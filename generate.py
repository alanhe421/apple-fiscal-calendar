import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / "periods.csv").open() as source:
    periods = list(csv.DictReader(source))

for lang, name in [("en", "Apple Fiscal Calendar"), ("zh-CN", "苹果财务日历")]:
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//alanhe421//Fiscal Calendar//EN",
             "CALSCALE:GREGORIAN", f"X-WR-CALNAME:{name}"]
    previous_end = None
    for row in periods:
        start = date.fromisoformat(row["start"])
        end = date.fromisoformat(row["end"])
        if (start.weekday(), end.weekday()) != (6, 5) or end < start:
            raise ValueError(row)
        if previous_end and start != previous_end + timedelta(days=1):
            raise ValueError(row)
        previous_end = end
        fy, month = row["fy"], int(row["month"])
        quarter = (month + 2) % 12 // 3 + 1
        if lang == "en":
            title = f"Apple FY{fy} Q{quarter} · Fiscal {date(2000, month, 1):%B}"
            details = "App Store sales reporting period."
        else:
            title = f"苹果 {fy} 财年 Q{quarter} · 财务 {month} 月"
            details = "App Store 销售报告统计周期。"
        lines.extend(["BEGIN:VEVENT", f"UID:{fy}-{month}-{lang}@apple-fiscal-calendar.alanhe421",
                      f"DTSTAMP:{row['revision']}", f"DTSTART;VALUE=DATE:{start:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{end + timedelta(days=1):%Y%m%d}",
                      f"SUMMARY;LANGUAGE={lang}:{title}", f"DESCRIPTION;LANGUAGE={lang}:{details}",
                      "TRANSP:TRANSPARENT", "END:VEVENT"])
    lines.append("END:VCALENDAR")
    (ROOT / f"{lang}.ics").write_bytes(("\r\n".join(lines) + "\r\n").encode())

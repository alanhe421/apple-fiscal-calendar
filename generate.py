import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / "periods.csv").open() as source:
    periods = list(csv.DictReader(source))

for lang, name in [("en", "App Store Payouts"), ("zh-CN", "App Store 打款日历")]:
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
        payday = date.fromisoformat(row["payday"])
        if payday <= end:
            raise ValueError(row)
        if lang == "en":
            title = "App Store estimated payout"
            details = f"Sales period: {start} to {end} (inclusive)."
        else:
            title = "App Store 预计打款"
            details = f"销售区间：{start} 至 {end}（含首尾）。"
        lines.extend(["BEGIN:VEVENT", f"UID:{fy}-{month}-{lang}@apple-fiscal-calendar.alanhe421",
                      f"DTSTAMP:{row['revision']}", "SEQUENCE:1", f"DTSTART;VALUE=DATE:{payday:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{payday + timedelta(days=1):%Y%m%d}",
                      f"SUMMARY;LANGUAGE={lang}:{title}", f"DESCRIPTION;LANGUAGE={lang}:{details}",
                      "TRANSP:TRANSPARENT", "END:VEVENT"])
    lines.append("END:VCALENDAR")
    (ROOT / f"{lang}.ics").write_bytes(("\r\n".join(lines) + "\r\n").encode())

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
            details = f"Sales (inclusive): {start} to {end}"
        else:
            title = "App Store 预计打款"
            details = f"销售区间：{start} 至 {end}"
        lines.extend(["BEGIN:VEVENT", f"UID:{fy}-{month}-{lang}@apple-fiscal-calendar.alanhe421",
                      f"DTSTAMP:{row['revision']}", "SEQUENCE:1", f"DTSTART;VALUE=DATE:{payday:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{payday + timedelta(days=1):%Y%m%d}",
                      f"SUMMARY;LANGUAGE={lang}:{title}", f"DESCRIPTION;LANGUAGE={lang}:{details}",
                      "TRANSP:TRANSPARENT", "END:VEVENT"])
    lines.append("END:VCALENDAR")
    (ROOT / f"{lang}.ics").write_bytes(("\r\n".join(lines) + "\r\n").encode())

# Google Play: sales period is the calendar month; payout is estimated on the
# 15th of the following month, moved to the next US business day if it falls on
# a weekend or a US Federal Reserve bank holiday.
def nth_weekday(year, month, weekday, n):
    first = date(year, month, 1)
    return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))


def us_bank_holidays(year):
    fixed = [date(year, 1, 1), date(year, 6, 19), date(year, 7, 4), date(year, 11, 11), date(year, 12, 25)]
    # The Federal Reserve observes Sunday holidays on Monday; Saturday holidays are not moved.
    observed = {d + timedelta(days=1) if d.weekday() == 6 else d for d in fixed}
    return observed | {
        nth_weekday(year, 1, 0, 3),   # Martin Luther King Jr. Day
        nth_weekday(year, 2, 0, 3),   # Presidents Day
        nth_weekday(year, 5, 0, 5) if nth_weekday(year, 5, 0, 5).month == 5 else nth_weekday(year, 5, 0, 4),  # Memorial Day
        nth_weekday(year, 9, 0, 1),   # Labor Day
        nth_weekday(year, 10, 0, 2),  # Columbus Day
        nth_weekday(year, 11, 3, 4),  # Thanksgiving
    }

GOOGLE_REVISION = "20261210T000000Z"
GOOGLE_FIRST, GOOGLE_LAST = (2025, 10), (2027, 9)

for lang, name in [("en", "Google Play Payouts"), ("zh-CN", "Google Play 打款日历")]:
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//alanhe421//Fiscal Calendar//EN",
             "CALSCALE:GREGORIAN", f"X-WR-CALNAME:{name}"]
    year, month = GOOGLE_FIRST
    while (year, month) <= GOOGLE_LAST:
        next_year, next_month = (year + 1, 1) if month == 12 else (year, month + 1)
        start = date(year, month, 1)
        end = date(next_year, next_month, 1) - timedelta(days=1)
        payday = date(next_year, next_month, 15)
        while payday.weekday() >= 5 or payday in us_bank_holidays(payday.year):
            payday += timedelta(days=1)
        if lang == "en":
            title = "Google Play estimated payout"
            details = f"Sales (inclusive): {start} to {end}"
        else:
            title = "Google Play 预计打款"
            details = f"销售区间：{start} 至 {end}"
        lines.extend(["BEGIN:VEVENT", f"UID:google-play-{year}-{month}-{lang}@apple-fiscal-calendar.alanhe421",
                      f"DTSTAMP:{GOOGLE_REVISION}", "SEQUENCE:1", f"DTSTART;VALUE=DATE:{payday:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{payday + timedelta(days=1):%Y%m%d}",
                      f"SUMMARY;LANGUAGE={lang}:{title}", f"DESCRIPTION;LANGUAGE={lang}:{details}",
                      "TRANSP:TRANSPARENT", "END:VEVENT"])
        year, month = next_year, next_month
    lines.append("END:VCALENDAR")
    (ROOT / f"google-play.{lang}.ics").write_bytes(("\r\n".join(lines) + "\r\n").encode())

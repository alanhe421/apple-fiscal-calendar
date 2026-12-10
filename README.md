# Apple Fiscal Calendar

**English** · [简体中文](README.zh-CN.md)

Track estimated App Store payouts. Each payout appears as a single all-day event with the first and last dates of the sales period it covers. The calendar includes no alerts.

## Subscribe

Copy the URL for your preferred language into your calendar app’s subscription field to receive updates.

| Language | Subscription URL |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/en.ics` |

### Google Play

Google Play settles by calendar month (1st to month end) and pays out around the 15th of the following month; if the 15th falls on a weekend or a US Federal Reserve bank holiday, the payout moves to the next business day. These calendars are separate from the App Store ones.

| Language | Subscription URL |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.en.ics` |

For Google Calendar, choose **From URL** and replace `webcal://` with `https://`.

## Data and maintenance

The calendar covers fiscal years 2026 and 2027. Estimated payout dates and sales periods come from [RevenueCat’s payout tables](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates).

To update an entry, copy its **Payday** and **Sales period** into `periods.csv`, update its `revision` timestamp, and run `python3 generate.py`. Commit the CSV and the generated calendar files together.

The Google Play calendars are generated from rules in `generate.py` and cover sales months 2025-10 through 2027-09. To extend them, change `GOOGLE_LAST` and rerun the script.

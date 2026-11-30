# Apple Fiscal Calendar

**English** · [简体中文](README.zh-CN.md)

Track estimated App Store payouts. Each payout appears as a single all-day event with the first and last dates of the sales period it covers. The calendar includes no alerts.

## Subscribe

Copy the URL for your preferred language into your calendar app’s subscription field to receive updates.

| Language | Subscription URL |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/en.ics` |

For Google Calendar, choose **From URL** and replace `webcal://` with `https://`.

## Data and maintenance

The calendar covers fiscal years 2026 and 2027. Estimated payout dates and sales periods come from [RevenueCat’s payout tables](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates).

To update an entry, copy its **Payday** and **Sales period** into `periods.csv`, update its `revision` timestamp, and run `python3 generate.py`. Commit the CSV and both generated calendar files together.

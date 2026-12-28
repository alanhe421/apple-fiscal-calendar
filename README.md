# Apple Fiscal Calendar

**English** · [简体中文](README.zh-CN.md)

Track estimated App Store and Google Play payouts. Each payout appears as a single all-day event with the first and last dates of the sales period it covers.

## Subscribe

App Store and Google Play are separate calendars; subscribe to either or both. Copy the URL for your calendar app. Both URL styles point to the same file; only the prefix differs.

### Apple Calendar (iPhone, iPad, Mac)

Use the `webcal://` URL. Opening it in Safari brings up the subscription prompt; you can also paste it when adding a subscription calendar in the Calendar app.

App Store

```
webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/en.ics
```

Google Play

```
webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.en.ics
```

### Google Calendar

Use the `https://` URL. In Google Calendar on a computer, click **+** next to **Other calendars**, choose **From URL**, paste the URL, and click **Add calendar**.

App Store

```
https://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/en.ics
```

Google Play

```
https://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.en.ics
```

### Display and refresh

The calendars include no alerts. How soon an update shows up depends on how often your calendar app refreshes subscriptions.

## What is included

- **App Store**: estimated payout dates by Apple fiscal month.
- **Google Play**: settles by calendar month (1st to month end) and pays out around the 15th of the following month; if the 15th falls on a weekend or a US Federal Reserve bank holiday, the payout moves to the next business day.

All payout dates are estimates; actual arrival depends on your bank.

## Data and maintenance

The calendar covers fiscal years 2026 and 2027. Estimated payout dates and sales periods come from [RevenueCat’s payout tables](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates).

To update an entry, copy its **Payday** and **Sales period** into `periods.csv`, update its `revision` timestamp, and run `python3 generate.py`. Commit the CSV and the generated calendar files together.

The Google Play calendars are generated from rules in `generate.py` and cover sales months 2025-10 through 2027-09. To extend them, change `GOOGLE_LAST` and rerun the script.

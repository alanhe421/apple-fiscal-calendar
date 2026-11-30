# Apple Fiscal Calendar · 苹果财务日历

选择一种语言，复制地址到日历应用的「添加订阅日历」。每个全天事件覆盖一个 App Store 财务月，包含财年和季度。订阅随文件更新。

| Language | Subscription URL |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/HEAD/zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/HEAD/en.ics` |

For Google Calendar, choose **From URL** and replace `webcal://` with `https://`.

## 数据与维护

覆盖 FY2026 和 FY2027。日期取自 [RevenueCat 逐月表](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates)。社区整理版，尚待对照需登录的 [App Store Connect 财务日历](https://appstoreconnect.apple.com/WebObjects/iTunesConnect.woa/wa/jumpTo?page=fiscalcalendar) 核验。事件仅标记销售统计周期。

新增财年或更正日期时，按官方日历更新 periods.csv（end 含当天），填写 UTC 修订时间，运行 `python3 generate.py` 并提交数据和两份日历。保持财年、月份和订阅地址稳定，客户端即可识别同一事件。

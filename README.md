# Apple Fiscal Calendar · 苹果财务日历

选择一种语言，复制地址到日历应用的「添加订阅日历」。只在预计打款日显示一个全天事件，详情列出该笔款项对应的销售起止日期（含首尾）。日历不设置通知。订阅随文件更新。

| Language | Subscription URL |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/HEAD/zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/HEAD/en.ics` |

For Google Calendar, choose **From URL** and replace `webcal://` with `https://`.

## 数据与维护

覆盖 FY2026 和 FY2027。日期取自 [RevenueCat 逐月表](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates)。打款日为预估日期。

更新时对照表中的 Payday 和 Sales period 修改 periods.csv，更新 revision 并运行 `python3 generate.py`，同时提交两份订阅文件。

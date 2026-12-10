# 苹果财务日历

[English](README.md) · **简体中文**

选择一种语言，复制地址到日历应用的「添加订阅日历」。只在预计打款日显示一个全天事件，详情列出该笔款项对应的销售起止日期（含首尾）。日历不设置通知。订阅随文件更新。

| 语言 | 订阅地址 |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/en.ics` |

### Google Play

Google Play 按自然月结算（1 号至月底），预计于次月 15 号打款；15 号若逢周末或美国联邦银行假日（Federal Reserve 假日）则顺延至下一个工作日；实际到账以银行为准。日历与 App Store 分开，按需订阅。

| 语言 | 订阅地址 |
|---|---|
| 简体中文 | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.zh-CN.ics` |
| English | `webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.en.ics` |

在 Google 日历中，选择「通过网址添加」，并将地址开头的 `webcal://` 换成 `https://`。

## 数据与维护

覆盖 FY2026 和 FY2027。日期取自 [RevenueCat 逐月表](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates)。打款日为预估日期。

更新时对照表中的 Payday 和 Sales period 修改 periods.csv，更新 revision 并运行 `python3 generate.py`，同时提交生成的订阅文件。

Google Play 日历由 `generate.py` 按规则自动生成，覆盖 2025-10 至 2027-09 的销售月；如需延长，修改脚本中的 `GOOGLE_LAST` 后重新运行。

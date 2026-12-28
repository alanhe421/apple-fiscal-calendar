# 苹果财务日历

[English](README.md) · **简体中文**

可订阅的 App Store 与 Google Play 打款日历。只在预计打款日显示一个全天事件，详情列出该笔款项对应的销售起止日期（含首尾）。

## 订阅

App Store 和 Google Play 是两个独立的日历，按需订阅。按你用的日历应用复制对应地址。两种地址指向同一个文件，只是开头不同。

### 苹果日历（iPhone、iPad、Mac）

使用 `webcal://` 开头的地址。在 Safari 中打开会弹出订阅窗口，也可以在日历应用里「添加订阅日历」时粘贴。

App Store

```
webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/zh-CN.ics
```

Google Play

```
webcal://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.zh-CN.ics
```

### Google 日历

使用 `https://` 开头的地址。在电脑上打开 Google 日历，点「其他日历」旁的 **+**，选择「通过网址添加」，粘贴地址后点「添加日历」。

App Store

```
https://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/zh-CN.ics
```

Google Play

```
https://raw.githubusercontent.com/alanhe421/apple-fiscal-calendar/main/google-play.zh-CN.ics
```

### 显示与刷新

日历不设置通知。更新多久能看到，取决于日历应用刷新订阅的频率。

## 收录内容

- **App Store**：按苹果财务月份列出预计打款日。
- **Google Play**：按自然月结算（1 号至月底），预计于次月 15 号打款；15 号若逢周末或美国联邦银行假日（Federal Reserve 假日）则顺延至下一个工作日。

打款日均为预估日期，实际到账以银行为准。

## 数据与维护

覆盖 FY2026 和 FY2027。日期取自 [RevenueCat 逐月表](https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates)。打款日为预估日期。

更新时对照表中的 Payday 和 Sales period 修改 periods.csv，更新 revision 并运行 `python3 generate.py`，同时提交生成的订阅文件。

Google Play 日历由 `generate.py` 按规则自动生成，覆盖 2025-10 至 2027-09 的销售月；如需延长，修改脚本中的 `GOOGLE_LAST` 后重新运行。

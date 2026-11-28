# 销售执行手册

目标：**7 天内拿到第一个付费小单，30 天内做出 3 个可展示案例。**

核心原则：不卖“我会 AI”，卖“我能把你每周 3 小时的重复整理变成 1 份可交付的简报”。

## 0. 先把 GitHub 账号变成店面

你的仓库不是简历，是**24 小时营业的样品柜台**。

```bash
git init
git remote add origin git@github.com:<你的用户名>/ai-brief-automation-demo.git
git add .
git commit -m "Add AI brief automation portfolio"
git push -u origin main
```

推送后做 5 件事：

1. 仓库 Description 填：`AI automation portfolio: JSON feeds → dedupe → summary → Markdown/HTML brief`
2. Topics 加：`ai-automation`、`python`、`rss`、`content-automation`、`freelance`
3. 把仓库 **Pin** 到个人主页
4. 在 GitHub Profile README 加一段“可接小项目”的说明和仓库链接
5. README 里放生成的 HTML 截图，而不是只放代码

Profile README 可贴这段：

```markdown
## Available for small projects

I build AI-powered automation for repetitive information work:
RSS/web feeds → cleanup → keyword scoring → summary → Markdown/HTML delivery.

Portfolio: https://github.com/<你的用户名>/ai-brief-automation-demo
```

## 1. 卖给谁（按优先级）

| 优先级 | 买家画像 | 他的痛点 | 去哪找 | 你卖的版本 | 起步价建议 |
|---|---|---|---|---|---|
| P0 | 内容创业者 / 知识博主 / 公众号运营 | 每周手动翻资讯、竞品、读者反馈 | 小红书、即刻、公众号评论区、知识星球、微信社群 | 行业周报自动化 | ¥399–899 |
| P0 | 独立开发者 / 小 SaaS 团队 | issue、用户反馈、更新日志没人整理 | V2EX、GitHub Discussions、电鸭、Indie Hackers | 反馈简报 / 更新日志自动化 | ¥599–1299 |
| P1 | 电商 / 跨境运营 | 竞品价格、评论、平台规则变化要盯 | 卖家社群、电鸭、行业论坛 | 监控表 + AI 摘要 | ¥899–1999 |
| P1 | 海外小团队 / 咨询顾问 | weekly research brief 耗人力 | Upwork、We Work Remotely、LinkedIn | Fixed-price brief automation | $99–299 |
| P2 | 大厂 / 强合规企业 | 流程长、采购慢、要资质 | 暂时不去 | 暂不接 | — |

**先打 P0**：中文沟通、付款方便、验收简单。海外平台作为第二步，不要一上来就 all in。

## 2. 不卖给谁

- 链上悬赏、钱包连接、先交 gas / 押金的单
- 要你提供账号密码、绕过登录或反爬的单
- 没有明确数据源、没有验收标准，只说“帮我搞个 AI”的单
- 要求“保证涨粉 / 保证转化 / 保证赚钱”的结果型承诺
- 大厂采购、需要发票和合同流程的单（现阶段不划算）

## 3. 怎么卖：四步漏斗

1. **15 分钟诊断**：问清数据源、输出格式、频率、谁看、现在花多久
2. **付费小样**：¥199–299，做 1 页样例，正式成交时抵扣
3. **正式小项目**：固定范围、固定价格、固定工期、含 1 轮修改
4. **包月复购**：每周/每月固定简报，变成稳定现金流

不要免费做完整方案。免费只给“诊断建议”，不交成品。

## 4. 三条可以直接发的消息

### A. 电鸭 / V2EX（中文，帖子回复或私信）

你好，我看你帖子提到需要整理（行业资讯 / 用户反馈 / 竞品更新）。我最近做了一个可运行的自动化简报 demo：输入 → 去重 → 关键词筛选 → 摘要 → Markdown/HTML，代码和样例输出都在 GitHub。

我可以先按你 5–10 条真实样例做一个 1 页小样，¥199，成交正式单时抵扣。合适的话再谈完整流程。仓库：（你的 GitHub 链接）

### B. 小红书 / 公众号 / 知识星球（中文）

你好，看到你每周都在整理（行业动态 / 竞品 / 读者留言）。这类重复工作我做成了一个自动化 demo，人只需要最后确认，输出可以直接发。

代码和输出样例在 GitHub：（链接）。如果你愿意，我可以先用你的一份公开样例做 1 页演示，不改动你现有系统。

### C. Upwork / We Work Remotely（英文）

Hi — I noticed you need help with recurring research/content cleanup. I built a runnable AI brief automation: JSON/RSS-style input → dedupe → keyword scoring → summary → Markdown + HTML output.

I can do a small paid sample (5–10 items, one output format) before we scope a larger project. Portfolio: (your GitHub link)

## 5. 平台怎么选

- **电鸭社区**：中文远程/外包社区，帖子里有“外包零活 / 线上兼职 / AI”等分类，活跃度高；属于社区撮合，结算和真实性要自己确认，先小单试水。
- **Upwork**：第三方 2026 资料显示注册免费、每份合同服务费约 0–15%、投标需购买 Connects；中国大陆注册资格以官网为准。AI 相关工作增长明显，但低复杂度工作也在被自动化挤压，所以别卖“廉价劳动力”，卖“可交付的自动化”。
- **We Work Remotely**：页面没有独立的 Part-Time 分类，但可见 `Contract`、`Full-Time/Part-Time`、`FT/PT` 标签，以及 AI prompt engineering 的 FT/PT 职位；用 `Contract`、`FT/PT`、`AI automation` 做关键词筛，并核对地区限制。
- **小红书 / 即刻 / V2EX**：不是招聘站，是“痛点发现地”。先观察别人抱怨什么，再带着 demo 去回复。

## 6. 第一周执行表

| 天数 | 动作 | 完成标准 |
|---|---|---|
| Day 1 | 推送仓库、Pin、写好 Profile | GitHub 主页能看到 demo 和接单说明 |
| Day 2 | 做 3 个垂直样例：资讯周报、用户反馈、竞品监控 | 3 份截图 + 3 段 30 秒说明 |
| Day 3–4 | 发 15 条消息：电鸭 5、V2EX 3、小红书/社群 5、Upwork 2 | 15 条真实发送记录 |
| Day 5 | 跟进一次，只问“是否需要我按样例做个演示” | 3 个以上回复 |
| Day 6–7 | 收 ¥199 小样费，交付 1 页样例 | 1 个付费小样或 1 个明确意向 |

目标数字不是承诺，是执行节奏：**15 条消息 → 3 个回复 → 1 个小样 → 1 个正式单**。

## 7. 成交规则

- ¥1000 以下：先收款后开工
- ¥1000 以上：50% 预付，50% 交付后付
- 含 1 轮修改，超出按 ¥100–200/次计
- 交付物写进消息：脚本/工作流 + Markdown + HTML + 运行截图
- 每个客户都要一句评价，作为下一个客户的信任材料

## 8. 异议处理

| 客户说 | 你回答 |
|---|---|
| “太贵了” | “那我们先缩小到 5 条输入、1 种输出、1 轮修改，价格也降下来。” |
| “你没有真实案例” | “这是可运行 demo，不是口头案例。你可以先花 ¥199 看一份按你数据做的 1 页小样。” |
| “能保证效果吗” | “我不能保证业务结果，但能保证交付物和运行截图；验收标准我们先写清楚。” |
| “先免费做一下” | “免费只做 15 分钟诊断，成品需要付费小样，这样双方都省心。” |
| “我要你帮我运营账号” | “这属于代运营，不在当前服务范围；我可以先做内容整理和简报自动化。” |

## 9. 一句话定位

> 我把重复的资讯 / 反馈整理做成可运行的自动化流程，人只做最后确认。

客户问“你是做什么的”，就背这句，然后发 GitHub 链接。

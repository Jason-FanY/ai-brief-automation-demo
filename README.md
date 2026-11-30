# AI 自动化简报服务（作品集 Demo）

一个可运行、可验证的 AI 自动化接单作品集示例。它把“公开信息 → 清洗去重 → 关键词打分 → 摘要 → Markdown/HTML 交付”的完整链路做成脚本，用来向客户证明你能把重复工作接成自动化流程。

> 说明：仓库里的文章均为**练习数据**，不代表真实客户成果，也不包含任何账户密码、钱包地址或第三方凭据。

## 它能做什么

- 读取 JSON 格式的资讯输入
- 按 URL 去重
- 按关键词筛选并按关键词密度打分
- 抽取关键句生成摘要
- 输出 Markdown 和 HTML 两种交付格式
- 提供单元测试和 GitHub Actions 自动运行

## 快速运行

```bash
python src/brief_generator.py \
  --feeds data/sample_feeds.json \
  --output examples/output_sample.md \
  --html-output examples/output_sample.html \
  --keywords AI 自动化 n8n \
  --limit 5
```

运行测试：

```bash
python -m unittest discover -s tests -v
```

示例输出：

- [Markdown 简报](examples/output_sample.md)
- [HTML 简报](examples/output_sample.html)
- [流程图](workflows/brief_pipeline.mmd)
- [三张演示配图](docs/DEMO_SAMPLES.md)：行业周报 / 用户反馈 / 竞品监控

## 可包装成什么服务

| 服务 | 输入 | 交付 | 建议起步价 |
|---|---|---|---|
| 信息简报自动化 | RSS/网页/表格 | Markdown + HTML 简报 | ¥300–800/套 |
| 私有知识库问答 | PDF/文档/网页 | 可追溯问答 demo | ¥800–2000/套 |
| 竞品/价格监控 | 公开商品页 | 监控表 + 异常通知 | ¥500–1500/套 |

价格为**起步报价建议**，不是市场均价；实际报价按客户规模、数据来源和交付频率调整。

## 交付边界

- 不做绕过登录、反爬或访问控制的数据采集
- 不处理银行卡、钱包私钥、账号密码等敏感凭据
- 不承诺“保证赚钱”“保证流量”“保证模型效果”
- 所有 AI 生成内容交付前保留人工复查

详细交付说明见 [docs/DELIVERY.md](docs/DELIVERY.md)，客户沟通话术见 [docs/OUTREACH.md](docs/OUTREACH.md)。

## 技术栈

- Python 3.10+（仅标准库，无需安装依赖）
- Markdown / HTML 双格式输出
- GitHub Actions（可选，用于定时生成示例简报）

## 下一步

1. 把这个仓库推到你的 GitHub
2. 用真实但已获授权的公开数据源替换 `data/sample_feeds.json`
3. 生成一份带截图和说明的 README，作为作品集首页
4. 按 `docs/OUTREACH.md` 里的模板去远程岗位平台和客户社群接单
5. 按 [docs/SALES_PLAYBOOK.md](docs/SALES_PLAYBOOK.md) 执行 7 天销售计划，明确卖给谁、去哪找、怎么报价
6. 用 [docs/DEMO_SAMPLES.md](docs/DEMO_SAMPLES.md) 做 3 张演示截图，作为帖子配图
7. 用 [docs/OUTREACH_15.md](docs/OUTREACH_15.md) 发首轮 15 条消息
8. 用 [docs/QUOTE_SHEET.md](docs/QUOTE_SHEET.md) 给客户发一页报价单
9. 用 [docs/TARGETS_5.md](docs/TARGETS_5.md) 回复首批 5 个公开目标帖子
10. 用 [docs/OUTREACH_LOG.md](docs/OUTREACH_LOG.md) 记录发送结果与后续跟进

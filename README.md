# 金融 / 投资 · Agent Skills

面向**「投资、找标的」**视角的 Claude Agent Skills——站在研究漏斗最上游，从一条产业链里定位价值捕获环节、筛出可投公司。

> 核心纪律：**证据驱动、每个环节按四问评分、短板一票否决**。输出 ticker 清单，深度单公司工作交给「[公司分析](https://github.com/haoyu-zhu/company-analysis-skills)」模块承接。

## 收录的 Skill

| Skill | 做什么 |
|---|---|
| [`value-chain-investing`](value-chain-investing/) | 产业链投资分析：映射链条 → 给每个环节打分 → 定位利润被谁持久捕获 → 输出排序后的可投公司清单 + 买入纪律 + 风险闸门。自带联网检索经营数据，不依赖本地财报。 |

> 这个模块还在起步，后续会陆续补充更多投资 / 市场向的 skill。

## 怎么用

这是一个 [Claude Agent Skill](https://docs.claude.com/en/docs/claude-code/skills)。把 skill 文件夹放到你的 skills 目录下即可（本地 Claude Code 通常是 `~/.claude/skills/`）：

```bash
cp -r value-chain-investing ~/.claude/skills/
```

然后在对话里说出触发词（如「帮我分析光模块产业链找投资标的」「这条链谁最赚钱」），Agent 会自动挂载。

## 相关

同系列另外两个模块：[公司分析](https://github.com/haoyu-zhu/company-analysis-skills) · [行业分析](https://github.com/haoyu-zhu/industry-analysis-skills)

作者主页：<https://haoyu-zhu.github.io/me/>

## 许可

[MIT](LICENSE) © 2026 haoyu-zhu

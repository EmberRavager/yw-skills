# yw-skills

八个独立的 Codex Skills。每个目录都包含自己的操作步骤和所需资料，可单独安装。其他技能已内置适用的调研规则，无需预先安装 research。

## 选择技能

| Skill | 用途 |
| --- | --- |
| [research](skills/research/SKILL.md) | 核实技术结论、比较方案、准备有来源的面试答案。 |
| [learn](skills/learn/SKILL.md) | 讲解概念和论文，结合例子、练习与反馈。 |
| [dev](skills/dev/SKILL.md) | 开发功能、重构、验证和验收。 |
| [fix](skills/fix/SKILL.md) | 复现故障、定位根因和验证修复。 |
| [review](skills/review/SKILL.md) | 审查代码差异、回归风险和测试覆盖。 |
| [prompt](skills/prompt/SKILL.md) | 从零设计或优化通用提示词、Agent 指令和工作流模板。 |
| [pm](skills/pm/SKILL.md) | 调研市场与竞品，拆解需求、评估方案和撰写 PRD。 |
| [design](skills/design/SKILL.md) | 设计和评审界面，验证交互与响应式布局。 |

## 容易混淆的任务

优先遵循用户指定的技能和交付范围。未指定时按要交付的结果选择主技能。复合任务按阶段衔接，复用已确认的需求、证据和测试结果。下表是分工示例，每个技能都能单独使用。

| 场景 | 任务与分工 |
| --- | --- |
| 阅读论文 | 核实实验能否支持结论用 `research`，带读并出练习用 `learn`。 |
| 选择搜索方案 | 比较引擎延迟和成本用 `research`，判断首版是否值得做搜索用 `pm`。 |
| 新增搜索 | 确定目标用户、范围与验收标准用 `pm`，设计搜索入口和空状态用 `design`，按定稿接入查询服务用 `dev`。 |
| 修改搜索页 | 恢复失效的筛选用 `fix`，新增筛选能力用 `dev`，优化筛选交互用 `design`。 |
| 检查改动 | 开发交付前自查由 `dev` 完成，独立查 PR 回归用 `review`，只评页面易用性用 `design`。仅评审时保留原文件。 |
| 输出格式错误 | 指令中字段定义冲突用 `prompt`，合法输出被解析器拒绝用 `fix`。 |

## 在 Codex 中安装

选择需要的一行粘贴到 Codex。安装后在新对话中调用，若未显示可重启 Codex。已安装的旧副本需自行更新，替换前保留本地改动。

```text
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/research
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/learn
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/dev
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/fix
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/review
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/prompt
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/pm
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/design
```

## 调研与验证

技术问题按需查 P0 官方文档与工程博客、P1 成熟开源项目源码、P2 论文与基准、P3 国内大厂和开发者实践。产品与设计按领域调整来源。简单任务直接处理，争议问题深入查证。访问受限时说明缺口，实测结论只覆盖实际运行的场景。

```text
$research 逐题核实 Agent 面试题中的超时、重试和幂等，附源码和适用版本。
$learn 带我理解 Transformer，从一个可以手推的例子开始。
$dev 给任务列表加游标分页，保留现有筛选。
$fix 查清为什么翻到第二页会重复显示第一条数据。
$review 审查当前 diff 是否会破坏旧客户端。
$prompt 帮我写一份可复用的提示词，把会议记录整理成团队行动清单。
$pm 把这个产品想法拆成 MVP，并列出验收标准。
$design 为工具执行日志做一个桌面和手机都能用的页面。
```

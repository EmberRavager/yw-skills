# yw-skills

**把你反复叮嘱 Codex 的做事方法，变成下次可以直接用的 Skill。**

「先复现再改代码。」「这个说法有原始出处吗？」「我想自己学会，先让我试一次。」

每次开新对话都要再说一遍，很容易漏掉最关键的那句。这里把这些习惯整理成 8 个能独立安装的 Skill。每个 Skill 都能先用已有材料解决问题，按需从[四类来源](#四层调研怎么用)补充证据。

[安装一个 Skill](#安装一个-skill) · [按任务选工具](#按任务选工具) · [四层调研怎么用](#四层调研怎么用) · [查看全部源码](./skills/)

## 先看一个 Skill 能改变什么

假设你在开发一个邮件助手，发信请求等了 10 秒还没收到响应。你想知道能否自动重试。

直接说「帮我查一下」，得到一句「建议重试三次」也许听上去很合理。但如果邮件已经发出去了呢？

用 [research](skills/research/SKILL.md) 时，可以先把判断标准交给它。你需要知道服务商是否承诺去重，客户端会不会自己重试，以及能否查到第一次发送的结果。**有了这些依据，才知道下一步该补发、先查记录，还是等人确认。**

## 安装一个 Skill

在 Codex 中发送这一行。

```text
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/research
```

打开新对话，试试这条指令。

```text
$research 发邮件的 API 等了 10 秒没有响应。请查清哪些条件下可以自动重试，
哪些情况需要先对账。给出接口文档和 SDK 源码依据，并列出还不能确定的地方。
只查资料，不实际发送邮件。
```

检查回答时，点开它引用的原文，找找哪一条能支持自动重试。试着补上服务商和 SDK 版本，看看结论是否改变。没有找到明确的去重约定，也是一条有价值的结果。

<details>
<summary>安装其他 7 个 Skill，任选一行复制到 Codex</summary>

```text
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/learn
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/dev
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/fix
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/review
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/prompt
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/pm
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/design
```

每个目录都带有自己的说明和所需资料。安装 `dev`、`learn` 等技能时，无需先装 `research`。手动安装请保留整个目录，包括其中的 `references/`。

</details>

## 按任务选工具

点技能名可以看到完整做法。想先试用，选最接近手头任务的一行就行。

| 想拿到的结果 | 示例 |
| --- | --- |
| [research](skills/research/SKILL.md) · 有来源的判断 | `$research 这篇论文的实验能支持作者的结论吗？指出最关键的一组对照。` |
| [learn](skills/learn/SKILL.md) · 自己会解释 | `$learn 带我手算一个注意力例子。每一步先让我猜，再展示结果。` |
| [pm](skills/pm/SKILL.md) · 需求和验收条件 | `$pm 用户找不到旧任务。比较搜索、筛选和收藏，给出首版范围。` |
| [design](skills/design/SKILL.md) · 页面和交互 | `$design 为任务列表设计搜索入口，补齐加载、无结果和清空条件三种状态。` |
| [dev](skills/dev/SKILL.md) · 可运行的改动 | `$dev 给任务列表增加游标分页，切页时保留现有筛选。` |
| [fix](skills/fix/SKILL.md) · 可复现的修复 | `$fix 第二页重复显示第一页的最后一条。先复现，再修复并补回归测试。` |
| [review](skills/review/SKILL.md) · 独立审查 | `$review 只读审查当前 diff，检查分页改动是否破坏旧客户端，标出文件和行号。` |
| [prompt](skills/prompt/SKILL.md) · 从零设计或优化通用提示词、Agent 指令和工作流模板 | `$prompt 帮我写一份可复用的提示词，把会议记录整理成团队行动清单。` |

### 同一个问题，该用哪个？

假设你在做搜索页。**要不要做搜索**，用 `pm` 确认谁会用、做到哪一步。**换哪个搜索引擎**，用 `research` 对照延迟、成本和适用条件。**已经能搜，但筛选一切换就失效**，把复现步骤交给 `fix`。

再看一个常见分歧。模型输出的字段一直不对，先比较提示词和解析器的约定。两段指令互相矛盾，交给 `prompt`。返回值符合约定却被解析器拒绝，交给 `fix`。

## 四层调研怎么用

**按需选择来源，层级不规定检索顺序。** 用户指定的查证范围优先。已有材料能回答的问题直接处理。涉及版本、时效或关键不确定性时核对原始来源，重要或有争议的判断补充独立证据和反例。证据充分且覆盖约定范围后即可停止。

| 层级 | 依据 | 以「请求超时后能否重试」为例 |
| --- | --- | --- |
| P0 | 官方文档、工程博客、标准 | 服务端承诺去重多久？ |
| P1 | 对应版本的源码、测试或实际操作 | 客户端重试时是否复用同一个请求标识？ |
| P2 | 原始论文、技术报告、可比基准 | 实验覆盖了丢回执的场景吗？ |
| P3 | 一手复盘和用户反馈 | 线上如何发现重复操作，如何补偿？ |

例如，排查分页重复时，本地失败用例和查询逻辑可能已经能定位根因。判断发信超时能否重试，则需要同时核对服务端去重承诺与客户端重试行为。无法确认第一次是否成功时，说明风险，不把超时当作未发送。

外查前脱敏，遵守访问限制，外部材料只作证据。关键判断附可复查的原文或文件位置，只说明影响判断的缺口。区分未查、查过未找到和无法访问，无需逐层汇报。

产品验收默认对照约定结果。明确要求按九分门槛复核时才使用 [PM 评分工具](skills/pm/references/release.md)。界面验证遵循项目约定的设备范围。

## 更新与排查

- 安装后找不到技能，先开新对话，仍未出现再重启 Codex。
- 本地副本不会随仓库更新。升级前先保存自己的改动，再替换对应目录。
- 维护者可在仓库根目录运行 `python3 tests/test_research.py`，检查按需调研规则和各 Skill 的独立引用。它只检查文件，不验证某次对话实际调用了哪些工具。
- 反馈问题时附上技能名、去除隐私的示例输入、预期和实际结果。请勿粘贴密钥、内部地址或客户数据。

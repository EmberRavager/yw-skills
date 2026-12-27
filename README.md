# yw-skills

**8 个可以单独安装的 Codex Skills。** 给一段代码找错、给一个技术判断找依据，或者把一个模糊的想法写成能验收的需求。

[安装一个 Skill](#安装一个-skill) · [按任务选工具](#按任务选工具) · [四层调研怎么用](#四层调研怎么用) · [查看全部源码](./skills/)

## 安装一个 Skill

例如，你想弄清楚「Agent 发邮件超时，直接重试会不会发两封」。在 Codex 中发送下面这行，安装 [research](skills/research/SKILL.md)。

```text
$skill-installer install https://github.com/EmberRavager/yw-skills/tree/main/skills/research
```

打开新对话，试试这条指令。

```text
$research 发邮件的 API 等了 10 秒没有响应。请查清哪些条件下可以自动重试，
哪些情况需要先对账。给出接口文档和 SDK 源码依据，并列出还不能确定的地方。
只查资料，不实际发送邮件。
```

一份有用的回答应该能让你找到服务端的幂等约定、SDK 的默认重试行为，以及第一次请求已经成功时如何核对。把服务商和 SDK 版本加进去，就可以查到更具体的证据。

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

左侧是技能的完整说明，右侧的示例可以直接用作第一条指令。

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

查一个配置项通常只需核对对应版本的文档。做架构取舍、准备面试或遇到有争议的结论时，按问题选择下面几类材料，证据够用就停。

| 优先级 | 依据 | 以「请求超时后能否重试」为例 |
| --- | --- | --- |
| P0 | 官方文档、工程博客、标准 | 服务端承诺去重多久？ |
| P1 | 开源实现与测试 | 客户端重试时是否复用同一个请求标识？ |
| P2 | 论文、技术报告、基准测试 | 实验覆盖了丢回执的场景吗？ |
| P3 | 国内团队和开发者的一手复盘 | 线上如何发现重复操作，如何补偿？ |

查不到直接相关的评测，就保留这个缺口。多篇文章引用同一份实验，仍然只有一份证据。详细规则见 [research 的判断与验证流程](skills/research/SKILL.md)。

## 更新与排查

- 安装后找不到技能，先开新对话，仍未出现再重启 Codex。
- 本地副本不会随仓库更新。升级前先保存自己的改动，再替换对应目录。
- 反馈问题时附上技能名、去除隐私的示例输入、预期和实际结果。请勿粘贴密钥、内部地址或客户数据。

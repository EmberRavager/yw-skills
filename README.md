# yw-skills

**把你反复叮嘱 Codex 的做事方法，变成下次可以直接用的 Skill。**

「先复现再改代码。」「这个说法有原始出处吗？」「我想自己学会，先让我试一次。」

每次开新对话都要再说一遍，很容易漏掉最关键的那句。这里把这些习惯整理成 8 个能独立安装的 Skill。每个 Skill 都要求在给答案、选方案或改代码前做[四层调研](#四层调研怎么用)，并说明哪些判断有依据，哪些还缺证据。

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

**8 个 Skill 都要求先查完 P0–P3，再做决定。** 每道题、每个关键判断都要逐层检索。即使官方文档已经给出了答案，也要继续核对实现、实验和实践。相同问题在同一任务、同一版本和条件下可以共用证据，每题仍要写清依据。

| 层级 | 依据 | 以「请求超时后能否重试」为例 |
| --- | --- | --- |
| P0 | 官方文档、工程博客、标准 | 服务端承诺去重多久？ |
| P1 | GitHub 成熟开源项目的源码与测试 | 客户端重试时是否复用同一个请求标识？ |
| P2 | 最新相关论文、技术报告、基准测试 | 实验覆盖了丢回执的场景吗？ |
| P3 | 国内大厂技术博客和开发者的一手复盘 | 线上如何发现重复操作，如何补偿？ |

做设计时，四层分别查平台规范、真实交互、可用性研究和一线反馈。修故障时，还要把外部资料与本地失败用例对照。同一个报错可能有多种原因，别人的修复只能提供线索。

### 怎么看它有没有查

每层都要交代结果，可以很短。

- **已核对**　给出能定位到原文的链接或文件位置、日期或版本，并说清它支持什么判断。
- **未找到**　给出实际查过的范围和缺口。例如，基准只测了响应速度，无法说明丢失回执后会不会重复发送。
- **受限**　说明限制及影响。例如，用户要求只看本地材料，就不能把外部资料写成已查。

缺少相关研究时，保留缺口。多篇报道引用同一份实验，只算一份证据。可以对照工具调用记录和原文检查回答。仅列四个层级名称或四个链接，无法证明结论可靠。

## 更新与排查

- 安装后找不到技能，先开新对话，仍未出现再重启 Codex。
- 本地副本不会随仓库更新。升级前先保存自己的改动，再替换对应目录。
- 维护者可在仓库根目录运行 `python3 tests/test_research.py`，检查每个技能是否保留四层要求、证据状态和独立引用。它只检查文件，不验证某次对话实际调用了哪些工具。
- 反馈问题时附上技能名、去除隐私的示例输入、预期和实际结果。请勿粘贴密钥、内部地址或客户数据。

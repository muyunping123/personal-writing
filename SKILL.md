---
name: personal-writing
description: "Personalized academic drafting and revision in Chinese and English for management, management–algorithm design science, and algorithm papers. Use for 论文初稿、研究故事梳理、引言与综述、逻辑过渡、英文润色、LaTeX、符号表、理论与实验解释、管理启示、按我的风格写，以及 update 从指定本地 AI 写作修改记录学习个人习惯，或 baseline-update 完善共享写作基线。Combine common drafting habits, genre-specific guidance and independent personal preferences. Skip unrelated copywriting and technical work."
---

# personal-writing

采用匿名、持续演进的共享 baseline，叠加当前使用者独立维护的个人偏好。默认交付可直接使用的论文正文。共享内容只保留可迁移的写法；人名、机构、私有项目名、论文题名、来源文件名、独有方法缩写和可反查的原句不进入分发包。

## 1. 确定操作

| 模式 | 作用与入口 |
|---|---|
| 写作 | 组织研究故事、撰写初稿、润色或修订。使用 baseline 与个人层，本次改稿不自动持久学习。 |
| `update` | 从使用者指定的本地写作记录学习其个人习惯。读 [个人更新](references/update.md) 和 [材料归因](references/codex-intake.md)，仅写个人数据目录。 |
| `baseline-update` | 维护者补充共享知识或修改技能功能。读 [共享维护](references/baseline-maintenance.md)，更新 baseline 内容与版本。 |

明确的 `update` 始终走个人路径。持续沿用会话中已经明确的维护意图。作者署名、账户名或档案代号不能代替维护请求。普通“改这段”直接改稿；连续对话只贴新段落时沿用上次要求；同时要求改稿和长期学习时完成两项工作。

## 2. 加载通用层、体裁层与个人层

1. 在技能根目录运行 `python3 scripts/update.py show --genre hybrid`，按本稿替换体裁；显式选人可用 `show writer --genre hybrid`，查看与切换用 `list`、`use writer`。无个人档案时直接采用 baseline。
2. 每次写稿先读 [通用写作习惯](references/craft.md)，再读下表对应体裁。共用的研究故事、句段组织和语言规则统一放在通用层；体裁指南负责各自的论证任务。
3. 采用当前任务明确要求，其次为该范围已生效的个人规则，再为 baseline 默认值。只应用 `active`；保留 `candidate` 供后续学习。事实、数值、引文、定理和作者归属按实际材料处理。
4. 出现 baseline 变化时用 `status` 查看受影响项，按 [个人更新](references/update.md) 处理；个人规则和自定义提示词继续保留。个人规则与共享规则同义时只应用一次，有分歧时按上述优先级处理。

| 类型 | 论文主线 | 指南 |
|---|---|---|
| 管理类 `management` | 决策问题、理论机制、关系或策略、组织行动 | [管理类](references/management.md) |
| 管理算法交叉类 `hybrid` | 管理约束、所需能力、设计机制、理论解释、决策价值 | [交叉类](references/hybrid.md) |
| 算法类 `algorithm` | 形式化问题、方法瓶颈、算法设计、性质与实验 | [算法类](references/algorithm.md) |

按主要贡献选择整篇主线，用户指定优先；必要时补读相邻体裁。算法模块类型另在算法指南中按任务选读，不能把某篇模型固定成通用模板。

## 3. 所有初稿共同执行的写作习惯

- **先组织故事，再展开章节。** 具体情境与研究对象 → 关键矛盾或约束 → 现有研究进展 → 明确 gap → 本文响应 → 主要发现及意义。有合适案例时，让读者看见同一情境中哪项信息会改变判断。目标交代要回答什么，贡献说明实际得到什么。参见[贯穿式示例](references/writing-examples.md#decision-example)。
- **严格清除防御性写作。** 直接写研究完成了什么、发现了什么、如何发挥作用。删除默认追加的自我免责、假想质疑、过密口径说明和核验门闸，不写“是什么而不是什么”“X 无法说明 Y”“仍需更多证据”等模板。保持实际事实和必要定义，把模型条件放在方法位置；遇到材料缺项，在正文外留下简短编辑待办，不用保守尾句填补。具体改写见通用指南。
- **交替使用句式。** 混用 `-ing` 短语与 `which`、`where` 从句，后两类合计略多，按语义自然分配。`which` 承接对象、机制或结果，`where` 说明情境或符号含义，`-ing` 表达同步过程、方式或直接后果。主句保持清楚，避免层层套接和悬垂修饰；不机械计算比例。
- **用关系选择过渡。** 用 `In particular,` 聚焦，用 `Specifically,` 具体化，用 `Then,` 推进步骤，用 `In this case,` 承接情境，用 `As a result,` 引出结果。`Therefore,`、`However,`、`Thus,` 一般放在句首突出推理或转折。跨句还需承接实际对象，不能只添加连接词。
- **分别管理摘要与正文缩写。** 同一术语在摘要首次出现写“完整名称（缩写）”，在正文首次出现重新写全称，后续保持缩写。正式方法名与缩写采用一致大小写；图表独立阅读时按需要补图注定义。
- **统一 LaTeX 公式。** 行内符号和公式统一用 `$x_i$`。行间公式用 `equation`，不编号用 `equation*`。同一式分行时在环境内部用 `aligned`，独立编号的公式分别保留标签。见[源码示例](references/writing-examples.md#tex-examples)。
- **实际制作两列符号表。** 有正式符号时只设 `Notation` 和 `Description` 两列，中文为“符号”和“含义”。必要的维度、单位或取值范围放在含义或正文定义中。纯定性稿不凭空添加符号。
- **按对象和语境引用。** 英文正文采用 `Fig. 1`、`Table 1`、`Eq. (1)`。数字制文献只在承接已有结果支撑下文时用 `Ref. [1]`；普通句尾直接引 `[1]`，综述中以作者为主语时用 `Author et al. [1] proposed ...`。标签、引用键与模板选择见[通用指南](references/craft.md#tex-style)。
- **让综述小节有明确收束。** 每个文献综述小节末尾完成“领域进展综合与评述 → 具体研究 gap → 本文对应响应”。评述具体能力或解释机制，把已有文献和本文实际贡献连接起来；引用随论断放置，不虚构“尚无人研究”。
- **让结果回到问题。** 先给主要发现与相关表图，再解释机制与情境含义。引言的问题、综述的 gap、方法的设计和结果的回答使用一致术语；管理启示落实到决策者、动作和采用情境。

细节、原创句式与表格样例见 [通用指南](references/craft.md) 和 [写作示例](references/writing-examples.md)。来源类型、实际复核范围与待补充内容见 [匿名来源笔记](references/source-notes.md)。观察到的样本习惯与维护者明确要求分别登记，示例均为重新构造的教学文本。

## 4. 完成实际写作

先使用当前有效稿件与上下文，确认研究问题、方法版本、符号和已有结果；无需把这些准备动作写进论文。按用户要求组织完整正文，局部润色保持原有数值、术语、引用键和公式。参考范段时只迁移其句子功能和详略。删除防御性套话时保留零结果、不显著差异与必要的排除条件。让每个新增句子承担定义、论证、解释或承接任务。

保持原稿语言。中文提出英文改稿时优先给可替换的英文正文；需要 LaTeX 时给完整可复制内容。仅在科学事实冲突或实质结构变化时附简短编辑说明。交付前通读一次，修正防御性尾句、连接词位置、从句指代、重复缩写展开、遗漏符号及综述小节的结尾。

## 5. 持续学习与匿名共享

个人数据默认位于 `~/.personal-writing/users/<代号>/`，或 `PERSONAL_WRITING_HOME` 指定的仓库外目录。个人 `update` 先读本人的 `update-prompt.md`；首次初始化复制 [可编辑起始提示词](prompts/update-starter.md)，后续升级保留使用者修改。由 AI 阅读指定记录、区分事实修正与风格偏好、生成补丁；脚本负责合成、预览和保存，不自行访问所有 AI 历史。

维护者后续补充的可共享知识进入 baseline，其他使用者从各自材料提炼个人差异。共享来源使用中性编号与抽象定位，示例重新撰写；私有映射、原始论文和完整会话留在其原位置。默认不随写作输出作者画像或来源身份。内容清单见 [baseline 元数据](references/baseline.json)，结构化规则见 [共享档案](references/author-baseline.json)。

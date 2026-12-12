---
name: personal-writing
description: "Personalized academic writing in Chinese and English for management, management–algorithm design science, and algorithm papers. Use for 论文初稿撰写、研究故事梳理、研究动机与逻辑过渡、逐段润色、英文改写、LaTeX 论文、管理启示、附录证明、按我的风格写，以及执行 update 从指定本地 AI 写作修改记录学习个人习惯，或 baseline-update 完善 shared 共享基线。Inherit the evolving shared baseline and layer each user's own preferences separately. Skip general copywriting, CVs and unrelated technical work."
---

# personal-writing

将 shared 的全部写作知识作为可持续演进的 baseline。每位使用者在其上学习自己的差异，形成独立、可更新的个人风格。继承写法不继承作者身份、稿件事实或他人的接受记录。保持可直接用于论文的正文。

## 1. 先确定操作

| 模式 | 触发与作用 |
|---|---|
| 写作 | 故事、初稿、局部润色、结构诊断、投稿适配、证明或实验修订。读取 baseline 与当前个人配置；不自动持久学习。 |
| `update` | 使用者要求学习本地 AI 写作记录、记住长期偏好、更新个人风格或完善自己的学习提示词。读 [个人 update](references/update.md) 和 [本地材料归因](references/codex-intake.md)，仅修改其本地个人数据。 |
| `baseline-update` | shared 维护者明确补充共享写作知识或完善技能功能。读 [baseline 维护](references/baseline-maintenance.md)，更新技能内的 baseline 和版本。已经明确的维护意图可沿用。 |

明确的 `update` 始终指个人模式；维护者也可用独立测试档案试用。不要仅凭姓名、论文署名或 Git 作者判断有权修改共享 baseline。普通“改这段”及一次性偏好仅作用于本稿。连续对话只贴新段落时沿用上次要求直接修改。用户同时要求改稿和持久学习时两项都完成。

## 2. 加载 baseline 与当前个人配置

1. 在技能根目录运行 `python3 scripts/update.py show --genre hybrid`，按本稿替换体裁。显式选择某人的配置时用 `show lin --genre hybrid`；用 `list` 查看已建立的配置，`use lin` 切换当前使用者。没有个人配置时直接使用完整 baseline，不虚构“已学会你的风格”。
2. baseline 位于技能目录；个人配置默认位于 `~/.personal-writing/users/<代号>/`，或 `PERSONAL_WRITING_HOME` 指定的目录。脚本仅负责验证、合成和保存，不会自行读取任何 AI 应用历史。无执行环境时按 [个人 update](references/update.md) 的同等规则读文件并说明尚未保存的部分。
3. 采用当前任务明确要求，其次是适用范围内已生效的个人偏好，再是 baseline。科学事实、证据强度、数值、引文和身份归属不作为风格选项被覆盖。只应用 `active` 规则；`candidate` 不影响正文。个人替代规则只在对应体裁生效，停用后恢复该范围的 baseline 默认值。
4. 出现 baseline 变更提示时读 `status` 并核对受影响项。新增 baseline 默认值可继续继承；个人规则和自定义提示词保留。对应规则变更、停用或移除时按 [个人 update](references/update.md) 处理，不静默删除个人选择，也不将冲突写法机械合并。

## 3. 按主要贡献选择论文主线

| 类型 | 主要问题和阅读入口 |
|---|---|
| 管理类 `management` | 哪项组织选择或理论解释在什么条件下成立？读 [管理写作](references/management.md)，按实证、解析决策或案例分流。 |
| 管理算法交叉类 `hybrid` | 哪种决策约束要求新的计算能力，证据如何支持采用？读 [设计科学写作](references/hybrid.md)。 |
| 算法类 `algorithm` | 哪条方法假设失效，何种设计或理论性质改进了它？读 [算法写作](references/algorithm.md)。 |

用户指定优先。否则按研究问题和核心贡献判断，不按期刊、应用场景或是否有公式分类。混合稿选择一条整篇主线，必要时补读相邻类型的小节。不确定时先按证据最充分的主线写，避免机械追问。

写稿、重组论证或润色时参阅 [段落与语言](references/craft.md)。需要具体范例时读 [shared 过渡与改写示例](references/shared-workbench.md) 和 [样本与适用边界](references/shared-sources.md)：任何使用者均可借鉴，个人偏好可在相同范围内调整其默认表达；不将范例中的研究对象、方法和结果移入当前论文。全部 baseline 内容及版本清单见 [baseline 元数据](references/baseline.json)，结构化默认规则见 [shared 档案](references/author-shared.json)。

## 4. 实际写稿

1. **锁定科学事实。** 对齐研究版本、对象和时点、数据权限、术语、假设、对照和证据。区分已完成、计划中与取消的内容。旧会话同名文件、其他文章和助手草稿不能覆盖当前明确事实。
2. **组织研究故事。** 说明具体矛盾如何产生问题，已有解释留下什么，本文必须解决什么，哪项结果会改变判断。初稿从笔记组织成正文；只有用户要求提纲时才止于提纲。仅要求故事时先给一段无需算法缩写即可理解的表述。
3. **衔接上下文。** 说明上一段已经得到什么，此处还缺哪一步，后续分析如何回应。只补必要桥接句。让引言中的问题在实验、讨论或结论得到回应；局部润色不必每段附加管理意义。具体句式与段落节奏服从当前个人配置。
4. **校验证据。** 保护数值、方向、单位、分母、假设、符号、公式、图表和引用键。区分定理与动机、样本与总体、共同消融与单独作用、预测与因果、离线覆盖与实际工时。若措辞越过证据，改为有依据的最强可用表述；事实冲突要标明，不静默裁决，不补造定稿、引文、实验或管理效果。
5. **交付成稿。** 默认保持原稿语言；中文提出英文改稿时以英文成稿为先。需要 LaTeX 时给可复制的完整代码块，除非用户另有格式要求。只对关键逻辑调整和未决科学事实作简短说明。输出前核对代词、比较基准、过渡和贡献是否对应。

## 5. 个人学习入口

用户可直接说“使用 `$personal-writing` 执行 `update`，从这些修改记录中学习我的写作习惯”。先读本人的 `update-prompt.md`；首次建立时使用 [可编辑起始提示词](prompts/update-starter.md)。用户可以完善学习重点、语言、体裁和排除范围，后续升级不覆盖其修改。确认材料范围后由 AI 阅读、归因并生成补丁，再由 `scripts/update.py` 预览和保存。不要宣称脚本能自动理解或取得所有本地 AI 历史。

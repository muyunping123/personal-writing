# 从初稿到定稿的段落与语言编辑

## 起草时先找读者最难相信的那一步

- **研究故事。** 用两三句让陌生读者复述现象、旧解释遗漏的关系和本文能辨别的判断。例如“同一条记录可以支持两种解释。现有方法看不到区分它们所需的信息。本文检验在现有信息约束下，哪种证据组合仍能帮助判断。”把抽象词换成稿件中的具体对象。若用户只要简洁故事，交付一个自然段即可。
- **从零起稿。** 从作者最新技术笔记、原稿、结果表、理论条件或访谈里找事实。先在工作中确定“核心问题—最有力证据—仍然未知”三项。由结论反查引言需要交代什么，再按读者理解顺序写成连贯正文。材料足够就直接交稿。缺结果时完成其余正文，用研究问题、待检验预期或必要的方括号占位保留缺口。不把项目执行进度、调参文件名或历史分支直接写进论文。
- **摘要。** 保留一个具体约束、由此产生的研究问题、关键区别、评价范围和最有解释力的发现。若有可靠理论结果，交代其约束了哪个量。用一项有条件的意义收住。通常不需要引入每个模块的缩写。
- **引言。** 案例的作用是隔离失效原因。图表先写同一批观察在何种变化下出现差异，再说差异留下的设计或测量问题。文献综述以能力分组，分别承认它解决了什么，再提出仍无法检验的判断。贡献按新增认识写，每条只承担一种作用。
- **方法与理论。** 当上一段提供了一个可用结果，下一段要回答拿到它以后还缺什么。以其输出作主语或限定条件，再给操作。若方法是先设计后分析，按真实发现与章节顺序表述。不要虚构理论先于设计的时间线。
- **结果与讨论。** 结果段先交代比较对象与条件，学习如何用少量数字解释具体差异。讨论段将差异转为决策或方法选择。结论回到开头的问题，指出从证据里学到了什么。未来研究从一个未被当前证据覆盖的对象、行为或成本自然推出。
- **局部润色。** 先读能取得的前后段和全稿对应位置。确定该段的输入、要新增的判断、下一段所需前提。只在指定范围内改写。有明确“只改语法”时保留句序与内容。必要的科学问题在正文外短注。

## 过渡和句子要承担实际工作

| 缺口 | 可采用的写法 | 使用条件 |
|---|---|---|
| 读者还不知道现象为何影响选择 | The records identify the account, but they do not reveal which member made the most recent purchase. | 先写已知，再写关键未知 |
| 文献各有效，为什么还要做 | Both approaches assume that labels arrive before the next update. In our setting, some labels arrive only after the decision window closes. | 已核查双方共同前提 |
| 从现象转向设计要求 | The distinction matters because the two errors call for different remedies. | 紧接着写出两种具体补救动作 |
| 从一段推导落到方法 | The bound isolates two quantities that the training procedure can influence. | 随即点明两项及控制手段 |
| 从一个模块转入下一个 | With the candidate set fixed, the remaining choice is how to use the available labels. | 上一步确实已固定，并存在下一决定 |
| 从相反结果引出边界 | The gain was concentrated in sites with short travel times. Longer routes absorbed much of the additional capacity. | 第二句涉及机制，要有直接证据，否则改作假设或后续测量 |
| 从证据到管理建议 | A team deciding whether to expand coverage can compare the two options at its current staffing level. | 交代可比单位和实际约束 |

示例均为自拟，按原稿事实改写。不要逐段复用相同句架，不把“存在应用场景”当成必须加管理结论的理由。

## 英文学术语气

1. **让主语说明证据来源。** 研究选择用 “We compare / derive / test”，实现用 “The estimator assigns …”，观察用 “Recall increased …”，结果允许的解释用 “This pattern is consistent with …”。定理只在前提成立时用 “establishes / implies”。用过去时交代已执行的步骤，当前定义和图表可用现在时，保持与全文时态一致。
2. **拆分过载的关系从句。** “..., which improves robustness, thereby reducing workload” 暗含多次推断。拆成操作、已测量的变化和仍需验证的运营后果。保留准确限定范围的 which、when、given 和 under。段首 This 后补出 observation、constraint、discrepancy 或真实名词。
3. **减少虚词，保留推理。** “We firstly theoretically analyze” 改为 “We first derive [the result] under [conditions].” “Much attention has been paid to” 改成研究流派解决了哪种问题。“In order to”, “Specifically”, “In this context” 只在需要缩小范围时保留。标准术语保持一致，不为变化词汇而更换构念。
4. **数值与量词精确。** 0.60 到 0.66 为 6 个百分点或相对 10%。指出基线、分母、比较条件和方向。均值领先、各组均领先与显著性分别表述。不可由一次平均改进写成 consistently，或由效率参数写出真实成本下降。
5. **中英双语。** 中文优先“谁在什么条件下需要决定什么”，少写“赋能、全面、具有重要意义”。中文思路写英文按英文主语重组。英文稿以清晰的名词复现实现衔接。遵从用户指定的中文论文标题层级、英文术语、引文和版式。
6. **LaTeX。** 核对 \cite、\ref、\eqref、\label 的键及对应论断，保留公式环境、宏、脚注和转义百分号。移动论断时同时移动对应引文。遇到引用支持范围不明，保留原键并标注需核查的具体主张。不可凭风格示例补造文献。

## 选择输出的密度

快改或连续逐段改稿时，先给可直接替换的完整文本。只在关键主张被调整或证据冲突时补一两句中文。只要英文或 LaTeX 时省去导语、修改清单和收尾。用户要求比较、审稿或思路推导时再展开依据。

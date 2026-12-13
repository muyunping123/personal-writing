# Writing examples

以下均为独立编写的学术示例。图、表、命题和公式的数字仅用于示意排版，正式稿用标签交叉引用。方括号留给当前论文的具体问题、结果和引用；示例用于学习行文结构。实际起草时先读取 `craft.md`，再结合对应体裁文件。

## 1. 通用：从决策情境走向研究问题

> Service managers allocate a fixed number of staff across locations before daily demand is fully observed. Each assignment affects the capacity available elsewhere, which connects local service decisions to system-wide waiting time. Demand information also arrives at different speeds across locations, creating variation in the quality of forecasts available to the planner. In this setting, the central question is how the manager should revise staffing decisions as new information arrives.

这一段依次给出行动主体、约束、相互作用、信息变化和研究问题。`which` 承接明确关系，`-ing` 说明伴随变化；结尾把背景收束成可研究的决策。

## 2. 通用：句式混合与信息承接

> We aggregate local forecasts into a common demand signal, which guides the initial staffing plan. The planner then updates this plan in locations where new reservations reveal a sustained change in demand. Using the revised signal, the allocation rule assigns additional capacity to the affected locations. This adjustment reduces the delay between information arrival and resource deployment, which links the update mechanism to the operational objective.

先确定句子的主要动作，再加入解释。`which` 对应前句中的信号或调整，`where` 说明变化发生的情境；`Using` 的动作主体与主句的主体一致。让从句略多于分词扩展，同时保留自然的短句。

## 3. 通用：按逻辑选择句首衔接

| 表达 | 逻辑功能 | 新写示例 |
| --- | --- | --- |
| In particular, | 突出当前论点中的关键部分 | In particular, the timing of an update determines how much demand information enters the allocation decision. |
| Specifically, | 将概念落实到操作或定义 | Specifically, the planner recomputes the allocation after each scheduled information update. |
| Then, | 推进确有先后关系的步骤 | Then, the revised plan is distributed to the local teams. |
| In this case, | 解释刚刚给出的具体情境 | In this case, the shared reserve absorbs the additional demand at the affected location. |
| As a result, | 承接已经说明的结果关系 | As a result, the revised allocation places more capacity in locations with higher expected service demand. |
| Under this setting, | 明确本段讨论的条件 | Under this setting, each local decision draws on the same capacity pool. |
| With this information, | 将已有信息连接到下一动作 | With this information, the planner updates the expected cost of each allocation. |
| At the system level, | 切换分析层次 | At the system level, these local adjustments change both the average delay and its distribution across locations. |

`Therefore`、`However`、`Thus` 通常独立置于句首，突出其逻辑关系：

> The forecast update changes the expected demand at several locations. Therefore, the planner recomputes the allocation before the next service period.

> The shared reserve absorbs variation across locations. However, transferring capacity also takes time, which makes the timing of a transfer part of the decision.

> The marginal waiting cost increases with unmet demand. Thus, the allocation rule directs the next available unit of capacity toward the location with the largest marginal benefit.

段落的前后关系仍由研究对象和信息推进承担。使用连接词时，对应关系应在相邻句子中清楚可见。

## 4. 通用：综述小节的评述、gap 与本文衔接

> Research on shared capacity explains how pooling resources helps service networks respond to local demand variation [relevant references]. These studies establish a basis for coordinating allocation across locations, where fluctuations can be absorbed by a common reserve. A further decision arises when demand information reaches the locations at different times: the planner must determine both how much capacity to move and when to revise the plan. We examine these linked choices through a model that couples information updates with allocation timing.

收束顺序为“综合已有认识→界定当前情境中的具体问题→落到本文研究任务”。每个小节针对本节文献形成自己的评述与 gap。连接当前研究时，使用该小节已经展开的对象、机制或条件。

## 5. 通用：摘要与正文独立定义缩写

**摘要中的首次出现：**

> We develop a decision support system (DSS) that links demand forecasts to staffing decisions. The DSS updates the allocation as new reservations arrive, which allows the planner to use information collected during the service period.

**正文中的首次出现：**

> The decision support system (DSS) combines a forecasting component with an allocation rule. We introduce the forecasting component first and then explain how the DSS converts its output into staffing decisions.

摘要和正文分别完成首次定义。后续使用保持缩写一致；只出现一次的普通短语通常直接写全称。表图按目标期刊要求保持独立可读。

<a id="tex-examples"></a>

## 6. 通用技术表达：公式、符号和引用

以下各段可放入已加载 `amsmath` 的英文稿件。示例中的图标签和文献键是占位符，须对应实际图和已核对的条目。编号由模板生成。

**单个编号式与行内变量。** 用 `equation` 表示稍后要引用的约束。标点随句子走，where 直接承接公式。

```latex
The planner allocates resources across $n$ locations under a common budget. A feasible allocation satisfies
\begin{equation}
\label{eq:budget}
\sum_{i=1}^{n} c_i q_i \leq B,
\end{equation}
where $q_i$ denotes the quantity assigned to location $i$, $c_i$ is the corresponding unit cost, and $B$ is the total budget.
```

**多行共用一个编号。** 将相互关联的表达式放进 `aligned`。若两行在后文需要单独引用，则分别使用带标签的 `equation`。

```latex
We denote total expenditure by $C$ and the remaining budget by $R$. The two quantities satisfy
\begin{equation}
\label{eq:balance}
\begin{aligned}
C &= \sum_{i=1}^{n} c_i q_i, \\
R &= B-C.
\end{aligned}
\end{equation}
By Eq.~\eqref{eq:budget}, the balance $R$ in Eq.~\eqref{eq:balance} is nonnegative.
```

**无编号式。** 不需回指的中间计算用 `equation*`，不放 `\label`。

```latex
For example, if $B=100$ and $C=85$, the remaining budget is
\begin{equation*}
R=100-85=15.
\end{equation*}
```

**对应符号表。** 只保留符号与含义两列。表线可按期刊模板调整，相关符号并列时含义顺序与符号一致。

```latex
Table~\ref{tab:notation} summarizes the notation used in the allocation model.
\begin{table}[htbp]
\centering
\caption{Summary of the main notations}
\label{tab:notation}
\begin{tabular}{|c|l|}
\hline
Notation & \multicolumn{1}{c|}{Description} \\
\hline
$n$ & Number of locations \\
\hline
$i$ & Location index, $i=1,\ldots,n$ \\
\hline
$q_i, c_i$ & Quantity assigned to location $i$ and its unit cost \\
\hline
$B$ & Total budget \\
\hline
$C, R$ & Total expenditure and remaining budget \\
\hline
\end{tabular}
\end{table}
```

**图与文献。** 以下三条引文分别演示论据过渡、普通句尾和作者叙述，供按语境选择。这里假设 `\cite` 仅产生数字方括号。若模板自动生成作者姓名，应去掉手写作者部分。

```latex
Fig.~\ref{fig:plan} illustrates how the planner allocates the available budget.

Based on the results in Ref.~\cite{key}, we examine how a change in unit cost affects the allocation.

The locations draw on a common budget~\cite{key}.

Author et al.~\cite{key} proposed a rule for allocating resources across locations.
```

## 7. 管理类：机制推演与行动含义

> Centralized scheduling gives the manager access to demand information from all locations, which changes the set of feasible staffing adjustments. When local demand fluctuations offset one another, the shared view creates opportunities to reassign idle capacity. As a result, the value of centralization depends on both the relationship among local demand patterns and the time required to move staff. This mechanism motivates an examination of how transfer time moderates the effect of information sharing on service performance.

> The estimated effect is strongest in locations with [observed condition], where [observed mechanism] creates additional value from coordination. For these locations, managers can use [supported action] to align staffing with demand. The same finding connects the organizational choice of [decision] to the operational outcome of [outcome].

这一体裁突出构念之间的机制、条件和行动含义。结果与启示使用当前研究中的真实估计和适用情境填充。

## 8. 管理与算法交叉类：从决策需要连接设计

> The manager must choose an allocation before all demand updates arrive, which makes the value of information depend on its timing. Therefore, we begin with a model of the update process and its effect on allocation cost. The resulting analysis identifies the information that changes the preferred allocation. We use this relationship to design an update rule, retaining the observations that influence the next decision. In particular, the rule prioritizes locations where a revised forecast changes the marginal value of capacity.

> Table 2 reports the allocation cost under [evaluated conditions]. The proposed rule reduces cost by [supported amount] relative to [comparison], with the largest gain occurring when [observed condition]. This pattern is consistent with the role of the update component, which directs capacity toward locations whose demand has changed. At the operational level, the result identifies when a manager benefits from revising the plan during the service period.

该体裁将管理困难、理论分析、设计选择、实证问题和使用价值连成一条线。每个模块的作用能够接回前文提出的决策需要。

## 9. 算法类：目标、步骤和理论解释

> We minimize the regularized objective over the feasible parameter set. Specifically, each iteration first computes the gradient at the current parameter vector and then projects the update onto the feasible set. The projection preserves feasibility, which allows the convergence analysis to follow the same sequence of iterates. Using the smoothness assumption stated in Proposition 1, we obtain the one-step decrease in Eq. (3). Thus, summing this decrease yields the stated bound on the average stationarity measure.

> Fig. 2 compares the optimization trajectories under the same computational budget. The proposed update reaches [supported objective value] after [observed computation], while [comparison] reaches [supported objective value]. In this case, the difference is concentrated in [observed phase], where the adaptive step size responds to [measured property]. This result connects the update mechanism to its observed computational behavior.

该体裁突出优化对象、数学条件、更新步骤、结论和计算表现。定理使用其实际证明的结论；实验段落围绕具体的比较问题组织。

## 10. 通用：直接表述发现与后续研究

> The analysis identifies [finding] under [study setting], which links [mechanism] to [outcome]. This relationship gives managers a basis for [supported action].

> A useful extension is to study sequential information sharing across teams. In that setting, an early update can change both the current allocation and the information collected in the next period. A longitudinal design could examine how these feedback effects shape coordination over time, connecting the timing of information sharing to cumulative service performance.

先清楚写出当前发现、作用机制与实际意义。后续研究提出新的对象、条件或研究设计，继续推进论文已经建立的问题。

<a id="decision-example"></a>

## 11. 贯穿式示例：同一组报名记录，两种排课结果

以下为虚构算例。社区中心有两个时段，每个时段可开一门课，能容纳该课全部报名者。三门课 A、B、C 各有 8、7、6 人报名。A 与 B 有 6 名共同报名者，C 与另外两门课都没有重合。仅观察报名记录和排课方案。

**引言：让一个选择暴露两种目标的分歧。**

> A community center can offer two of three workshops. The two most popular workshops attract eight and seven registrations, yet six people have signed up for both. The third workshop attracts six people who appear on neither list. Which pair should the center offer if it wants to reach the largest number of residents?

**方法：交代目标怎样改变操作。**

> We compare two scheduling rules. The first selects the two workshops with the highest registration counts. The second counts each resident once across the two lists in each feasible pair and selects the pair with the largest combined reach.

**结果：先交代共同选择，再解释变化来自哪里。**

> Both schedules include A. Pairing it with B accounts for 15 registrations from nine residents, whereas pairing it with C accounts for 14 registrations from 14 residents. Switching from B to C therefore gives five additional residents a place in the schedule.

**讨论：从同一差异说明机制与行动条件。**

> Overlap determines how much a second workshop adds to the reach of the first. In this example, B adds just one resident to the eight already covered by A. When the center seeks to serve more distinct residents, the coordinator can use the overlap between lists to compare schedules before assigning the two slots.

核对：A 与 B 覆盖 8 + 7 − 6 = 9 人，A 与 C 覆盖 14 人，B 与 C 覆盖 13 人。算例说明排课覆盖人数如何变化。若要研究实际出席，需要另外观察签到记录。

**换一种体裁，改变问题的落点。** 管理稿可问“人次和人数分别服务于什么目标”；交叉稿要交代报名记录如何经过去重进入排课规则；算法稿须说明比较的是单门课的分数还是可行组合的目标值。这里枚举了三个组合，只能据此判断本例的最佳组合。

# Writing examples

以下均为独立编写的学术示例。方括号留给当前论文的具体问题、结果和引用；示例用于学习行文结构。实际起草时先读取 `craft.md`，再结合对应体裁文件。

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

## 6. 通用技术表达：公式、符号和作用

> The planner assigns a quantity to each location subject to a common budget. Specifically, the feasible allocation satisfies
>
> \[
> \sum_{i=1}^{n} c_i q_i \leq B,
> \]
>
> where \(q_i\) is the quantity assigned to location \(i\), \(c_i\) is its unit cost, and \(B\) is the available budget. This constraint couples the local choices through their use of the same financial resource, which makes the marginal value of an assignment depend on the remaining budget.

**对应符号表：**

| Symbol | Type or unit | Meaning | First definition |
| --- | --- | --- | --- |
| \(n\) | Positive integer | Number of locations | Problem definition |
| \(i\) | \(1,\ldots,n\) | Location index | Problem definition |
| \(q_i\) | Nonnegative quantity | Allocation to location \(i\) | Allocation model |
| \(c_i\) | Currency per unit | Unit cost at location \(i\) | Allocation model |
| \(B\) | Currency | Total allocation budget | Allocation model |

符号表与正文就地定义配合使用。根据模型增加集合、向量维度、随机变量及估计量的定义，确保相同符号沿全文表示相同对象。

## 7. 管理类：机制推演与行动含义

> Centralized scheduling gives the manager access to demand information from all locations, which changes the set of feasible staffing adjustments. When local demand fluctuations offset one another, the shared view creates opportunities to reassign idle capacity. As a result, the value of centralization depends on both the relationship among local demand patterns and the time required to move staff. This mechanism motivates an examination of how transfer time moderates the effect of information sharing on service performance.

> The estimated effect is strongest in locations with [observed condition], where [observed mechanism] creates additional value from coordination. For these locations, managers can use [supported action] to align staffing with demand. The same finding connects the organizational choice of [decision] to the operational outcome of [outcome].

这一体裁突出构念之间的机制、条件和行动含义。结果与启示使用当前研究中的真实估计和适用情境填充。

## 8. 管理与算法交叉类：从决策需要连接设计

> The manager must choose an allocation before all demand updates arrive, which makes the value of information depend on its timing. Therefore, we begin with a model of the update process and its effect on allocation cost. The resulting analysis identifies the information that changes the preferred allocation. We use this relationship to design an update rule, retaining the observations that influence the next decision. In particular, the rule prioritizes locations where a revised forecast changes the marginal value of capacity.

> Table [number] reports the allocation cost under [evaluated conditions]. The proposed rule reduces cost by [supported amount] relative to [comparison], with the largest gain occurring when [observed condition]. This pattern is consistent with the role of the update component, which directs capacity toward locations whose demand has changed. At the operational level, the result identifies when a manager benefits from revising the plan during the service period.

该体裁将管理困难、理论分析、设计选择、实证问题和使用价值连成一条线。每个模块的作用能够接回前文提出的决策需要。

## 9. 算法类：目标、步骤和理论解释

> We minimize the regularized objective over the feasible parameter set. Specifically, each iteration first computes the gradient at the current parameter vector and then projects the update onto the feasible set. The projection preserves feasibility, which allows the convergence analysis to follow the same sequence of iterates. Using the smoothness assumption stated in Proposition [number], we obtain the one-step decrease in Eq. [number]. Thus, summing this decrease yields the stated bound on the average stationarity measure.

> Figure [number] compares the optimization trajectories under the same computational budget. The proposed update reaches [supported objective value] after [observed computation], while [comparison] reaches [supported objective value]. In this case, the difference is concentrated in [observed phase], where the adaptive step size responds to [measured property]. This result connects the update mechanism to its observed computational behavior.

该体裁突出优化对象、数学条件、更新步骤、结论和计算表现。定理使用其实际证明的结论；实验段落围绕具体的比较问题组织。

## 10. 通用：直接表述发现与后续研究

> The analysis identifies [finding] under [study setting], which links [mechanism] to [outcome]. This relationship gives managers a basis for [supported action].

> A useful extension is to study sequential information sharing across teams. In that setting, an early update can change both the current allocation and the information collected in the next period. A longitudinal design could examine how these feedback effects shape coordination over time, connecting the timing of information sharing to cumulative service performance.

先清楚写出当前发现、作用机制与实际意义。后续研究提出新的对象、条件或研究设计，继续推进论文已经建立的问题。

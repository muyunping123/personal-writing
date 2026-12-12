# 算法类 | 从失败条件、机制到可复现的检验

将主要贡献落在任务定义、学习原则、算法性质、效率或可复现证据上。用应用场景解释假设的来源即可。按研究实际选择理论、方法、系统、评测或资源贡献。

## 初稿主线

1. **任务和失效。** 指出模型能观察什么、需输出什么、现有做法隐含哪条假设、它在哪个最小例子下失效。先给一个可辨认的失败，再决定是否需要新表征、损失、推断或评测协议。用一句通俗的话把研究故事说清，再展开技术细节。
2. **研究差异。** 按信息访问、优化对象、反馈时点、部署预算等关键坐标分组相关工作。让最近方法与本文在同一维度上比较。效率需交代训练、更新、推理或人工成本中的哪一种。
3. **形式化。** 分清数据生成、人工扰动与优化时的局部扰动。写明标签定义、采样单位、维度、独立性、条件分布、噪声、待学参数和固定量。对序列或流式问题标出事件、预测、标签返回、更新的时间顺序。将训练、验证、模型选择、测试能访问的数据和标签分别列清。
4. **推导与算法。** 在式前解释需要控制哪个量。式后定义新符号、解释一项关键关系和下一选择。对象多时分清总体、经验和数值近似。把理论项映射到算法可实现操作，说明无法直接观测的项由什么替代。规范交代初始化、冻结、更新、选择与部署的顺序。将证明细节按稿件结构放入附录。
5. **实验。** 先说比较能排除什么解释，再写指标与设置。并列公平的控制条件与不能完全控制的差异。需要时报告强基线、单模块与组合、敏感性、失败组、效率和可复现实验条件。计划和已完成实验分别用将来、建议语气与事实语气。
6. **结论。** 提炼机制在哪些条件下有用，哪类输入或任务仍失败，失败如何产生可操作的后续检验。别为算法稿补写与当前实验无关的社会后果。

## 公式、证明与附录

- 保留原 LaTeX 环境、标签、引用、宏、索引、向量粗体及上下标。遵循正文现有记法，检查新符号首次出现及与伪代码映射。只润色证明时不替作者更换定理。若有反例，明确指出受影响的命题和最小可成立版本。
- 写清假设、对象、关键不等式、求和或取期望的理由与结论。说明是必要、充分、存在、最优、稳定还是一致性。不要把可行解集合扩大、下界改善、代理损失下降混作实际性能提升。
- 区分逐点不等式与需独立性的统计保证。重复端点不妨碍逐点求和，但可能影响方差或置信区间。同一个条件风险的上下界不能直接比较不同规则的真实风险次序。
- 舍弃无支撑的逻辑跳跃。例如固定视图上的连续函数在紧单纯形上取得最小值，凸性保证局部极小也是全局极小。二者不保证唯一性、数值迭代已到最优、神经网络整体凸或目标域收益。
- 区分识别可靠、置信度校准、拒判覆盖、排序质量和固定阈值分类。一个模型的不同指标可能反向变化。用反例解释何以需要另一项直接检验，避免把反例写成模型有效性证据。

## 原创过渡示例

**从时间约束到可用样本。**

> A label that arrives at time \(t+d\) describes the observation made at \(t\). If the underlying distribution changes during the delay, the newest label may describe an earlier regime. We therefore index each update by both the observation time and the time at which its label becomes available.

**从理论到选择。**

> The bound applies to each observed margin and therefore survives averaging over pairs that share an endpoint. It does not establish that every decrease in the surrogate loss improves empirical discrimination. We evaluate discrimination directly when selecting the model.

**从反例到算法任务。**

> A calculation can use authentic figures and still answer a different question. Adding a subtotal to one of its components counts the component twice. This motivates checking both the relation between the operands and the quantity represented by the result.

**从负结果到可判别的实验。**

> Restoring source performance leaves open whether the update improves transfer. We compare the updated model with its frozen predecessor under the same source validation rule and measure the change in each held-out domain.

## 结果与实验方案的两种交付

- 有结果时，按“比较口径、关键量级、例外、证据允许的解释”写。绝对百分点和相对增幅分开，明确均值在哪些维度上聚合，检验显著性需已有检验依据。可视化、插值示意、模拟预算、离线评测和真实部署各自标明。
- 需要下一轮研究方案时，优先给最有区分力的少数实验。逐项写假设、最小改动、必要对照、数据隔离、支持或推翻的信号及停止条件。先检验异常是否存在，避免先假定算法会在某一组失败再追求该现象。

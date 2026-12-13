# baseline-update：维护共享写作基线

共享 baseline 包含通用初稿习惯、三类论文写法、匿名规则和示例。`references/author-baseline.json` 保存结构化规则，`references/baseline.json` 保存版本、档案入口和知识文件清单。

用户明确要求维护共同能力或执行 `baseline-update` 时使用此流程。使用者自己的习惯通过本地 `update` 保存；当前会话已经明确的维护意图可以沿用。

## 维护流程

1. 阅读当前技能与相关指南。在 GitHub 克隆中维护当前工作副本，遵循仓库说明；ChatGPT 中的个人技能按 skill-creator 流程保存。
2. 从维护者指定的材料与长期要求提炼规则。先考虑跨三类论文通用的故事、句式、过渡与格式习惯，再补充各类别特有的论证方式。具体研究事实留在原稿。
3. 将共享来源匿名化，只保留样本代号、片段位置与归纳结论。删除姓名、机构、独特文件名、文章题名、DOI、日期组合、专属方法缩写及可反查原文的引句。原始定位映射留在私有材料中。
4. 结构化补丁使用 `author: "baseline"`、实际 `base_revision`、`sources`、`rules`，以及可选 `promote`、`retire`。先预览，再按当前更新要求保存。普通个人层的 `user` 和 `replaces` 不进入共享档案。
5. 同时更新必要的指南、示例和提示词，并维护 baseline 版本与 files 清单。知识扩充增加次版本，兼容修正增加修订版本，数据结构或调用行为改变增加主版本。
6. 运行下列检查，完成当前平台保存及已授权的 GitHub 更新。个人数据保持独立，示例验证使用临时匿名档案。

3.0 版本集中完成匿名迁移，保留常用规则 ID 并更新对应文本，由内容指纹提示个人层复核。身份相关的旧文件与原始来源描述不进入当前分发包。后续常规规则更新采用新增、停用和来源记录，避免覆盖使用者个人差异。

```sh
python3 scripts/profiles.py show baseline --all-states
python3 scripts/profiles.py baseline-update --input PATCH_PATH
python3 scripts/profiles.py baseline-update --input PATCH_PATH --write
python3 scripts/profiles.py check
python3 scripts/update.py check
```

## 通用写作基线的维护重点

- 保持直接、积极推进研究内容的语气。严格清除防御性铺垫、无关的否认式对照、模板化证据不足声明和过度的口径说明。必要定义放在方法、模型或符号表的相应位置，不把内部检查流程写成正文。
- 在自然行文中交替使用 -ing 结构与 which/where 从句，后者略多；保持指代清楚，不按数量配额堆叠句式。
- 按语义使用 In particular, Specifically, Then, In this case, As a result 等句首引导；Therefore, However, Thus 通常置于句首突出逻辑。
- 摘要与正文分别在缩写首次出现时给出全称，随后保持缩写一致。使用两列符号表，维度或单位按需要写进含义。公式与正文引用遵循[统一排版规则](craft.md#tex-style)。
- 每个文献综述小节以领域评述和具体研究 gap 收束，自然承接本文实际完成的研究内容。

这些规则属于共享默认写法。其他使用者继承默认值，新增个人差异仍应来自本人材料，不能把模板内容登记为其接受记录。保留真实研究结论，不以句式偏好改变事实。

## 维护者提示词

```text
使用 $personal-writing，执行 baseline-update。
阅读我指定的新材料和长期写作要求，完善共享写作基线。
先提炼适用于三类论文初稿的共同习惯，再区分类别特有的内容。
整理研究故事、句式、过渡、缩写、符号表及综述小节评述与 gap。
严格清除防御性写作，保持正文直接说明研究对象、机制和发现。
共享规则、来源和示例全部匿名化，使用中性的样本与规则代号。
更新必要指南、示例与 baseline 版本，完成检查后保存。
```

共享版本更新后，个人使用者通过 `status` 和 `sync` 处理变化。已有个人规则及提示词保留；历史快照只在本地存在，可见诊断采用中性标记。GitHub 与 ChatGPT 中的副本按各自流程更新。

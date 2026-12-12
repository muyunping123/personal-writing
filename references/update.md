# update：学习个人写作习惯

`update` 维护使用者的本地个人层。共享 baseline 提供通用写法与三类论文方法，个人层保存本人的差异。维护共享内容使用 [baseline-update](baseline-maintenance.md)。

## 个人数据

默认目录为 `~/.personal-writing`，也可通过 `PERSONAL_WRITING_HOME` 指定技能仓库之外的位置。每个档案包含 `users/代号/profile.json` 与可编辑的 `update-prompt.md`；`settings.json` 保存当前选择。共享规则位于 `references/author-baseline.json`。

普通改稿只影响本稿。用户要求学习或记住长期习惯时才更新个人层；指定“仅预览”时不写入。个人更新不进入共享仓库。首次建档以 baseline 为默认，个人差异与证据从空白开始。

## 从自然语言请求执行

1. 用 `list` 确定指定或当前档案。代号为小写字母、数字和短横线，首字符为字母；`baseline` 为共享基线保留字。首次保存用 `init 代号 --label "显示名"`，首次建档自动激活，其他档案用 `use` 切换。仅预览且尚未建档时，在内存中拟定差异即可。
2. 读取 `status`、`show`、个人档案及 `prompt`。再按 [材料学习流程](codex-intake.md) 阅读用户指定的论文、会话导出或前后稿。由 AI 提炼习惯，脚本负责保存；不宣称能够自动取得所有应用历史。
3. 先整理通用习惯，再分出体裁特有的写法。用 `all` 表示确实跨体裁的规则，用 `management`、`hybrid`、`algorithm` 保存特定类别规则，正文中的条件进一步限定章节或任务。已有 baseline 默认不重复登记为本人证据。
4. 形成新增、替代、停用或候选规则。来源采用“材料01，结果段修改”等匿名定位，不写姓名、机构、文章题名、DOI、私人路径或可反查身份的原句。原始资料留在用户指定位置。
5. 取得实际 revision 与当前 baseline 指纹后生成补丁，运行 `update 代号 --input PATCH_PATH` 预览。用户已要求保存时对同一补丁加 `--write`，随后运行 `check` 和对应体裁的 `show`。无需重复询问已授权的保存。
6. 简述生效、停用和候选变化。重复材料或同义规则不重复添加；写入失败时保留可导入补丁，说明保存状态。

## 学习重点

| 通用初稿习惯 | 类别特有习惯 |
|---|---|
| 研究故事、主张推进、段落承接、句子节奏与语气 | 管理类的理论解释、决策主体、行动与组织机制 |
| -ing 结构与 which/where 从句的组合，以及从句清晰的指代 | 交叉类的管理问题、设计要求、方法机制与采用价值 |
| 句首过渡、摘要和正文各自的缩写首定义、符号表 | 算法类的问题形式化、推导组织、算法步骤与实验解释 |
| 综述小节末尾的领域评述、具体 gap 与本文承接 | 某类稿件或特定章节独有的段落和表达习惯 |

以上是观察维度。共享基线已提供可用默认值；只有真实的本人反馈或样本支持，才作为该使用者的新增偏好。保留 baseline 对防御性写作的严格约束：正文直接推进研究内容，不主动添加自我辩护、无关否定对照、泛化的证据不足声明或反复的口径解释。必要定义与条件放在实际使用的位置，内部核实过程不写成论文段落。

## 命令

以下 `writer-a` 仅为匿名示例；Windows 可将 `python3` 换为 `py -3`。

```sh
python3 scripts/update.py init writer-a --label "写作者A"
python3 scripts/update.py use writer-a
python3 scripts/update.py prompt writer-a
python3 scripts/update.py status writer-a
python3 scripts/update.py show writer-a --genre hybrid
python3 scripts/update.py update writer-a --input PATCH_PATH
python3 scripts/update.py update writer-a --input PATCH_PATH --write
python3 scripts/update.py check
```

`show` 不带体裁时分别显示三类有效规则；`--genre all` 只显示通用规则。

## 补丁与来源

必填 `user`、实际 `base_revision` 和当前 `baseline_fingerprint`。AI 负责生成补丁，使用者无需手写 JSON。

| 字段 | 用法 |
|---|---|
| `sources` | 来源 ID → `{kind, work, locator}`，保留简短匿名定位。 |
| `rules` | 规则 ID → `{genre, state, text, sources}`，可加 `replaces`。 |
| `replaces` | 在该个人规则生效的体裁内替代对应 baseline 规则。候选不影响默认写法。 |
| `promote` | 旧候选 ID → 新增支持来源的 ID 数组。 |
| `retire` | 停用本地规则并保留历史；相应 baseline 默认重新生效。 |

`active` 用于写稿，`candidate` 供后续学习，`retired` 停用。本人长期指令用 `instruction`，明确采纳且可推广的改法用 `approved`；本人样本用 `published` 或 `draft`；参照和未采纳建议用 `reference` 或 `note`。

明确长期指令或明确接受的通用改法可生效。纯文本推断需至少两项独立 `work` 支持；同篇论文多个版本共用 work。规则内容改变时停用旧规则并新增，保留原有来源。同一体裁对同一 baseline 目标只保留一条生效替代；多项要求合为一条有清楚适用范围的规则。

## baseline 更新与个人提示词

拉取新版后运行 `status`。个人规则和提示词继续保留；`show` 结合当前 baseline 输出。若个人替代项受到影响，读取对应本地规则并决定继续采用、改指新目标或改为独立偏好。

```sh
python3 scripts/update.py sync writer-a
python3 scripts/update.py sync writer-a --write --reviewed-targets syntax
```

上例的 `syntax` 应替换为本次实际需要复核的目标；没有目标变化时省略 `--reviewed-targets`。已移除或停用的目标先通过个人 `update` 处理，再 `sync`。

读取旧版档案不改文件，个人更新也保留其历史 baseline 快照；明确 `sync` 后才换成当前快照。可见诊断使用中性元数据、内容指纹、移除数量和 `legacy-*` 标记，不复述历史身份信息。根据受影响的本地规则 ID 处理即可，不将旧快照或来源映射打包分享。

初始化只复制一次 [起始提示词](../prompts/update-starter.md)。用户可以持续编辑自己的副本；后续 baseline 升级不覆盖个人修改。提示词只调整学习重点或流程时，不必新增写作规则。

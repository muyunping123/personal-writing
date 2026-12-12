# update：学习使用者的个人写作风格

把 `update` 解释为更新当前使用者的本地个人层。shared 的全部既有知识和后续维护是共同 baseline；读取并继承其中适用的写法，再记录该使用者的差异。只有明确的 `baseline-update` 或 shared 本人的 baseline 维护请求才按 [baseline 维护](baseline-maintenance.md) 修改共享内容。作者代号本身不构成维护授权。

## 操作边界与存储

- 普通改稿只影响本次文稿。用户明确说“执行 update”“记住我的长期偏好”“从这些修改记录更新我的风格”时才持久学习。若要求预览，只读材料并给建议，不建档、不写入。
- 本地数据默认位于 `~/.personal-writing`；可用 `PERSONAL_WRITING_HOME` 指向另一个持久目录，不能指向技能仓库内部。每位使用者拥有 `users/代号/profile.json` 和可自行编辑的 `update-prompt.md`，当前档案选择保存在 `settings.json`。
- 普通 `update` 只写本地个人层，不更改 `references/author-shared.json`、三类指南、共享提示词或 baseline 版本，也不推送共享仓库。用户要备份个人层时，按其明确指定的目标另行处理；不要夹带在 baseline 更新中。
- 无个人档案时使用 baseline，不宣称使用者就是 shared。初始化只创建空的个人差异，不把 shared 的来源复制成使用者的证据。每位使用者的材料、规则和提示词独立。

## 从自然语言请求执行更新

1. **确定目标。** 运行 `python3 scripts/update.py list`，使用明确指定或当前激活的档案。代号使用小写英文字母、数字和短横线，首字符为字母；`shared` 与 `baseline` 保留给共同 baseline。首次要求保存时用 `init 代号 --label "显示名"`；首次建档自动激活，以后用 `use 代号` 切换，不根据论文署名猜测操作者。
2. **读取已有知识。** 查看 `status 代号`、`show 代号 --genre 体裁`、该人的 `profile.json` 及 `prompt 代号`。读取当前 baseline 和个人提示词，保留已有候选、来源与停用历史。个人提示词可细化学习重点，不能扩大用户本次授权的材料范围。
3. **读取真实材料。** 限于用户指定的本地项目、AI 会话导出、版本差异、前后稿及本次对话。按 [本地材料学习](codex-intake.md) 辨认用户实际纠正、明确采纳、反复拒绝与未采纳的 AI 建议。脚本负责校验和保存；阅读、归因和提炼由当前 AI 完成，不宣称脚本能自动理解所有 AI 应用的历史。
4. **生成差异补丁。** 优先去重，区分新增偏好、体裁内替代、旧偏好停用和候选。科学事实、数字、引文及证据边界始终保留。当前明确任务要求优先于长期风格；已生效个人偏好优先于同范围 baseline。具体稿件事实不推广为个人写法。
5. **预览并按请求保存。** 从 `status` 取得当前 baseline 指纹，从目标档案取得实际 revision，生成绑定目标的补丁，先运行 `update 代号 --input PATCH_PATH`。用户已要求更新保存时，核对预览后对同一补丁加 `--write`，无需重复请求许可。仅要求预览时止于预览。没有可读材料或身份证据时，不制造学习结果。
6. **核对结果。** 运行 `check` 和目标体裁的 `show`，确认只改变目标个人层。简报新增、替代、停用、候选和未解决冲突。没有新证据或规则完全重复时不升版。若保存失败，保留可导入补丁并明确尚未生效。

## 常用命令

在技能目录运行，Windows 可将 `python3` 换为 `py -3`。以下 `lin` 是示例身份，不要未经用户请求在真实环境中创建。

```sh
python3 scripts/update.py init lin --label "Lin"
python3 scripts/update.py use lin
python3 scripts/update.py prompt lin
python3 scripts/update.py status lin
python3 scripts/update.py show lin --genre hybrid
python3 scripts/update.py update lin --input PATCH_PATH
python3 scripts/update.py update lin --input PATCH_PATH --write
python3 scripts/update.py check
```

不传 `--genre` 时，`show` 分别显示三类有效规则；`--genre all` 只显示通用规则。

## 个人补丁与证据规则

补丁由 AI 根据已读材料生成，使用者无需手写 JSON。必填 `user`、`base_revision`、`baseline_fingerprint`；后两项必须取自当前实际状态，不能为了绕过冲突改写数字或指纹。

| 字段 | 用途 |
|---|---|
| `sources` | 新来源 ID → `{kind, work, locator}`。只保存简短、脱敏且可定位的来源说明。 |
| `rules` | 新规则 ID → `{genre, state, text, sources}`，可加 `replaces`。规则写清适用条件、可执行写法与例外。 |
| `replaces` | baseline 规则 ID 数组。仅当个人规则为 `active` 且适用当前体裁时，替代相应 baseline 规则；`candidate` 不遮蔽 baseline。 |
| `promote` | 旧候选 ID → 新增支持来源 ID 数组。满足证据门槛后才生效。 |
| `retire` | 要停用的本地规则 ID 数组。停用保留历史；替代规则停用后，相应 baseline 默认重新生效。 |

`genre` 为 `all`、`management`、`hybrid` 或 `algorithm`。只在算法稿替代 `syntax`，不能改变管理稿的同一默认规则。同一体裁内对同一目标只保留一条生效的替代规则；有新的长期改法时，在同一补丁停用旧规则并增加新规则。需要长期取消某项默认写法时，用带理由和适用范围的个人规则替代它，例如“不预设所有引言都以现实错位开篇，按本稿最清晰的研究问题选择开头”，而不是删除共享规则。

`state` 为 `active`、`candidate` 或 `retired`。`instruction` 表示本人明确的长期写作要求；`approved` 表示本人明确采纳且可推广的改法；`published`、`draft` 表示核实归属的本人样本；`reference`、`note` 为参照或未被接受的辅助材料。不能把助手草稿自动标为 `approved`。

本人明确指令或明确接受的通用修改可生效。仅从文章推断的偏好需至少两项不同 `work` 的本人作品支持；同篇论文的初稿、返修、预印本、发表版和不同语言版本属于同一 work。单篇线索保留候选。新增来源不能冒用 baseline 中的 shared 证据。规则内容改变时停用旧 ID、增加新 ID；不覆盖旧来源。

## baseline 升级与个人偏好保留

拉取新版技能后先运行 `status 代号`。指纹覆盖 baseline 清单中的指南、示例、入口和提示词等知识文件，不只检查 shared 档案的 revision。`show` 使用当前 baseline 加个人层，并报告变化；个人规则和自定义提示词不会被清空。

查看变化后，用 `sync 代号` 预览，再用 `sync 代号 --write` 记录已核对的 baseline。若个人规则替代的 baseline 目标变了，先比较新旧含义；仍适用时，用诊断中列出的目标 ID 明确记录已核对，例如：

```sh
python3 scripts/update.py sync lin
python3 scripts/update.py sync lin --write --reviewed-targets syntax
```

只列实际看过的目标，不自动接受全部。目标已被删除或停用时，先用 `update` 停用旧个人规则，并按需要新增指向新目标的规则或无 `replaces` 的独立偏好，再执行 `sync`。个人更新本身不会偷偷确认 baseline 升级。指南中的语义冲突仍需 AI 阅读处理，指纹只定位变化，不替代判断。

初始化会把 [基础更新提示词](../prompts/update-starter.md) 复制为该人的 `update-prompt.md`，以后不会覆盖。用户可以直接编辑这份本地文件，或明确要求 AI 完善它。新版默认提示词只供比较和选择性吸收；更新某人的提示词不修改他人提示词或共享模板。

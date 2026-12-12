# personal-writing

以 shared 持续积累的论文写作知识作为 **baseline**，为每位使用者建立独立的个人风格。适用于管理类、管理算法交叉类和算法类论文，覆盖研究故事、初稿、语言细节、逻辑过渡、理论与实验解释。

## 两条更新路径

| 操作 | 用途 | 写入位置 | 影响 |
| --- | --- | --- | --- |
| 写作 | 使用 baseline 与本人已生效偏好改稿 | 本次文稿 | 不自动学习长期习惯 |
| `update` | 从本人指定的本地 AI 写作记录、前后稿和反馈学习 | 本机个人数据目录 | 只影响本人 |
| `baseline-update` | shared 后续补充风格、知识，或维护共同能力 | 本技能仓库 | 供所有使用者继承 |

shared 的现有规则、三类指南、研究故事流程、语言说明及改写示例共同构成 baseline。新使用者可以立即使用整套 baseline，然后逐渐形成自己的差异。继承写法不代表继承 shared 的作者身份或把其论文事实迁入自己的研究。

本次结构版本为 **2.0.0**，见 [baseline 元数据](references/baseline.json)。个人规则独立计版本。未建立个人档案时采用 baseline，不宣称已经学习该使用者。

## 安装到 Codex

仓库根目录就是技能目录。需要 Git；运行档案脚本需要 Python 3.9+，只使用标准库。私有仓库请使用有访问权的 GitHub 账号。

### Windows PowerShell

```powershell
$skillRoot = Join-Path $env:USERPROFILE '.agents\skills'
$writingSkill = Join-Path $skillRoot 'personal-writing'
New-Item -ItemType Directory -Force $skillRoot | Out-Null
git clone "REPOSITORY_URL" $writingSkill
Set-Location $writingSkill
py -3 scripts/profiles.py check
py -3 scripts/update.py show --genre hybrid
```

如果没有 `py`，替换为指向 Python 3.9+ 的 `python`。

### macOS / Linux / WSL

```bash
mkdir -p "$HOME/.agents/skills"
git clone "REPOSITORY_URL" "$HOME/.agents/skills/personal-writing"
cd "$HOME/.agents/skills/personal-writing"
python3 scripts/profiles.py check
python3 scripts/update.py show --genre hybrid
```

目标目录已经存在时检查来源和已有修改，不覆盖；已有克隆用 `git pull --ff-only` 更新。Codex 的技能发现位置以 [OpenAI 官方文档](https://developers.openai.com/codex/skills) 为准，可在 `/skills` 查看或用 `$personal-writing` 调用。本文的 `python3` 在 Windows 可替换为 `py -3`。

## 使用者：建立自己的风格

不需要手写 JSON。直接向 Codex 提供当前使用者代号和可读取的材料：

```text
使用 $personal-writing，执行 update。
为我建立个人档案 lin，显示名 Lin。
读取我指定的论文项目和已导出的 AI 写作修改记录：
[填写具体目录或文件]。

重点学习研究故事、句子节奏、段落过渡和实验结果解释。
以 shared baseline 为起点，只保存属于我的新增、替代和停用偏好。
先核对来源、作者归属和同篇论文的不同版本；
未经我接受的 AI 建议不算我的习惯。
完成预览和校验后保存到我的个人配置，不修改共享 baseline。
```

AI 负责读取和提炼；脚本负责校验、预览、保存和合成有效规则。脚本不会自行扫描或取得所有 AI 应用历史。若历史不可访问，可使用明确选定的导出会话、版本差异或修改前后稿。

手动初始化和切换的等效命令：

```bash
python3 scripts/update.py init lin --label "Lin"
python3 scripts/update.py use lin
python3 scripts/update.py show lin --genre hybrid
python3 scripts/update.py prompt lin
```

首次初始化会在尚无当前使用者时选中该人；其他使用者独立建档，并用 `use` 明确切换。`shared` 与 `baseline` 保留给共享基线，不用作本地个人档案代号。

### 个人数据与可编辑提示词

默认目录为 `~/.personal-writing/users/lin/`，其中 `profile.json` 保存个人规则，`update-prompt.md` 保存本人的学习提示词。可以用环境变量 `PERSONAL_WRITING_HOME` 指定另一个位于技能仓库之外的数据目录。

初始化只复制一次 [起始提示词](prompts/update-starter.md)。使用者可以不断补充自己的学习重点、语言、体裁、长期偏好和排除范围；重新初始化不会覆盖，baseline 升级也不会替换个人提示词。只想改提示词时可以说：

```text
使用 $personal-writing，完善 lin 的个人 update 提示词：
以后重点学习引言的问题递进和结果段的解释边界，
保留我已有的学习重点和材料范围。这次仅修改个人提示词。
```

个人数据在仓库之外，因此不会随 baseline 拉取被覆盖，也不会随 baseline 提交传播。跨设备使用个人风格时另行备份或迁移相应个人目录。

## 写作时如何生效

```text
使用 $personal-writing，以当前个人配置采用管理算法交叉类写法。
结合全文动机和上下段落润色这段内容。
保留公式、数值、术语和 LaTeX 引用，直接给出可替换的英文正文。
```

优先采用当前任务要求，再采用已生效的个人偏好，最后采用 baseline 默认写法。事实、证据、引文和身份不能作为风格偏好被改造。只有 `active` 个人规则参与写稿；`candidate` 留待核对；`retired` 保留记录但不再应用。

个人规则可以指定 `replaces`，在特定体裁替代 baseline 某条规则。例如仅在算法论文中替代 `syntax`，不会影响管理类写法。没有被替代的 baseline 内容继续使用；不把 shared 的来源复制为本人风格的证据。资料归因与补丁示例见 [个人 update](references/update.md) 和 [本地材料归因](references/codex-intake.md)。

## 获取新的 baseline

在技能仓库中先保留已有修改，再执行：

```bash
git status --short
git pull --ff-only
python3 scripts/update.py status lin
python3 scripts/update.py show lin --genre hybrid
```

`status` 比较完整知识文件和结构化规则的指纹。新 baseline 可继续提供默认值；个人偏好及提示词保持原样。受个人替代的规则发生变化时先核对，不能静默抹掉个人选择。

`sync lin` 先预览核对报告，`sync lin --write` 记录已核对的新 baseline；其作用不是重置个人配置。受影响目标需要显式处理，具体命令见个人 update 文档。普通个人 `update` 不执行 baseline 仓库的提交或推送。

## shared：继续完善共同 baseline

维护者可以持续提供更多个人论文、修改记录与写作习惯：

```text
使用 $personal-writing，执行 baseline-update。
把我新提供的论文写法和长期修改偏好补入 shared baseline。
区分可推广规则与单篇研究事实，保留原有证据和适用范围，
按需要更新三类指南、研究故事与语言示例、baseline 版本。
完成校验后更新技能，并推送到当前 GitHub 仓库。
其他使用者的本地个人配置和提示词保持独立。
```

结构化规则的维护命令为：

```bash
python3 scripts/profiles.py baseline-update --input baseline-patch.json
python3 scripts/profiles.py baseline-update --input baseline-patch.json --write
python3 scripts/profiles.py check
python3 scripts/update.py check
```

维护者还应更新适用的指南和 `references/baseline.json` 版本，检查差异后暂存具体文件、提交并正常推送。不要把其他使用者的个人数据或本地补丁加入 baseline。详细流程见 [baseline 维护](references/baseline-maintenance.md)。旧 `profiles.py apply` 保留用于维护兼容，不用于普通使用者的个人学习。

## 内容导航

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 三种模式、写作流程与个人层优先级 |
| [三类指南](references/management.md) / [交叉类](references/hybrid.md) / [算法类](references/algorithm.md) | 按主要贡献组织论文 |
| [craft.md](references/craft.md) | 研究故事、段落组织、中英文与 LaTeX |
| [author-shared.json](references/author-shared.json) | shared baseline 规则与原始来源归属 |
| [shared-workbench.md](references/shared-workbench.md) / [shared-sources.md](references/shared-sources.md) | 基础示例与证据边界 |
| [update.py](scripts/update.py) | 本地个人配置、有效规则、更新和 baseline 变更检测 |
| [update-starter.md](prompts/update-starter.md) | 可复制、可完善的个人学习提示词 |
| [baseline-maintenance.md](references/baseline-maintenance.md) | 维护者完善共同基线 |

## 与 ChatGPT 已安装版本的关系

本仓库供 Codex 独立维护。GitHub 更新不会自动覆盖 ChatGPT 中已安装的技能，反过来也一样；需要时明确指定版本再更新相应平台。个人层要求可持久的本地文件位置；不能访问或保存该位置的环境可以使用 baseline，并返回待导入补丁，不能把临时输出称为已保存。

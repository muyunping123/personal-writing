# personal-writing

一套可持续更新的匿名学术写作基线。先应用三类论文共同需要的初稿与语言习惯，再采用管理类、管理算法交叉类或算法类的研究组织方式，并叠加当前使用者自己的写作偏好。

当前 baseline 版本为 **3.2.0**，包含 **37 条通用规则、21 条体裁规则**，共 58 条生效规则。版本与内容范围见 [baseline 元数据](references/baseline.json)。

3.2 统一了 [LaTeX 排版与引用](references/craft.md#tex-style)：行内用 `$...$`，行间用 `equation` 或 `equation*`，需要对齐时内嵌 `aligned`。符号表只设 `Notation` 与 `Description` 两列。英文正文引用用 `Fig. 1`、`Table 1` 和 `Eq. (1)`，数字制文献按语境区分 `Ref. [1]`、句尾 `[1]` 和 `Author et al. [1]`。见[可复用的源码示例](references/writing-examples.md#tex-examples)。

3.1 新增 22 条写作规则。引言用同一情境中的两种判断说明研究动机，方法解释理论如何影响设计，结果区分预算、实际用量和决策后果。参见[贯穿引言、方法与讨论的英文示例](references/writing-examples.md#decision-example)。这些写法随技能提供，无需创建个人档案；只在相关章节和证据适用时采用。

## 写作内容

| 层级 | 主要内容 |
|---|---|
| 通用初稿 | 研究故事、段落承接、贡献对应、直接陈述发现、删除防御性套话 |
| 通用语言 | -ing 与 which/where 交替，后两类略多；按语义使用句首过渡；Therefore / However / Thus 一般放句首 |
| 通用结构 | 摘要和正文分别首次展开缩写；实际符号表；每个综述小节的综合评述、具体 gap 与本文响应 |
| 管理类 | 构念与机制、决策主体、方案比较、组织行动和管理意义 |
| 交叉类 | 管理情境、设计要求、理论解释、算法机制、评价发现与采用价值 |
| 算法类 | 形式化问题、性质与推导、更新步骤、实验规律；另按算法任务补充特有表达 |

[通用指南](references/craft.md) 适用于各类论文初稿。[写作示例](references/writing-examples.md) 包含新写的英文段落、过渡词、缩写处理和符号表，可直接参考其组织方式。实际论文的事实、数值、定理和引用使用当前稿件材料。

共享内容采用中性来源编号，去除可识别个人的名称、私有项目、文献身份信息和原句。资料复核采用定性阅读，观察与明确偏好分别记录，见 [匿名来源笔记](references/source-notes.md)。

## 两条更新路径

| 操作 | 作用 | 写入位置 |
|---|---|---|
| 写作 | 用有效规则完成当前稿件 | 本次文稿 |
| `update` | 从本人指定的写作修改记录学习个人习惯 | 本机个人数据目录 |
| `baseline-update` | 维护者继续完善供所有人使用的写作知识 | 本技能仓库 |

维护者已有知识及后续补充共同形成 baseline。新使用者立即继承默认写法，随后从自己的材料形成个人差异。普通改稿不会自动登记长期偏好。

## 安装到 Codex

仓库根目录就是技能目录。需要 Git；档案脚本使用 Python 3.9+ 标准库。把下面的 `REPOSITORY_URL` 替换为当前仓库的克隆地址，私有仓库使用有访问权的账号。

### Windows PowerShell

```powershell
$writingSkillRoot = Join-Path $env:USERPROFILE '.agents\skills'
$writingSkill = Join-Path $writingSkillRoot 'personal-writing'
New-Item -ItemType Directory -Force $writingSkillRoot | Out-Null
git clone "REPOSITORY_URL" $writingSkill
Set-Location $writingSkill
py -3 scripts/profiles.py check
py -3 scripts/update.py show --genre hybrid
```

没有 `py` 时使用指向 Python 3.9+ 的 `python`。

### macOS / Linux / WSL

```bash
mkdir -p "$HOME/.agents/skills"
git clone "REPOSITORY_URL" "$HOME/.agents/skills/personal-writing"
cd "$HOME/.agents/skills/personal-writing"
python3 scripts/profiles.py check
python3 scripts/update.py show --genre hybrid
```

已有目录先查看来源和本地修改，已有克隆使用 `git pull --ff-only`。技能位置可参考 [Codex 官方说明](https://developers.openai.com/codex/skills)，在 Codex 中用 `$personal-writing` 调用。

## 直接写稿

```text
使用 $personal-writing，采用管理算法交叉类写法。
结合全文问题和上下段落，将以下材料组织为可替换的英文正文。
使用通用写作习惯，保留数值、术语、公式和 LaTeX 引用。
[提供材料]
```

当前任务要求优先，接着采用对应范围的已生效个人偏好和 baseline 默认值。没有个人档案时直接使用 baseline。脚本的 `show --genre all` 可查看通用规则，`show --genre management|hybrid|algorithm` 查看相应有效规则。

## 建立与更新个人风格

无需手写 JSON。可以直接发送：

```text
使用 $personal-writing，执行 update。
为我建立个人档案 writer-a，显示名“写作者A”。
读取我指定的论文项目、修改前后稿和已导出的 AI 写作会话：
[填写目录或文件]。

先提炼通用习惯，再区分管理、交叉和算法类的独有写法。
重点学习研究故事、句式节奏、过渡词、缩写、符号表、
综述小节评述与 gap，以及理论和结果的表达。
以共享 baseline 为起点，只保存属于我的新增、替代和停用偏好。
保留匿名来源摘要，预览后保存到我的个人配置。
```

AI 阅读指定材料并生成规则补丁，脚本完成合成、预览和保存。可使用会话导出、版本差异或前后稿；脚本不自行取得所有 AI 应用历史。

手动初始化和切换：

```bash
python3 scripts/update.py init writer-a --label "写作者A"
python3 scripts/update.py use writer-a
python3 scripts/update.py show writer-a --genre hybrid
python3 scripts/update.py prompt writer-a
```

`baseline` 为共享层保留代号。每位使用者分别建档；`active` 参与写稿，`candidate` 保留供后续学习，`retired` 记录停用。个人替代规则可通过 `replaces` 限定到某一体裁，例如只改变算法论文的句式。

### 可持续完善的提示词

个人数据默认存放在 `~/.personal-writing/users/writer-a/`，包含 `profile.json` 和 `update-prompt.md`。可用 `PERSONAL_WRITING_HOME` 指定另一处仓库外持久目录。

初始化只复制一次 [起始提示词](prompts/update-starter.md)，之后由使用者编辑个人副本。baseline 升级保留这些修改。可以直接说：

```text
使用 $personal-writing，完善 writer-a 的个人 update 提示词：
以后重点学习引言的问题递进和综述小节的收束，
保留已有学习重点和材料范围。这次仅更新个人提示词。
```

详细的来源归因、补丁格式和命令见 [个人更新](references/update.md) 与 [材料学习](references/codex-intake.md)。

## 获取新的 baseline

在技能仓库中保留现有修改，然后运行：

```bash
git status --short
git pull --ff-only
python3 scripts/update.py status writer-a
python3 scripts/update.py show writer-a --genre hybrid
```

个人规则及提示词在仓库之外，拉取新版本会保留它们。`status` 报告共享文件和规则的变化；若涉及本人替代的规则，先处理对应个人项。

```bash
python3 scripts/update.py sync writer-a
python3 scripts/update.py sync writer-a --write
```

受影响且继续采用的目标按实际报告加 `--reviewed-targets`；已经移除的目标先修订对应个人项。个人 `update` 不自动确认 baseline 变化，具体流程见个人更新指南。

### 3.2 符号表升级

原多列规则 `notation-table` 已停用，替代规则为 `notation-pair`。若 `status` 显示个人规则曾覆盖旧目标，请按[个人更新指南](references/update.md)处理该项，再运行 `sync`。未自行覆盖该规则的档案直接使用新版两列表格。

### 3.0 迁移说明

此版本将共享档案、来源和文件名统一为中性标识，并重写通用与体裁写法。常用规则 ID 保留，变化由内容指纹提示。旧个人档案读取时保持原文件，诊断只显示中性元数据和旧项标记；明确 `sync` 后记录当前匿名 baseline 快照。

当前分发文件已采用匿名内容。既有 Git 历史仍保存各版本原状；本次正常版本更新不重写仓库历史。发布一份新的匿名分发副本时，使用当前文件树并单独处理历史内容。

## 维护共享基线

维护者可以持续提供新材料和长期偏好：

```text
使用 $personal-writing，执行 baseline-update。
阅读我新提供的论文与修改要求，完善共享写作基线。
先整理跨三类论文通用的习惯，再补充各类别特有的写法。
以中性编号登记来源，重新编写示例，去除身份线索。
同步相关指南、结构化规则和版本，完成检查后保存，
并推送到当前 GitHub 仓库。
```

结构化规则入口：

```bash
python3 scripts/profiles.py baseline-update --input baseline-patch.json
python3 scripts/profiles.py baseline-update --input baseline-patch.json --write
python3 scripts/profiles.py check
python3 scripts/update.py check
```

指南、示例、提示词及版本也按变更一起维护。共享维护不自动合并其他使用者的个人记录。参见 [baseline 维护](references/baseline-maintenance.md)。

## 内容导航

| 文件 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | 模式选择、规则加载、共同写作要求 |
| [craft.md](references/craft.md) | 通用初稿与语言细节 |
| [management.md](references/management.md) | 管理类研究组织 |
| [hybrid.md](references/hybrid.md) | 管理算法交叉类组织 |
| [algorithm.md](references/algorithm.md) | 算法类与算法情境特有写法 |
| [author-baseline.json](references/author-baseline.json) | 匿名结构化规则与来源 |
| [writing-examples.md](references/writing-examples.md) | 原创英文与符号表示例 |
| [source-notes.md](references/source-notes.md) | 材料观察与来源范围 |
| [update.py](scripts/update.py) | 个人更新、有效规则与版本变化 |
| [update-starter.md](prompts/update-starter.md) | 可编辑的个人学习起点 |

GitHub 与 ChatGPT 已安装副本按各自流程更新。个人层需要可持久的本地位置；受限环境可先使用 baseline，生成待导入的个人补丁。

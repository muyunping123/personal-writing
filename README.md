# personal-writing

面向管理类、管理算法交叉类和算法类论文的个人学术写作技能。用于研究故事、初稿撰写、逻辑过渡、中英文润色、理论与实验解释，以及独立作者风格的增量学习。默认作者为 `shared`。

本仓库根目录就是技能目录，`SKILL.md` 为入口。把仓库直接克隆到 Codex 的个人技能目录，后续可以在同一目录拉取、编辑并推送，无需反复复制文件。

## 安装到 Codex

需要 Git。档案更新脚本需要 Python 3.9+，只使用标准库；只阅读写作规则时不需要运行脚本。私有仓库请先在本机 Git 或 GitHub CLI 中登录有访问权的 GitHub 账号。

### Windows PowerShell

```powershell
$skillRoot = Join-Path $env:USERPROFILE '.agents\skills'
$writingSkill = Join-Path $skillRoot 'personal-writing'
New-Item -ItemType Directory -Force $skillRoot | Out-Null
git clone "REPOSITORY_URL" $writingSkill
Set-Location $writingSkill
py -3 scripts/profiles.py check
```

如果 Python 安装不提供 `py`，将 `py -3` 替换为指向 Python 3.9+ 的 `python`。其他文档中的 `python3` 在 Windows 下同样可替换为 `py -3`。

### macOS / Linux / WSL

```bash
mkdir -p "$HOME/.agents/skills"
git clone "REPOSITORY_URL" "$HOME/.agents/skills/personal-writing"
cd "$HOME/.agents/skills/personal-writing"
python3 scripts/profiles.py check
```

目标目录已存在时先检查其来源与修改，不要覆盖。已经克隆的工作副本使用 `git pull --ff-only` 更新。Codex 在用户目录的 `.agents/skills` 下发现本技能；可在 `/skills` 中检查，或用 `$personal-writing` 调用。目录规则以 [OpenAI 官方技能文档](https://developers.openai.com/codex/skills) 为准。

将本仓库目录作为 Codex 工作项目时，可以维护技能本身；在论文项目中调用个人技能时，不必把原稿复制到此仓库。

## 写作调用

```text
使用 $personal-writing，作者选择 shared，采用管理算法交叉类写法。
结合全文动机和上下段落润色以下内容。
保留公式、数值、术语和 LaTeX 引用，直接给可替换的英文正文。
```

可选类型：`management`（管理）、`hybrid`（管理算法交叉）、`algorithm`（算法）。按主要贡献选主线；同一篇可以在证明或讨论部分参考相邻类型。

## 从 Codex 学习新材料

将论文或修改记录保留在自己的科研项目中，把具体路径告诉 Codex：

```text
使用 $personal-writing，读取我指定项目中的初稿与最终修改稿，
提炼研究故事、段落承接和实验解释上的个人修改习惯，
更新本仓库的 shared 档案。相同论文的多个版本算同一项工作。
区分事实修正、期刊要求、共作者意见和个人长期偏好。
核对差异并检查通过后，提交并推送到这个仓库。
```

只要求润色不会自动改长期档案。需要新增合作者时明确指定作者代号；新档案从空白开始，与 `shared` 独立。来源摘要、适用范围与版本号随规则保存；不把完整论文、原始聊天日志或访问凭证提交到仓库。

规则状态为 `candidate`（继续验证）、`active`（用于写稿）、`retired`（保留来源但停用）。作者明确的偏好可生效；仅从文章推断的习惯需核实独立证据，不能把同篇修订当作多篇。

## 拉取、修改与回推

在此仓库目录执行。先确认工作区状态；有未提交修改时先保留或提交，不自动丢弃。

```bash
git status --short
git pull --ff-only
```

完成修改后（Windows 将 `python3` 换为 `py -3`）：

```bash
python3 scripts/profiles.py check
python3 scripts/profiles.py show shared --genre hybrid
git diff
```

确认差异符合预期，再暂存明确要更新的文件、提交和推送。例如只改作者档案：

```bash
git add references/author-shared.json
git commit -m "Update shared writing preferences"
git push origin main
```

若修改了指南或脚本，将相应路径加入 `git add`。不强制推送；发生远端分歧时先合并并检查冲突。详细的新增来源、候选提升和旧规则停用见 [作者档案维护](references/update.md) 与 [Codex 来稿示例](references/codex-intake.md)。

## 内容导航

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 调用入口、类型路由与写作流程 |
| [management.md](references/management.md) | 管理实证、决策模型与案例写作 |
| [hybrid.md](references/hybrid.md) | 管理约束、设计原则、机制与验证 |
| [algorithm.md](references/algorithm.md) | 算法问题、推导、实验与边界 |
| [craft.md](references/craft.md) | 研究故事、段落组织、中英文与 LaTeX |
| [author-shared.json](references/author-shared.json) | 当前作者规则与来源记录 |
| [shared-workbench.md](references/shared-workbench.md) | 个人过渡和改写示例 |
| [shared-sources.md](references/shared-sources.md) | 已核对样本及证据适用范围 |
| [profiles.py](scripts/profiles.py) | 分作者查看、预览、保存、提升和停用规则 |

## 与 ChatGPT 已安装版本的关系

这个 GitHub 仓库供 Codex 独立维护。GitHub 的更新不会自动覆盖 ChatGPT 中已经安装的副本，反过来也一样。需要同步时，应明确指定这个仓库或某个提交作为来源，再执行相应平台的技能更新流程。

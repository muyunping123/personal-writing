# personal-writing 仓库维护

本仓库是可独立克隆的 Codex 技能，根目录即技能根目录。以当前工作副本为准；不要转去 ChatGPT 的受管目录或假设存在其他安装。

## baseline 与个人 update 分工

- 仓库内的 SKILL.md、三类指南、语言/故事流程、shared 档案及示例共同构成共享 baseline；references/baseline.json 记录版本与纳入指纹的文件。
- 使用者的普通 update 只写仓库之外的 PERSONAL_WRITING_HOME（默认 ~/.personal-writing）。用户档案、选中用户与自定义 update-prompt.md 独立保存。
- 只有维护者明确的 baseline-update 或共同技能功能维护请求才修改本仓库。不能从作者姓名、论文署名或 Git 账号推断此授权。当前会话已经明确的维护意图可持续沿用。
- 不把其他使用者的个人来源、候选规则或提示词合入 shared baseline。继承 baseline 写法不等于本人证据。保持 shared baseline 与个人数据的写入路径分离。
- scripts/update.py 是个人层 CLI；scripts/profiles.py baseline-update 是维护者结构化规则入口。旧 apply/new 命令仅作维护兼容。
- 普通论文润色和一次性要求不自动学习长期偏好。

## 维护步骤

1. 查看当前分支和工作区，保留其他未提交工作。只读用户明确指定的材料。
2. 实现时保持 Python 3.9+ 标准库兼容，跨 Windows 与 POSIX；档案采用版本检查和原子写入。
3. 更新共享写作内容或兼容行为时，维护 references/baseline.json 版本和文件清单。新增知识文件需要纳入，已有规则的来源归属与适用范围保留。
4. 运行 python3 scripts/profiles.py check 和 python3 scripts/update.py check。个人层验证使用仓库外的临时 PERSONAL_WRITING_HOME，不在真实用户档案中插入示例。
5. 改动个人写入或继承逻辑时，验证本地更新不改 baseline/其他用户、体裁覆盖不外溢、候选不抑制默认规则、旧版本拒绝，以及 baseline 更新保留个人提示词。
6. 修改技能入口后检查 README、references/update.md、codex-intake.md 与 baseline-maintenance.md 的命令和职责一致。
7. 按当前用户已经授权的范围暂存具体文件、提交并推送；远端分歧先读取并合并，不覆盖他人历史。
8. 报告新增能力和实际验证结果，区分本地修改与远端完成。

## 学习与事实约束

只把本人明确长期指令、明确接受的通用修改或有独立作品支持的偏好归入其个人层。同篇论文多版本共用 work；AI 未获接受的建议、期刊要求、科学纠错及共作者意见不能直接升级为本人通用偏好。

个人 active 规则在对应体裁优先于 baseline 表达；当前任务要求优先于长期风格。不得虚构定理、引文、数据、原话、作者接受记录或管理效果。个人偏好不能取消证据与事实约束。

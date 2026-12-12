# baseline-update：维护 shared 的共同基准

把 shared 已有的全部个人写作知识及其后续补充作为共同 baseline，供没有个人档案或尚未覆盖相应写法的使用者采用。baseline 包括 `author-shared.json`、三类指南、语言与研究故事规则、个人示例和来源说明，以及 `baseline.json` 清单指定的其他知识文件。保留每项规则的适用条件，不将具体稿件事实推广到其他论文。

## 何时使用这条路径

用户明确要求 `baseline-update`、完善共享 baseline，或 shared 本人明确要求把新材料加入其供所有使用者继承的写作方法时，执行本流程。普通使用者的“更新我的风格”一律走本地 `update`；不能因为档案名或材料中出现 shared 就改写 baseline。路径区分是维护约定，不是账号认证或权限隔离系统。

## 更新顺序

1. 读取当前技能、`baseline.json`、shared 档案和相关指南。GitHub 克隆按仓库 AGENTS.md 和 README.md 维护当前工作副本；ChatGPT 中已安装的个人技能按 skill-creator 流程保存。保留无关未提交改动。
2. 阅读 shared 明确指定的新论文、修改记录、风格说明或长期要求。按本地材料学习流程核实归属、版本、work 与适用范围，不将其他使用者的本地规则或私人历史自动吸收为 baseline。
3. 对规则变化保留来源和历史；新增来源与规则使用新 ID，替代时停用旧规则。个人表达、体裁惯例和科学事实分开。仅修改指南时也要登记 baseline 版本变化。
4. 先预览 shared 补丁，核对后按用户的更新要求保存。补丁仍采用维护者格式：`author: "shared"`、实际 `base_revision`、`sources`、`rules`，以及可选 `promote`、`retire`。不要把普通个人补丁的 `user` 或 `replaces` 写进 shared 档案。
5. 同步需要变化的共享指南、示例或默认提示词；更新 `baseline.json` 的版本，新增知识文件加入其 files 清单。一般知识扩充增加次版本，兼容修正增加修订版本，破坏兼容的数据或行为变更增加主版本。不要仅改版本号而遗漏实际内容。
6. 运行两套校验，检查 baseline 文件和个人层合并行为。维护者升级不读取或修改其他人的本地数据。使用临时、匿名数据验证升级保留个人规则和自定义提示词，并检测受影响的替代目标。
7. 按用户请求完成当前平台的保存或 GitHub 更新，核对实际结果。简报 baseline 的变化、适用边界和可能受影响的个人替代项。GitHub 与 ChatGPT 已安装副本不自动双向同步，需分别完成更新才可分别报告成功。

```sh
python3 scripts/profiles.py show shared --all-states
python3 scripts/profiles.py baseline-update --input PATCH_PATH
python3 scripts/profiles.py baseline-update --input PATCH_PATH --write
python3 scripts/profiles.py check
python3 scripts/update.py check
```

## 维护者的可用提示词

```text
使用 $personal-writing，执行 baseline-update。
我是 shared。请读取我本次指定的新论文、修改记录和长期写作要求，
补充供所有使用者继承的 shared baseline。
区分跨论文的写作偏好与本稿事实，保留来源、适用条件和旧规则历史。
同步需要修改的指南、示例及 baseline 版本，完成校验后保存。
不要读取或合并其他使用者的本地个人档案，也不要覆盖他们的提示词。
```

普通使用者拉取新版本后，通过 `status` 和 `sync` 核对 baseline 变化。未被个人偏好替代的写法使用新 baseline；个人偏好继续保留。共享提示词升级只提供新的参考模板，不自动重置本地 `update-prompt.md`。

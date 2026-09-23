# Presentation 后的研究与工程路线

Updated: 2026-09-24

## 当前起点

- **USER-CONFIRMED（2026-09-24）**：presentation 已完成；用户希望接续 proposal 做研究工程，并持续将可核实的进展更新到 GitHub。日常 meeting 可能减少，仍可通过微信向 Dr. Qiao 请教方向性问题。本条不表示导师已批准最终研究协议。
- **CONFIRMED（本次仓库核对）**：GitHub `main` 的当前归档稿是 `proposal/v2/`；其 PDF 有已记录的 Figure 1 标签重叠和末页留白。原本地研究目录仍有未提交工作；本计划在基于远端 `main` 的独立 worktree 中编写，不覆盖原目录。
- **CONFIRMED（已有工程证据）**：项目环境、固定 revision 的 Qwen2.5-7B-Instruct 下载校验、NF4 模型 smoke、状态路径对齐检查和合成 decoding 检查已记录在 `docs/ENVIRONMENT.md`、`docs/MODEL_FEASIBILITY.md` 与 `docs/model_checks/`。这些仅证明特定配置下的工程可行性。
- **OPEN QUESTION**：正式 A/S 判定、数据构造与划分、状态提取语义、模型和 decoding、recovery 细节均未冻结。尚无正式 EI/EU 样本、probe 结果或 recovery 结果。

## 近期顺序与完成条件

1. **统一执行依据。** 逐项对照 `proposal/v2/`、`proposal/v1.6pro-r1/`、`proposal/v1.6pro/OPEN_ITEMS_v1.6pro.md` 与 `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md`。形成差异与决策表，明确哪些是论文表述、哪些会改变实验；不自动把任一草案当作执行批准。
2. **先确定独立标签和样本资格。** 给 A（正确、错误、未决、弃答）及 S（充分、不充分、未决/OTHER）写可审核规则和盲审视图；固定数据版本、原始 ID、同题分组及排除理由。先用虚构边界案例验证判定与记录工具，再在正式生成前记录已批准版本。
3. **固定可复现的生成和表征协议。** 选定 checkpoint/量化、prompt、解码预检查题单与事前接受标准；选定单一状态来源、token span、EOS、层编号及保存字段。复用已有模型文件，不把旧合成检查当成正式 preflight。
4. **实施受控 pilot。** 数据构造与人工证据审核完成后，生成并独立判定初始回答；仅在 A=0 且 S∈{0,1} 的合格样本上做 RQ1。按问题分组隔离训练、probe validation、policy validation 与 test，记录所有剔除和类别产出。
5. **再检验恢复价值。** 同一合格失败分别运行补充检索加 EVAR、原上下文 EVAR；在独立 validation 上选择策略，在 test 上与固定策略和离线 oracle 比较正确率与成本。将 RQ1 的预测表现与 RQ2 的恢复效果分开报告，包括零收益和失败案例。

每一步提交可复现的脚本、配置、来源版本、检查摘要和局限；模型权重、原始数据与个人环境留在本地并按 `.gitignore` 管理。每次 GitHub 更新应区分 **已完成的工程检查**、**已冻结的协议**、**正式实验结果** 与 **下一步计划**。

## 与 Dr. Qiao 沟通的触发条件

先查原论文、代码、数据说明与本仓库证据，并把可选方案和取舍写清楚。以下问题如仍需研究方向判断，再通过微信请教；不把未获回复当成默认批准：

- v2 的两项贡献与最近工作相比，是否足够支撑当前 focused study；若 pilot 只能得到很少可靠的 EU 样本，应缩小目标、换数据构造，还是调整研究问题？
- 单模型、受控 C+/C− pilot 对预期 short paper 是否足够；何时需要加入自然检索错误或第二模型作为外部有效性检查？
- 当计算/人工审核资源与研究目标冲突时，哪些比较是必须保留的核心证据，哪些可作为后续工作？

这些是待具体证据出现后可提出的问题，不是已向 Dr. Qiao 发送的信息。常规实现、复现和排错由项目先自行处理，并保留可供讨论的记录。

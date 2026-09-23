# v2 文稿与执行协议的首轮对照

Date: 2026-09-24
Status: **CONFIRMED（文本对照） / PROPOSED（后续处理）**；未批准或运行正式实验。

范围：`proposal/v2/proposal_body.tex` 是当前文稿；`proposal/v1.6pro-r1/METHOD_REVIEW.md` 是独立历史修订；`docs/PRE_SAMPLE_PROTOCOL_DRAFT.md` 与 `proposal/v1.6pro/OPEN_ITEMS_v1.6pro.md` 是待审核的执行材料。本表只核对这些仓库文件，不替代原论文、数据或模型的重新核验。

| 项目 | 当前 v2 已写明 | 执行前仍需决定 |
| --- | --- | --- |
| 样本资格 | 仅已确认 A=0 且 S=0/1 分别进入 EI/EU；未决与无效输出不进入主二分类（v2 §II-A、§III-A）。 | 正确性规范化、aliases、语义裁决、弃答/截断/parser；S=unknown、冲突与 OTHER 的审核标准。草案 §2–3 提出单人盲审方案，尚未批准。 |
| 证据构造 | v2 §III-B 提议保留真实来源和标题的 passage-level C+/C− 替换，审核完整支持链与替代路径。 | 数据 release/config、题目 ID、候选来源、miner、去重、匹配容差、审核工作量与失败时的剔除规则；HotpotQA 和 BM25 仍是候选。 |
| 表征 | v2 §II-B 给出 pre、answer-mean、final-position 三族，但明确留待冻结 token/span/EOS/索引语义。 | 草案 §4 推荐 prompt-only pre、非 EOS answer span、EOS 前最后 token 与 full-forward 重算；需核对“final context-token”旧措辞和 cached/full-forward 数值路径，再选一套跨 split 固定的定义。 |
| 训练与阈值 | v2 §III-A 已明确 EI=1、逐层 logistic、BCE+L2、train-only scaling，probe-validation 选层/正则；κ 与恢复阈值 τ 分开。r1 也细化过这条链，但 v2 不代表合并了 r1 全部修改。 | 特征族选择、平局规则、κ 的固定或选择准则、超参网格、样本不足时的处置；τ 只能在独立 policy-validation 上选，不能读取 test 结果。 |
| 解码与资源 | v2 §IV-A 要求独立题集的 decoding preflight，按问题隔离划分。 | 固定题单、A 规则、greedy/sampling 候选、seeds、预算、接受标准与实际审核工作量。已有 6 题 synthetic check 不能选正式解码；草案附录 B 的 10 题/24 小时方案尚未批准。 |
| 恢复 | v2 §III-C/§IV-B 要求补充检索+EVAR 与原上下文 EVAR 从同一失败独立执行；比较固定策略、分数策略和离线 oracle。 | 检索器/语料/查询/top-k、EVAR prompt、输入与输出预算、答案解析、弃答规则、成本记录；不得从 EI/EU 真值直接假设最佳动作。 |

## 对照结论

1. **CONFIRMED**：v2 的主要逻辑与预采样草案方向一致：正确性决定错误子集，独立证据充分性决定 EI/EU；RQ1 和 RQ2 是两个评价问题。
2. **CONFIRMED**：v2 对很多实现细节故意保持开放。r1 的说明和预采样草案提供候选值，不构成 v2 已批准的协议。当前最先需要审定的是 A/S 与样本资格，然后才能冻结模型生成和特征路径。
3. **OPEN QUESTION**：单人审核是否能够在可接受时间内获得足够可靠的 EU 错误样本。可先做不运行模型的审核工具与边界案例检查，并记录真实审核耗时；正式规模需根据事前规则决定，不能观察 test 结果后补采。
4. **PROPOSED**：若早期证据表明可靠 EU 样本过少或受控构造严重失真，整理样本产出、剔除原因和资源成本后，再请 Dr. Qiao 判断研究范围或数据方向。日常参数、工具和复现问题先在项目中解决。

下一项可执行交付：把草案 §2–3 的 A/S 决策整理为逐条可审核规则、虚构边界案例与记录字段；通过审核后才记入 `docs/DECISIONS.md`，并在正式样本生成前固定版本。

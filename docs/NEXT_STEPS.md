# NEXT_STEPS

Updated: 2026-09-09

以下均为未来任务，尚未执行。proposal v1.4 已形成并完成文稿 QA，但不表示导师批准或实验协议冻结。

1. **提交导师并记录新反馈**：以 v1.4 PDF 和修订说明为审阅材料；将导师反馈与“已批准”严格区分。
2. **用户恢复实验工作后再冻结数据/审核协议**：确认 HotpotQA 版本、A/aliases、S/OTHER、单人分阶段审核、样本规模及按题分组 split；正式样本生成前必须完成。
3. **冻结生成与状态协议**：确认研究 checkpoint、数值配置、decoding preflight、token/EOS/layer/mask/storage，以及 cached-generation 或 full-forward 的单一路径。
4. **冻结比较和恢复协议后再实现**：明确 matched text-only baseline、confidence/prompt baselines、recovery query/assembly/prompts/budgets、oracle/regret 与解析规则；不得根据 test 结果选择设置。

当前实施 blocker：上述协议仍未冻结。文稿已更新不等于正式实验获准；截至本记录没有正式 EI/EU 研究结果。

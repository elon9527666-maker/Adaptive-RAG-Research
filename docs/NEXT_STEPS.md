# NEXT_STEPS

Updated: 2026-09-07

以下均为未来任务，尚未执行。最高优先级是把当前提案收敛为可执行且可核验的最小实验协议。

1. **确认研究边界与最近工作差异**：确认 RQ1/RQ2；对照 Skill-RAG、Knowing Before Answering、Interpretable Uncertainty 原文，记录关键章节证据，解决图示与正文的范围/动作歧义。
2. **确认最小运行条件**：确认 exact 7–8B model、GPU source、available VRAM、inference precision、batch size、number of examples、hidden-state storage strategy，以及 retriever 和上下文预算。Blocker：上述资源项未定前不开始大规模实验实现。Final Presentation 已由用户确认于 2026-09-22；short paper 约 3,000–4,000 words，提交日期仍待确认。
3. **冻结数据和标注协议**：确认 HotpotQA 版本、样本规模、C+/C− 构造、独立正确性与充分性判定、OTHER 规则、按题分组 split 和抽样复核。A=0 规则须在生成正式实验样本前冻结；EM、token F1、normalized matching、LLM/human judge、multi-hop answer aliases 均待定。重点讨论替代证据泄漏、synthetic shortcuts 与 EU 样本可获得性。
4. **冻结比较与评分协议**：冻结 hidden-state extraction 的 token/EOS、layer numbering、embedding layer、全层保存与 padding/变长处理协议，定义三类表征、linear probe、observable baselines、负对照、bootstrap、两种恢复动作预算、oracle/regret 与平局规则；之后再开始实现。

当前实施 blocker：运行条件与数据/评分协议未定。是否已有仓库外实验记录仍需确认。

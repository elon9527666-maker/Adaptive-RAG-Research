# DECISIONS

仅记录可由材料明确确认的方向选择或提案设计。设计被写入不表示已经实施或批准。日期缺失时不以本次整理日期冒充决策日期。

## 范围演变与批准边界

1. **Early exploration — 日期未报告**：B/Dashboard 记录 chunking / retrieval optimization，包括 embedding/retriever choice 与 ranking；这是早期探索，不是当前并行开展的独立研究方向。
2. **Shift — 2026-08-23**：B/Dashboard 与 Literature Map 明确记录转向 adaptive external-knowledge access，见 D001；当时问题仍 provisional。
3. **Current narrowed study — 形成日期未报告**：A/Introduction 已将研究收窄到已知错误 RAG attempts 的 post-retrieval EI/EU diagnosis 与 recovery-action selection，见 D002。

**OPEN QUESTION**：没有明确证据表明导师已经批准当前最终 RQ。2026-08-19 的反馈不能作为批准现有 RQ 的证据。以上分层描述不新增研究方向，也不把形成日期写成整理日期。

## D001 — 由 chunking 转向 adaptive knowledge access

Date: 2026-08-23
Decision: 从 chunking optimization 转向 adaptive external-knowledge access；chunking 作为 retrieval-unit construction 的子问题保留。
Reason: 资料将问题从局部切分配置上移到外部知识访问，并记录 2026-08-19 对解释性理解的方向反馈。
Evidence: B/00 Proposal Dashboard.md，Current Research Direction — 2026-08-23；B/01 Literature Map - RAG to Adaptive Knowledge Access.md，Emerging Direction。
Alternatives considered: chunking optimization、retrieval-quality 配置比较；尚未排除其作为辅助分析的价值。

## D002 — 聚焦已知错误回答中的 EI/EU 分类

Date: 未报告；2026-09-06 从现有提案核实
Decision: 当前 focused study 为 Diagnosing Post-Retrieval Failure from Internal LLM States，处于 Adaptive RAG / adaptive external-knowledge access umbrella 之下。主分析限定为独立确认错误、且充分性标签可靠的 EI/EU 样本，研究分类及 recovery-action selection；OTHER 排除或单独报告；初期不研究在线错误检测。
Reason: 将研究问题限定为可控制的证据条件分类，不声称穷尽失败类型。
Evidence: A/proposal_body.tex，Preliminaries / Failure Definitions / Problem Formulation。
Alternatives considered: 更广泛失败类型与在线检测被明确置于初期范围之外；B 中广义 adaptive routing 为早期候选。

## D003 — 表征可分性不等于因果归因

Date: 未报告；2026-09-06 从现有提案核实
Decision: 将内部状态视为待检验预测证据；不以 hidden-state probing、failure-aware routing、Search-versus-Think 本身主张创新。
Reason: 提案明确承认相关技术已有先行研究，贡献限定为独立标签与已知失败子集中的生成后可分性检验。
Evidence: A/proposal_body.tex，Introduction / Internal States and Knowledge Boundaries / Evaluation Plan。
Alternatives considered: 提案明确不采用通用 probing/routing 创新主张及无干预证据的因果解释。

## D004 — 生成前后对照与简单 probe

Date: 未报告；2026-09-06 从现有提案核实
Decision: pilot 设计使用一个 7–8B 开放权重模型，逐层 linear probe，比较生成前 context-token、answer mean-pooling 和 final-token 表征；MLP 仅作敏感性分析。
Reason: 检验生成后是否提供超出证据充分性检测的增量信息。
Evidence: A/proposal_body.tex，Internal-State Failure Diagnosis。
Alternatives considered: pre-answer vs post-answer；linear probe vs small MLP。具体模型未选定。

## D005 — 对每个失败交叉执行两种恢复动作

Date: 未报告；2026-09-06 从现有提案核实
Decision: 每个保留失败均运行额外检索与基于证据的重新推理/验证，并与固定策略和 oracle 比较。
Reason: 实测动作效用，不预设 EI 必须检索、EU 必须重新推理。
Evidence: A/proposal_body.tex，Diagnosis-Aware Recovery / Evaluation Plan。
Alternatives considered: 确定性标签到动作映射；固定检索和固定推理保留为比较项。

## D006 — 配对证据与按问题分组的数据划分

Date: 未报告；2026-09-06 从现有提案核实
Decision: 设计 C+/C− 配对上下文，长度匹配 distractor；同题配对留在同一 split，使用表面线索对照。
Reason: 检验分类是否依赖证据条件，而非长度、答案实体或词汇重合等捷径。
Evidence: A/proposal_body.tex，Evaluation Plan。
Alternatives considered: 原文未记录其他完整数据设计；不得推测。HotpotQA 仍为 provisional，不记为最终选型。

## 后续记录格式

Date:
Decision:
Reason:
Evidence:
Alternatives considered:

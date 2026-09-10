# Abstract 审查稿 02

- 版本：ABSTRACT-2026-09-10-02
- 状态：新修订稿，待用户审查；已保存版本快照，不覆盖先前固定稿。
- 修订依据：用户要求保留原版结构和优点，结合现有研究使内容更具体。
- 范围：仅摘要；未修改仓库，未生成 PDF 或源码。

## Abstract

Retrieval-augmented generation (RAG) may produce an incorrect answer when the retrieved context lacks necessary evidence or when sufficient evidence is present but the model still answers incorrectly. Both conditions result in a wrong answer, but additional retrieval may supply missing evidence in the former, whereas verification and answer revision may help correct the answer using existing evidence in the latter. Existing work has assessed context sufficiency, decoded evidence conditions before answer generation, and combined hidden-state correctness probes with prompt-based failure routing. However, whether post-generation states provide additional diagnostic value within incorrect attempts remains an empirical question. This proposal formulates that question as a controlled post-retrieval classification problem: distinguishing evidence-insufficient from evidence-sufficient-but-incorrect attempts using post-generation internal states. Evidence sufficiency will be annotated without access to generated answers, while answer correctness will be assessed separately. Among verified incorrect attempts, we will compare pre-answer and post-answer states under matched classification settings, alongside observable-feature baselines, to test whether answer-associated representations improve evidence-condition discrimination. We will then evaluate whether the diagnostic score improves selection between supplementary retrieval followed by verification and answer revision, and the same verification and revision procedure using only the original context. Both actions will be run independently on each failure, allowing comparison with always retrieving or always using the original context, without assuming that either action is optimal for a particular evidence label. The study will assess diagnostic discrimination and recovery utility separately, focusing on two evidence conditions rather than claiming an exhaustive taxonomy or causal explanation of RAG failures.

## 修订记录

- 保留问题、补救意义、已有研究、待检验问题、拟开展工作、研究边界的顺序。
- 明确补充检索可补齐缺失证据，原上下文核验及答案修订可利用已有证据，均不保证成功。
- 将研究问题收窄为错误样本中的生成后状态诊断价值及其相对生成前状态的增益；此定位是基于下列相关研究的综合判断，不声称穷尽文献。
- 明确独立证据标注、生成前后对照、两种动作分别执行及固定策略比较；实验表述均为计划性。

## 本轮核对的研究来源

- [Sufficient Context](https://arxiv.org/abs/2411.06037)：上下文充分性与错误分析。
- [Knowing Before Answering](https://arxiv.org/html/2608.27661v1)：从最后一个提示词元的状态识别生成前证据条件。
- [Probing-RAG](https://aclanthology.org/2025.findings-naacl.181/)：利用内部状态指导补充检索。
- [Skill-RAG](https://arxiv.org/html/2604.15771v4)：正确性监督探针与提示式失败路由。

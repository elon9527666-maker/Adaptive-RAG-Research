# Preliminaries 修订稿 01

- 版本：PRELIMINARIES-DRAFT-2026-09-10-01
- 状态：根据审查意见生成的可读稿，待用户审查；保存本轮版本快照。
- 范围：仅 Preliminaries；未修改 Abstract、Introduction、Method、图示或仓库文件，未生成 PDF 或源码。
- 保留 A/S/z 及三个状态特征和 logistic readout 的数学结构。
- 提取位置、跨度、解释/EOS 与返回状态映射继续待审核，本稿未冻结这些具体选择。

## Preliminaries

This section defines the RAG attempt, diagnostic target, and standard tools shown in grey in Figure 1. Method will describe their proposed use for independently supervised diagnosis within incorrect attempts.

### A. RAG Attempts, Correctness, and Evidence

Let \(C=R(q,\mathcal D)\) be the context retrieved for question \(q\) from corpus \(\mathcal D\). A fixed generator produces an answer \(\hat y=M(q,C)\) and internal states \(H\). An attempt is \((q,C,\hat y,H)\). In the controlled study, constructed contexts will replace the initial retriever output.

For a resolved answer assessment, \(A(q,\hat y)\in\{0,1\}\) denotes correctness under a reference-based rubric. Context sufficiency is assessed separately as \(S(q,C)\in\{0,1,\bot\}\): \(S=1\) requires a complete, consistent support chain for the reference answer using the supplied context; \(S=0\) indicates missing necessary support; and \(\bot\) denotes an unresolved assessment. Review permits explicit composition of statements, but not unsupported bridging from outside knowledge. A context may refute the generated answer while fully supporting the correct answer; support for a candidate answer and question-level evidence sufficiency are therefore different targets.

Evidence review will use the question, context, and reference support without access to the generated answer or internal states. Independence here refers to the assessment procedure, not statistical independence between correctness and sufficiency.

The diagnostic target is

\[
z=
\begin{cases}
\mathrm{EI}, & A(q,\hat y)=0 \land S(q,C)=0,\\
\mathrm{EU}, & A(q,\hat y)=0 \land S(q,C)=1.
\end{cases}
\]

Correctness thus determines failure eligibility, while sufficiency distinguishes the two conditions within eligible failures. EU denotes the evidence-sufficient error condition, historically termed evidence-utilization failure; it does not identify a particular causal mechanism. Correct responses, unresolved correctness or sufficiency, and rubric-excluded conflict or invalid-output cases remain outside the primary binary analysis.

### B. Internal Features and Standard Readouts

Probing-RAG uses pooled generated states, while Knowing Before Answering uses pre-answer activations with a linear readout. This study adopts these established feature and readout tools. Let \(h_{i,\ell,t}\) denote the internal state for attempt \(i\), layer \(\ell\), and token position \(t\). The feature families are

\[
x^{\mathrm{pre}}_{i,\ell}=h_{i,\ell,t_{\mathrm{pre}}},
\]

\[
x^{\mathrm{mean}}_{i,\ell}
=\frac{1}{|T_i|}\sum_{t\in T_i}h_{i,\ell,t},
\]

\[
x^{\mathrm{last}}_{i,\ell}=h_{i,\ell,t_{\mathrm{last}}}.
\]

Here \(t_{\mathrm{pre}}\) denotes a selected position before answer generation, \(T_i\) a nonempty span selected for answer-associated pooling, and \(t_{\mathrm{last}}\) a selected final position. The pre-answer feature provides a reference. The post-generation candidates summarise a span or use a single final-position state.

Before formal data collection, the extraction protocol will specify position and span boundaries, inclusion of explanation or end-of-sequence tokens, and whether token indices refer to consumed or predicted tokens. These choices remain open; the agreed convention will be shared across data partitions.

A standard logistic readout maps a feature vector to a score:

\[
p_{i,\ell}=\sigma(w_\ell^\top x_{i,\ell}+b_\ell).
\]

For the diagnostic task, EI will be encoded as one and EU as zero. Higher scores will indicate greater predicted evidence insufficiency within the eligible failure population. The score is neither an answer-error score nor an estimate of whether supplementary retrieval will succeed; its calibration is not assumed.

The readout will be trained using mean binary cross-entropy with an \(L_2\) penalty, while the generator remains fixed. A shared readout family and matched tuning budgets will support comparison of the feature representations. Restricting readout complexity does not by itself eliminate construction artifacts or establish a causal explanation.

The blue boundary in Figure 1 marks independent evidence supervision within verified failures, including both the pre-answer comparator and post-generation candidates. Method will specify the supervision and recovery procedures; Evaluation will assess diagnostic value and recovery utility separately.

---

## 本轮改动记录

1. 增加开头定位：Preliminaries 定义基础对象与标准组件，Method 论证拟提出的使用方式。
2. 保留独立证据与错误答案的区分，明确独立指审查流程而非统计独立。
3. 明确 pre-answer 的对照角色与两个生成后候选特征的区别，公开列明仍待决定的提取细节。
4. 明确 EI 为正类，分数不等于答错分数或检索成功概率，不预设概率校准。
5. 将线性读出的解释收敛为支持共同条件下比较，不声称消除伪线索或证明因果。
6. 增加与图 1 蓝色研究范围及后续方法、评估章节的衔接。

## 来源与正式引用

基于本轮审查记录及此前已核对的 v1.6pro 正文；正式排版时保留对应原引用。

- [v1.6pro 正文](https://github.com/elon9527666-maker/Adaptive-RAG-Research/blob/main/proposal/v1.6pro/proposal_body.tex)
- [RAG](https://arxiv.org/abs/2005.11401)
- [Probing-RAG](https://aclanthology.org/2025.findings-naacl.181/)
- [Knowing Before Answering](https://arxiv.org/html/2608.27661v1)

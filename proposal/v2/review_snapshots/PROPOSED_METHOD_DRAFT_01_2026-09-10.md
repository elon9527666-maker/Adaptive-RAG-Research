# Proposed Method 修订稿 01

- 版本：PROPOSED-METHOD-DRAFT-2026-09-10-01
- 状态：按用户授权修改的可读审查稿，保存本轮快照；尚未冻结实验参数或图示设计。
- 范围：Method A、C、D 及图 1 的详细节点说明。B 保留原文五步和解释，仅转换为可读格式与引文编号。
- 未修改 Abstract、Introduction、Preliminaries、GitHub 仓库或现有图示；未生成 PDF 或 LaTeX 源码。
- 阅读顺序：下文 A–D 为完整方法稿；图示说明是待排版的节点/箭头方案，随后为修改记录和待审核项。

## Proposed Method

### A. Independent Supervision and Diagnostic Prediction

The proposed diagnosis consists of a training procedure and a prediction procedure. Figure 1 will distinguish the annotation path from the state-based prediction path through Steps 1–4; Step 5 will connect the diagnostic score to recovery.

**Step 1: Establish independent targets.** Evidence reviewers will assess \(q,C\) and reference support without seeing the generated answer \(\hat y\) or internal states \(H\). Correctness will be assessed separately. Attempts with confirmed \(A=0\), resolved sufficiency, and no rubric exclusion will receive EI or EU labels as defined in Preliminaries. Correctness determines eligibility; evidence sufficiency supplies the target \(z\).

**Step 2: Fit and select the diagnostic readout.** For each eligible training attempt, the fixed extraction convention will produce a feature vector \(x_i\) from its internal states. A separate logistic readout will be fitted for each candidate feature family and layer using \((x_i,z_i)\), with EI encoded as one. Any feature scaling will be fitted on training data only. Training will minimise mean binary cross-entropy with an \(L_2\) penalty.

Probe-validation will select layer and regularisation under a common macro-F1 comparison budget. The post-generation configuration supplying the recovery score will also be designated using probe-validation, with pre-answer models retained as matched comparators. The rules for choosing between post-generation feature families, resolving ties, and fixing or tuning the classification threshold \(\kappa\) will be specified before formal sample generation. These rules will not use test outcomes. The selected feature definition, transformation, readout, and classification threshold will then be frozen.

**Step 3: Compute a diagnostic score.** For a held-out eligible attempt, the method will extract \(x_i\) using the frozen configuration and apply the training-fitted transformation \(g\). The frozen readout will return

\[
p_i=\sigma\!\left(w^\top g(x_i)+b\right),
\]

where \(g\) is the identity if no scaling is used. This computation receives state features, not the reference answer, evidence label, or construction metadata. It produces a predicted evidence-insufficiency score; it does not directly identify a missing passage or explain the cause of the error.

**Step 4: Report the diagnostic prediction.** The predicted label will be

\[
\hat z_i=
\begin{cases}
\mathrm{EI}, & p_i\geq\kappa,\\
\mathrm{EU}, & p_i<\kappa.
\end{cases}
\]

The independent label \(z_i\) will be used to evaluate \(\hat z_i\), not to calculate it. This study conditions diagnosis on attempts already assessed as incorrect; it does not introduce a complete deployment-time error detector. The same score \(p_i\) will separately feed the recovery policy in Step 5.

### B. Evidence Construction and Eligibility
HotpotQA provides multi-hop questions and supporting-fact annotations [8]. These annotations guide candidate construction, but do not establish that a selected fact is necessary. The proposed unit is a source-faithful passage, including its true title, rather than a generated replacement sentence inserted under another document's identity. Let $B$ denote unchanged background passages and $\oplus_j$ insertion at slot $j$:
\[
C^+=B\oplus_j p^*,\qquad C^-=B\oplus_j d.
\]
Passage $p^*$ contains a necessary link; $d$ is related to the question or its entities but does not restore that link or another complete support chain. Both contexts retain the same passage count and slot order. Whole-passage replacement may change several facts, so the contrast is controlled support availability rather than an isolated single-fact causal intervention.

The construction follows five steps:
1. **Establish the broken chain.** Review $C^+$, record its supporting spans and entity relations, and identify $p^*$ such that $B$ lacks a necessary link. Reject questions answerable through another chain already in $B$.
2. **Retrieve candidate replacements.** Search a versioned pool from the same corpus, preserving passage IDs, titles, and original text. Exclude duplicate/background passages. BM25 supplies a reproducible lexical reference; dense retrieval or reranking can supply semantic candidates. Select the mining configuration on disjoint construction-calibration questions by valid-candidate yield, relevance, matching quality, and review cost, then hold it fixed. Do not select candidates using the target model's errors or probe scores.
3. **Screen possible support.** Search for the missing relation, bridge-entity aliases, paraphrases, and reference-answer mentions. Inspect suspicious candidates instead of equating answer absence with insufficiency. Cross-encoder or NLI scores can prioritise review, but cannot establish the final label.
4. **Review the complete replacement context.** Inspect $B\oplus_j d$, including titles and cross-passage links. Accept only when it remains coherent, contains no introduced conflict, and lacks a complete answer-supporting chain. Record the missing link and the rejected alternatives; unresolved cases receive $S=\bot$.
5. **Match and audit surfaces.** Compare tokenizer-measured passage/context length, question overlap, entity coverage, passage and unique-document counts, position, and source style. Choose source passages satisfying the declared tolerances; reject unmatched pairs rather than pad or fabricate text. Preserve measurements and rejection reasons for the artifact analysis.


This adapts retrieval-based negative mining [9] and distracting-passage screening [10] to a set-level evidence constraint. MuSiQue motivates checking whether the required reasoning chain remains connected [11]. SURE-RAG's hard-insufficient condition and shortcut audits provide a closer construction precedent [6]. Retrieval rank defines candidate hardness; semantic review defines insufficiency. Neither implies that a passage will distract this generator.

After evidence review, the generator answers each context independently. Correctness assessment then determines which attempts enter the EI/EU definition in Preliminaries. A $C^-$ answer can be correct through prior knowledge or guessing; a $C^+$ answer can also be correct. Neither belongs to the failure-only task. A question need not yield two eligible failures, and both-retained pairs are reported separately. The construction does not force failures to obtain balanced classes.

### C. Worked Example: From Evidence Labels to Diagnostic Predictions

Consider the fictional question “In which city was the author of Book A born?” Both contexts contain the shared statement “Mira was born in Luma.” Their replacement-slot statements differ:

| Context | Replacement-slot statement | Independent assessment, assuming the answer is “Nero” |
|---|---|---|
| \(C^+\) | Book A was written by Mira. | \(S=1,\ A=0\): EU |
| \(C^-\) | Book A was discussed at a festival attended by Mira. | \(S=0,\ A=0\): EI |

Only the first context establishes the authorship relation needed to connect Book A to Luma. In the second, the answer city is present, but festival attendance does not establish authorship. If another passage supplied that relation, the second context would fail the insufficiency check.

These are schematic statements and hypothetical answers, not mined passages or measured model outputs. To illustrate Steps 3–5, suppose \(\kappa=0.5\) and the recovery threshold \(\tau=0.6\). These thresholds and the following scores are illustrative only.

| Attempt | Gold label \(z_i\) | Hypothetical readout score \(p_i\) | Prediction \(\hat z_i\) | Selected recovery |
|---|---|---:|---|---|
| \(C^+\), answer “Nero” | EU | 0.2 | EU | Original-context verification and revision |
| \(C^-\), answer “Nero” | EI | 0.8 | EI | Supplementary retrieval followed by verification and revision |

For each row, the score would be obtained by extracting the selected state feature, applying the training-fitted transformation, and evaluating the frozen readout. The gold label does not determine the score. As an alternative hypothetical outcome, if the \(C^-\) attempt received \(p_i=0.3\), it would be misclassified as EU and routed to original-context verification despite its EI label.

Classification and action thresholds have different roles. For example, \(p_i=0.55\) under these illustrative thresholds would produce an EI prediction but select original-context verification. Recovery therefore depends directly on the score and policy threshold, not solely on the predicted class.

Neither selection establishes recovery success. Both actions will be evaluated independently from the same original failure, and their outcomes will be used to assess the previously selected action.

### D. Diagnosis-Guided Recovery

**Step 5: Select an action from the diagnostic score.** Action B is *Evidence Verification and Answer Revision* (EVAR): one additional call will receive \(q\), unchanged numbered \(C\), and \(\hat y\). It will check required support, cite passage IDs, and retain or revise the answer using that evidence. Its instruction is:

> Check the proposed answer against the supplied context. Identify the evidence needed and cite supporting or contradicting passage IDs. Keep a supported answer; otherwise revise it only when the context supports an alternative. If no answer is supported, indicate insufficient evidence. Return a brief evidence check and a final answer.

The call will receive no correctness verdict, gold answer, or evidence label. Action A will retrieve supplementary passages and apply the same EVAR instruction to the enlarged context. Each action will start independently from the original attempt, using the same generator, decoding settings, output format, and revision-token cap, including verification text. Additional input and retrieval costs will be measured separately.

Let \(a_R,a_V\) denote Actions A and B. The policy is

\[
\pi_\tau(p_i)=
\begin{cases}
a_R, & p_i\geq\tau,\\
a_V, & p_i<\tau.
\end{cases}
\]

The classification threshold \(\kappa\) determines the reported EI/EU prediction; the policy threshold \(\tau\) determines the recovery action. They serve different objectives and need not coincide. The orientation of the policy will test whether greater predicted insufficiency favours supplementary retrieval.

A separate policy-validation partition will select \(\tau\) by recovered-answer accuracy, with generated tokens breaking ties; both constant policies will remain candidates. The diagnostic configuration will remain frozen during policy selection. On the test set, the policy will choose an action before either recovery outcome is inspected. Both actions will then be evaluated independently, with Figure 2 detailing the paired comparison against fixed policies and an offline oracle.

A direct retry outside this policy will control for an additional model call without EVAR. Greedy repetition with identical inputs may reproduce the same answer, so this comparator must be interpreted in its actual decoding setting.

---

## Figure 1: Detailed diagram specification for review

This is the planned node-and-arrow specification; the existing figure has not been edited.

| Step | Inputs | Operation and outputs | Information boundary |
|---|---|---|---|
| 1. Independent targets | Question, context, reference support; separately, generated answer for correctness | Evidence assessment \(S\), correctness \(A\), eligibility, gold label \(z\) | Evidence assessment excludes the generated answer and states |
| 2. Training and probe-validation | Training features and \(z\); separate probe-validation data | Fit transformation/readout; select and freeze the diagnostic configuration and \(\kappa\) | No test-outcome-based selection |
| 3. Held-out prediction | Eligible attempt's states \(H\) | Selected feature \(x\) → training-fitted transformation → frozen readout → \(p\) | No gold labels, reference answers, or construction metadata enter the readout |
| 4. Diagnostic output | \(p\), frozen \(\kappa\) | Predicted label \(\hat z\); compare with gold \(z\) for evaluation | Gold \(z\) enters the evaluation node only |
| 5. Recovery selection | \(p\), policy-validation-selected \(\tau\) | Select \(a_R\) or \(a_V\); carry selected action to paired evaluation in Figure 2 | Recovery outcomes are not inspected before test action selection |

The generator feeds feature extraction. Training features and training labels feed fitting; the selected fitted parameters transfer to the prediction path. The prediction path splits at \(p\): one branch produces \(\hat z\), and the other selects a recovery action. Both recovery actions start from the original attempt. Pre-answer, mean, and final-position features are alternative configurations, not consecutive stages.

Grey boxes will continue to identify adopted components. The blue dashed boundary will mark their use for independent evidence supervision within verified failures, including the matched pre-answer comparison. A separate recovery branch will connect the diagnostic score to the second proposed contribution. This distinction should remain visible instead of colouring every included operation as novel.

**Proposed caption.** Independent evidence supervision and state-based diagnosis within verified incorrect RAG attempts. Steps 1–2 establish labels and fit the diagnostic model; Steps 3–4 produce and evaluate held-out predictions without using gold labels as prediction inputs. Step 5 uses the diagnostic score to select a recovery action, whose utility is evaluated separately in Figure 2. Grey boxes denote established components; the blue boundary denotes their proposed study-specific use, including matched comparators. Classification threshold \(\kappa\) and policy threshold \(\tau\) have distinct roles.

---

## 修改记录

1. A：将训练与预测分开，增加训练变换、冻结配置、测试前向计算、显式预测标签与评估边界。
2. A：说明恢复分数来自经 probe-validation 指定的生成后配置；pre-answer 保持比较角色。具体特征选择、并列处理和 kappa 规则继续待定。
3. B：保留证据构造五步及相关解释。仅转换标题、列表、数学显示及引用；原式 (1) 的交叉引用替换为可读的 Preliminaries 标签定义指代。
4. C：保留原故事与支持链逻辑，加入纯假想分数、误判反例及 kappa/tau 不同的演示。所有数字均不是实验结果或正式参数设置。
5. D：保留 EVAR 指令原文、两动作独立执行及直接重试比较；补充两个阈值分工、模型冻结和先选择后查看结果。
6. 图 1：只记录五步节点、输入输出、信息边界、箭头及建议图注，未重新绘图。图 2 保留配对结果评价职责。

## 尚待审核的协议选择

- 状态提取位置、跨度、EOS/解释文字与返回状态映射沿用 Preliminaries 中的待定状态。
- 两类生成后特征的最终选择规则、并列处理、kappa 固定或调优规则及其数值均未冻结。
- 示例 kappa=0.5、tau=0.6 及 p=0.2/0.8/0.3/0.55 仅用于解释，不作为默认实验设置。
- 本文保留原稿已有的 probe-validation / policy-validation 分工与拟用指标，不表示正式实验协议已获确认。

## 来源与引文

- [v1.6pro Method 原文](https://github.com/elon9527666-maker/Adaptive-RAG-Research/blob/main/proposal/v1.6pro/proposal_body.tex)
- B 中 [8]、[9]、[10]、[11]、[6] 保留原 PDF 编号，分别对应 HotpotQA、DPR、The Distracting Effect、MuSiQue、SURE-RAG。正式整合时统一重新排版引文。


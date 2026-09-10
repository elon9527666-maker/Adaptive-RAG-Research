# Introduction 审查稿 02

- 版本：INTRODUCTION-2026-09-10-02
- 状态：已按用户确认在第一段末尾增加方法概述句；其余正文保持审查稿 01 原样，不代表全文已确认。
- 范围：仅 Introduction 与 Proposed Contributions；不改动任何 Abstract 版本，不修改仓库，不生成 PDF 或源码。
- 后续修改需另存版本并说明改动，保留本稿。

# Introduction

Retrieval-augmented generation (RAG) combines language models with external evidence, but an incorrect answer alone does not reveal whether the supplied context lacks necessary information or contains sufficient support. Sufficient Context distinguishes evidence sufficiency from answer correctness, providing a basis for examining these conditions separately. Supplementary retrieval may supply missing evidence, whereas verification and answer revision may correct an answer using evidence already available. Neither action is guaranteed to repair a particular failure. This proposal investigates whether independently supervised post-generation state classification can distinguish these evidence conditions within incorrect attempts and inform recovery-action selection.

Existing methods provide relevant foundations. Probing-RAG uses pooled generated reasoning and answer states with correctness-derived supervision to guide retrieval. Knowing Before Answering classifies evidence conditions from pre-answer activations. Skill-RAG combines a hidden-state correctness probe with a prompt-based failure router. Building on these approaches, we propose an evidence-supervised diagnostic method within independently verified incorrect attempts: correctness identifies eligible failures, while independent context-sufficiency labels supervise a classifier over post-generation states. The classifier will output an evidence-insufficiency score for subsequent recovery selection. The proposed distinction concerns the supervision target and its use within failures, rather than a new pooling operation or classifier architecture.

Evidence sufficiency will be reviewed without access to generated answers or internal states, and answer correctness will be assessed separately. Context construction will require checking whether a complete support chain remains, including alternative paths to the answer. We will compare pre-answer and post-answer states from the same eligible attempts under matched classifiers and tuning budgets. Text-based baselines, observable-feature controls, and a correctness-trained probe's continuous scores will test alternative explanations for diagnostic performance. Surface differences will be examined after failure filtering as well as during construction. These comparisons will test whether answer-associated representations provide additional diagnostic value.

The target is whether the context supports answering the question, which differs from assessing support for a candidate answer, as in SURE-RAG. The proposed readout also differs from latent interventions such as Lat-Defuse: it observes internal states without modifying them. Successful classification would demonstrate predictive discrimination under the tested conditions; it would not establish the causal mechanism responsible for the error.

For recovery, the diagnostic score will select between supplementary retrieval followed by evidence verification and answer revision, and the same verification and revision procedure using the original context. Both actions will be executed independently from each initial failure. Comparison with always retrieving and always using the original context will test whether diagnosis improves action selection, without assuming that an evidence label determines the best action.

The study focuses on attempts already assessed as incorrect and addresses two questions:

**RQ1:** Among RAG attempts known to be incorrect, can post-generation internal states distinguish contexts independently labeled as evidence-insufficient from contexts labeled as evidence-sufficient?

**RQ2:** Can this classification improve recovery-action selection when additional retrieval and evidence-grounded reasoning or verification are both evaluated on each failure?

## Proposed Contributions

1. **An independently evidence-supervised method for post-generation failure diagnosis.** The method combines correctness-based eligibility, independent context-sufficiency supervision, and a classifier over answer-associated states. Matched feature comparisons and construction-artifact controls will test its diagnostic value relative to the selected baselines.

2. **A diagnosis-guided recovery policy.** The policy uses the diagnostic score to choose supplementary-retrieval recovery or original-context verification and revision. Paired execution of both actions will test recovered-answer accuracy and cost against fixed policies and an offline oracle.

The two evaluations will assess diagnostic discrimination and recovery utility separately. The study does not assume a post-generation advantage or claim an exhaustive taxonomy or causal explanation of RAG failures.

---

## 修订记录

### 审查稿 02

- 用户确认在第一段末尾增加方法概述句，使开头同时概括研究问题与拟提出的方法。
- 本次仅增加该句，RQ、Contributions 及其余正文均未改动；保留审查稿 01。

### 审查稿 01

- 保留原 RQ1 和 RQ2 的措辞。
- 明确提出的方法流程：错误样本筛选、独立证据监督、生成后状态分类、诊断分数指导补救。
- 成对交代与 Probing-RAG、Knowing Before Answering、Skill-RAG 的承接关系及本研究定位；保留 Sufficient Context、SURE-RAG 和 Lat-Defuse 的边界说明。
- 将数据构造、控制比较、配对补救评估分别对应到标签可信度、诊断增益和动作选择价值。
- 将未开展评估写为计划，避免预设分类成功、生成后优势或因果解释。

## 对应研究来源

- [Sufficient Context](https://arxiv.org/abs/2411.06037)
- [Probing-RAG](https://aclanthology.org/2025.findings-naacl.181/)
- [Knowing Before Answering](https://arxiv.org/html/2608.27661v1)
- [Skill-RAG](https://arxiv.org/html/2604.15771v4)
- [SURE-RAG](https://arxiv.org/abs/2605.03534)
- [Lat-Defuse](https://aclanthology.org/2026.findings-acl.583/)

正文采用论文名称便于审查；正式引文排版留待内容确认后处理。

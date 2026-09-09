# PROJECT_CONTEXT

Updated: 2026-09-09

## 1. 状态与证据约定

- **CONFIRMED**：在指定资料或本次仓库初始化中可直接核实。对于研究设计，表示“提案明确写了该设计”，不表示已实施、已得到结果或已获导师批准。
- **USER-CONFIRMED**：用户于 2026-09-07 明确提供或确认；不冒充原始仓库资料的独立证据。
- **WORKING HYPOTHESIS**：拟检验的解释、预期收益或研究定位，不能当作结论。
- **OPEN QUESTION**：尚未解决、资料冲突或需要确认的信息。
- 本仓库的项目状态以本文件、PROGRESS.md、NEXT_STEPS.md 为 canonical source of truth；重要决策记录于 DECISIONS.md。事实更新须附来源，实验结论须关联代码版本、配置和结果证据。

## 2. 来源及适用范围

- **A（历史来源）**：原始提案目录 `C:\Users\35526\Documents\Codex\2026-09-04\cho\outputs\ieee_adaptive_rag_proposal`。2026-09-06 曾将正文、入口和参考文献复制到本仓库；当前文件已由后续修订替代。
- **C（当前修订稿）**：`proposal/main.tex` 与 `proposal/proposal_body.tex` 当前为 v1.4。v1.2--v1.4 变更见对应 `REVISION_NOTES`；v1.3 的逐项审阅要求见 `docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md`。历史 PDF 与当前 v1.4 PDF 均保留在 `proposal/`。
- **B**：Obsidian 目录 `C:\Users\35526\Documents\Obsidian Vault\paper-reading\proposal`。本次只读，未整体导入。
- **CONFIRMED**：A 包含具体研究提案；B 同时保留早期方向、2026-08-23 阅读与方向记录及未填完的模板。
- 依用户指定，本文以 A 描述当前提案设计，以 B 补充背景与演变；不把 B 的旧候选问题自动并入当前研究范围。
- **OPEN QUESTION**：A 的正式批准状态及研究方向最终确定日期未见明确记录。本次未重新核对论文原文、Zotero 或外部网站；文献观点仅按资料中的表述整理。

## 3. 当前研究目标与 research questions

**USER-CONFIRMED — 范围层次（2026-09-07）**：Umbrella project 为 Adaptive RAG / adaptive external-knowledge access；Current focused study 为 Diagnosing Post-Retrieval Failure from Internal LLM States。当前研究不是泛泛比较 Adaptive-RAG 策略，而是已知错误 RAG attempts 中的 EI/EU 区分及 recovery-action selection。

**CONFIRMED — 当前提案内容**（A：Introduction、Expected Contributions；main.tex）：

当前题目为 **Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States**。研究初次 RAG 回答已经被独立判定为错误后，生成后内部状态能否区分两类独立标注的证据条件，并检验这种分类能否帮助选择恢复动作。

- **RQ1**：Among RAG attempts known to be incorrect, can post-generation internal states distinguish contexts independently labeled as evidence-insufficient from contexts labeled as evidence-sufficient?
- **RQ2**：Can this classification improve recovery-action selection when additional retrieval and evidence-grounded reasoning or verification are both evaluated on each failure?

拟议贡献是明确标签/纳入规则下的受控诊断程序、匹配的生成前/生成后/可观察特征增量预测比较，以及恢复动作效用评估。v1.4 明确采用标准 probe 组件，不把 post-generation timing、pooling 或线性 readout 本身包装成新方法。这些是提案目标，不是已有成果；当前阶段仍为提案与实验协议准备。

**CONFIRMED（文稿状态，2026-09-09）**：v1.4 新增近邻方法与 baseline 对照表、区分外部真值 $z$ 与预测 $p$ 的诊断图，以及贯穿标签、预测和配对恢复评估的虚构案例；压缩 decoding 操作说明，并明确匹配文本对照、单人审核限制、工程 smoke 与状态采集路径边界。六页 PDF 已编译并逐页检查；21 个引用键解析完整。此为文稿 QA，不是研究验证或导师批准。

## 4. Adaptive RAG 背景与方向演变

**CONFIRMED — 资料记录**：

- B 的 Dashboard 记录早期关注 retrieval quality、chunking、embedding/retriever choice 和 ranking。
- 2026-08-19 反馈记录要求超越配置优劣比较，增强 explanatory / mechanistic understanding；该记录不是导师长期偏好的证明。
- 2026-08-23 明确记录从 chunking optimization 转向 adaptive external-knowledge access，候选问题为结合 predictive routing 与 post-retrieval self-reflection，选择最便宜且足够的知识访问策略。
- B 的 Literature Map 将 DPR / Original RAG、现代流水线、RAGChecker、chunking、长上下文与 Adaptive-RAG 组织为文献脉络。其广义候选策略包括直接回答、单次检索、迭代检索、长上下文和其他工具。
- A 将范围收窄为已知失败样本中的 post-generation EI/EU 分类；不把 hidden-state probing、failure-aware routing 或 Search-versus-Think 本身作为新颖性主张。

来源：B/00 Proposal Dashboard.md；B/01 Literature Map - RAG to Adaptive Knowledge Access.md；B/02 Candidate Research Questions.md；A/Introduction。

## 5. Failure、knowledge boundary 与 routing 的边界

**CONFIRMED — 提案操作定义**（A：Preliminaries、Problem Formulation）：

- 输入为问题 q、初次检索上下文 C、生成回答 y，以及内部表征 H。
- A(q,y) 表示独立评价的回答正确性；主分析仅纳入 A=0 的已知错误回答。
- S(q,C) 是独立于模型回答和 H 的证据充分性标注：1 为包含推导参考答案所需的显式支持，0 为必要支持缺失，⊥ 为无法可靠判断。
- **EI**：A=0 且 S=0，即 evidence-insufficient。
- **EU**：A=0 且 S=1，即 evidence-sufficient-but-incorrect；EU 是 evidence-utilization condition 的简称，不证明特定推理机制导致了错误。
- 部分充分、冲突、模糊、共同原因、答案抽取、格式及标注不确定等案例归 OTHER，排除于主要二分类或单独报告。
- 在线错误检测、穷尽所有 RAG 失败类型和因果解释不在初始研究范围。

**CONFIRMED — 提案中的概念区分**（A：Internal States and Knowledge Boundaries）：

参数知识边界 / 自知之明不等同于给定上下文的证据充分性。模型可以缺少参数知识却获得充分证据，也可以拥有相关知识却未正确使用上下文。本项目的直接分类对象是证据条件，不是参数知识边界本身。

**WORKING HYPOTHESIS**：

1. 在控制问题、上下文和答案表面差异后，生成后内部状态仍可能区分 EI 与 EU。
2. 生成后的表征可能提供超出生成前证据充分性信号的增量信息。
3. 分类可能改善恢复动作选择；EI→额外检索、EU→重新推理只是待检验的倾向，不是确定映射。
4. B 中“路由策略依赖 query × generator × retriever × corpus × tools”等观点是背景假设，尚非当前 pilot 已验证的结论。

## 6. Proposal 已明确写出的研究设计

**CONFIRMED — 拟议设计，尚未实施**（A：Proposed Method、Evaluation Plan）：

- 最小 pilot 使用一个开放权重、instruction-tuned、decoder-only 的 7–8B LLM。
- 比较三类表征：生成前最后一个 context token 的状态、生成 answer tokens 的 mean-pooled states、最后一个生成 token 的状态。
- 每层分别训练 linear probe；小型 MLP 仅作为 sensitivity analysis。
- 必须比较 pre-answer 与 post-answer，检验生成是否增加信息。
- 主要分析在已知错误且证据标签可靠的 EI/EU 子集中进行。
- 每个保留的失败样本都执行两种恢复干预：额外检索，以及受约束、基于证据的重新推理或验证。
- 依据纠正答案是否成功选择 oracle action；两者均成功时选成本更低者。恢复分支用于效用评估。
- 不将表征可分性解释为错误原因的因果证明。

### Hidden-state extraction protocol — OPEN QUESTION

提案已写出 final context-token、generated-answer mean pooling、final generated-token 三类表征，以及逐层 linear probe；以下实现语义尚未明确，不自行选定：

- **OPEN QUESTION**：pre-answer representation 具体对应哪个 token？提案的 final context-token 如何映射到实际 prompt / chat template 中的 token 位置，是否涉及模板末尾或 assistant generation marker？
- **OPEN QUESTION**：generated-answer mean pooling 是否包含 EOS？
- **OPEN QUESTION**：final generated token 指 EOS 前最后一个 answer token，还是 EOS state？
- **OPEN QUESTION**：是否保存所有 Transformer layers？逐层分析的设计不等于已决定全部状态的持久化方式。
- **OPEN QUESTION**：layer numbering convention 如何定义，并如何对应模型输出的 hidden-state 索引？
- **OPEN QUESTION**：embedding layer 是否参与分析？
- **OPEN QUESTION**：padding / variable answer length 如何处理，如何使用 mask、定位有效 token 并定义 pooling 范围？

来源：A/proposal_body.tex，Internal-State Failure Diagnosis；2026-09-07 用户要求显式保留未决协议。本轮未确定任何提取选项。

## 7. 数据集与标注

**CONFIRMED — 提案中的暂定选择**（A：Evaluation Plan）：

- 使用带显式 supporting-fact annotations 的 multi-hop QA benchmark，**HotpotQA 为 provisional 候选**，并非已完成选型、下载或处理。
- 对每题构造 C+：保留标注的必要支持；构造 C−：删除一个必要 supporting fact，用长度匹配的 distractor 替换，保持文档数量和近似上下文长度。
- 证据标签由支持证据协议产生，不依赖模型回答或 probe。
- 同一题的 C+/C− 必须留在同一 split；按原始问题或问题模板分组划分 train / validation / test。
- 使用 answer-entity masking、lexical-overlap matching 和 length-matched replacement 检查表面线索捷径。

**OPEN QUESTION**：数据集版本 / 配置、样本数、拆分比例、标注人员与一致性检查、必要证据判定、替代证据泄漏、足够 EI/EU 错误样本的可获得性尚未确定。

### Methodological limitation — controlled evidence perturbation

**USER-CONFIRMED — 本次明确的研究定位与方法限制（2026-09-07）**：C+ / C− 是 controlled evidence perturbation design。删除 supporting fact 并加入 length-matched distractor 有利于建立受控证据条件，并在 A=0 子集中构造 EI/EU 数据，但可能引入 synthetic shortcuts，不能自动代表自然检索系统中的真实 evidence-insufficient failures。长度匹配和表面线索对照不能单独证明外部有效性。

当前 pilot 是 **controlled mechanistic / diagnostic pilot**，不是对真实 RAG failure distribution 的完整建模。mechanistic 在此表示研究理解的取向，不提升为因果证明；结论仍受表征可分性与受控数据范围限制。

**OPEN QUESTION**：受控扰动引入的捷径有多大，结论能否迁移到自然检索失败，尚无实验结果支持；本轮不扩展新的实验方向。

## 8. Baselines 与对照

**CONFIRMED — 提案明确列出的比较项**（A：Internal-State Failure Diagnosis、Evaluation Plan）：

- Observable baselines：answer confidence、prompted sufficiency judgments、context-only classification、answer-entity presence、lexical overlap。
- Negative control / ablation：shuffled labels、layer-wise comparisons、pre-answer vs post-answer；小型 MLP 为敏感性分析。
- Recovery 对照：固定额外检索、固定重新推理/验证，以及逐样本 oracle action selector。

Adaptive-RAG、SeaKR、CtrlA、Probing-RAG、Skill-RAG 等是相关工作，不能据引用就视为已承诺复现的实验 baseline。

**OPEN QUESTION**：confidence 和 context-only baseline 的具体定义、prompt、训练参数、retriever、corpus、Top-k、两种恢复动作的预算及可比性未明确。

## 9. Evaluation metrics

**CONFIRMED — 计划指标，并无已测数值**（A：Evaluation Plan）：

- RQ1：macro-F1、balanced accuracy、AUROC，附 bootstrap confidence intervals。
- RQ2：action-selection accuracy、final QA accuracy、相对 oracle 的 regret。
- 成本：retrieval count、generated tokens、latency。
- B 的 retrieval recall、context precision / evidence density 等为早期讨论维度，未在 A 中确定为本 pilot 的主指标。

**OPEN QUESTION**：答案正确性评分规则（是否使用 EM / token F1 等）、regret 公式、成本归一化、两种动作都失败或成本相同时如何定义 oracle、bootstrap 单位及置信水平尚未明确。

### Answer correctness A(q,y) — OPEN QUESTION / 样本生成前置条件

当前尚未决定使用或组合以下判定方式，也未冻结相应规则：

- **OPEN QUESTION**：Exact Match 是否用于判定正确性？
- **OPEN QUESTION**：token-level F1 是否用于判定，若使用，阈值是什么？
- **OPEN QUESTION**：normalized answer matching 的规范化规则是什么？
- **OPEN QUESTION**：是否采用 LLM / human judge，如何定义判定标准与分歧处理？
- **OPEN QUESTION**：multi-hop answer aliases 如何接受、规范化与核验？

**USER-CONFIRMED — 执行约束（2026-09-07）**：A=0 的判定规则会直接决定进入 EI / EU 主分析的数据，因此必须在生成正式实验样本前冻结。提案仅定义独立正确性指示量，不能据此自行选择 EM、F1 或 judge。

## 10. 已阅读的重要论文与当前引用

**CONFIRMED — 阅读状态记录，不等同于原文证据全部核验**（B/03 Reading Status.md，标注日期 2026-08-23）：

首轮完成：DPR；Original RAG；Searching for Best Practices in RAG（另记 presentation complete）；RAGChecker；Is Semantic Chunking Worth the Computational Cost?；Document Segmentation Matters for RAG；Late Chunking；Stronger Baselines for RAG with Long-Context LMs；Retrieval-Augmented Generation or Long-Context LLMs?；Adaptive-RAG。

SELF-RAG 标为 Previously studied；GraphRAG 为 Background only / not deeply read；FLARE 为 Background / not yet systematically read。

**CONFIRMED — 当前提案引用关系**：

A 的 bibliography 有 21 个条目，正文引用覆盖这 21 个条目。与当前问题最接近的引用包括 Sufficient Context、Probing-RAG、SeaKR、CtrlA、Skill-RAG、Knowing Before Answering、Interpretable Uncertainty、TIRESRAG-R1、D2R-RAG，以及 knowledge boundary survey 和 Ni et al. 的 internal-states 工作；另有 RAGChecker、S2G-RAG、Search-R1、R-Search、Search Wisely、HotpotQA 等。完整键与元数据保留在 proposal/references.bib。

**OPEN QUESTION**：上述新增引用的逐篇阅读深度没有独立阅读记录。A/README 称包含最新核对的 Skill-RAG，但本次未复核原文，不据此升级全部文献为“已读 / 已验证”。DPR source note 明确标为 needs-verification，缺 citekey 与原文 locator。

## 11. 项目约束与未解决事项

**CONFIRMED — B 中记录的项目背景**（B/00 Proposal Dashboard.md）：

University of Auckland 三个月本科研究项目，导师记录为 Dr. Miao Qiao；预期产出约 3,000–4,000 words report 和 5–8 min presentation。记录强调第一次正式研究、主要使用个人 laptop、优先规模适中且可复现的实验、不训练大型模型。

### 时间与交付要求

- **USER-CONFIRMED（2026-09-07）**：Final Presentation: **2026-09-22**。当前检查的原始材料中未找到该日期的独立记录；来源为用户本次明确确认。
- **USER-CONFIRMED（2026-09-07），并有 B/Dashboard 记录支持**：Short paper: **approximately 3,000–4,000 words**。
- **OPEN QUESTION**：Short paper 的提交日期尚未提供；不得把 presentation 日期直接用作 paper 截止日期。

### Resource constraints — implementation blocker

以下均为 **OPEN QUESTION**，尚未确认：exact 7–8B model、GPU source、available VRAM、inference precision、batch size、number of examples、hidden-state storage strategy。

**USER-CONFIRMED — 执行约束（2026-09-07）**：在上述内容确定前，不开始大规模实验实现。7–8B 模型范围并不代表具体 checkpoint、精度、设备或状态存储方案已选定。

**OPEN QUESTION — 需确认仍有效**：

1. 历史三个月周期和 laptop 为主的资源背景是否仍有效，可用 GPU / RAM / 云预算是什么？7–8B 内部状态采集是否可行？Presentation 日期和 short paper 篇幅按上方用户确认记录；paper 截止日期仍未定。
2. A 中更窄的 RQ 是否已获确认？相对 Skill-RAG / Knowing Before Answering 等最近工作的区别是否经原文核实？
3. B 的旧 Dashboard / Survey Matrix 与 Reading Status 不同步：旧矩阵仍有 In progress / To read，而 2026-08-23 阅读表记录首轮完成；当前以带日期阅读表报告“记录状态”，不消除冲突。
4. B 的 Scope、Gap、Positioning 和 Overleaf 仍有模板占位；不能宣称完整 literature review、研究缺口或正式提案审批已完成。
5. A 的数学定义要求已确认错误，框架图却写 incorrect / unreliable；执行协议需统一，本文按 A=0 的正式定义描述范围。
6. A 的框架图画出 EI→retrieval、EU→reason 分支，但正文要求每个失败都运行两种干预；实施时应以交叉评估文字设计为准，避免把箭头当作真实规律。
7. 是否存在两个资料源之外的实验实现或运行记录？本次没有验证到。

**CONFIRMED — 当前实施状态**：

No implementation/experimental result has been verified yet.

2026-09-06 已建立文档、复制提案并初始化本地 Git；2026-09-07 已清理实验前状态文档。尚未验证到实验实现或运行结果。

## 12. Current infrastructure status

- **CONFIRMED（2026-09-07，本地 Git）**：Local Git repository 已建立，当前分支为 main，origin 为 https://github.com/elon9527666-maker/Adaptive-RAG-Research.git。
- **CONFIRMED（本地 Git）**：基线提交为 7efe5f6（Initialize research context and proposal baseline），本地 main 与 origin/main 指向同一提交。
- **USER-CONFIRMED（2026-09-07）**：GitHub private repository 为 elon9527666-maker/Adaptive-RAG-Research，default branch 为 main，初始基线已 push。
- **USER-CONFIRMED（2026-09-07）**：ChatGPT 已验证可从 GitHub 读取 PROJECT_CONTEXT.md 和 NEXT_STEPS.md。
- 本轮依据本地 git status、git branch -avv、git remote -v、git log，以及用户确认核实；未联网重验远端可见性、默认分支或 ChatGPT 读取能力。
- 项目状态维护遵循根目录 AGENTS.md：重要任务前阅读四份状态文档，有实质变化时按证据更新；不得把会话记忆作为唯一依据，不自行 push。

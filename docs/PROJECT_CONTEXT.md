# PROJECT_CONTEXT

Updated: 2026-09-24

## 1. 状态与证据约定

- **CONFIRMED**：在指定资料或本次仓库初始化中可直接核实。对于研究设计，表示“提案明确写了该设计”，不表示已实施、已得到结果或已获导师批准。
- **USER-CONFIRMED**：用户在所标注日期明确提供或确认；不冒充原始仓库资料的独立证据。
- **WORKING HYPOTHESIS**：拟检验的解释、预期收益或研究定位，不能当作结论。
- **OPEN QUESTION**：尚未解决、资料冲突或需要确认的信息。
- 本仓库的项目状态以本文件、PROGRESS.md、NEXT_STEPS.md 为 canonical source of truth；重要决策记录于 DECISIONS.md。事实更新须附来源，实验结论须关联代码版本、配置和结果证据。

## 2. 来源及适用范围

- **A**：原始提案目录 `C:\Users\35526\Documents\Codex\2026-09-04\cho\outputs\ieee_adaptive_rag_proposal`。2026-09-06 正文、入口和参考文献曾原样复制为本仓库 `proposal/proposal_body.tex`、`proposal/main.tex`、`proposal/references.bib`，并保留 README 和 IEEEtran.cls。
- **C（当前修订稿）**：2026-09-10 的 `proposal/v2/v2.tex` 与 `proposal_body.tex`，对应用户提供的 8 页 `manuscript_v2.pdf`。v2 基于 v1.6pro，整合 Abstract、Introduction / Contributions、Preliminaries、Proposed Method 逐模块审查；保留原题目、RQ1/RQ2、证据构造和 Related Work 至 Conclusion。来源、保留范围与审查快照见同目录 REVISION_NOTES_v2.md、review_snapshots/；归档与 PDF 已知排版问题见 REPOSITORY_RELEASE.md。v1.6pro-r1 为单独保留的历史修订，v2 不表示合并其全部改动。文献来源审计与未决实施项仍参考 v1.6pro/；历史源稿/PDF 均保留。GitHub 根目录为 e18f859 的 v1.4，原本地旧根目录未提交内容继续保留。
- **B**：Obsidian 目录 `C:\Users\35526\Documents\Obsidian Vault\paper-reading\proposal`。本次只读，未整体导入。
- **CONFIRMED**：A 包含具体研究提案；B 同时保留早期方向、2026-08-23 阅读与方向记录及未填完的模板。
- 依用户指定，本文以 C 描述当前修订稿，以 A 保留设计来源、B 补充背景与演变；不把 B 的旧候选问题自动并入当前研究范围。
- **OPEN QUESTION**：A 的正式批准状态及研究方向最终确定日期未见明确记录。前次 review 已核对 Probing-RAG Algorithm 1、Knowing Before Answering §2.4、Skill-RAG §§3.1–3.2；不等于完整 novelty search 或所有参考文献核验。来源链接见修订说明。

## 3. 当前研究目标与 research questions

**USER-CONFIRMED — 范围层次（2026-09-07）**：Umbrella project 为 Adaptive RAG / adaptive external-knowledge access；Current focused study 为 Diagnosing Post-Retrieval Failure from Internal LLM States。当前研究不是泛泛比较 Adaptive-RAG 策略，而是已知错误 RAG attempts 中的 EI/EU 区分及 recovery-action selection。

**CONFIRMED — 当前提案内容**（A：Introduction、Expected Contributions；main.tex）：

当前修订稿题目为 **Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States**；此前题目为 Diagnosing Post-Retrieval Failure from Internal LLM States。标题变化不改变下面的 RQ1/RQ2。研究初次 RAG 回答已经被独立判定为错误后，生成后内部状态能否区分两类独立标注的证据条件，并检验这种分类能否帮助选择恢复动作。

- **RQ1**：Among RAG attempts known to be incorrect, can post-generation internal states distinguish contexts independently labeled as evidence-insufficient from contexts labeled as evidence-sufficient?
- **RQ2**：Can this classification improve recovery-action selection when additional retrieval and evidence-grounded reasoning or verification are both evaluated on each failure?

当前 v2 拟议贡献收拢为两项：独立证据标签监督的生成后诊断方法，以及 EI 分数驱动的恢复选择策略。匹配 pre/post、correctness-trained probe、可观测/文本基线与 artifact controls 支持第一项检验；同一失败的双动作与固定策略/oracle 支持第二项检验。它们是拟议对象与评价设计，不是新算子或已有实验成果。当前阶段为 v2 源稿与用户 PDF 归档，图 1 标签重叠及末页留白待后续修订。**USER-CONFIRMED（2026-09-24）**：presentation 已完成，用户希望继续研究工程并更新 GitHub；先对齐文稿与执行协议。正式样本生成与实验结论仍须等待必要规则冻结。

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

以下 A/v1.2/v1.3 条目保留设计演变；当前文稿细化以本节 v1.6pro 更新和第 7 节为准，执行批准仍单独记录。

**CONFIRMED — 拟议设计，尚未实施**（A：Proposed Method、Evaluation Plan）：

- 最小 pilot 使用一个开放权重、instruction-tuned、decoder-only 的 7–8B LLM。
- 比较三类表征：生成前最后一个 context token 的状态、生成 answer tokens 的 mean-pooled states、最后一个生成 token 的状态。
- 每层分别训练 linear probe；小型 MLP 仅作为 sensitivity analysis。
- 必须比较 pre-answer 与 post-answer，检验生成是否增加信息。
- 主要分析在已知错误且证据标签可靠的 EI/EU 子集中进行。
- 每个保留的失败样本都执行两种恢复干预：额外检索，以及受约束、基于证据的重新推理或验证。
- 依据纠正答案是否成功选择 oracle action；两者均成功时选成本更低者。恢复分支用于效用评估。
- 不将表征可分性解释为错误原因的因果证明。

### v1.2 method specification — draft, not protocol freeze

**CONFIRMED（历史 v1.2 文档状态）**：该版增加离线证据构造→固定模型生成→独立 A/S 过滤→逐层提取与 probe→验证选择→测试的流程图，区分既有生成器、离线评价工具与待研究诊断流程；新增明确标为 fictional 的 EI/EU 示例。

**WORKING HYPOTHESIS / PROPOSED SPECIFICATION（2026-09-08，尚未冻结）**：采用 binary logistic readout、训练集拟合预处理、validation macro-F1 选层和 regularisation；分类阈值暂拟 0.5，MLP 仅作敏感性分析。recovery-policy validation 按题与 probe-selection validation 分开。

候选 recovery policy 按 EI 分数阈值选择 retrieval 或 original-context verification，在 policy-validation 上最大化恢复正确率，平局按 generated tokens；包含两种常量策略。test 上每个失败都运行两种动作供离线评估，policy 不读取 test outcomes。拟议 oracle 按正确性、再按 recovery tokens 排序，两者都平局则两种动作均可；accuracy regret 定义为 oracle 成功减去选中动作成功。both-failed 案例单独报告。tokens 仅是代价代理，不声称完整计算成本。

上述是可评审的草案细化，不表示导师批准或运行过；冻结前仍需核对可行性、分区样本数与参数。没有以本文自动解决下列提取协议问题。

### v1.6pro manuscript design — proposed, not protocol freeze

**CONFIRMED（文稿状态）**：R1–R5 已写入本版源稿。Preliminaries 介绍已有 pooling/readout，Figure 1 蓝虚线表示本研究组合用途，Figure 2 分别检验 RQ1 预测与 RQ2 恢复价值。加入正确性训练分数对照和文本对照，未复现或运行对应实验。

**PROPOSED / OPEN QUESTION**：采用来源保真的 passage-level 替换 `C+=B⊕p*`、`C−=B⊕d`。p* 包含必要关系，d 为同源相关但不支持的候选；审核 B+d 的完整关系链、标题、别名和替代路径。该设计不声称单事实因果隔离。BM25 是词汇检索参考，dense/reranking 为候选；具体方法在独立构造校准集上依据有效候选率、匹配质量、相关性和审核成本选择，不依赖目标模型答错或 probe 结果。粒度、语料、数值和审核方式尚未批准。

**WORKING HYPOTHESIS**：生成后状态在 A=0 中比匹配 pre-answer / correctness-derived / 文本信号提供更有用的证据条件信息，并可能改善恢复。SURE-RAG、Lat-Defuse、The Distracting Effect、MuSiQue 等已有交叉工作已加入来源比较；不能据此宣称完整 novelty search、首创 sufficiency/probing 或已证实因果机制。来源：proposal/v1.6pro/SOURCE_AUDIT_v1.6pro.md。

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

**CONFIRMED（2026-09-09，工程诊断；不冻结协议）**：现有 NF4 smoke 配置下，cached generation states 与 full-sequence / identical-prefix `use_cache=false` states 高度相似但并非逐值等价。512-token 虚构 prompt 的同 prefix 对照中，prompt prefill 的 29 个返回索引逐值相等；生成 token 的 embedding 相等，但 Transformer states 的最坏绝对差为 0.25、最坏相对 L2 约 0.002403。生成 step 与 token 存在一位时序关系：step 0 是 prompt prefill；step i>0 包含 generated token i−1；最终新生成 EOS 没有自己的 cached state。证据与完整限制见 `docs/MODEL_FEASIBILITY.md`、`docs/model_checks/2026-09-09-cache-alignment.json` 和 `...cache-prefix-alignment.json`。

**OPEN QUESTION**：正式研究采用 cached-generation states 还是统一的 full-forward states、是否需要 EOS state、如何验证提取路径差异不会改变 probe 结论，尚未决定。训练/validation/test 不得静默混用两条路径。

## 7. 数据集与标注

**CONFIRMED — 提案中的暂定选择**（A：Evaluation Plan）：

- 使用带显式 supporting-fact annotations 的 multi-hop QA benchmark，**HotpotQA 为 provisional 候选**，并非已完成选型、下载或处理。
- 历史 A/v1.5：C+ 保留支持，C− 删除必要 supporting fact 并做长度匹配替换。当前 v1.6pro 提出整段来源保真替换并明确其多事实变化限制；该粒度尚待审核，不把旧版的单 fact 说法当作已实现干预。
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
- v1.5 将 Probing-RAG 的生成后 pooling 作为 answer-mean 特征家族的来源，不再另列重复的 Probing-RAG-style feature baseline。核心比较在同一 EI/EU 子集、生成过程和 readout 家族下比较 pre-answer / answer-mean / final-position；不承诺完整 controller 复现。v1.6pro 进一步明确 correctness-trained 分数与独立 S-trained 分数的对照，并加入 q,C / q,C,answer 文本比较；具体执行定义待审核。若使用 gold-answer entity 特征，仅作为离线 shortcut control，不作为 deployable policy 输入。

Adaptive-RAG、SeaKR、CtrlA、Probing-RAG、Skill-RAG 等是相关工作，不能据引用就视为已承诺复现的实验 baseline。

**OPEN QUESTION**：confidence 和 context-only baseline 的具体定义、prompt、训练参数、retriever、corpus、Top-k、两种恢复动作的预算及可比性未明确。

## 9. Evaluation metrics

**CONFIRMED — 计划指标，并无已测数值**（A：Evaluation Plan）：

- RQ1：macro-F1、balanced accuracy、AUROC，附 bootstrap confidence intervals。
- RQ2：action-selection accuracy、final QA accuracy、相对 oracle 的 regret。
- 成本：retrieval count、generated tokens、latency。
- B 的 retrieval recall、context precision / evidence density 等为早期讨论维度，未在 A 中确定为本 pilot 的主指标。

**OPEN QUESTION / 草案状态**：答案正确性规则仍未决定。v1.2 提出 accuracy regret、token tie-break、set-valued oracle 和 95% question-group bootstrap 的候选定义，但尚未冻结；bootstrap 次数、完整成本度量及执行参数仍需确认。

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

**CONFIRMED — 原始 A 的引用关系（历史）**：

A 的 bibliography 有 21 个条目，其原正文引用覆盖这 21 个条目。v1.6pro 的当前 13 项引用及新增来源见 proposal/v1.6pro/SOURCE_AUDIT_v1.6pro.md；旧引用列表不等于当前稿引用列表。与当前问题最接近的引用包括 Sufficient Context、Probing-RAG、SeaKR、CtrlA、Skill-RAG、Knowing Before Answering、Interpretable Uncertainty、TIRESRAG-R1、D2R-RAG，以及 knowledge boundary survey 和 Ni et al. 的 internal-states 工作；另有 RAGChecker、S2G-RAG、Search-R1、R-Search、Search Wisely、HotpotQA 等。完整键与元数据保留在 proposal/references.bib。

**OPEN QUESTION**：上述新增引用的逐篇阅读深度没有独立阅读记录。A/README 称包含最新核对的 Skill-RAG，但本次未复核原文，不据此升级全部文献为“已读 / 已验证”。DPR source note 明确标为 needs-verification，缺 citekey 与原文 locator。

## 11. 项目约束与未解决事项

**CONFIRMED — B 中记录的项目背景**（B/00 Proposal Dashboard.md）：

University of Auckland 三个月本科研究项目，导师记录为 Dr. Miao Qiao；预期产出约 3,000–4,000 words report 和 5–8 min presentation。记录强调第一次正式研究、主要使用个人 laptop、优先规模适中且可复现的实验、不训练大型模型。

### 时间与交付要求

- **USER-CONFIRMED（2026-09-07）**：Final Presentation: **2026-09-22**。当前检查的原始材料中未找到该日期的独立记录；来源为用户本次明确确认。
- **USER-CONFIRMED（2026-09-07），并有 B/Dashboard 记录支持**：Short paper: **approximately 3,000–4,000 words**。
- **OPEN QUESTION**：Short paper 的提交日期尚未提供；不得把 presentation 日期直接用作 paper 截止日期。

### Resource constraints — implementation blocker

**USER-CONFIRMED（2026-09-09）**：当前只有用户本人可参与人工答案与证据审核，没有第二位独立审核者。单人复查不等于独立双审，不能报告 inter-rater agreement；候选流程及限制见 `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md` 附录 A。具体审核规模、间隔、争议处理与审计比例仍为 OPEN QUESTION。

**USER-CONFIRMED（2026-09-09）**：接下来几天用户每天可投入约 30–60 分钟人工审核。这是可用时间说明，不是已测单题耗时或总完成时间。当前具体候选流程见同一草案附录 B。

**USER-CONFIRMED（2026-09-08）**：当前只能使用个人电脑。CPU 为 Intel Core i7-13650HX，RAM 为 32.0 GB（用户报告可用 31.6 GB），系统为 64 位 x64；独立显卡为 NVIDIA GeForce RTX 4060 Laptop GPU（8 GB），另有 Intel UHD Graphics（用户报告 128 MB）。CPU、RAM 和系统信息未作独立设备核验。

**CONFIRMED（2026-09-08，本机只读检查）**：`nvidia-smi --query-gpu=name,memory.total,memory.free,driver_version --format=csv` 返回 RTX 4060 Laptop GPU、总显存 8188 MiB、驱动 592.00；当次空闲显存 7956 MiB 仅为瞬时读数，不作为实验可用显存保证。此检查不证明 PyTorch/CUDA/量化环境兼容或模型可运行。

**CONFIRMED（2026-09-08，环境验证）**：已建立项目独立 Python 3.12.14 环境，锁定 PyTorch 2.14.0+cu130、Transformers 5.16.1、Accelerate 1.14.0、bitsandbytes 0.50.2 等依赖。CUDA 设备识别、FP16 矩阵计算和小型 NF4 算子通过；具体版本与复现方法见 `docs/ENVIRONMENT.md`，脚本见 `scripts/check_environment.py`，结果见 `docs/environment_checks/2026-09-08.json`。

**CONFIRMED（2026-09-09，工程 smoke）**：工程候选 Qwen2.5-7B-Instruct 固定 revision 已在本机以 NF4 double quantization、FP16 compute、SDPA、batch 1、GPU 0 完成加载、512/1024/2048-token 短答案生成、full-forward hidden-state 形状/数值核对及 safetensors 保存读取。全部参数位于 `cuda:0`；最大 PyTorch reserved peak 约 6.02 GiB。证据与限制见 `docs/MODEL_FEASIBILITY.md` 和 `docs/model_checks/2026-09-09-smoke.json`。

**OPEN QUESTION**：最终研究 checkpoint、是否采用该 NF4 数值配置、正式 compute dtype / inference precision、batch size、number of examples、上下文与输出长度、hidden-state storage strategy 仍未冻结。工程 smoke 不验证更长答案/上下文、batch>1、正式吞吐、量化对研究结论的影响，或 full-forward 与 cached-generation states 的等价性。若采用量化，研究结论须明确对应所用量化模型及数值配置，不能默认等同于未量化模型。

**USER-CONFIRMED — 执行约束（2026-09-07）**：在上述内容确定前，不开始大规模实验实现。7–8B 模型范围并不代表具体 checkpoint、精度、设备或状态存储方案已选定。

**OPEN QUESTION — 需确认仍有效**：

1. 当前仅用个人电脑及其硬件已于 2026-09-08 确认，见上方资源记录；历史三个月周期是否仍适用尚待确认。指定 NF4 smoke 的峰值显存、耗时和小型向量存储已测，但正式样本规模、长答案/上下文、吞吐与总存储需求尚未验证。Presentation 日期和 short paper 篇幅按上方用户确认记录；paper 截止日期仍未定。
2. A 中更窄的 RQ 是否已获确认？相对 Skill-RAG / Knowing Before Answering 等最近工作的区别是否经原文核实？
3. B 的旧 Dashboard / Survey Matrix 与 Reading Status 不同步：旧矩阵仍有 In progress / To read，而 2026-08-23 阅读表记录首轮完成；当前以带日期阅读表报告“记录状态”，不消除冲突。
4. B 的 Scope、Gap、Positioning 和 Overleaf 仍有模板占位；不能宣称完整 literature review、研究缺口或正式提案审批已完成。
5. 历史 A 图示的 incorrect / unreliable 歧义已在 C 中统一为 A=0；具体 A 的评分规则仍待冻结。
6. 历史 A 的固定标签→动作图示已在 C 中移除；C 明确验证选择 policy 与每个失败交叉执行两种干预，候选阈值策略尚未冻结。
7. 是否存在两个资料源之外的实验实现或运行记录？本次没有验证到。

**CONFIRMED — 当前实施状态**：

No formal EI/EU research pipeline or experimental result has been verified yet.

此处指研究管线与研究结果。基础设施已有独立环境、锁定依赖及通过检查的环境脚本。2026-09-09 已下载并校验工程候选 Qwen/Qwen2.5-7B-Instruct，revision 为 a09a35458c702b33eeacc393d103063234e8bc28（证据：`docs/model_checks/2026-09-09-download.json`），并完成指定 NF4 配置的完整模型工程 smoke（证据：`docs/model_checks/2026-09-09-smoke.json`）。最终研究模型与正式协议未冻结；尚未建立研究数据管线、训练 probe 或执行 recovery 实验。

2026-09-06 已建立文档与 Git；2026-09-07 已清理实验前状态；2026-09-08 已按导师反馈形成 v1.2 修订稿。尚未验证到实验实现或运行结果。

## 12. Current infrastructure status

**CONFIRMED（2026-09-10，本次只读 Git 核对）**：原本地 main 的 HEAD 为 bfc9546，既有未提交修改保留；本轮已 fetch 核实 GitHub main 的 v1.4 提交 e18f859，并从该历史准备独立发布提交。发布版本与原工作目录分别核对，不把原本地分支当作已自动同步。以下 2026-09-07 记录是历史快照。

- **CONFIRMED（2026-09-07，本地 Git）**：Local Git repository 已建立，当前分支为 main，origin 为 https://github.com/elon9527666-maker/Adaptive-RAG-Research.git。
- **CONFIRMED（2026-09-07 历史本地 Git）**：基线提交为 7efe5f6（Initialize research context and proposal baseline），本地 main 与 origin/main 指向同一提交。
- **USER-CONFIRMED（2026-09-07）**：GitHub private repository 为 elon9527666-maker/Adaptive-RAG-Research，default branch 为 main，初始基线已 push。
- **USER-CONFIRMED（2026-09-07）**：ChatGPT 已验证可从 GitHub 读取 PROJECT_CONTEXT.md 和 NEXT_STEPS.md。
- 本轮依据本地 git status、git branch -avv、git remote -v、git log，以及用户确认核实；未联网重验远端可见性、默认分支或 ChatGPT 读取能力。
- 项目状态维护遵循根目录 AGENTS.md：重要任务前阅读四份状态文档，有实质变化时按证据更新；不得把会话记忆作为唯一依据，不自行 push。

## v1.3 operational clarification — proposed, not frozen

**USER-CONFIRMED（2026-09-08，对话）**：采用题目 Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States。RQ1/RQ2 不变。

**CONFIRMED（文档状态）**：v1.3 已写入下列候选定义；来源为本轮用户授权修改及此前 Action B / decoding 讨论，详见 proposal/REVISION_NOTES_v1.3.md，不代表导师批准或实验完成。此前“重新推理/验证”的宽泛称呼由此具体化。

**WORKING HYPOTHESIS / PROPOSED SPECIFICATION**：B=一次 EVAR 调用，输入 q、原 C、原答案，核对 passage IDs 后保留/修正答案；不增加证据、工具、gold label 或“你答错了”的反馈。A=补充检索后使用相同核对/修正指令、原答案、解码和生成上限。直接 retry 为额外对照，不加入两动作 oracle。弃答暂拟计恢复失败并单报弃答率，标记/解析/计分未冻结。

**PROPOSED SPECIFICATION**：先在完全独立于正式 splits 的 preflight 题集核查模型推荐设置；适用时比较 greedy 与推荐采样，记录循环、截断、正确性和代价；采样使用预定多个 seeds。不按 EI/EU 可分性选择设置。正式生成前冻结有效配置，不沿用另一条生成轨迹的 A 标签或 hidden states。

**OPEN QUESTION**：模型/thinking mode、preflight 数量与接受标准、评分、seed 数量与值、解码参数、预算、停止与弃答规则、检索组装仍待确定。此前提取协议和本机可行性 blocker 保留。

**CONFIRMED（2026-09-09，synthetic engineering check；不冻结 decoding）**：在 6 条虚构短答案输入上，greedy 2 次与 sampling seeds 11/22/33 共 30 条轨迹全部正常 EOS 结束、无截断/重复，且每题五条 token trajectory 完全相同。极简工程 reference match 只得到每轮 4/6，因为 `Ember laboratory` / `The silver bell.` 与短 reference 形式不同。该结果说明此 synthetic set 不能区分 decoding，也不能替代 A(q,y)/aliases；详见 `docs/MODEL_FEASIBILITY.md` 和 `docs/model_checks/2026-09-09-decoding-behavior.json`。

## Historical v1.5 manuscript presentation — 2026-09-10

**USER-CONFIRMED**：v1.5 采用精简研究论文体例；项目实施状态、待批准参数和交接提示放在外部状态文件，不在正文重复。当时用户要求源稿，不生成 PDF；后续已授权 PDF 检查与继续修改，当前 r1 已重新编译。研究范围、RQ 和实验暂停保持不变。

**CONFIRMED（历史 v1.5 文稿）**：该版新增独立标签/预测诊断图、选择与测试流程图、近邻比较表和贯穿示例；图表表达设计与假设，不表达已测结果。源文件静态检查通过，未编译或进行版面检查。现有协议草案的开放问题继续有效；L2 penalty 等文稿细化属于候选方法说明，不是批准执行。证据：proposal/v1.5/REVISION_NOTES_v1.5.md、OPEN_ITEMS_v1.5.md、VALIDATION_v1.5.json。

## Distractor construction target — 2026-09-10

**USER-CONFIRMED**：controlled C− 目标为 relevant but non-supporting evidence / retrieval-hard distractor；与问题、实体和主题相关，但不得恢复缺失必要关系或形成替代完整支持链，不主动制造错误/冲突事实。

**OPEN QUESTION / PROPOSED**：v1.6pro 已写出同源候选检索、完整上下文审核和表面审计流程，并选择 passage-level 作为可审阅的文稿方案。具体 miner、粒度的执行批准、语料、门槛及复核程序仍未冻结；原有 A/S 要求继续有效。R5 已落实到源稿，见 proposal/v1.6pro/OPEN_ITEMS_v1.6pro.md。该描述不保证任何真实样本 S=0，不表示执行恢复。

## User PDF review and version provenance — 2026-09-10

**USER-CONFIRMED**：本轮用户允许检查后上传 GitHub。

**CONFIRMED**：用户提供 v1.5 / v1.6pro PDF，各 6 页，已逐页查看并与对应源稿核对关键内容。PDF 原样归档；未拿到原构建日志，不声称复现编译。v1.6pro 当时作为研究讨论稿归档，其 Figure 2 训练范围说明和排版问题见 docs/PDF_REVIEW_v1.6pro.md；后续 v1.6pro-r1 已修复这些问题并完成六页编译/视觉复查，见 proposal/v1.6pro-r1/METHOD_REVIEW.md。历史“未有 PDF/未检查版面”适用于源稿创建阶段，不代表当前归档情况。

**CONFIRMED（证据协调）**：GitHub e18f859 已包含 v1.4，当前发布基于其历史继续，保留根目录旧稿。此前本地找不到 v1.4 是范围受限的检查记录，不再作为远端缺失的判断。

**OPEN QUESTION**：用户允许上传不等于已认可所有文稿设计；实验暂停、A/S、替换粒度和模型/解码/提取/恢复参数均保持未冻结。

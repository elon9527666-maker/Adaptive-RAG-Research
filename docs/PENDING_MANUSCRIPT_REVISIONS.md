# Pending manuscript revisions

Recorded: 2026-09-10
Status: R1–R5 implemented in v1.6pro source; awaiting content review. No PDF or experiment execution.

**后续 PDF 复查（2026-09-10）**：用户提供的 v1.6pro 已逐页检查并归档，具体未决图示/排版问题见 PDF_REVIEW_v1.6pro.md；此前 source-only 记录保留为历史。

## 当前状态与历史反馈

2026-09-10 最新 USER-CONFIRMED 指令要求生成 v1.6pro 并继续，取代此前先记录的操作限制。R1–R5 已落实到 proposal/v1.6pro/；逐项对应见 REVISION_NOTES_v1.6pro.md，新增近邻及局限见 SOURCE_AUDIT_v1.6pro.md。旧 v1.5 源码与源码包不改。

以下保留原始反馈及当时的“待实施/建议”措辞，作为来源记录；它们不代表当前仍未修改。源稿已落实不等于用户或导师已最终验收，也不等于实验协议批准。实验继续暂停，不生成 PDF，不 commit/push。

## R1 — Introduction：解释内部 activations/features 的使用差异

**USER-CONFIRMED**：现稿尚未充分回答导师的 “Similar work, so what is its difference in the way of using internal activations/features from your proposed method?”。Introduction 必须直接解释差异，不能只说 evaluation target 不同或让读者自行从 Related Work 表格推断。

**待实施说明**：沿着特征来源/时间、聚合或 readout、监督标签、纳入样本和输出用途展开。依据已有原文核对：Probing-RAG 的 correctness-derived supervision 与本研究 A=0 子集中的独立 S 标签区分；Knowing Before Answering 的 pre-answer 使用与本研究匹配 readout 的 pre/post 比较区分；Skill-RAG 的 hidden-state correctness gate 和 textual router 与本研究直接预测证据条件的用途区分。复用的 pooling/probe 要准确归属，不能包装成新的提取算法；正确性标签本身不提供失败子集内的 EI/EU 监督，不等于既有模型的连续分数绝无区分能力。

验收：Introduction 明确交代共同组件和使用差异；Related Work 展开并保留来源，两处一致。

## R2 — Contributions：提出什么，以及实验计划检验什么

**USER-CONFIRMED**：按导师要求加强 contribution，中心为 proposed 了什么、后续用实验验证什么；当前只包括实验计划。

**助手建议，尚未定稿**：收拢为两项主贡献，每项对应验证：
1. 面向已知错误回答的内部状态诊断方法：输入 answer-associated states，以独立 S 标签学习 EI 分数；通过匹配的 pre-answer / post-answer / observable baselines 和表面线索控制检验预测价值。
2. 诊断分数驱动的 recovery selection：阈值选择额外检索或原上下文 EVAR；同一初始失败分别执行两动作，与固定策略和离线 oracle 比较恢复正确率及成本。

两项结构与具体英文措辞是待整合的编辑建议，并未因用户要求记录而成为新的研究决策。受控比较可以嵌入各贡献的验证计划；不能把尚未开展的评估写成已验证收益，不新增模型结构以人为制造创新。

验收：每项交代提出的对象、关键机制及对应检验；诊断性能和恢复收益分别论证，允许零收益或反向结果。

## R3 — Preliminaries 与 Figure 1：区分已有组件和本研究流程

**USER-CONFIRMED（用户转述导师要求）**：The established pipeline components shall be introduced in preliminaries. Figure 1 的 dashed blue procedure-under-study 标识必须与正文的已有/拟议组件划分一致。

**待实施建议**：先在 Preliminaries 介绍已有 RAG 检索/生成、相关 hidden-state 表征与标准 pooling/readout 原理并保留来源；Method 解释本研究如何组织这些组件完成 A=0 条件下的 EI/EU 监督诊断及恢复评估。具体小节和公式搬移待统一修订时确定。

Figure 1 须与章节和图注一起核对：标准 feature extraction、linear probe 和 BCE 等组件不能仅因属于待研究流程就被暗示为新算法。可区分已有组件样式与包围本研究组合流程的蓝色虚线边界；蓝色具体画法尚未决定。独立标签→训练监督与状态→预测的路径继续保持清楚。

验收：每个已有组件在 Preliminaries 有介绍；Method 具体说清本研究对组件的使用；蓝色虚线含义无歧义，不将流程范围等同于每个算子的原创性。

## R4 — Figure 2 与 Introduction / Contributions 的对应

**USER-CONFIRMED（反馈）**：用户注意到 Figure 2 与 Introduction 中的方法区分相关，要求说明如何处理；仍遵循先记录、不直接生成的指令。

**CONFIRMED（源稿定位）**：当前 v1.5 的 Figure 2（fig:evaluation）是 Training → Probe-validation → Policy-validation → Test → Offline evaluation 流程图；近邻方法比较是 Table 2（tab:related）。本次核对的是 LaTeX 源码，没有编译或查看新版排版。

**助手建议，待统一修订**：Introduction 说明与近邻工作的使用差异；Figure 1 说明本研究的诊断计算；Figure 2 说明实验如何分别检验诊断预测价值与恢复效用；Table 2 提供逐方法对比。不能让 Figure 2 替代 Introduction 的直接论述，也不能把标准 train/validation/test 划分作为创新依据。

- 对应 RQ1：图或紧邻说明显式写出 A=0 的纳入范围、独立 S 标签，以及 pre-answer / answer-mean / final-position 的匹配 readout 比较。可观测基线应有清楚的比较位置；相同问题划分和测试实例保证结果可比较。避免笼统的 x,z 掩盖本研究特定的监督与特征用法。
- 对应 RQ2：由诊断分数进入策略，保留独立 policy-validation 选阈值；测试策略不能读取两动作的结果。两动作从同一初始失败分别运行，用于与固定策略/oracle 离线比较，明确分类准确与恢复收益是两个不同检验。
- 版面上优先考虑现有图内的分组标识或短图注，避免将其扩为第二张复杂架构图。现有五框顺序可能使训练/选择与 RQ1/RQ2 含混，具体布局待后续统一修改，不在此冻结。
- 图内若使用蓝色虚线，应沿用 R3 对“本研究考察范围”的含义；已有训练/验证流程不因着色变成原创算法。

验收：读者能从 Introduction 的每项差异找到对应的特征/监督说明和实验比较；Figure 2 同时展示选择边界与两类检验，不能把测试结果用于选模型或策略。图号/表号以届时修订后的实际顺序为准。

## R5 — Evidence Construction：相关但不提供必要支持的 distractor

**USER-CONFIRMED**：distractor 目标为与 q/entity/topic 相关的真实 non-supporting evidence；不主动制造错误/冲突；不得恢复 missing fact 或 alternative support chain。先分析方法和文献，提供可执行协议及建议文字；沿用暂不改正文/实验暂停。

**CONFIRMED（审阅）**：docs/DISTRACTOR_CONSTRUCTION_REVIEW.md 已完成原文核对与协议设计，分开现稿内容、文献做法和建议。现稿缺候选来源、mining、替换单位和具体接收条件；DPR 的高 rank/no-answer-string 不能自动保证多跳 S=0。MuSiQue/充分性研究提供按完整链审核的相关依据。

**PROPOSED / OPEN QUESTION**：建议固定同源语料+BM25挖掘，表面匹配后审核完整上下文；优先评审 passage-level 一对一替换，但它改变单句最小删除的粒度，尚未批准。K/长度及 overlap 容差、语料范围和审核程序均为待评审默认值。不得按待测模型是否答错或 probe 分数选 distractor。人工通过不等于无误的形式化 S=0 保证。

后续修改位置：Evidence Construction and Eligibility 第一、二段；保留第三段 attempt-level A 过滤。与 Discussion 的合成/粒度限制、Figure 1/2 的构造→审核→生成顺序及引用同步。完整候选英文见独立报告，尚未写入正文；不将其当作新数据集或新实验方向。

### R5 补充 — 先比较更直接的现成构造

CONFIRMED（文献定位）：已补查 SURE-RAG 2026 的 hard-insufficient HotpotQA 条件、ACL 2025 The Distracting Effect 的标准/answer-skewed 检索、MuSiQue 的断链对应项；另定位 Lat-Defuse 2026 与内部状态干预的交叉。细节见 DISTRACTOR_CONSTRUCTION_REVIEW.md 第 9 节。先查构造实现与可复现性再定 retrieval 方法；BM25 只是候选，不把第一版成本理由当作完整选型依据。上述发现需纳入 R1/R2 的近邻与贡献复核，未改变 RQ 或执行范围。

## 联动与证据

后续实施时统一检查 Introduction、Contributions、Preliminaries、Method、Figure 1、Figure 2、近邻比较表和 Related Work；保持标题、RQ1/RQ2 和研究范围。仍不生成 PDF，除非用户另行要求。

证据：用户本轮及前两轮的明确反馈；当前 proposal/v1.5/proposal_body.tex；docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md 中 C03–C10 和已核实近邻对比。该审阅报告是证据索引，不代表导师已接受当前方案。

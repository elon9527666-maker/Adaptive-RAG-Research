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

## D007 — 以具体方法和可检验增量价值回应导师反馈

Date: 2026-09-08
Decision: 按用户授权形成 v1.2 修订稿；保持 RQ1/RQ2，更新标题、贡献组织、方法说明、流程图、示例及最近工作比较。将新 readout/policy 参数明确标为候选协议，不记录为最终冻结的研究决策。
Reason: 导师批注要求解释 diagnosis 如何完成、设计理由、与 Probing-RAG / pre-answer evidence classification 的区别；单独问题形式化不充分。
Evidence: 导师批注版 易凡皓_v1.1.pdf 第 1–2 页；用户本次 “do as you said”；proposal/REVISION_NOTES_v1.2.md 的 10 条回应及原文链接。
Alternatives considered: 只润色叙述或用 post-generation timing 主张创新均未采用；保留简单 probe 与匹配基线，不为制造新颖性而增加模型复杂度。导师是否批准最终 RQ、候选 policy 和参数仍未确认。

## 后续记录格式

Date:
Decision:
Reason:
Evidence:
Alternatives considered:

## D008 — 采用明确标题并将恢复动作操作化（草案）

Date: 2026-09-08
Decision: 采用用户选定的新标题；在 v1.3 中将 B 明确为 EVAR，并写入独立解码 preflight。只有标题为 USER-CONFIRMED；操作参数仍为候选。
Reason: 避免将重新采样、证据核对和显式错误反馈统称为“重新推理”；防止以贪心自动等同于最优实验设置。
Evidence: 本轮及此前用户对标题、动作 B、解码的讨论；proposal/REVISION_NOTES_v1.3.md。
Alternatives considered: identical retry 作为额外对照；显式错误反馈不用于当前候选 B；不预选 greedy 或 sampling，不根据 probe 测试结果挑选解码设置。

## D009 — 使用项目独立、版本锁定的 Windows GPU 环境

Date: 2026-09-08
Decision: 在项目内维护 uv-managed Python 3.12.14 与 `.venv/`；以 pyproject.toml/uv.lock 固定 PyTorch 2.14.0+cu130 和 Transformers/量化依赖。安装与验证脚本、版本清单和小型检查证据纳入版本控制，解释器、依赖和缓存忽略。此为已执行的工程决策，不冻结研究模型、量化方案或解码协议。
Reason: 当前仅能使用 RTX 4060 Laptop 8 GB 个人电脑；此前发现的 Python 属于其他应用且无推理依赖，需要可重建、与系统及应用隔离的环境。官方 Windows GPU wheel 可用，实际 CUDA/NF4 算子检查通过。
Evidence: 用户授权继续环境准备；scripts/setup_environment.ps1、scripts/check_environment.py、pyproject.toml、uv.lock、docs/ENVIRONMENT.md、docs/environment_checks/2026-09-08.json。
Alternatives considered: 不复用或修改 LibreOffice/Codex 自带解释器；本轮未采用 WSL、系统级 Python/CUDA Toolkit 或研究模型 CPU offload。其他硬件/完整模型方案未因环境决策而排除。

## D010 — 研究文稿与项目执行状态分开维护

Date: 2026-09-10（本次落地记录）
Decision: USER-CONFIRMED：v1.5 使用精简研究论文体例；将项目进度、待批准操作参数和助手交接提示放到外部文档。本轮交付源稿，不编译 PDF，实验保持暂停。CONFIRMED：新稿以独立 proposal/v1.5/ 保存，既有版本保留。
Reason: 用户指出 v1.4 中反复的 not-new / implementation-not-verified 说明影响论文表达，要求将此类内容用于后续提示而非正文；同时需要保持事实来源清楚、不把设计写成实验结果。
Evidence: 用户关于 v1.4 表述与 v1.5 指导文案的明确要求及后续“继续生成/继续”；proposal/v1.5/REVISION_NOTES_v1.5.md、OPEN_ITEMS_v1.5.md。
Alternatives considered: 保留管理式说明未采用；伪造结果或擅自冻结未决协议未采用；本条不构成导师批准或实验恢复。

## D011 — 明确 distractor 的内容目标，保留构造协议未决

Date: 2026-09-10
Decision: USER-CONFIRMED：目标为相关但不提供必要支持的 evidence；不主动加入错误/冲突事实，不恢复 missing fact 或 alternative support chain。只确认该内容边界，未选定 DPR/BM25、corpus、替换粒度、数值或具体审核规则。
Reason: 用户指出原稿 length-matched distractor 未说明产生方式；需要区分证据不足、虚假/冲突证据及无关随机噪声。
Evidence: 用户本轮关于 Evidence Construction and Eligibility 的七点要求；docs/DISTRACTOR_CONSTRUCTION_REVIEW.md 和 docs/PENDING_MANUSCRIPT_REVISIONS.md R5。
Alternatives considered: 用户排除主动错误/冲突构造；LLM 自由生成与语料检索已比较，后者为当前方法学建议但尚未批准；句子级与段落级替换继续开放。

## D012 — 批判性整合近邻工作，形成 v1.6pro 源稿

Date: 2026-09-10
Decision: USER-CONFIRMED：下一版命名 v1.6pro，吸收近期查到的相关工作并明确既有与延伸部分；不生成 PDF。CONFIRMED：本次以独立版本落实 R1–R5，保留两项研究问题与实验暂停。
Reason: 直接近邻已覆盖部分 evidence construction、internal-state probing 和 failure recovery；需要以具体监督目标和可比较评价支撑拟议贡献，而非泛化首创表述。
Evidence: 用户关于“批判性地从中获取已有优质结构，真正区分已有的和更新的”的指令及“继续”；proposal/v1.6pro/REVISION_NOTES_v1.6pro.md、SOURCE_AUDIT_v1.6pro.md。
Alternatives considered: 仅追加几条引用而保留旧论证未采用；未增加新 probe 架构或新研究方向。整段替换、候选检索配置及新增比较是文稿建议，不作为已批准的实验决策；无导师最终批准证据。

## D013 — 归档用户 PDF 并在保留远端历史的基础上发布

Date: 2026-09-10
Decision: USER-CONFIRMED：重新检查并允许上传 GitHub。CONFIRMED：v1.5 与 v1.6pro PDF 原样归档；以 v1.6pro 为当前讨论稿，保留复查问题和所有未冻结实验条件。以远端 e18f859 为发布基础，保护原工作目录未提交修改。
Reason: 两份 PDF 对应不同版本，且 GitHub 已有本地工作目录尚未整合的 v1.4；需要明确版本入口和完整来源，避免覆盖历史或把讨论稿当作最终批准。
Evidence: 用户本次附件与“重新检查，可上传GitHub”；docs/PDF_REVIEW_v1.6pro.md；proposal/v1.6pro/PDF_REVIEW.json；远端 e18f859。
Alternatives considered: 未用无后缀旧版替换当前稿；未更改用户 PDF 或强制覆盖远端；未将上传当作实验启动。

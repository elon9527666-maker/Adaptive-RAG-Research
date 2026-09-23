# PROGRESS

Updated: 2026-09-24

## 2026-09-24：presentation 后研究工程重新进入准备阶段

- **USER-CONFIRMED**：用户表示 presentation 已完成，希望接续 proposal 推进研究工程并在 GitHub 更新内容；日常 meeting 可能减少，方向性疑问仍可通过微信向 Dr. Qiao 请教。完成日期仅按本次陈述记录，不推定为 2026-09-22 当天，也不推定导师批准实验协议。
- **CONFIRMED（仓库核对）**：联网核实 `origin/main` 为 `6213969`，当前版本为 v2；原本地 `main` 仍在 `bfc9546` 且保留大量未提交修改。为本次状态更新从 `origin/main` 建立独立 worktree，未合并或覆盖原工作目录。
- **CONFIRMED（本次工作）**：增加 `docs/POST_PRESENTATION_RESEARCH_PLAN.md` 和 `docs/PROTOCOL_ALIGNMENT_REVIEW_2026-09-24.md`，逐项对照 v2、单独 r1 修订和预采样草案；更新 README、PROJECT_CONTEXT 与 NEXT_STEPS 的当前阶段和近期顺序。没有修改研究方法参数或 v2 提案正文，没有生成正式数据、训练 probe、运行 recovery 或获得 EI/EU 结果。

以下仅记录已发生事项。CONFIRMED 表示资料有明确记录，不代表本次重新验证了论文实验。

## 2026-09-10：v1.6pro-r1 方法、图表和贯穿例子修订

- **USER-CONFIRMED**：用户允许继续改动，要求检查 Proposed Method 的精确性及图、例子联动；此前 GitHub 上传授权继续适用于本轮文稿同步。
- **CONFIRMED（文稿）**：新增 proposal/v1.6pro-r1/；明确 BCE + L2、eligible training set、训练内 scaling、分类阈值 kappa 与恢复阈值 tau。Figure 1 编号步骤与 Table I、III-C 的 Book A/Mira/Luma/Nero 案例及 Figure 2 相互对应；correctness-control 训练图示修正为 A=0/A=1。未改变标题、RQ1/RQ2、13 项 bibliography。
- **CONFIRMED（验证）**：源码成功编译六页；最终六页已渲染查看。修复旧末页空栏、Table I 标签折行和数学指示符字形；引用键和交叉引用检查通过，最终日志无 overfull、missing character 或 undefined reference。仍有 underfull/字体初始化警告，无对应可见缺陷。证据：proposal/v1.6pro-r1/METHOD_REVIEW.md、VALIDATION.json、build.log。
- **边界**：此为文稿细化；A/S、token/EOS/layer、模型/解码及其他执行配置未冻结，没有新实验代码、正式样本、probe、recovery 或研究结果。原工作区未提交工程文件继续保留；发布沿用独立副本。
- 前次 v1.6pro 归档已发布到 GitHub main，提交 c5d20a2；下面旧进展条目中的问题描述对应其历史版本，本轮 r1 已处理。

## 2026-09-10：用户 PDF 复查与 GitHub 版本归档

- **USER-CONFIRMED**：用户提供两份 PDF，要求重新检查并允许上传 GitHub。
- **CONFIRMED（文件/视觉核查）**：识别为 v1.5 与 v1.6pro，各 6 页；共 12 页逐页查看，核心内容与各版源稿一致，引用分别为 21/13 项，未见裁切或文字遮挡。原文件复制字节不变，未重新编译；版本、SHA256 和检查项见 docs/PDF_REVIEW_v1.6pro.md 与 proposal/v1.6pro/PDF_REVIEW.json。
- **已知问题**：v1.6pro Figure 2 应明确 correctness control 的训练集也包括正确 attempts；末页右栏空白、Table I 标签折行可优化。正文已明确监督区别，当前按研究讨论稿归档，不称为最终提交稿。
- **CONFIRMED（远端历史）**：fetch 核实 main 已有 e18f859 的 v1.4；保留该提交和根目录文件，合入其进展条目。发布在独立工作副本准备，原本地工作区未提交修改保留。
- 本次同步旧有小型工程文件及检查证据以支撑状态恢复；没有新工程实现、样本、probe 或 recovery。实验继续暂停。


## 2026-09-10：完成 v1.6pro 源稿修订（未生成 PDF）

- **USER-CONFIRMED**：用户要求批判性吸收新发现文献，区分已有结构与本研究延伸，下一版命名 v1.6pro；后续“继续”授权实施源稿修订。此前“先记录”边界由此更新，实验暂停仍有效。
- **CONFIRMED（文稿）**：新建 proposal/v1.6pro/，整合 R1–R5，重写 Intro 的特征/监督差异、两项贡献、Preliminaries、两幅 TikZ 图、两张表、证据构造与断桥示例。原 v1.5 及根目录旧稿保留。
- **CONFIRMED（来源）**：复核更直接近邻，新增 SURE-RAG、Lat-Defuse、The Distracting Effect、MuSiQue、DPR 引用；本版共 13 项。SOURCE_AUDIT 区分已有做法、项目建议和局限，未声称全面 literature review 或最终 novelty 结论。
- **CONFIRMED（检查）**：22 项静态检查通过；引用键、交叉引用、环境/括号、标题/RQ/作者、资源与源包字节一致性已核对。未运行 TeX、未生成 PDF、未验证版面；详见 VALIDATION_v1.6pro.json。正文不含虚构实验结果。
- **PROPOSED / OPEN QUESTION**：整段来源保真替换、独立 mining 校准、correctness-derived 与文本比较均是可审核的文稿细化，未冻结实施选择。PRE_SAMPLE_PROTOCOL_DRAFT.md 保持原状，后续执行须先协调各草案并记录批准。
- 未修改工程/实验代码，未生成样本、训练 probe、执行 recovery、commit 或 push。没有正式 EI/EU 研究结果。

## 2026-09-10：补查更直接的 distractor / hard-insufficient 研究

- CONFIRMED：读取 SURE-RAG 2026 v1 的方法和 HotpotQA-RAG v3 条件说明；补核 The Distracting Effect 的 answer-skewed retrieval、MuSiQue 对应构造；定位 Lat-Defuse 2026 的内部特征干预交叉。
- 已将来源、差异和未核实的 artifacts 可用性记录于 DISTRACTOR_CONSTRUCTION_REVIEW.md 第 9 节及 R5。修正推荐依据：BM25 保持候选，先比较更直接已有做法，再作方法选择。不是已经批准新算法或已确认完整研究缺口。
- 未修改论文、参考文献或实验；未生成样本，未 commit/push。

## 2026-09-10：完成 distractor construction 方法审阅与协议草案

- **CONFIRMED（文献/方法工作）**：核对 v1.5 构造段、已有预样本草案，以及 DPR、HotpotQA、RocketQA、MuSiQue、Sufficient Context、两篇 RAG distraction 工作和多跳 shortcut 文献；来源和适用边界见 docs/DISTRACTOR_CONSTRUCTION_REVIEW.md。
- **CONFIRMED（文档）**：形成候选获取、替换粒度、表面匹配、完整上下文审查、拒绝/unknown、冻结和审计字段的可执行草案；提供对应英文改写并加入待修订 R5。候选 passage-level 与数值默认值仍未批准。
- **USER-CONFIRMED**：目标为 relevant but non-supporting evidence，排除主动构造的错误/冲突事实；记录于 PROJECT_CONTEXT 和 D011，仅确认目标，不冻结方法。
- 未检索实际数据候选、运行模型、生成正式样本或改变论文/图表/参考文献。proposal 全部文件哈希保持不变；未生成 PDF、commit/push。

## 2026-09-10：补记 Figure 2 与 Introduction 的联动

- **CONFIRMED（源码核对与记录）**：Figure 2 为选择/评估流程，Table 2 为近邻方法比较；在 PENDING_MANUSCRIPT_REVISIONS.md 增加 R4，将 Introduction 的差异分别对应 RQ1 的特征/监督比较与 RQ2 的恢复效用评估。
- 具体图形重排、标注和文字仍是待实施建议，未改正文或图表；只同步待办及交接记录。proposal/ 文件哈希保持不变，没有编译、实验、commit/push。

## 2026-09-10：记录三项后续文稿修订要求，未实施

- **USER-CONFIRMED**：先记录、后续一并修改 Introduction 的内部特征使用差异、contribution 的提出对象及实验验证计划、Preliminaries/图 1 的已有组件划分；暂不直接生成。
- **CONFIRMED（记录工作）**：新增 docs/PENDING_MANUSCRIPT_REVISIONS.md，区分用户要求、助手建议和后续验收；同步 NEXT_STEPS/HANDOFF。
- 本轮只保存反馈与状态记录，未将聊天中的替换段落或两项 contribution 建议写入正文。proposal/ 全部文件哈希保持不变，未编译 PDF、更新源码包、运行实验、commit 或 push。

## 2026-09-10：形成 v1.5 英文源稿，实验继续暂停

- **USER-CONFIRMED**：按精简研究论文体例改写；将反复的实施状态/批准说明移出正文；本轮不生成 PDF。
- **CONFIRMED（文稿工作）**：新增 proposal/v1.5/ 英文正文、LaTeX 入口、原样 bibliography/class、修订说明和独立未决清单。保留标题、作者及 RQ1/RQ2；增加两幅图的源代码、三张表及串联标签与预测的虚构例子；消除重复命名的 pooling baseline。
- **CONFIRMED（静态核验）**：20 项检查通过，包括 21 个引用键、交叉引用、结构、标题/RQ、原 bibliography/class 及原件保持。证据：proposal/v1.5/VALIDATION_v1.5.json。未执行 TeX 编译，未做 PDF 版面验证。
- **来源边界**：本地核实到 v1.3，未找到 v1.4 文件；本版依据 v1.3、已核对的导师意见和用户明确提供的 v1.4 编辑问题形成。没有声称逐页检查 v1.4。
- 本轮没有运行模型、生成正式样本或冻结实验选择；既有工程代码/输出、v1.3 源稿及旧 PDF 保留。未 commit/push。

## 2026-09-09：按导师批注复审 v1.3，暂停实验工作

- **USER-CONFIRMED**：用户要求先按导师要求检查 proposal v1.3，暂时搁置实验部分；后续确认后拟使用其称为花费更低的 work 模型继续实验。助手具体型号未指定，本轮未切换或验证价格，也未更换研究 checkpoint。
- **CONFIRMED（原件核验）**：重新读取导师 v1.1 PDF，核实 5 页及 Miao Qiao 的 10 条非空批注；原件 SHA256 与既有记录一致。核对 v1.3 的 6 页 PDF 与此前渲染构建字节相同，当前 LaTeX/参考文献也与构建一致；查看了六页及批注所在两页。
- **CONFIRMED（审阅）**：新增 `docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md`，逐项对照 C01–C10；建议保留标题/RQ，进一步澄清 baseline 差异、诊断图和贯穿示例，压缩操作细节并更新过期工程状态。这是审阅判断，不是导师批准。
- **CONFIRMED（原文核对）**：本轮重新读取 Probing-RAG §3/Algorithm 1、Knowing Before Answering §2.4、Skill-RAG §§2.2–3.2，支持三篇近邻比较；没有执行全面 novelty search。
- 本轮仅新增审阅报告并同步 PROGRESS/NEXT_STEPS/HANDOFF。未改 proposal 源码或 PDF、未运行实验、未确认待定审核流程、未 commit/push。

## 2026-09-09：单人审核方案具体化至 v0.3

- **CONFIRMED（文档工作）**：协议草案增加附录 B，提出首轮 10 题/20 条上下文、其中 2 题计时、至少 24 小时间隔、S/A 全量复查、两种审核视图和争议处理步骤。数字是待确认的工作量方案，不是已执行或统计充分性证明。
- **USER-CONFIRMED**：用户每天约可投入 30–60 分钟亲自审核。具体方案已发出确认问题，回复前不冻结。
- 修正草案第 2 节仍要求双审、与单人资源冲突的当前推荐；保留独立审核作为未来资源允许时的替代，单人复查不冒充独立一致性验证。
- 已同步 PROJECT_CONTEXT、NEXT_STEPS、HANDOFF；未生成数据、运行模型、修改实验代码、commit 或 push。既有协议草案提交仍为 bfc9546，本轮 v0.3 是其后的未提交修改。

## 2026-09-09：协议草案本地提交与单人审核约束

- **CONFIRMED（Git）**：按用户指定说明创建 main 提交 `bfc9546`：`Draft pre-sample evaluation and extraction protocol`。本提交仅包含 `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md`，其余既有文档、proposal、工程脚本与结果更改保留在工作区；未 push。证据：git log -1 和 git show --stat HEAD。
- **CONFIRMED（文档工作）**：草案附录补充 13 个虚构边界案例，列明规范化、语义裁决、截断、替代支持路径、EOS 和 pre-answer 位置的预期处理；它们不是已运行测试或正式实验样本。
- **USER-CONFIRMED**：用户答复“目前只有我自己”，没有其他独立人工审核者。候选流程改为可供评审的单人分阶段审核、隐藏条件字段和复查，并明确不能声称独立双审或 inter-rater agreement；不将同人复查等同于无偏盲审。
- 更新 NEXT_STEPS、PROJECT_CONTEXT 与 HANDOFF 的相关状态；研究规则仍未冻结，没有创建实验代码、运行模型或生成正式研究样本。本段及其余状态同步属于提交后的未提交更改。

## 2026-09-09：实验前协议评审草案

- **CONFIRMED（文档工作）**：新增 `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md`，将正确性/aliases/OTHER、S 审查、token/layer/pooling/storage 和独立 decoding preflight 整理为候选规则及明确未决项；未冻结协议、未生成正式样本、未修改研究代码。
- 查阅 HotpotQA 官方 evaluator，区分其 normalized EM/token F1 与本项目拟议 aliases 扩展；来源链接及冻结时需固定版本的要求见草案。字符串不匹配不被自动当作语义错误。
- **USER-CONFIRMED**：用户报告 GitHub 已更新；**CONFIRMED（本地）**：当前 main 最新提交仍为 4242341，存在已修改及未跟踪文件。本轮未验证私有远端内容，不据此宣称同步失败或所有本地更改已上传；未 commit/push。

## 已完成的文献与提案工作

**First-round literature survey and proposal synthesis completed.** 此处仅指已有首轮阅读记录、主题综合与提案草稿；不表示 literature review 正式完成、所有原文证据核验完成、研究 gap 最终验证或导师批准当前 RQ。

- **CONFIRMED**：B 已有从 DPR / Original RAG 到现代流水线、诊断、chunking、长上下文和 adaptive routing 的主题式文献地图。
- **CONFIRMED**：2026-08-23 的 Reading Status 记录十篇文献首轮完成，包括 DPR、Original RAG、Best Practices、RAGChecker、两篇 segmentation/chunking 工作、Late Chunking、Stronger Baselines、RAG or Long-Context LLMs、Adaptive-RAG；Best Practices 另记录汇报完成。SELF-RAG 记为此前学习过。
- **边界**：这确认阅读记录已存在，不确认全部原文证据已核实。Survey Matrix 的主表仍为空，DPR source note 标为 needs-verification，Scope / Gap / Positioning 仍有占位。因此不能报告“完整 literature review 已完成”。
- **CONFIRMED**：A 已有题为 Diagnosing Post-Retrieval Failure from Internal LLM States 的提案正文，包括 Abstract、Introduction、Expected Contributions、Preliminaries、Proposed Method、Related Work、Evaluation Plan、Conclusion，以及 TikZ 框架图。
- **CONFIRMED**：A 已写出 RQ1（已知失败中的生成后 EI/EU 可分性）与 RQ2（分类对恢复动作选择的效用），EI/EU/OTHER 操作定义、表征对照、暂定 HotpotQA 配对设计、baseline 和指标计划。
- **CONFIRMED**：A 的 bibliography 包含 21 条引用，正文引用集合与其一致。引用存在不代表逐篇精读或本次完成了外部元数据校验。

## 已发生的方向调整

- **2026-08-19，CONFIRMED（B/Dashboard 记录）**：反馈指出 Best Practices 路线偏经验配置比较，需增强 explanatory / mechanistic understanding。
- **2026-08-23，CONFIRMED（B/Dashboard、Literature Map、Candidate Research Questions）**：由 chunking optimization 转向 adaptive external-knowledge access，探索 predictive routing + post-retrieval reflection；当时明确无最终确认 gap。
- **日期未报告，CONFIRMED（A/Introduction）**：现有提案已收窄到已知失败样本中的 post-generation EI/EU 分类；不把通用 hidden-state probing / routing 当作创新本身。形成日期和批准情况仍待确认。

## 实现、实验与结果

**No formal EI/EU research pipeline or experimental result has been verified yet.**

此处指研究管线与研究实验。项目独立环境及环境检查脚本已于 2026-09-08 建立并验证，见末尾记录；小型算子测试不属于 EI/EU 实验。

- 初次 A/B 文件清单中未发现 Python 实验代码、notebook 或实验结果记录；后续已建立独立环境与工程检查脚本。
- 截至 2026-09-09，没有运行正式数据生成、probe 训练、EI/EU 评测或恢复实验；下方模型推理仅为虚构输入的工程 smoke。
- 提案中的数据构造、probe、指标、对照及恢复分支是设计，不是已实现模块或实验结果。
- 未找到可确认的历史失败实验；不能据此判断其他路径是否存在实现或运行记录。

## 2026-09-06：正式仓库初始化

- 创建本地主仓库 Adaptive-RAG-Research 并初始化 Git。
- 建立 README、四份状态/决策文档，以及 proposal、experiments、src、results 目录。
- 将源 A 的 main.tex、proposal_body.tex、references.bib、IEEEtran.cls、README.md 原样复制到 proposal/；B 仅用于只读提取背景和阅读状态。
- experiments、src、results 仅含 .gitkeep，无实验内容。
- 初始化当时仅建立本地目录与文档，原资料保留原状；后续基线提交和 GitHub 同步状态见下方记录。

## 2026-09-07：第一次实验前状态清理

- 明确 umbrella project 与 current focused study 两层范围，以及 controlled mechanistic / diagnostic pilot 的结论边界。
- 显式记录 hidden-state extraction、A(q,y) 判定和资源配置的 OPEN QUESTION，未替用户决定协议。
- 记录用户确认的 2026-09-22 Final Presentation 和约 3,000–4,000 words short paper；paper 截止日期仍未定。
- 保留首轮文献综合与正式 gap 验证的区别，整理三阶段范围演变；未宣称导师批准。
- 该轮仅更新文档，未生成样本、实现实验代码或运行实验；Git 基线与同步为后续完成的独立事项，见下方记录。

## 2026-09-07：GitHub 基线状态核实与维护协议

- **CONFIRMED**：本地已有基线提交 7efe5f6（Initialize research context and proposal baseline）；当前 main 与本地 origin/main 一致，检查开始时 working tree clean。来源：git status、git branch -avv、git log。
- **CONFIRMED**：origin 已指向 https://github.com/elon9527666-maker/Adaptive-RAG-Research.git。来源：git remote -v。
- **USER-CONFIRMED**：仓库为 private、default branch 为 main、基线已 push；ChatGPT 已成功读取 PROJECT_CONTEXT.md 和 NEXT_STEPS.md。来源：2026-09-07 用户明确确认；本轮未联网复验。
- 创建根目录 AGENTS.md，规定重要任务前状态恢复、工作中证据分类、任务后文档维护及 Git 同步规则。
- 修正 PROJECT_CONTEXT.md、PROGRESS.md 和 README.md 中过期的基础设施描述，保留早期操作的历史语境及证据来源。
- 本轮没有修改 research questions 或实验协议，没有创建实验代码，也未 commit 或 push。

## 已知问题

- B 内部阅读状态不同步，研究范围与 A 不同；本仓库保留差异并以 A 表述当前提案设计。
- 个人电脑硬件已于 2026-09-08 确认（见下方记录）；模型、数值配置、运行可行性、具体数据版本、标注协议、样本规模、恢复预算及评分细则仍未定。
- 研究 gap 的新颖性、论文原文证据与导师批准状态尚需确认。
- 历史 A 的图示歧义已在 v1.2 草案修正；具体正确性规则与 recovery policy 仍需冻结，见 PROJECT_CONTEXT.md。
- 初始导入时未编译 LaTeX；v1.2 的编译与视觉核查结果见下方本轮记录，文稿编译不等于实验验证。

来源：PROJECT_CONTEXT.md 中的 A/B 定义及对应文件；本次初始化操作。

## 2026-09-08：导师反馈 review 与 v1.2 方法修订

- **CONFIRMED**：已读取五页导师批注 PDF，识别 10 条非空批注，核对图示和正文；原件未改动。来源与 SHA-256 见 `proposal/REVISION_NOTES_v1.2.md`。
- **CONFIRMED**：已将 Expected Contributions 移至 Introduction，改写具体方法/匹配分析/恢复评估三项交付；保留 RQ1/RQ2，更新标题与作者栏，新增 fictional example 和分层说明的流程图。
- **CONFIRMED**：写出 layer-wise logistic readout、validation selection、候选 recovery policy 和 offline oracle 的可评审定义；保留 correctness、token/EOS、模型资源等 OPEN QUESTION，不宣称协议已冻结。
- **CONFIRMED**：前次 primary-source review 核对 Probing-RAG Algorithm 1、Knowing Before Answering §2.4、Skill-RAG §§3.1–3.2；当前稿明确 post-generation timing 不是独有创新。原文链接见回应表；并未核验全部 bibliography。
- **USER-CONFIRMED**：本轮用户授权落实前次修改建议。导师反馈赞许叙述/RQ 清晰不等同于批准当前 final RQ 或实验协议。
- **CONFIRMED（文稿 QA）**：Tectonic 0.17.0 编译成功，PDF 为 5 页；逐页渲染检查了图、公式、标题和参考文献，无可见裁切或重叠。21 个引用键齐全，最终 log 无 undefined references、missing characters 或 overfull boxes（仍有 underfull 排版提示）。RQ1/RQ2 文本逐字保持，references.bib 与 IEEEtran.cls 字节未变。这些是文稿检查，不是实验验证。
- No implementation/experimental result has been verified yet. 本轮没有创建实验代码、运行实验、commit 或 push。

## 2026-09-08：本机硬件约束确认

- **USER-CONFIRMED**：当前只能使用个人电脑；i7-13650HX、32 GB RAM、RTX 4060 Laptop GPU 8 GB、Intel UHD Graphics、64 位 x64 系统。来源：本轮用户提供的设备信息；CPU/RAM/系统尚未独立核验。
- **CONFIRMED**：只读 nvidia-smi 查询核实 RTX 4060 Laptop GPU，总显存 8188 MiB，驱动 592.00；当次空闲 7956 MiB 是瞬时值。命令与解释见 PROJECT_CONTEXT.md 的资源约束。
- 已将 GPU 来源与容量从未确认项移出；具体模型、量化/计算精度、解码设置、样本规模及 hidden-state 提取/存储协议未冻结。没有因本次硬件确认改变 research questions 或实验协议。
- 本轮未下载模型、安装实验依赖、创建实验代码或运行模型；驱动查询不是推理或实验验证。No implementation/experimental result has been verified yet.

## 2026-09-08：v1.3 标题与操作协议修订

- **CONFIRMED（文稿工作）**：按用户请求完成 v1.3；采用用户选定题目，具体定义一次 EVAR、匹配的额外检索分支、辅助 retry、候选弃答计分和独立解码 preflight。RQ1/RQ2 不变，所有操作数值仍待冻结。来源：proposal/REVISION_NOTES_v1.3.md 与本轮对话。
- 同步此前已确认的 RTX 4060 Laptop 8 GB / 个人电脑约束；没有重新运行硬件检查或把 4-bit 候选写成已采用配置。
- **CONFIRMED（文稿 QA）**：Tectonic 0.17.0 编译为 6 页 PDF，逐页检查标题、流程图、公式、候选 prompt 和参考文献，无可见重叠或裁切。RQ1/RQ2 文本未改，21 个引用键与 bibliography 一致，references.bib / IEEEtran.cls 字节未变。最终 log 无未解析引用、overfull boxes 或 missing characters；仍有字体替代和 underfull 排版提示。
- 编译首轮遇到候选 prompt 等宽字体缺少缓存字体，改用正文体后成功；这是排版修复，不是模型实验失败。
- **No implementation/experimental result has been verified yet.** 本轮未创建实验代码、运行模型实验、commit 或 push。

## 2026-09-08：本机环境与候选模型只读评估

- **CONFIRMED**：当前进程的默认 python 指向 LibreOffice 解释器（3.12.13）；另检查了 Codex 缓存解释器（3.12.14）。包元数据查询均未发现 torch、transformers、accelerate、bitsandbytes、safetensors、huggingface-hub；没有验证到可用于本轮推理的项目环境。
- **CONFIRMED**：仓库 .venv、默认用户 Hugging Face hub 缓存及所检查常见 Conda 路径不存在。py launcher 在当前执行账号下未发现已注册 Python；不据此断言全机没有其他环境。C 盘当次空闲约 242.9 GiB。
- **CONFIRMED（资料核查）**：读取 Qwen2.5-7B-Instruct 官方模型卡、config/generation_config，以及 bitsandbytes Windows 支持和 Transformers 量化说明。核实其上游默认启用采样，temperature=0.7、top_p=0.8、top_k=20、repetition_penalty=1.05；不将上游默认写成本项目决定。
- 创建 `docs/LOCAL_PILOT_READINESS.md`，记录检查证据、候选模型、显存理论估算及未执行的分阶段检查方案。模型、4-bit NF4/计算精度、解码/预算/种子和状态采集方式均为候选；未冻结研究设计。
- 本轮没有修改原 proposal、安装依赖、下载模型、创建实验代码、运行模型、commit 或 push。No implementation/experimental result has been verified yet.

## 2026-09-08：独立 GPU 环境建立与基础设施验证

- **USER-CONFIRMED**：用户授权继续建立项目独立环境，并以 “GO ON” 要求继续；本轮范围为环境安装与验证，不包含研究模型下载和正式实验。
- **CONFIRMED**：项目内安装 uv 0.12.10 和独立 CPython 3.12.14，建立 `.venv/`；没有修改系统 PATH、LibreOffice/Codex 自带 Python 或显卡驱动。
- **CONFIRMED**：`pyproject.toml`、`uv.lock`、`.python-version` 固定 Windows x64 环境。直接依赖为 PyTorch 2.14.0+cu130、Transformers 5.16.1、Accelerate 1.14.0、bitsandbytes 0.50.2、Safetensors 0.8.0、huggingface-hub 1.30.0。PyTorch 使用专用官方 CUDA 源；uv bootstrap wheel 校验固定 SHA256。
- **CONFIRMED**：新增 `scripts/setup_environment.ps1` 和 `scripts/check_environment.py`；可重复执行的安装检查通过，38 个已安装依赖通过兼容性检查。它们是基础设施工具，不是研究样本生成或实验代码。
- **CONFIRMED**：CUDA 可用、RTX 4060 Laptop compute capability 8.9；小型 FP16 identity matmul 最大绝对误差为 0；小型 NF4/double-quantization/FP16 linear 输出有限且 shape 正确，相对 FP16 参考 L2 误差约 0.024725。这是合成张量算子检查，不是模型准确率损失或研究结论。脚本、参数、版本与结果见 `docs/ENVIRONMENT.md` 和 `docs/environment_checks/2026-09-08.json`。
- **CONFIRMED（安装问题与处理）**：沙箱内 HTTPS 元数据请求失败；使用正常网络权限后从官方来源完成安装，未关闭 TLS 校验。检查时提示缺少 Triton 的 FLOP 计数支持，本轮未使用该功能，CUDA/NF4 检查通过。
- 新增环境使用文档与小型验证摘要，忽略 `.python/`、`.tools/` 等本地大文件；既有 `.venv/`、`tmp/` 忽略规则保留。环境已就绪，模型适配与 hidden-state 提取仍未验证。
- 本轮没有下载研究模型或数据，没有实施 RAG/probe/recovery 实验，没有修改原 proposal、commit 或 push。No implementation/experimental result has been verified yet（研究实现/结果）。

## 2026-09-09：候选下载完成与新对话交接

- **CONFIRMED**：工程候选 Qwen/Qwen2.5-7B-Instruct 固定 revision a09a35458c702b33eeacc393d103063234e8bc28 下载完成并通过文件校验；证据为 docs/model_checks/2026-09-09-download.json，状态 downloaded_and_hash_verified。原始权重保存在忽略的 models/ 下。
- **CONFIRMED**：已准备下载脚本、完整模型工程检查脚本及 configs/local_model_smoke.json；tokenizer 构造检查得到 512/1024/2048 tokens。此项不是模型生成或研究实验。
- 完整模型加载、生成、显存和 hidden-state 保存检查尚未运行；不存在可据此报告的模型适配成功或 EI/EU 实验结果。No implementation/experimental result has been verified yet（研究管线/结果）。
- 新增 docs/HANDOFF.md，修正当前状态中“模型尚未下载”的过期描述；历史条目保留原时间范围。研究问题与正式协议未改变，未 commit 或 push。

## 2026-09-09：完整模型离线工程 smoke 通过

- **CONFIRMED**：固定 revision `a09a35458c702b33eeacc393d103063234e8bc28` 的 Qwen2.5-7B-Instruct 以 NF4 double quantization、FP16 compute、SDPA、batch 1 全部驻留 `cuda:0`；加载约 8.80 s，模型 footprint 约 5.07 GiB，加载峰值 reserved 约 5.33 GiB。证据：`configs/local_model_smoke.json`、`scripts/check_model_feasibility.py`、`docs/model_checks/2026-09-09-smoke.json`。
- **CONFIRMED**：512/1024/2048-token 三条虚构输入均生成 `Luma` 并以 EOS 结束；完整序列 backbone forward 均返回 29 个 FP16 状态，形状为 `1×(input+3)×3584`，全部有限。embedding/last-hidden 索引核对通过，2048-token hidden-state reserved peak 约 6.02 GiB。
- **CONFIRMED**：每个长度的四类逐层向量均保存为 `29×3584` FP16 safetensors，脚本内逐值回读相等；另行复核 artifact 哈希、尺寸、重新加载 shape/dtype/有限性均通过。本地 raw artifacts 位于被 Git 忽略的 `results/raw/model_smoke/2026-09-09/`。
- **记录的失败**：attempt 1 因当前模型对象不暴露 `hf_device_map` 而在报告阶段失败；attempt 2 因相对 artifact 路径处理错误而在 512-token 状态保存后失败。修复为直接核对参数设备并把命令行路径解析到仓库根目录；失败摘要保存在 `docs/model_checks/2026-09-09-smoke-attempt1-failed.json` 和 `...attempt2-failed.json`，最终成功摘要未覆盖它们。
- **边界**：本轮只验证指定 NF4 工程配置与三种短答案长度；full-forward 状态尚未与 cached-generation states 做等价性检查，greedy 也未与推荐采样做独立 preflight。没有冻结正式模型/量化/decoding/token/EOS/layer/pooling/storage 协议，没有生成 EI/EU 样本、训练 probe、执行 recovery 或产生研究结论。

## 2026-09-09：cached-generation 与 forward states 对齐诊断完成

- **CONFIRMED**：新增 `scripts/check_cached_state_alignment.py`，在 512-token 虚构 prompt 上比较生成时 cached states 与完整 515-token `use_cache=false` forward。生成返回 3 个 step、每步 29 个状态；正确映射为 prompt prefill→预测 `L`、消费 `L`→预测 `uma`、消费 `uma`→预测 EOS。最后 EOS 没有自己的 cached state。证据：`docs/model_checks/2026-09-09-cache-alignment.json`。
- **CONFIRMED**：87 个位置×层索引比较中，只有 3 个 embedding 对应逐值相等；最坏绝对差 0.25，最坏相对 L2 约 0.002898，最低 cosine 约 0.9999958。`rtol=1e-3, atol=1e-3` 仅为工程诊断显示 11/87 allclose，不是研究接受标准。
- **CONFIRMED**：新增 `scripts/check_prefix_state_alignment.py`，将 cached states 与恰好相同 prefix 的非缓存 forward 比较，拆分序列长度与 cache 影响。prompt prefill 的 29 个索引全部逐值相等；两个生成 token 的 embedding 相等，但 Transformer states 仍有数值差异。87 项中 31 项逐值相等、35 项通过上述诊断 allclose；最坏绝对差 0.25，最坏相对 L2 约 0.002403，最低 cosine 约 0.9999971。证据：`docs/model_checks/2026-09-09-cache-prefix-alignment.json`。
- **边界**：结果仅说明指定 NF4/FP16/SDPA 工程配置下一条虚构轨迹的数值关系，不能据高 cosine 宣称科研等价或 probe 不受影响。正式协议必须选择一致的状态来源，并决定 EOS、token、layer 与 pooling 语义。本轮没有正式样本、probe、recovery、decoding 选择、commit 或 push。

## 2026-09-09：synthetic decoding behavior check 完成

- **CONFIRMED**：新增 `configs/synthetic_decoding_check.json` 与 `scripts/check_decoding_behavior.py`；使用 6 条完全虚构的短答案输入，对 greedy 重复 2 次，并对上游 sampling 候选参数使用预声明 seeds 11/22/33，共运行 30 条轨迹。该集合不是正式 preflight、benchmark 或 EI/EU 数据。
- **CONFIRMED**：30/30 非空、单行、短输出并以 EOS 结束；无生成上限截断、无重复 trigram。所有模式平均生成 4 tokens；最大单次 PyTorch reserved memory 约 5.34 GiB。证据：`docs/model_checks/2026-09-09-decoding-behavior.json`。
- **CONFIRMED**：每个案例的两次 greedy 与三个 sampling seeds 产生完全相同的 token trajectory；这说明当前虚构题无法区分 decoding 设置，不是 sampling 广泛稳定或任一配置更优的证据。
- **CONFIRMED / LIMITATION**：极简工程 trim/casefold 匹配每轮为 4/6；另两项输出为 `Ember laboratory` 和 `The silver bell.`，相对简短 reference 发生形式不一致。没有事后放宽规则；这不是研究正确率，而是正式 A(q,y)/aliases 必须预先冻结的具体例证。
- 有效配置中 greedy `do_sample=false` 且 sampling-only fields 为 null；sampling 为 `do_sample=true, temperature=0.7, top_p=0.8, top_k=20`。本轮没有选定正式 decoding、定义接受阈值、生成正式样本、训练 probe、执行 recovery、commit 或 push。

## 2026-09-09：正式样本生成前协议草案复核至 v0.2

- **CONFIRMED（文档工作）**：新增并复核 `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md`；草案仍为 **PROPOSED / OPEN QUESTION**，没有冻结研究协议，也不是执行批准。
- **CONFIRMED（外部代码核对）**：固定 HotpotQA 官方 evaluator 到 commit `fa3a36370899e1d85822de61e58c85ea19993154`；只读取得的文件为 4,257 bytes，SHA256 `d35fc91a6db21d791dbdda11daf3856e9359f5701d54e3eefba20d88fecc02c0`。官方实现读取单个 `answer` 字段；aliases、人工语义裁决和主分析纳入规则是本项目候选扩展，不得写成官方功能。
- 将答案判定拆为 resolved correctness 与独立状态：只有 confirmed correct/incorrect 才定义 A；unresolved、abstention、空输出、异常终止、截断和格式问题单独记录。建议盲审自动不匹配输出、跨同题变体一致应用裁决，并在查看 EI/EU yields 或 probe 结果前冻结 adjudication-log 版本；这些建议尚未批准。
- 强化 S 审核的盲法和替代支持路径检查，并提出 answer/evidence manifest 的最小审计字段。C− 仍不自动等于 EI，C+ 仍不自动等于 EU；具体数据版本、构造、审核人员及抽样方案均未确定。
- **CONFIRMED（本地依赖源码核对）**：在 Transformers 5.16.1 中，Qwen2 标准 hidden-state tuple 的返回索引 0 为首层输入，1–27 为对应 decoder block 输出，索引 28 被 final-normalized `last_hidden_state` 替换；raw block-28 output 不在标准 tuple 中。源码文件 hash 已写入草案，升级依赖后须重新验证。
- **同步修正**：用户交接称 PROGRESS 已记录协议草案，但本地实际文件末尾仍停留在 synthetic decoding check；本条补齐了本地事实记录。未修改 proposal、代码或 DECISIONS，未下载数据、生成正式样本、训练 probe、执行 recovery、commit 或 push。


## 2026-09-09：proposal v1.4 修订、QA 与发布准备

- **USER-CONFIRMED**：用户明确授权将新版本 commit 并 push 到 GitHub。
- **CONFIRMED（文稿工作）**：依据 `docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md` 完成 v1.4；保留标题、RQ1/RQ2、EI/EU、受控研究范围与 EVAR，新增近邻/baseline 对照表、诊断与两阶段评估图、区分真值与预测的虚构案例，并完成五项 P1 表述修订。
- **CONFIRMED（文稿 QA）**：Tectonic 0.17.0 编译为六页；全部页面已渲染并检查，无可见裁切、重叠、断表或孤立参考文献页。21 个引用键与 bibliography 对齐；最终日志无未解析引用/交叉引用、missing character 或 overfull box。`references.bib` 与 `IEEEtran.cls` 相对本机 v1.3 字节未变。
- **边界**：本轮没有生成正式样本、训练 probe、运行 recovery 或产生研究结论。v1.4 是 proposal 文稿修订，不表示导师批准或协议冻结。

## 2026-09-10：v2 源码与用户 PDF 归档

- **USER-CONFIRMED**：用户提供 `易凡皓v2.pdf` 并表示“可入仓库”，授权本轮 v2 文稿归档发布。
- **CONFIRMED（文稿归档）**：新增 `proposal/v2/`，保留已交付源码、原始源码 ZIP 与四份审查快照；用户 PDF 原样复制为 `manuscript_v2.pdf`，8 页、279944 bytes，SHA256 `bce6ba8258faf403d7dec58439dde247c6721dd4dc9e1ef5064cf91d6c23a3ae`。
- **CONFIRMED（来源边界）**：v2 从 v1.6pro 整合四个模块的审查改动，不表示合并单独 v1.6pro-r1 的全部修改。历史版本保留；源码阶段 README/VALIDATION 等记录也按原字节保留，后续状态见 REPOSITORY_RELEASE.md 与 PDF_REVIEW_v2.json。
- **CONFIRMED（PDF 检查）**：已渲染并逐页检查全部 8 页。第 4 页 Figure 1 的 “both outcomes” 箭头标签与节点文字重叠；第 8 页仅左栏参考文献 [10]–[13]，留白较大。原 PDF 未修改、未重新编译，不声称最终排版验收或可复现原构建。
- **CONFIRMED（发布准备）**：使用远端 `4151d6957bc486686b7732fa311917d67dd01284` 的独立副本准备发布，保留原研究工作区。同步 README、proposal/README、PROJECT_CONTEXT、NEXT_STEPS 的当前文稿入口。
- **边界**：没有改动研究代码、生成样本、运行实验或冻结协议；没有新研究/工程决策，因此 DECISIONS 保持不变。

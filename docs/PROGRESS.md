# PROGRESS

Updated: 2026-09-09

以下仅记录已发生事项。CONFIRMED 表示资料有明确记录，不代表本次重新验证了论文实验。

## 2026-09-09：proposal v1.4 修订、QA 与发布准备

- **USER-CONFIRMED**：用户明确授权将新版本 commit 并 push 到 GitHub。
- **CONFIRMED（文稿工作）**：依据 `docs/PROPOSAL_V1_3_SUPERVISOR_REVIEW.md` 完成 v1.4；保留标题、RQ1/RQ2、EI/EU、受控研究范围与 EVAR，新增近邻/baseline 对照表、诊断与两阶段评估图、区分真值与预测的虚构案例，并完成五项 P1 表述修订。
- **CONFIRMED（文稿 QA）**：Tectonic 0.17.0 编译为六页；全部页面已渲染并检查，无可见裁切、重叠、断表或孤立参考文献页。21 个引用键与 bibliography 对齐；最终日志无未解析引用/交叉引用、missing character 或 overfull box。`references.bib` 与 `IEEEtran.cls` 相对本机 v1.3 字节未变。
- **边界**：本轮没有生成正式样本、训练 probe、运行 recovery 或产生研究结论。v1.4 是 proposal 文稿修订，不表示导师批准或协议冻结。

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

**No implementation/experimental result has been verified yet.**

- 本次检查的 A/B 文件清单中未发现 Python 实验代码、notebook 或实验结果记录。
- 本次没有创建实验代码，也没有运行训练、推理、评测或恢复实验。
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
- 模型、硬件、具体数据版本、标注协议、样本规模、恢复预算及评分细则未定。
- 研究 gap 的新颖性、论文原文证据与导师批准状态尚需确认。
- A 的图示与正文在 incorrect/unreliable、标签到动作的表达上存在歧义；见 PROJECT_CONTEXT.md。
- 本轮未编译 LaTeX；复制源文件和引用完整性检查不等同于编译验证。

来源：PROJECT_CONTEXT.md 中的 A/B 定义及对应文件；本次初始化操作。

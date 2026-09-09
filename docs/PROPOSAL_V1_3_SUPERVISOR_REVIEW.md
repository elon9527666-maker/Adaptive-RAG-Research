# Proposal v1.3 — supervisor requirements audit

Date: 2026-09-09
Status: **Review completed; revision recommended; proposal unchanged**

## 结论与范围

v1.3 已完成一批明确整改，但仍建议做一轮聚焦的 v1.4 文稿修订后再交导师。保留当前标题、RQ1/RQ2、EI/EU 定义和受控研究范围；重点修贡献与对照的可辨识性、诊断图与例子的解释力、正文信息层次。不能从“批注已回应”推断导师已认可创新性或批准方案。

本轮按用户要求暂停实验流程确认与执行，只审查论文中的实验设计是否说清楚，不冻结任何实验数值或生成样本。用户计划在后续确认后改用其称为“花费更低的 work 模型”继续工程/实验任务；具体助手型号尚未说明，不把它理解成研究用 Qwen checkpoint 的替换，不声称已切换模型或核实价格。

## 证据

- 导师批注原件：`C:/Users/35526/xwechat_files/wxid_66htiw8bajwi22_1129/msg/file/2026-09/易凡皓_v1.1.pdf`，5 页，SHA256 `bbcd3133738449a83a4956ec9f52b9b31a14ae12ff5c8fa83fb36a4d5ec9b5b9`。本轮重新读取 PDF annotations，核实 Miao Qiao 的 10 条非空评论，集中于第 1–2 页；原件未改。
- 当前被审稿：`proposal/proposal_v1.3.pdf`，6 页，SHA256 `96d1ecf72129ff5a272f623e8b94478d58b38c411b43e81724f45ec013e089a7`。核对仓库 PDF 与已有渲染构建的 PDF 字节哈希一致，main.tex/proposal_body.tex/references.bib 与该构建源文件也逐字节一致；查看了 v1.3 全部六页和导师批注所在两页的页面图像。
- `proposal/REVISION_NOTES_v1.2.md` 的 C01–C10 用于索引；本报告不是只根据该自述判定完成情况。下列页码为 v1.3 PDF 的一基页码，源码定位为本次 `proposal/proposal_body.tex`。
- 仅重新核对最贴近的三篇原文，不是全面 novelty search，也不验证全部 21 篇引用。

## 导师要求逐项核对

| 批注 | 导师要求（转述） | v1.3 中的证据 | 本轮判断 |
|---|---|---|---|
| C01 | 标题更具体、有信息量 | p1 明确 EI/证据充分但错误、RAG、post-generation states | 已回应。保留用户选定标题；标题略长但可读，不需再改名 |
| C02 | Contributions 放在 Introduction 子节 | p1 I.A Expected Contributions | 已回应 |
| C03 | 说明与 Probing-RAG 的方法差别 | p1、p3 III.F、p4 IV.A 承认共同的生成后 probing，并区别标签和任务 | 部分回应。baseline 的 token span/normalisation/readout 与本方法仍未明确区分，见 P0-1 |
| C04 | 说明与已有内部激活证据分类的差别 | p1、p3、p5 IV.C 给出 pre-answer 对照和生成后增量目标 | 部分回应。需把“研究对象差别”和“表征/读出方法的复用”放进同一对照表 |
| C05 | 仅提出/形式化问题不足以构成贡献 | p1 删除独立 problem formulation，改列 pipeline、controlled analysis、recovery evaluation | 文字已回应；第一贡献仍较概括，尚不能单凭此判断满足导师对方法贡献的期待 |
| C06 | 方法 why/how 更清楚；图和例子更具体 | p2–4 增加线性 probe、表征公式、流程图、虚构案例和 EVAR | 明显改善，但例子主要解释标签，图主要解释流程；对诊断运算仍须补充 |
| C07 | 已有组件放入 Preliminaries，说明灰框来源 | p1–2 II.A 定义 R/M；p2 Fig.1 图注明确灰色生成器和离线工具 | 已回应，不必把离线 A/S 工具包装成新在线组件 |
| C08 | 具体说明如何进行表征调查/诊断 | p3 III.D/E 给出三种特征及 logistic probe、训练和验证选择 | 方法骨架已回应；补一段贯穿例子/伪代码即可增强，不需为“新方法”堆复杂网络 |
| C09 | 贡献体现相对 baseline 的评价 | p1 贡献2/3、p3 III.F、p5 V.A 列出比较对象和指标 | 部分回应。对照名单存在，但需要明确每个比较回答什么问题，避免重复 baseline |
| C10 | 作为主要贡献，把 diagnosis 过程展开，必要时详细图/例子 | p2 Fig.1 与 Mira 例子，p3 式(2)–(5) | 部分回应。需展示 H→特征→读出→预测，区分真实标签与预测输出 |

## 与近邻研究的交叉与延伸

| 工作 | 本轮原文核实的相关内容 | 本项目可陈述的延伸边界 |
|---|---|---|
| Probing-RAG | 使用生成 rationale/answer states、mean pooling 与 normalization；标签由回答正确性构造，服务于追加检索 | 复用表征 probing；改在 A=0 子集预测独立 S 标签。不能以 post-generation timing 或 pooling 本身主张新颖 |
| Knowing Before Answering | 使用最后 prompt token 的逐层内部特征，logistic regression 分类证据条件 | 在同一失败子集与同等读出预算下检验 post-answer 的增量预测价值；不是首次用内部激活判断充分性 |
| Skill-RAG | 正确性标签训练 hidden-state gate；文本 skill router 读取 reasoning/answer/evidence 选择修复检索技能 | 研究 post-generation states 对独立 EI/EU 标签的可读出性，并单独评估恢复效用；不能说先前没有失败诊断或路由 |

来源：[Probing-RAG §3.1–3.3 / Algorithm 1](https://aclanthology.org/2025.findings-naacl.181.pdf)、[Knowing Before Answering §2.4](https://arxiv.org/html/2608.27661v1#S2.SS4)、[Skill-RAG §§2.2–3.2](https://arxiv.org/html/2604.15771v4)。上述是针对三篇的原文比较，不证明全领域研究缺口已经最终验证。

## P0 — 再次提交导师前优先改

### P0-1. 明确 baseline 与所提方法的具体差别

位置：p1 I.A、p3 III.F；源码约第 22、115 行。

当前 answer-mean+probe 与“Probing-RAG-style generated-token feature baseline”可能在实际设置下重复。正文尚未说明其差别究竟来自 rationale+answer vs answer-only、normalisation、readout、layer aggregation，还是只换了标签。

修改要求：加入一张紧凑比较表，逐行列出 feature access、token span、readout、训练标签、样本范围与本研究要检验的差异。若最终算法相同，应合并命名并承认是采用既有方法做受控诊断，不制造独立 baseline。若为适配而非完整复现，明确保留/改变哪些组件。不得让一个方法生成 rationale、另一个只生成短答案，然后把所有差异归因于 probing 方法；生成内容变化也会改变 y、A 和纳入样本。

第一贡献建议具体化为“明确标签与样本选择、采用标准 probe 的诊断程序及其与既有特征方法的受控评价”。是否构成足够的方法贡献仍由导师判断，不把补表格当作已经证明创新。

### P0-2. 让图真正解释诊断和两阶段评估

位置：p2 Fig.1，源码第 48–74 行。

现图灰/白/蓝分类清楚且可读，但“extract/train”“select/predict”各自挤在同一框里。validation recovery outcomes 只在文字中出现，而执行两个动作的框位于 policy 之后，容易让读者混淆学习与测试顺序；最后 every failure 的范围也应明确为 retained policy-validation/test failures。

建议保留现总览图，增加一个小型诊断细节 panel（或重排为双 panel）：左侧为独立 A/S→真实标签 z；中间为 H→三类特征→标准 linear readout→预测分数 p；仅在训练端画 z→loss，在测试端不画 gold→prediction。把 probe-validation 的选层、policy-validation 的选阈值和 test 的离线双动作评估分开标注。两个动作都从同一原始 attempt 出发，不画成先 A 再 B。

这属于方法解释的修订，不要求现在确定 EOS、层数、token budget 或运行实验。

### P0-3. 将现有标签例子扩展为贯穿诊断过程的例子

位置：p2 III.A 的 Mira/Nero/Luma 段，以及 p4 EVAR 说明。

保留现有虚构事实与相同错误答案，改成紧凑对照表：q、C 中支持链、假设初始回答、独立 A/S、真值 EI/EU；再展示特征提取与训练好的 probe 产生预测分数的步骤。明确真值由外部审核给出，probe 可能预测错误；不要因为给了 C− 就给它预设高 EI 分数。

采用符号 p、阈值 τ 或明确标注“纯演示数值”，不能伪造 hidden vectors、准确率或恢复成功率。EVAR 段只说明允许如何核对与修正，保留可能两动作都失败的情况。这样例子回答“如何 diagnosis”，而不只回答“EI/EU 怎么定义”。

## P1 — 同轮完成的表达与事实修订

1. **压缩操作说明，突出设计理由。** p2–3 III.C 对 temperature、seed、候选 token 的解释偏教学；EOS/存储/冻结事项反复出现。正文保留固定条件、独立 preflight、禁止按 probe 效果选参数三个原则，细节指向协议附录。保留证据边界，但减少重复的 not frozen/not new 声明，腾出空间给近邻表和方法图。没有证据表明导师要求固定页数，不为凑页数删关键方法。
2. **将“增量信息”限定为受控读出下的增量预测价值。** post-answer 优于某个 pre-answer probe 不证明生成创造了新证据，也不等于条件互信息或因果机制。现有 confidence/lexical 控制不是完整 answer-text comparator；若声称内部状态超越可见答案内容，应明确一个同 q/C/y 信息可见范围的文本对照，或收窄主张。此处是待确认的比较说明，不在本轮扩展/实施实验。
3. **更新过时的实施状态。** p5–6 V.C 的“未验证模型运行”与现在的工程记录不再一致。建议只增加一两句：固定 Qwen2.5-7B-Instruct 的 NF4 工程检查已在个人 GPU 上通过短合成输入验证；正式 EI/EU 管线和研究结果仍未验证。来源 docs/model_checks/2026-09-09-smoke.json。不能把约 6.02 GiB 的短答案检查扩写为正式工作负载全部可行。
4. **把单人审核限制写进方法限制。** “independent annotation”应解释为标签不依赖 y/H（S）或构造条件（A），不等于独立多人审核。用户目前仅能单人审核，应简要承认残余记忆偏差和不确定样本排除；无需把尚未批准的 10 题/24 小时写进 proposal 正文。
5. **统一状态采集表述。** p2 的 collected during initial attempt 与后续草案建议的 post-generation full-forward recomputation 尚未统一。正式路径未决定时，正文可用 representations associated with the initial generated sequence，并说明在线 cached 与离线重算路径待验证/选择。不要在审稿修辞中偷偷冻结技术协议。

建议的中心表述（供下一版采用/调整，未写入原稿）：

> We adopt standard layer-wise probes to test a narrower diagnostic question: among independently verified incorrect attempts, do post-generation representations improve prediction of independently annotated evidence conditions over matched pre-answer and observable-feature baselines? The contribution sought is a controlled diagnostic evaluation and its recovery utility, rather than a new probing architecture.

## 图表、版式与暂不需要改的部分

- v1.3 六页均已查看；未见明显重叠、裁切、公式丢失或不可读图中文字。第 6 页开头承接 V.C 的两行后才是 Conclusion，属于可通过精简改善的分页问题，不是内容缺失。
- 当前 Fig.1 的灰色生成器来源、白色离线工具及蓝色研究程序说明已满足原始颜色疑问；增强内部运算图是对 C06/C10 的进一步回应，不应报告为“现图完全没有解释”。
- 当前没有实测曲线或结果表；proposal 无需制造这些内容。建议新增的是方法比较表、虚构案例表和诊断细节 panel。
- 标题、RQ1/RQ2、贡献的章节位置、EI/EU 非因果定义、C+/C− synthetic-shortcut 限制、A/B 配对比较、EVAR 非 retry/非显式错误反馈定义都应保留。
- 具体 EOS、层索引、审核题数、24 小时间隔、decoding 参数、恢复预算留给后续协议确认。暂停实验不妨碍现在修清概念和方法叙述。

## 下一版验收清单与交接

1. C03/C04：读者能在一个表中找到与三篇近邻工作的共享方法与不同研究检验，baseline 不重复。
2. C06/C08/C10：只看图和案例即可追踪真值 z 与预测 p 的不同来源、probe 如何学习及测试时可用输入。
3. 贡献写成具体方法/受控比较/恢复效用，既不把改标签包装成全新算法，也不退回只“提出问题”。
4. 工程状态和单人审核限制准确；开放参数集中列示；不声称导师已批准或研究结果已存在。
5. 如用户确认修改，再创建 v1.4、重新编译并逐页检查；本轮不改 v1.3 源文件/PDF、不运行实验、不 commit/push。
6. 后续助手先读本报告、AGENTS 和四份状态文档。只有用户确认恢复实验后才回到协议工作；不得把尚未答复的单人流程确认自动算作接受。用户拟更换的工作助手与研究 checkpoint 分开记录。

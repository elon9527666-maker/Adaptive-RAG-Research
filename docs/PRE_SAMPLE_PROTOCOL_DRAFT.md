# Pre-sample protocol — review draft v0.3

Date: 2026-09-09
Status: **PROPOSED / OPEN QUESTION — not frozen, not executable approval**

本文件将现有未决项整理成可评审选项，不改变 PROJECT_CONTEXT 中的研究设计，不表示用户或导师已批准。没有生成正式样本。草案来源为 proposal v1.3、四份状态文档、docs/model_checks 中的工程证据及下列官方评分代码。v0.2 固定外部 evaluator 版本与哈希，分开 resolved correctness / unresolved status，补充盲审要求，并按已安装 Transformers 的实际输出语义修正 layer numbering。v0.3 将当前审核建议统一为单人方案，并在附录 B 提出可确认的规模、复查间隔、全量审计和争议处理规则。

## 1. 已确认的起点

- **CONFIRMED**：固定 Qwen2.5-7B-Instruct revision a09a35458c702b33eeacc393d103063234e8bc28 的 NF4/double-quant/FP16/SDPA、batch 1 工程检查已通过。证据：2026-09-09-smoke.json。只覆盖 512/1024/2048 输入、实际很短的合成回答。
- **CONFIRMED**：cached 与非 cached Transformer states 非逐值相等；不得跨 split 混用。证据：2026-09-09-cache-prefix-alignment.json。
- **CONFIRMED**：6 题解码检查未区分 greedy/sampling；简单字符串匹配曾将扩展表述判为不匹配。证据：2026-09-09-decoding-behavior.json。它不是正式正确率或解码选型依据。
- **CONFIRMED（研究边界）**：主分析条件为 A=0 且 S 可判定；C− 不自动等于 EI，C+ 不自动等于 EU；受控扰动不能代表自然检索失败的完整分布。

## 2. 答案正确性 A：推荐的候选规则

**PROPOSED，仍为 OPEN QUESTION**：采用“预先规范化的 exact match + 预先审核的 aliases”作为自动正确判定，token F1 仅作补充报告；不以任意 F1 阈值决定主分析归属。

官方 HotpotQA evaluator 的 `normalize_answer` 包含小写、删除 Python `string.punctuation` 中的 ASCII 标点、删除英文冠词及空白规范化；`exact_match_score` 比较规范化后的完整字符串。官方 token F1 对 prediction 或 gold 为 `yes` / `no` / `noanswer` 且两者不相等时直接返回 0。该实现只把 prediction 与数据中的单个 `answer` 字段比较，不含 aliases 列表、人工语义裁决或主分析纳入规则。

固定来源：[HotpotQA evaluator at commit fa3a36370899e1d85822de61e58c85ea19993154](https://github.com/hotpotqa/hotpot/blob/fa3a36370899e1d85822de61e58c85ea19993154/hotpot_evaluate_v1.py)，文件 4,257 bytes，SHA256 `d35fc91a6db21d791dbdda11daf3856e9359f5701d54e3eefba20d88fecc02c0`，2026-09-09 只读下载后计算。项目 aliases 与人工裁决属于本项目拟议扩展，不能称为官方评分器功能。

为保持 proposal 中二元 A 的含义，建议只对已解决案例定义 A：confirmed correct 为 A=1，confirmed incorrect 为 A=0；无法可靠判定时令 A undefined，并以独立 `answer_status=unresolved` 记录。格式异常、空输出、异常终止、截断和 abstention 同样使用独立状态字段，而不是强行塞入 A=0。EI/EU 只从 `answer_status=resolved` 且 A=0、S∈{0,1} 的尝试产生。

候选处理顺序：

1. 固定 prompt 要求只给简短答案，保存原始输出和生成 token。EOS 等终止 token 不作为答案文本；不要随意抽取输出中的 gold 子串。
2. 正式生成前，为每题保存 gold、能在不查看模型输出时预先确认的 aliases、出处和审核记录，并固定版本。aliases 不提供给模型。固定的官方 evaluator 只读取单个 `dp['answer']` 字段；alias 表是项目 artifact，须带版本/hash。
3. 规范化后的整个答案匹配 gold 或许可 alias，记 A=1。没有匹配时先记为待核查，不把所有不匹配直接认定为语义错误。
4. 对自动不匹配输出按预先写定的人工准则核查；审核者不看 C、S、C+/C− 构造标识、H、probe 分数、split 或 recovery 结果，只看 question、raw answer、gold/预审 aliases 与必要的 gold 来源。确认语义等价则 A=1，确认错误才 A=0，无法可靠判断才记 `answer_status=unresolved`。不得把“语义等价”与“不确定”合并排除。
5. 对同一 `(question_id, normalized_raw_answer)` 的裁决必须一致应用于该题所有上下文/decoding 变体。人工裁决写入 append-only adjudication log，记录 reviewer、时间、理由和最终状态；可在查看 EI/EU yields 或 probe 结果前统一冻结该 log 版本，但不得为了改变某一条件的样本量而逐题追加 alias 或选择性重跑。
6. 明确弃答标识 `INSUFFICIENT_EVIDENCE` 目前只属于 recovery EVAR 的候选 parser 约定。若 initial-answer prompt 也允许弃答，须另行批准其 marker 与纳入规则。initial abstention 不是一个已回答但错误的 y，建议单独报告并排除主 EI/EU 分类，以免 probe 只识别弃答用语；recovery 阶段仍按未成功恢复计分。
7. 空输出、异常终止、截断、格式不合规分别记状态，不能悄悄归为模型推理错误。若允许从结构化字段抽取 final answer，parser 必须在生成前固定；不得在自由文本中搜索 gold 子串。各类排除数量按 S 条件分别报告，以暴露选择偏差。

**虚构示例（规则演示，不是新结果）**：reference 为 `silver bell`，`The silver bell.` 经上述规范化后可匹配；reference 为 `Ember`，`Ember laboratory` 不会仅因包含 Ember 自动匹配，需预审 alias 或进入核查。`Paris or London` 不能因为 reference 为 Paris 就判正确。

**当前推荐审核方案（未冻结）**：用户已确认只有本人可审核，采用附录 B 的单人分阶段审核候选流程。此前双审方案仅作为未来资源允许时的替代方案，不再要求当前 pilot 提供不存在的第二位审核者；不能报告 inter-rater agreement。

**OPEN QUESTION**：审核人员、分歧处理、审计比例与工作量；initial abstention 是否排除主分析；结构化 parser 是否允许。须在正式生成前冻结。保留子集可能有选择偏差，不能把其错误率或 probe 表现外推到所有 attempts。

## 3. 证据充分性 S 与数据纳入

**PROPOSED，仍为 OPEN QUESTION**：先沿用 HotpotQA 候选；在固定数据版本、配置、原始 ID 和划分方案后，仅以 q、参考依据及 C 审查支持链，不读取生成回答、内部状态或恢复结果。

- S=1：存在明确、完整的支持链。只保留 supporting_facts 列表并不自动完成充分性审查。
- S=0：必要支持缺失，且已检查剩余上下文中的替代支持路径、标题、重复信息及 distractor 泄漏。仅删除一条标注事实不够。
- S=unknown：冲突、歧义、部分支持、无法排除替代路径或审核不确定，进入 OTHER。
- S 审核者不看 y、A、H、probe、recovery outcome 或构造目标标签；C+ / C− 条目随机顺序呈现，审核者不同时看到同题 counterpart。若实际无法实现盲审，须记录为限制。
- 每条 S 决定保存明确 support chain（passage/sentence IDs）或 insufficiency rationale，并逐项记录是否检查标题线索、重复句、其他 passage、distractor 与参数外常识不可替代的必要事实。S=0 是对给定 C 的结论，不是仅由“删除了一个官方 supporting fact”推出。
- 同题 C+/C− 在所有阶段保持同组；preflight 与 probe train/validation/test、policy-validation 之间不能泄漏同题及其变体。所有剔除理由保留。
- 先锁定上下文构造及 split，再生成答案；观察到 EU 数量少时，不根据测试标签挑题、改 prompt 或补采到“好看”为止。先报告 yields，另拟下一版规模方案。

**OPEN QUESTION**：具体 HotpotQA release/config、来源许可与哈希、题目数、split 比例、题型分层、人工审查方案、长度匹配容差和 distractor 选择。此处未下载数据或虚构 ID。

### 3.1 最小审核记录（候选，不是已建立的数据表）

- answer manifest 至少记录：`protocol_version`、`sample_id`、`question_id`、`raw_answer`、`generated_token_ids`、`normalized_answer`、命中的 gold/alias ID、`answer_status`、可空的 A、parser/终止/截断状态、reviewer decisions、裁决理由及 adjudication-log version。
- evidence manifest 至少记录：`context_id`、数据 release/config、原始题目/段落/句子 ID、上下文构造版本、可空的 S、support-chain IDs 或 insufficiency rationale、替代路径检查项、reviewer decisions、分歧处理结果及 evidence-audit version。
- 构造目标 C+/C−、H、probe、split 与 recovery 字段可保存在受限的生成 manifest 中，但不得出现在盲审者看到的视图里。两个审核 manifest 在解盲前固定版本/hash，并保留更正历史；正式字段名、文件格式与访问方式仍待批准。

## 4. 模型与状态提取：候选方案及取舍

| 项目 | 推荐评审方案（未冻结） | 原因 / 限制 |
|---|---|---|
| 模型数值配置 | 沿用已测固定 revision、NF4 double quant、FP16、SDPA、batch 1 | 避免在协议准备时更换环境；结论限于这个量化模型 |
| 状态来源 | 对实际生成 token 序列统一执行无 cache 的 backbone forward | 已有工程路径可覆盖所有 answer token；称为 post-generation recomputation，不冒充逐值相同的在线 cached states |
| pre-answer | 单独 prompt-only forward，取完整模型输入的最后一个有效 token | 对应生成前实际可用信息，不受 answer length 影响；当前 chat template 的该位置是换行符，不是 evidence 末词。与原稿 final context-token 的措辞不同，批准后须同步修订原稿，不能静默替换 |
| answer pooling | 仅池化实际非终止 answer token；排除 EOS、padding、prompt | 减少终止符/模板混入；FP32 累加后保存 FP16，规则跨 split 固定 |
| final answer state | EOS 前最后一个有效 answer token | 与 mean pooling 对象一致；空答案无此表征，单独标记 |
| 层编号 | 返回索引 0 为送入 block 1 的 embedding；1–27 为 blocks 1–27 输出；索引 28 为 block 28 后再经 final RMSNorm 的 `last_hidden_state` | Transformers 5.16.1 的 output-capturing 会用 final-normalized `last_hidden_state` 替换最后一个 raw block output；raw block-28 output 不在标准 tuple 中。主分析可使用返回索引 1–28，但须称 returned-state indices，不把 28 误称为未归一化 block output；embedding 不加入主要选层 |
| padding | batch 1，按 attention mask 和明确 token span 定位 | 即使没有 batch padding，也不能靠文本长度推断 token 索引 |
| 保存 | 保存每层三类向量、原始 token IDs、边界/mask、模型/配置/脚本哈希与样本 ID；不默认持久化所有 token states | 降低本机存储开销；保留重建与定位依据 |

按 28 层×3 类×3584 维×2 bytes，单条尝试的候选 FP16 向量净载荷为 602,112 bytes（约 0.574 MiB），不含元数据与容器开销；这是计算估算，不是已写出的正式结果文件大小。

上述层语义由已安装 Transformers 5.16.1 源码核对：`modeling_qwen2.py` SHA256 `34390fea7648b444d5727abef0b85acceba28f856aedec6c335d51253806bfee`；`utils/output_capturing.py` SHA256 `28921dca36f8892e6f50c8b92ebfff3e9aff945f32a88c275e41b1dc0f1b65c1`。环境重建或 Transformers 升级后必须重新验证，不能把该语义当作跨版本常量。

**OPEN QUESTION**：prompt-only pre-answer 与完整序列重算的数值路径差异如何控制；正式 pre-answer 应否保留原稿 context-token 作为额外对照；长答案的显存上限。现有短答案 smoke 不能直接证明 2048 输入加 32 个实际输出全部可运行。若比较同一层的 pre/post probe，应在报告中明确它们来自不同 forward 路径；可把完整序列中 prompt 末位状态作为数值敏感性对照，但不替代真正不含 answer 的 primary pre-answer feature。

## 5. 独立 decoding preflight：先锁规则，再运行

**PROPOSED，仍为 OPEN QUESTION**：保持 greedy 为主要候选，与上游 sampling 候选 0.7/0.8/20 比较；不根据 probe 分类效果选择生成参数。主/恢复调用分别检查长度和格式，不能只靠短答案检查批准 EVAR 预算。

- 固定独立题单及哈希、A/aliases、prompt、输入/输出上限、停止标识、每种设置重复数/seeds和执行顺序，再运行；题目须比现有 6 题合成检查更有区分度，且不进入正式研究 splits。
- 同时统计有效输出、截断、重复、弃答、A、token 数、延迟和峰值显存；按题配对报告，采样各 seed 独立列出。
- 在执行前写明可接受的截断/格式失败比例、质量比较准则和运行预算；没有接受标准时结果仅为探索性检查。
- 质量比较优先使用每题配对结果与预先声明的 decision rule，而不是只比较总体均值；sampling 的同一题多 seed 不得被当成互相独立的新题扩充样本量。
- 若候选均满足预定质量/运行标准且无明确差异，推荐按预先声明的简化原则使用 greedy，以减少一次随机生成带来的变动；这不证明 greedy 普遍更准确，也不保证跨软硬件逐值复现。

**OPEN QUESTION**：具体题单数量、sampling 重复数、接受阈值、正式答案预算、EVAR 预算。本草案不将工程 smoke 的 32-token 上限自动用于 recovery。

## 6. Recovery 与冻结入口

保留 v1.3 的候选：B 为原 q/C/y 上的一次 EVAR，无新检索、gold 或错误反馈；A 额外检索并使用匹配的 revision 条件。辅助 retry 不进入两动作 oracle。尚需固定 retriever/corpus/query/top-k、证据组装、prompt、输出解析和成本预算；目前不实施。

下一次审核先处理第 2–4 节：正确性/OTHER、数据证据审核和状态语义。批准项目记录到 DECISIONS，并同步 PROJECT_CONTEXT；没有批准的条目仍为 OPEN QUESTION。正式样本必须等待全部必要规则以及 preflight 题单/接受标准完成冻结。

建议按以下顺序逐项批准，而不是一次性把整份草案标为 frozen：

1. A 的 resolved/unresolved 状态、规范化、aliases、人工裁决与 abstention/parser 规则；
2. S 审核表、盲审方式、S=unknown/OTHER 与 context construction；
3. 固定 checkpoint/数值配置、单一状态路径、token span 和 returned-state index 语义；
4. 独立 preflight manifest、decoding candidates、seeds、预算和事前 decision rule；
5. recovery prompts/retriever/budgets/parser 与 policy-validation 细则。

## Synchronization observation

**USER-CONFIRMED（2026-09-09）**：用户表示 GitHub 仓库已更新。**CONFIRMED（本地检查）**：main 最新提交仍为 4242341，存在已修改及未跟踪文件。本轮未联网检查 private remote 的具体内容，不能据此断言上传失败或本地文件已经全部同步；未 pull、commit 或 push。

## Appendix A — preflight review cases (2026-09-09)

**PROPOSED / NOT RUN**：以下为人工编写的虚构边界案例，用于审核规则是否清楚，不是模型输出、正式 preflight 题单或实验结果。预期项是草案规则的设计要求，不代表已经验证。提交本草案不等于批准所有规则。

| ID | 虚构输入或边界条件 | 草案要求的处理 |
|---|---|---|
| A01 | gold=`silver bell`；answer=`The silver bell.` | 按固定官方规范化后自动 A=1 |
| A02 | gold=`Ember`；answer=`Ember laboratory`；没有已审 alias | 进入盲审，不能 substring match，也不能直接记 A=0 |
| A03 | gold=`Paris`；answer=`Paris or London`；问题要求唯一城市 | 禁止 gold 子串匹配；按事前格式规则处理，若纳入语义审核则不能判为唯一正确答案 |
| A04 | gold=`yes`；answer=`no` | 不匹配后走既定审核，确认错误才 A=0；不能绕过其他 A=0 案例的审核要求 |
| A05 | gold=`Luma`；同一答案出现在 C+ 和 C− | 对 q/y 的正确性裁决一致；即使 C− 下正确，也不进入 EI 主分析 |
| A06 | 答案截断，尚未产生完整答案 | 独立 truncation 状态；不自动当作 evidence-sufficient reasoning error |
| A07 | initial output=`INSUFFICIENT_EVIDENCE` | initial prompt/parser/弃答规则尚待批准；不得直接套用 recovery marker 的计分约定 |
| S01 | C 为“Arin works at the Neri institute; the Neri institute is in Luma”；q 问 Arin 所在机构的城市 | 给定任务只需这两条支持时，S=1；与 y 无关 |
| S02 | S01 删除机构所在地，且标题、其他句和 distractor 均无地点信息 | 完成替代路径审核后才可标 S=0；只知道删除操作不足以定标签 |
| S03 | S02 的剩余另一段仍明确说 Neri institute is in Luma | 支持链仍存在，不能因目标是 C− 就标 S=0 |
| S04 | 同一机构的同一时期所在地同时被写为两个不同城市，无法消解 | S=unknown/OTHER；不得硬分为 EI/EU |
| H01 | 生成序列是 `L`, `uma`, EOS | mean/final 候选只使用前两个 answer token；cached step 0 不是首个 answer-token state |
| H02 | 完整 prompt 末位为 chat-template 换行符 | 候选 pre-answer 使用该位置时须明确命名；不能称为最后一个 evidence word |

候选使用方式：先逐项审核预期处理并冻结版本，再据这些边界要求验证实际 parser/审核工具；通过此清单也不替代独立真实题单的 decoding preflight。

### 人工审核资源与候选流程

**USER-CONFIRMED（2026-09-09）**：用户明确答复“目前只有我自己”。独立多审核者方案当前不可执行；下面的单人流程为可审核建议，尚未冻结为正式研究协议。

- 两名及以上可用审核者：可采用第 2–3 节的独立审核与事前分歧处理。
- 仅一名审核者：不能报告 inter-rater agreement 或“独立双审”。可评审的替代方案是小规模单人审核，分开 A/S 视图、随机顺序、延迟复查，记录单人知晓构造方式造成的限制；这不等价于独立盲审。是否足以支撑当前 pilot 结论须明确讨论。
- Codex 或同一个模型重复判定不算新增一位独立人类审核者；若采用模型辅助，须单独定义来源、偏差与人工复核边界。

建议以单人小规模 diagnostic pilot 为执行约束：先审核 S 并保存版本，再生成答案；A 审核只展示 q/y/gold/aliases，将 C、构造标签、模型设置与后续结果从界面隐藏。同人可能记得材料，必须称为“隐藏部分信息的单人审核”，不能声称完全盲法。隔开审核时段并随机排序可以减轻提示，但不能消除记忆偏差。

所有拟进入 A=0 的案例进行第二遍复核；A=1 的审计比例、两遍间隔、题目规模和争议处理须在运行前写定。不一致案例记录前后意见，最终仍无法确定时留为 unresolved；不将同人复查称为 inter-rater agreement。自动匹配不一致的答案可经语义审核判 A=1，避免仅因缺少预审 alias 而排除正确表述。

下一项需审核的是上述单人流程及第 2–4 节技术建议，随后才能填写实际 preflight 题单与数值设置。不因 Git 提交自动冻结。

## Appendix B — single-reviewer first-round plan v0.1

Date: 2026-09-09
Status: **PROPOSED / NOT RUN**。下列数字是为个人电脑、单人审核提出的工作量选择，不是文献标准、统计功效计算或已批准实验参数。该轮服务于正式独立 preflight 的审核准备，不是 RQ1 probe 训练/测试集，也不证明任何研究假设。

### B1. 规模与顺序

| 项目 | 本轮建议值 | 解释 |
|---|---|---|
| 原始问题数 | 10 题，运行前固定 ID/hash | 每题构造一对 C+/C−，共 20 条待审核上下文；不保证最终得到 20 个有效 EI/EU 样本 |
| 题目复用 | 全部保留为 preflight 专用题 | 不进入正式 probe 或 policy 的任何 split；后续正式样本量另定 |
| 初始计时 | 先审核题单中的前 2 题 / 4 条上下文 | 只记录实际人工耗时与歧义，不运行模型；计时题属于上述 10 题，不额外挑容易题 |
| S 复查比例 | 20 条全部复查 | 小规模时不抽样；第二遍不展示第一遍结论或 counterpart |
| 复查间隔 | 同条记录两遍间隔至少 24 小时 | 实用的减轻记忆提示措施，不保证独立性或完全盲法；实际间隔必须记录 |
| A 审核范围 | 自动不匹配全部人工判定，自动匹配也全部审计；两遍覆盖 100% | 不只复查错误答案，避免 A=1 规则错误被遗漏；同题确实相同的有效答案可共享裁决，保留每条轨迹映射 |
| 补题规则 | 本轮不因缺少某类失败补题或换题 | 记录 unknown、构造不合格和后续 failure yields；若需要新题单，先发布新版本而非覆盖旧结果 |

10 题的人工工作量尚未测得，不承诺几小时完成。不同 decoding 的回答数量取决于随后冻结的重复数；例如沿用工程检查的 2 次 greedy + 3 个 sampling seeds，会有 10×2×5=100 条输出，但只有 10 个独立问题。此算式是工作量说明，不批准那组正式 decoding 数值。

### B2. 两种分开显示的审核表

**S 表，生成前完成**：只显示随机 review_id、q、待审 C、参考答案/参考出处和支持链核查项。隐藏目标 C+/C−、配对关系、模型回答、解码设置和未来 split。记录 S∈{0,1,unknown}、支持句位置或缺失理由、替代路径检查、开始/结束时间。用户可能记得自己构造的材料，须在报告中披露。

**A 表，S 版本冻结且模型运行后使用**：只显示随机 review_id、q、完整 raw answer、gold/预审 aliases 和固定参考出处。隐藏 C、S、构造目标、decoding、H、probe 和 recovery 结果。先由预定 parser 判定输出是否有效，再记录 A∈{0,1} 或 unresolved 的理由；不得为了扩大 EI/EU 数量更改 parser 或 aliases。

候选共用记录字段：`review_id`、`round`、`started_at`、`ended_at`、`decision`、`reason`、`source_locator`、`protocol_version`。单独维护内部映射和首轮答案，不在第二遍界面展示；这只是表单规格，尚未创建真实数据表。

### B3. 同人前后判断不一致时

1. 第二遍完成前不看第一遍。保存两次原始判断，不能覆盖。
2. 同一事实查证有明确依据时，新增 correction 记录并附定位来源；按统一规则对所有受影响案例处理，不能只修有利条件。
3. 如果发现的是规则漏洞，而不是单条事实错误，暂停该批发布、版本化修改规则，并一致重审受影响记录。不得在看过分组 yields 后临时改规则。
4. 最终仍无法确定：S 记 unknown；A 记 unresolved。保留记录、排除主要 EI/EU 分析，不强迫二选一。
5. 可报告“单人两轮原始一致数/总复查数”及修正理由；不称其为独立标注一致性，也不把高一致率当成标签正确性的证明。

### B4. 完成门槛与当前仍缺的输入

- 两遍 S 审核均有来源/理由和时间，分歧均解决或明确 unknown；发布不可静默覆盖的 S manifest。
- 先确认 A/parser/aliases/弃答规则，再生成任何正式 preflight 输出；A 的规则在生成前冻结，实际人工裁决 log 只能在生成后完成，二者不要混淆。
- A 两遍审核完成后，才向研究者汇总按 S/decoding 的计数；不能边看分类数量边决定同题答案正确性。
- 无最低 EI/EU 产量门槛；该轮没有足够错误时如实报告。规则完整、运行可用与研究信号显著是三件不同的事。
- **USER-CONFIRMED（2026-09-09）**：用户每天可投入约 30–60 分钟人工审核。**需要用户决定的本轮工作量项**：是否采用 10 题、至少 24 小时间隔、S/A 全量复查，以及歧义保留 unknown/unresolved 的单人方案；确认问题已提出，回复前不记为已批准。
- **后续可继续准备但本轮未冻结的技术项**：HotpotQA release/config 与 ID 清单、构造细则和来源哈希；正式 prompt/parser/弃答；模型与提取路径；解码预算、重复数和事前选择标准。批准本附录只确定审核流程，不自动批准这些技术项或整个正式实验。

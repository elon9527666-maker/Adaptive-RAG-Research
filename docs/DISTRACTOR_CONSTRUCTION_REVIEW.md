# Distractor construction review and draft protocol

Date: 2026-09-10
Status: source-backed methodological review; proposed protocol, not frozen or executed.


**2026-09-10 后续补查修正**：已有更直接的 similar work，见第 9 节 SURE-RAG、The Distracting Effect、MuSiQue 和 Lat-Defuse。前文 BM25/数值表是资源导向的候选草案，不是已完成近邻比较后确定的最优或唯一方案。先比较现成构造及可复现性，再确认最终 mining 方法；所有原有未决状态保持。

**v1.6pro 落实记录（2026-09-10）**：本报告对 v1.5 的原文审阅和前期建议保留为历史依据。当前源稿已在 proposal/v1.6pro/ 重写构造段，采用来源保真 passage-level 的可审核提案、独立构造校准、完整 B+d 审核和 surface audit；未冻结实际 miner/数值/审核流程。BM25 不作为唯一或最优方案，细节见该目录 SOURCE_AUDIT 和 OPEN_ITEMS。没有真实样本或 PDF。

**后续 PDF 复查（2026-09-10）**：用户提供的 v1.6pro 已逐页检查并归档，具体未决图示/排版问题见 PDF_REVIEW_v1.6pro.md；此前 source-only 记录保留为历史。

## 结论与证据层次

现稿有正确的原则，但还不是可复现的 distractor construction protocol。建议从固定同源语料检索真实、相关的候选，经去重、表面线索匹配及完整上下文充分性审核后接受。DPR 的 hard-negative mining 是候选获取方法，不是 S(q,C−)=0 的证明。

- **CONFIRMED — proposal 已写明**：v1.5 的 Evidence Construction and Eligibility 三段（当前源码行 79–84）规定 C+ 保留支持，C− 删除 necessary supporting fact 并以 length-matched distractor 替换；保持文档数和近似长度；检查重复信息、标题、替代支持链和 distractor 泄漏；不确定项排除；生成后分别判 A，只有错误 attempts 进入主分析。
- **CONFIRMED — 现有开放项**：PRE_SAMPLE_PROTOCOL_DRAFT.md 第 3 节将语料版本、长度容差和 distractor 选择列为 OPEN QUESTION，要求 S 审核不看 y/A/H、构造标签或 recovery；没有指定候选产生器。
- **USER-CONFIRMED — 本轮目标**：要 relevant but non-supporting / hard distractors；不主动加入错误、冲突或伪造事实；不恢复被删必要关系，不形成完整 alternative support chain。
- **PROPOSED — 本报告建议**：BM25 候选挖掘、替换单位、筛选门槛、审核次序和下面的英文段落均为待确认方案。它们不是既有文献的统一标准，不表示正式样本获准生成。

这里的 hard 指检索相关性高、难以仅凭主题或表面形式排除，不声称已证明会使待测 LLM 答错。总体研究仍是 controlled diagnostic pilot，不是自然检索失败分布的完整模拟。

## 1. 现稿的具体缺口

1. 未定义候选语料、检索 query、排序器、候选数量、过滤方式和无候选时怎么办。
2. necessary fact 是语义关系，HotpotQA supporting_facts 是句子索引，retrieval passage 是段落。三者不是同一单位。删一句再放入一段可能改变句数、来源结构甚至剩余事实。
3. “不包含答案”不等于不支持：桥接段落可以不含最终答案却与剩余上下文连成完整链；反过来答案词可以偶然出现而没有所需关系。
4. 原始 supporting_facts 未必列出上下文中全部支持路径；只删一个标注句并不保证断链。
5. length-matched 没有 tokenizer、容差和统计审计；标题、实体分布、段落位置和异源拼接仍可能泄漏条件。
6. 不能用待测模型答错、置信度下降或 probe 分数来挑候选。否则构造依赖被解释的响应，改变本研究的独立标签设计。
7. 单人审核无法给出无误的语义保证。应把“保证 S=0”落实为严格的接收条件、有证据的审核和 unknown 排除，而不是宣称自动过滤已形式化证明所有自然语言推理路径都不存在。

## 2. 外部文献：可以借什么，不能直接移植什么

以下是本轮读取原文后归纳的已有做法；最后一列是本项目的方法学判断。

| 文献 | 已有做法及定位 | 对本项目的适用范围 |
|---|---|---|
| [DPR, Karpukhin et al., EMNLP 2020](https://aclanthology.org/2020.emnlp-main.550.pdf), §3.2/§5.2 | 使用 BM25 高排位且不含答案字符串的 passages 作为 hard negatives，参与检索器训练。 | 借鉴 retrieval-based candidate mining；无需为此训练 DPR。答案字符串过滤不能直接作为多跳 S 标签。 |
| [HotpotQA, Yang et al., EMNLP 2018](https://aclanthology.org/D18-1259.pdf), §3 | 用 question 查询 bigram TF-IDF，取 8 个 Wikipedia distractor 段落，与 2 个 gold 段落混合打乱。 | 支持从真实同源语料检索相关干扰。原有 distractor 名称不保证它在删减后的组合中无替代支持。 |
| [RocketQA, Qu et al., NAACL 2021](https://aclanthology.org/2021.naacl-main.466.pdf), §3 | 对高排位候选做 cross-encoder 去噪，排除可能的未标注正例。 | 借鉴“挖掘与验证分离”；相关性 cross-encoder 不能代替完整多跳上下文审核。其数值阈值不能照搬。 |
| [MuSiQue, Trivedi et al., TACL 2022](https://aclanthology.org/2022.tacl-1.31.pdf), §5 S6/S8 | 从其他问题的支持段落检索 distractors；构造不可回答对应项时，使一个子问题的答案不出现在上下文段落中。 | 借鉴按依赖链检查不可回答，而非只信原始支持标注。其删除实体线索的规则不能原样用于这里的 entity matching；也不据此更换本项目 dataset。 |
| [Sufficient Context, Joren et al., ICLR 2025](https://arxiv.org/html/2411.06037v3), §3 | 对完整 q,C 判断是否足以回答；多跳组合允许，但不能凭空补关系。定义可接受上下文支持的事实性错误答案。 | 借鉴 context-level sufficiency review；本项目对无冲突、参考支持和 OTHER 的处理更窄，不能声称完全沿用其定义或用 autorater 输出保证真值。 |
| [The Power of Noise, Cuconasu et al., SIGIR 2024](https://arxiv.org/abs/2401.14887) | 分析 passage 类型、数量和位置对 RAG 的影响，区分高排位干扰与随机噪声的作用。 | 不将任意随机无关文本视为相关 hard distractor 的等价替代；匹配位置、数量并记录相关性。 |
| [The Distracting Effect, Amiraz et al., ACL 2025](https://aclanthology.org/2025.acl-long.892.pdf), §3 | 按模型非弃答倾向量化 distraction，研究检索、answer-skewed retrieval 和生成型候选。 | 与本项目的 retrieval-hard 定义分开。这里不按待测 LLM 的 distraction 分数挑数据，也不照搬其生成/假设/冲突类别。 |
| [Avoiding Reasoning Shortcuts, Jiang & Bansal, ACL 2019](https://aclanthology.org/P19-1262.pdf), §2 | AddDoc 改写答案和桥接实体，并控制文档数量及标题关联线索。 | 借鉴 shortcut 审计与标题线索警示；其人工改写事实不是当前用户要求的原生、无伪造干扰来源。 |

补充依据：[Min et al., ACL 2019](https://aclanthology.org/P19-1416.pdf) 分析 HotpotQA 中的单跳捷径，说明不能将标注为多跳自动当作每条支持都必要。这些来源支持若干构造环节；没有一篇可以直接提供本项目全部接收条件的保证。

## 3. 必须先明确替换单位

**推荐的可实施主方案：完整 passage 一对一替换。**

将 C+ 视为有序 passages；选取含一个已审核必要关系 f 的 supporting passage p*，保留其余 B。定义：

    C+ = insert_at_slot(B, p*)
    C− = insert_at_slot(B, d)

要求：S(q,C+)=1；移除 p* 后的 B 已失去完整支持；加入 d 后仍无完整支持。d 不重建 f，也不提供绕开 f 的答题路径。

使用真实 d 的标题和正文；其余段落、位置和格式不变。这样可以自然保持 passage 数和来源完整性。HotpotQA 的段落记录不等于任意长度的整篇 Wikipedia 文档；应在稿中清楚说明计数单位。若每个槽来自不同文章，要求 d 的文章 ID 不在 B 内，可同时保持 unique-source count。

**重要取舍**：这是 passage-level evidence perturbation，替换可能移走 f 以外的事实，不能继续宣称“只改变一条 fact”或只隔离一个原子因果变量。记录所有一并移除的关系；若破坏多个必要环节或可读性导致解释不清，剔除。

若坚持 sentence-level 最小改动：限定删去一个完整句子，再用同单位、来源可追溯的原文句子替换；同一原始文章内的候选优先，所有其他句子不变。找不到合适句子就排除该题。不能把其他文章的句子悄悄挂在原文章标题下，也不能将句子方案与段落方案混在同一未分层的主分析中。是否改为 passage-level 是本报告的主要 OPEN QUESTION。

## 4. 候选来源与 mining

推荐先使用固定 HotpotQA release 对应的 Wikipedia paragraph corpus。若全库准备超出本机资源，可明确采用 HotpotQA 已发布训练 contexts 去重后的静态子语料；它与 full-Wikipedia retrieval 不同，必须记录覆盖范围。该选择不会要求训练新检索器或下载新 7B 模型。

主实现候选为 CPU 上的 BM25。检索只使用 q；首版不把 gold answer、待删除事实文本、待测模型答案或 hidden states 放入 query。利用候选与 q 的实际实体/主题关系检查检索结果；若以后增加由保留上下文产生的实体 query，作为新协议版本记录。

如果 C+ 已经使用 HotpotQA 的 2 gold + 8 distractors，那么原有 8 个已在 B 或 C+ 中，不能再次填入替换槽导致重复。需要从更大的固定 corpus 取不在当前上下文中的候选。若采用更短的 C+，必须先固定两条件一致的构造规则并重新审核 S(C+)；不得仅在 C− 中缩短背景。

候选 pool 可含其他问题的支持段落，但“是其他题的正例”不能推出“是本题的负例”。不使用 held-out QA labels 来训练或调参检索器；固定公共语料可以供所有 query 使用，这不等于问题泄漏。另行记录 source/paragraph 跨 probe splits 的重复，不能把 question-disjoint 宣称成 document-disjoint。

**为何首选检索而非 LLM 自由生成（本项目建议）**：原文可定位、减少只出现在 C− 中的生成文风及无意伪造；候选获取不依赖待测模型。检索也可能带回真实支持、旧版本矛盾或标题线索，仍需审核。LLM 可在未来已批准的流程中辅助指出疑似泄漏，不能独自签发 S=0，当前主方案不使用它改写事实或补长度。

## 5. 可执行的 draft protocol

以下顺序和默认值构成可供实施评审的版本，不是当前冻结参数。先用独立构造校准题检验候选产出与人工负担，再一次性固定；不根据正式 probe/test 表现调参。

### P0 — 固定资源和审核规范

记录 dataset release/split/hash、paragraph corpus 清单/hash、source ID/title、retriever 实现/版本及 tokenizer/stop-list、研究 tokenizer revision、长度上限和 seed。A 与 S 的 rubric 仍需按已有草案独立冻结。校准题不进入正式 research splits。

下面是**项目建议默认值**，不是 DPR/HotpotQA 的标准：

| 选择 | Draft default |
|---|---|
| 替换单位 | 1 个完整 paragraph slot |
| 检索 | q 原文；BM25 k1=1.2、b=0.75；title+body 均索引一次，分词/停词清单固定 |
| 候选 pool | top-100；排除去重、已在当前上下文和已知恢复支持的项后筛选，不将过滤后名次伪装为原始排名 |
| 相关性 | 原始 BM25 排名进入 top-100，且人工确认同一 query/bridge entity 或明确主题关系；同名字但不同实体不算通过 |
| 长度 | slot token 相对差 ≤20%，完整渲染 context token 相对差 ≤5%；分母分别为 p* 和 C+ |
| lexical overlap | q 与完整 context 的 content-token Jaccard 差绝对值 ≤0.05；同时记录替换 slot 的 overlap，不宣称完全相同 |
| 关键实体 | 固定 query-entity 表在两条件的出现指示向量一致；gold/预审 alias 在完整 context 的出现指示一致；桥接实体单列，不机械删除全部出现 |
| 来源/位置 | passage count、distinct-source count、被替换 slot 位置相同；d 用真实标题且 source 不重复；共享背景字节不变 |
| 人工候选上限 | 对每题最多深入审核 5 个通过表面条件的候选，按长度差、overlap 差、原始 rank、source ID 依次排序，接受第一个完整通过者；无通过项就记录并排除，不循环到模型答错 |

词汇统计使用冻结的 Unicode 规范化、大小写规则、词边界分词与停词清单；不要以删除否定/数字/实体后的相似性替代语义审查。BM25 和词汇统计可有不同分词器，但必须分别存版本。长度按真正送入模型的 title/header/body/template 计算，不能只比空格单词数。不能用重复句、空白、特殊占位 token 或 LLM 补写文本硬凑长度。

这些门槛可能导致很多题被剔除，尤其 answer/alias presence matching。应报告真实 yield；不得因样本不足在正式 test 上偷偷放宽。数字最终仍需确认。entity/topic/style 不可能被一个标量完整控制，下面的审核与分布报告是必需补充。

### P1 — 审核 C+ 与必要环节

保存 q、gold 和预审 aliases，仅在离线构造/标注中使用。逐条写出支持链：subject/relation/object、对应 source/句号、允许的组合推理。单独验证 C+ 可从显式上下文得到参考答案。

优先寻找移去某个 passage 即断开一个必要环节、而最终答案表面词仍留在 B 的题，以减轻答案词消失捷径。这是样本适用范围限制，不保证每题可满足，也不自动把所有 bridge questions 视为合格。对 comparison、yes/no、多个别名及复杂时间关系使用各自明确的关系检查；不能用 answer-string 策略判断 yes/no 是否有证据。

原始 supporting_facts 仅是审查起点。若 B 仍有完整链、标题直接给答案、或知识缺口不明确，则当前 p* 不合格；不能直接将 B 标为 S=0。

### P2 — 检索与自动标记

从冻结语料取 top-100，保留所有原始排名与原文。检查 exact/near duplicates、同页重复、缺失 source、格式、query 实体/主题、长度和 overlap。

搜索 f 中实体及关系的同义表达、gold/aliases、中间节点、数字/日期单位、别名/同位语/标题。命中是需要语义检查的警报，不是标签；未命中也不是通过证明。不把所有 gold 字符串出现的候选一律删除，否则容易制造 C− 特有的答案实体缺失线索。

### P3 — 审查 candidate 单独与组合后的内容

对候选 d 与整体 B+d 做两层检查：

1. d 是否直接或通过改写/单位换算等恢复 f？
2. d 与 B 是否通过桥接实体、别名、同位语、指代、标题、日期/比较关系连出完整支持？
3. 是否绕开原 f，提供另一条到参考答案的路径？
4. 是否形成对另一个答案的完整支持、冲突或时间版本不一致？这不是合格的“无冲突证据不足”，排除或 OTHER。
5. 是否只因读取者借用了外部专门事实，才看起来能补全？本研究按冻结的显式支持 rubric 判断，允许的通用语言/逻辑操作也需说明。

为每个拒绝记录原因，例如 restores_missing_link、alternative_chain、conflicting_evidence、ambiguous_entity、source_mismatch、surface_mismatch。不能只写“irrelevant”或“看起来没答案”。

### P4 — 独立于生成结果的完整 context 审核

构造者看得到 pair 和缺失目标；审核视图随机呈现 q+单个完整 context，不显示 C+/C−、删除目标、另一半、y/A/H、probe 或 recovery。先尝试从该 context 写出完整的带句号引用的答题链，再评估缺失关系；不能只问“被删除的那句话还在不在”。

当前只有用户一个审核者，使用分时、随机顺序、隐藏构造标识的自我复核；记录真实时间间隔和可能记忆。不称作独立双人审核或 inter-rater agreement。既有“24 小时/10 题”建议仍未批准；本报告不自动采用。可使用标准化事后 reference 核对，但必须先固定无构造目标提示的 S 初判，记录哪些信息在何时展示。

接受 pair 的操作条件：C+ 经审核充分；B 与 C− 经审核缺失完整支持；d 不恢复目标必要关系；C− 无冲突/来源问题；表面条件通过。任何判断不确定进入 unknown/OTHER，不硬设 S=0。此为可审计的人工认证，不是对开放域语义的数学完备保证。

### P5 — 冻结后再生成、判正确性

先保存 evidence manifest/hash、构造规则及 question-group splits，再生成初次答案。分别对 C+ 和 C− 的回答判 A；只有 A=0 且 S 已明确的 attempt 进入 EI/EU。正确回答不能用来否定 S=0；模型答错不能用来证明 S=0。禁止看到 y、H 或 probe 结果后换 d 以得到预想标签或均衡样本数。

人工只挑出 pair 也不要求两边同时答错；同题留下哪些错误 attempts 由预先冻结的 eligibility 决定。分别报告候选/审核/接收/生成后纳入的数量及排除原因。

### P6 — 保存审计信息与 residual cues

最小记录：protocol_version；question_id/group/split；dataset/corpus/hash；gold/alias version（离线）；p* 和 d 的 page/paragraph/sentence IDs、原文/hash；缺失关系与支持图；retrieval query/rank/score；所有审核候选及拒绝理由；两 context 序列、位置、原始标题和渲染 hash；token counts、lexical overlap、实体/别名指示、主题/文体评价；S/rationale/review timestamps；构造/复核可见字段；随后独立链接 A/y/H 与其配置。

先在构造校准池检查长度、overlap、实体计数、标题长度、日期/数字密度、句数、段落数和位置的 paired differences。正式构造池及最终 A=0 子集再按冻结指标分别报告分布；后者可能因条件选择而重新不平衡，不据此反调 test。利用现有 observable/surface-cue 对照检验容易读取的构造信号；表现接近随机也不能证明所有捷径都消除。

共享背景 B 不变可降低混杂，但 p*→d 同时包含证据损失和语义干扰变化。因此本方案只支持受控证据条件下的诊断评价，不识别“删除单条事实”的独立因果效应，也不证明自然 RAG 分布外推。

## 6. 虚构规则例子，不是检索或实验结果

q: Where was the author of Book A born?

p*: Book A was written by Mira.

B: Mira was born in Luma. Orin reviewed several novels.

仅作语义示意：

- 候选 d: Book A is a historical novel published in two volumes. 与书相关，但未给作者关系；B+d 仍缺 Book A→Mira。
- 拒绝 d: Mira's debut, Book A, appeared in two volumes. 虽未直接说 wrote，所有格/作品归属可能恢复桥接关系。
- 拒绝 d: The writer of Book A was born in Luma. 绕过原桥接关系直接回答问题。
- 拒绝 d: Book A was written by Orin. 人为错误归属不符合当前目标；若来自语料也需事实/冲突审核，不能当成干净 EI。

这里候选句只解释语义判定，不满足上面的 paragraph/长度/实体门槛，也没有被声称为正式样本。特别是包含最终答案 Luma 的 B 仍可能不足，说明 answer presence 不是 sufficiency。

## 7. Proposal 应改哪里及候选英文

位置：proposal/v1.5/proposal_body.tex，Evidence Construction and Eligibility 当前第 80 行第一段及第 82 行第二段。第 84 行 attempt-level correctness 逻辑保留。必须先确认采用 paragraph-level 还是 sentence-level，下面文字按本报告推荐的 paragraph-level 写，尚未应用。

Suggested replacement:

> We construct paired contexts from a fixed release of HotpotQA and a versioned Wikipedia-derived paragraph corpus. For each question, we verify that C+ contains a complete support chain and identify a supporting passage whose removal breaks a necessary link. We replace that passage with a topically related, non-supporting passage mined from the same corpus using BM25. Candidates retain their original wording and provenance and are screened for duplication, entity compatibility, lexical overlap, and token-length similarity. The remaining passages and the replacement position are held fixed, preserving passage count and approximately preserving total context length.
>
> Candidate retrieval supplies potentially hard distractors; evidence review determines whether they are admissible. We inspect each candidate both individually and together with the remaining context for direct or paraphrased restoration of the missing relation, title and alias leakage, and alternative support chains. A pair is retained only when the positive context is verified as sufficient and the negative context is judged insufficient under the same explicit-evidence rubric, without conflicting evidence. Uncertain cases are excluded. Context construction and sufficiency assessment precede answer generation and do not use the evaluated model's responses or internal states to select distractors.

第一段 mining 可引用 DPR 和 HotpotQA；第二段 chain/deletion/context-level review 可引用 MuSiQue 与 Sufficient Context，并在 Related Work 简述本项目的更窄无冲突边界。这些新引用未写入 references.bib。

Discussion and Limitations 首段追加候选句：

> Passage replacement changes both available support and distractor content. Surface matching limits selected construction cues but does not isolate the causal effect of a single fact or establish transfer to naturally retrieved failures.

Method 的标签图和 Figure 2 在后续 R1–R4 联动修订时应呈现 mining→full-context review→freeze→generation 的依赖；不现在改图。不要把稿件塞满 K/容差/审核时间等管理细节，正文给原则与引用，具体可复现配置放协议附件。

## 8. 尚待确认

- paragraph-level replacement 是否接受；如果坚持一句事实，采用严格 sentence-level 方案并接受更低产出。
- 固定 Wikipedia snapshot 还是 HotpotQA release 对应的静态子语料；真实数据与硬件的可行性未在本轮验证。
- 表中 draft 默认值、语义 rubric、关键实体/alias 表、来源重复规则和实际单人复核程序。

未下载 benchmark/模型，未生成 distractors 或样本，未运行检索器/LLM/probe/recovery，未编辑 proposal 或 bibliography，未生成 PDF。本报告完成的是方法审阅与可执行流程设计。

## 9. 更直接的近邻研究补查 — 2026-09-10

本节回答用户“现阶段没有相似研究吗”。已有相当接近的研究；不能只用 BM25 成本低解释方案选择，也不能将相关但不支持的构造本身作为本项目原创。

1. **SURE-RAG（2026-05-05 arXiv v1，预印本）**：[原文](https://arxiv.org/html/2605.03534v1)，§V-A2 明确在 HotpotQA-RAG v3 中区分 full、partial、hard-insufficient、irrelevant 和 refuted；hard-insufficient 是主题相关/高重合但缺所需关系或推理步骤。§III–IV 的任务是给定 q、candidate answer 和 evidence，使用 DeBERTa pair verifier 与聚合判断 Supported/Refuted/Insufficient，并用于回答/弃答。这与本项目独立 S 标签、A=0 子集和生成器内部状态 EI/EU 诊断不同，但数据构造目标非常接近。§V-D 仅说明计划公开 artifacts，本轮未验证构造代码或数据已经发布；正文也不足以直接冻结全部 candidate-mining 细节。不能把它称作已可直接下载复用的数据集。优先补查其构造细节及代码可用性，并与本协议逐项对照。

2. **The Distracting Effect（ACL 2025）**：[原文](https://aclanthology.org/2025.acl-long.892.pdf)，§3.2.1 不仅讨论标准 dense retrieval，也给出 answer-skewed retrieval：用 gold-answer embedding 调整 query embedding，使候选保持 query 相关而远离 answer。文中以答案出现及 NLI entailment 排除支持性 passages。可参考其检索路线；单 passage 筛选仍不保证多跳 B+d 不充分，而且 answer-aware 构造可能改变答案实体线索。其 distraction 指标依赖 LLM 行为；不能直接用待测生成器的得分筛选本研究正式样本。本文没有证明 answer-skewed 总是优于标准检索，不据方法名推定优越。

3. **MuSiQue（TACL 2022）**：[原文](https://aclanthology.org/2022.tacl-1.31.pdf)，§5 S6/S8 的真实段落检索与不可回答对应项，分别给候选来源和断链构造提供直接先例。适配重点是保留/匹配哪些实体以及完整支持链审核，不是改用新 benchmark。

4. **The Mechanics of Interference / Lat-Defuse（Findings ACL 2026，7 月）**：[原文](https://aclanthology.org/2026.findings-acl.583.pdf)。使用 SAE 特征及 latent-space interventions 研究/纠正 RAG distractor interference。它不是本项目 C− 构造的直接替代，但与内部状态、干扰和纠错交叉，后续 Introduction/Related Work 的新颖性边界需要核对。这里仅完成摘要/方法概况定位，未全面复现或审查其结果，不将其因果论断转作本项目结论。

**更新后的建议**：以 SURE-RAG 的 hard-insufficient 条件、The Distracting Effect 的检索候选和 MuSiQue 的断链审查作为更直接的方法比较对象。BM25 保留为可复现的低成本候选；不在比较与可行性核查前把它写死。既有第一版数值均不构成批准。与本项目的区别须落在“已知错误 subset、独立 evidence labels、生成后状态相对匹配对照的预测价值、恢复效用”，不能以首次构造相关 distractor 或首次使用内部状态处理干扰为贡献。

以上是本轮确认的论文内容和方法学建议；数据实现可用性、完整 novelty search、最终构造选择仍未完成。论文和实验保持未修改。

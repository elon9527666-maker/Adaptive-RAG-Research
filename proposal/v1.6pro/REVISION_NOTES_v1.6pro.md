# v1.6pro 修订说明与审阅入口

Date: 2026-09-10

## 本版的中心变化

新稿不再依靠“用了 hidden states”“发生在生成后”或“构造了 hard distractors”支撑新颖性。这些方向已有直接近邻。拟议贡献收拢为：在独立确认的错误回答中，以独立证据充分性监督训练状态诊断分数；然后单独检验这个分数能否帮助选择恢复动作。它仍是待检验的方法，不宣称已经证实研究缺口或性能收益。

标题、作者信息、RQ1/RQ2 和核心 EI/EU 定义保持不变。全文采用研究论文体例，实验写为评价设计；进度、批准状态和实现提醒保留在本文件及 OPEN_ITEMS 中。没有 Results 数值，没有新 PDF。

## R1–R5 对照

| 反馈 | v1.6pro 位置 | 已完成的源稿修改 |
|---|---|---|
| R1：Intro 未明确解释内部特征使用差异 | Introduction 第 2–3 段；Related Work；Table 2 | 解释 correctness-derived supervision、pre-answer evidence triage、state gate + textual router 与本研究独立 S / A=0 监督的差异。明确既有 correctness 连续分数仍可能有价值，避免错误排除基线。 |
| R2：贡献应说明提出什么、检验什么 | Contributions；Evaluation Design | 两项贡献分别是诊断方法和分数驱动恢复策略，每项绑定相应对照与评价。标准划分、pooling、linear probe 不单列为原创贡献。 |
| R3：既有组件进入 Preliminaries | Preliminaries；Figure 1 | RAG、token 表征、mean pooling 和 logistic readout 移入背景。灰框为既有组件，蓝虚线包围本研究的组合用途；独立标注和训练监督不进入 held-out prediction。 |
| R4：Figure 2 应检验 Intro 中的差异 | Figure 2；RQ1 / RQ2 小节 | 左侧为同一失败集合的匹配特征比较，右侧为独立 policy-validation 与测试恢复收益。图示与两项贡献一一对应，保留按题分区。 |
| R5：distractor 来源与完整证据审核 | Evidence Construction and Eligibility；公式 label eq:contexts；Worked Example | 写明来源保真 passage 替换的候选设计、候选检索、支持泄漏筛查、完整上下文审核和表面属性审计。不以“高排名”“非 gold”或“无答案词”直接赋 S=0。 |

公式编号以未来编译结果为准；当前通过源码 label 定位，不声称已核实排版编号。

## 需要重点审阅的实质改动

1. **替换粒度**：新稿明确提出整段替换 `C+ = B ⊕ p*`、`C− = B ⊕ d`，保持背景和插入位置。它有利于来源保真，但会改变多个事实，因此移除了“只删除一个 fact 就隔离了其因果效应”的暗示。这是本次拟议方法的写法，尚未成为正式实验决定；如选择句子级，必须另行规定来源和呈现方式，不能把两个粒度混在一起执行。
2. **检索器地位**：BM25 是可复现词汇检索参考，dense/reranking 是可能的语义候选来源。选择依据是独立构造校准集上的有效候选率、相关性、匹配质量和审核成本。正文不预设哪个最好，也不以待测模型是否答错来挑 distractor。
3. **新增近邻**：SURE-RAG、The Distracting Effect、MuSiQue、Lat-Defuse 加入比较，DPR 加入构造方法来源。对已有工作的具体采用和不采用事项见 SOURCE_AUDIT。
4. **例子换成断桥但答案词仍在**：C− 保留 Mira 出生于 Luma，却缺少 Mira 是 Book A 作者的关系。说明答案出现、实体重合和证据充分不是同一回事；另说明补回关系会使 C− 构造无效。
5. **可否证的贡献**：生成后特征无优势、优势被文本线索解释、或诊断准确但恢复无收益，均有对应解释。新增 pre+post 与文本比较属于待审核评价细化，不代表已实现基线。

## 文献与版本处理

当前参考文献精简为正文实际使用的 13 项：沿用原稿中的 8 项并新增 5 项。未引用的旧条目仍完整保留在历史版本和 proposal 根目录，未删除原始文献文件。Knowing Before Answering 在本版按 arXiv 引用；不沿用本轮未独立确认的 COLM acceptance note。

来源起点是本地 v1.5，早期 v1.3 与用户对 v1.4 的具体反馈保留为历史；本地未找到 v1.4，不能声称逐页比较过它。IEEEtran.cls 与作者信息沿用旧版。

## 验证边界

执行的是源码结构、交叉引用、引用键、资源、版本保护和打包一致性检查。未运行 TeX，未生成 PDF，未做页面视觉检查。图表间距、分页和最终字数仍需未来编译后确认。

实验继续暂停；正式模型、A/S rubric、mining 配置、匹配阈值、采样规模、token/EOS/layer/state、解码和恢复预算均未因本次写作而冻结。没有导师最终批准的新增证据。没有创建或运行研究实验代码，没有 commit/push。

# PDF review and GitHub publication — v1.5 / v1.6pro

Date: 2026-09-10
Status: CONFIRMED review completed; discussion drafts archived with follow-up issues. Not final submission approval.

## 文件身份与来源

| 用户文件 | 对应内容 | 仓库归档 | 页数 / 引用 |
|---|---|---|---|
| 无数字后缀 PDF | v1.5：三项贡献、旧例子和旧 Figure 2 | proposal/v1.5/manuscript_v1.5.pdf | 6 页 / 21 项 |
| __1_ 后缀 PDF | v1.6pro：两项贡献、新近邻、整段替换、断桥例子和双端点评价图 | proposal/v1.6pro/manuscript_v1.6pro.pdf | 6 页 / 13 项 |

两份原始 PDF 均无批注内容。来源为用户本次附件，复制后字节不变。逐页检查并核对版本特征；没有拿到用户编译时的源码包或日志，因此不声称已重现 PDF 构建。当前源码和 PDF 核心内容一致，不等于编译链逐字节验证。

SHA256：

- v1.5 PDF: `40aa8ba46a977d2dbac44db883cf0aba1f9ffced8188ae0be6acc6a7e1422dce`
- v1.6pro PDF: `c731c9764c539d49950c13a5882f7593270ce760caf33c288d206a72a4b7306a`
- v1.5 body: `175cc9429582657f7326f115a1402d1425b75b1408ff429c19a4451741c78463`
- v1.6pro body: `651b75c1921a84fccd631947181a274d385ea305679c1d827400a14ee7640183`

## 已检查的内容

- 两份共 12 页均已渲染、逐页查看；标题、作者、RQ1/RQ2、EI/EU 定义、EVAR、公式、表格、图示和引用可读，未见裁切或文字遮挡，没有 [?] / ?? 未解析引用标记。
- v1.6pro 第 1 页明确不同监督目标和 matched pre/post 比较，两项 contribution 分别对应预测价值和恢复价值。
- 第 2–3 页写入来源保真 passage-level C+/C− 构造及全上下文审核；不把无答案词、非 gold ID、检索排名或模型答错直接作为 S=0 证明。
- 第 3 页 Figure 1 将既有组件标灰、组合用途置于蓝虚线内；例子保留 Luma 但缺少作者关系，明确标签不等于模型预测。
- 第 4–5 页区分文献关系、诊断和恢复评价；SURE-RAG 的候选答案关系标签未直接当作 EI/EU，Lat-Defuse 的干预也未当作本研究的因果依据。
- 文稿没有实验结果表、测得收益或导师批准声明；未决协议继续由 OPEN_ITEMS 和 canonical docs 维护。

## 待改进，已明确记录

1. **Figure 2 训练范围（方法表述）**：左上框将 training 概括为 eligible A=0，但第 4 页 correctness-trained comparator 明确需要训练题中的正确与错误 attempts。当前正文可消除歧义，下一稿仍应在图或图注明确：A=0 适用于 S-supervised 主诊断；correctness control 使用全部 resolved training attempts；测试比较均在 A=0。此项是图文精度修订，不是变更研究标签。
2. **第 6 页栏平衡（版面）**：v1.6pro 最后一页右栏为空，结论跨页。建议正式交稿前调整浮动体与末页栏平衡；当前无内容缺失，不能称为已完成最终版式润色。
3. **Table I assessment 栏（版面）**：A=0 被折行，仍可辨认。可把 S/A 和 EU/EI 分成明确短行，提高阅读顺畅度。
4. **实验执行仍开放**：替换粒度、miner、匹配阈值、A/S rubric、模型/解码与状态语义尚未冻结。源稿和 PDF 可以作为讨论稿归档，不把本次上传解释为实验批准。

本轮保持用户 PDF 和正文不变，以便保存待审阅版本及其问题。未运行 TeX、未重编 PDF、未开始实验。下一次排版/图示修改须同步源码与新 PDF，不能只改一边。

## Git 历史与发布范围

- 本轮 fetch 核实 GitHub main 已有 `e18f859`（Revise proposal to v1.4 for supervisor review）。过去“本地未找到 v1.4”的记录保留其时间范围；不能再据此推断 GitHub 没有 v1.4。
- 发布基于该远端提交的独立工作副本；保留远端根目录的 v1.4 源码、PDF 和修订记录，同时新增 v1.5/v1.6pro 目录。原本地工作区的 v1.3 根目录源码及其他既有修改不被替换。
- 同步当前状态文档及其引用的小型工程配置、脚本、锁文件和检查摘要，避免文档引用的证据在 GitHub 缺失。这些文件是先前已存在的工程工作，本轮未修改其代码或重新运行检查。
- 模型权重、原始数据、运行环境和 raw outputs 遵循 .gitignore 留在本地；不纳入发布。
- 用户本次已授权上传 GitHub；本次上传不代表导师批准研究问题或方法。

提交和远端状态以 Git commit/ref 为准。原工作目录为保护既有修改，不自动切换到发布提交；继续工程工作前需显式协调本地与已发布历史，避免从旧 HEAD 覆盖新稿。

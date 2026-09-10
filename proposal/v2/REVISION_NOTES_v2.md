# v2 整合记录

日期：2026-09-10。

用户授权：将本轮 Abstract、Introduction / Contributions、Preliminaries 和 Proposed Method 的审查改动整合为名为 v2 的 LaTeX 源码。

## 模块来源

| 模块 | 采用的最新审查稿 | 整合内容 |
| --- | --- | --- |
| Abstract | `ABSTRACT_REVIEW_02_2026-09-10.md` | 保留原版叙事结构，具体化问题、方法、对照和补救，使用计划性表述 |
| Introduction / Contributions | `INTRODUCTION_REVIEW_02_2026-09-10.md` | 包含第一段末尾经确认加入的方法概述句；保留两个 RQ；集中方法定位与两项贡献 |
| Preliminaries | `PRELIMINARIES_DRAFT_01_2026-09-10.md` | 标签、标准特征、诊断分数含义、待定提取细节及图文衔接 |
| Proposed Method | `PROPOSED_METHOD_DRAFT_01_2026-09-10.md` | 训练 / 预测五步、独立标签与预测的区分、假想分数和误判反例、分类与策略阈值分工 |
| 图 1 | Proposed Method 01 的详细图示说明 | 已转为 TikZ：训练和验证、冻结的预测路径、分类输出、分数指导的恢复分支及独立动作执行 |

## 保留范围

- 原题目、作者及主文档宏包配置保持不变；入口文件改名为 `v2.tex`。
- Evidence Construction and Eligibility 五步及说明直接保留 v1.6pro 源码。
- Related Work、Evaluation Design、Discussion and Limitations、Conclusion 以及其中的图 2，直接保留 v1.6pro 源码。
- 两个 RQ 和 EVAR 提示词原文保持不变。
- `references.bib` 和 `IEEEtran.cls` 与基线文件逐字节一致。
- 未修改原仓库、未提交或推送，未执行实验，未生成 PDF。

## 必要的排版整合

- 将可读稿中的标题、列表、数学和表格转换为 LaTeX；保留正文措辞。
- 恢复相关论文的正式引用，所有编号由 LaTeX / BibTeX 解析，不沿用手工固定编号。
- 为新增诊断分数与预测规则添加公式标签；图号使用交叉引用。
- 原例扩展为两个表格：上下文与独立标签；假想分数、预测与动作。原 Related Work 表格保留，表号自动更新。
- 图 1 将诊断分数同时连接到分类阈值和策略阈值；金标准不进入测试预测路径，两种恢复动作从同一初始失败分别执行。
- 文中灰色表示已有组件，蓝色虚线表示其在本研究中的使用范围，未把标准分类器、损失函数或对照特征宣称为新算法。

## 尚未冻结的内容

状态提取位置、解释与 EOS 范围、词元和状态的对应规则、生成后特征选择与并列处理、分类阈值规则仍待审核。例子中的 0.2、0.8、0.3、0.55 及阈值 0.5、0.6 均为演示值。

## 验证边界

完成实际 XDV 编译和 BibTeX 解析、静态引用检查以及未修改内容的对照检查。本次没有生成 PDF，也未对 v2 执行 PDF 视觉验收；后续生成 PDF 时应检查新增双栏图表和整体分页。

# v2 LaTeX 源码

本版本按 2026-09-10 多模块审查稿整合，交付源码，不含 PDF。原 v1.6pro 与本轮可读审查稿均保留。

## 使用

1. 将 `v2.zip` 上传至 Overleaf，或解压到本地工作目录。
2. 将 **v2.tex** 设为主文档。
3. 可使用 XeLaTeX + BibTeX；本版本已使用 Tectonic 的 XDV 输出模式完成实际编译与引用解析检查，没有生成 PDF。

本次未完成新版本的 PDF 视觉排版审查。编译过程中保留了字体替代与部分行排版松散（underfull hbox）提示，具体记录见 `VALIDATION_v2.json`；这不等于完成了最终页面布局验收。

## 文件

| 文件 | 内容 |
| --- | --- |
| `v2.tex` | 主文档；沿用原题目、作者、IEEE 模板和宏包 |
| `proposal_body.tex` | 整合后的完整正文 |
| `figures/diagnosis_v2.tex` | 与诊断五步对应的详细 TikZ 流程图 |
| `references.bib` | 沿用 v1.6pro 的文献库 |
| `IEEEtran.cls`、`IEEEtran.bst` | IEEE 类文件与文献样式 |
| `REVISION_NOTES_v2.md` | 模块来源、改动范围及保留内容 |
| `VALIDATION_v2.json` | 编译、引用和内容保留检查记录 |

本包不包含实验脚本、实验数据或编译产生的临时文件。

## 内容状态

v2 整合的是研究计划。示例中的分数与阈值仍为假设值，状态提取、最终特征选择及分类阈值规则等待定项保持待定；源码生成不等于正式实验协议已经冻结。

# IEEE Adaptive RAG Proposal

## Overleaf 使用方法

1. 在 Overleaf 新建空白项目，或选择 **New Project → Upload Project**。
2. 上传 `ieee_adaptive_rag_proposal.zip`。
3. 如果 Overleaf 没有自动识别入口文件，将 **Main document** 设置为 `main.tex`。
4. 在 `main.tex` 中替换作者、院系、大学、城市和邮箱占位信息。
5. 点击 **Recompile**。

## 文件说明

- `main.tex`：IEEE 模板入口和作者信息。
- `proposal_body.tex`：Proposal 正文。
- `references.bib`：BibTeX 参考文献。
- `IEEEtran.cls`：原模板提供的 IEEE 文档类。

正文结构为：Introduction、Expected Contributions、Preliminaries、Proposed Method、Related Work、Evaluation Plan、Conclusion。

当前版本引用 21 篇文献，其中包含最新核对的 Skill-RAG 和用于受控数据构造的 HotpotQA。Related Work 按研究主题组织，并对最接近工作明确说明其覆盖范围与不足。

Figure 1 使用 TikZ 绘制：灰色框表示已有组件，蓝色粗虚线框表示本文提出的内部状态失败诊断。

最终科学边界：主要分析只覆盖独立标注的 EI 与 EU 两种受控条件；冲突、模糊、部分充分和标注不确定案例归入 OTHER。分类结果不被表述为因果证明。

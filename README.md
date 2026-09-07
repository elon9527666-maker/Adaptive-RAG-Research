# Adaptive-RAG-Research

**Umbrella project:** Adaptive RAG / adaptive external-knowledge access

**Current focused study:** Diagnosing Post-Retrieval Failure from Internal LLM States

当前研究不是泛泛比较 Adaptive-RAG 策略，而是在已知错误的 RAG attempts 中研究 EI / EU 区分及 recovery-action selection。当前 pilot 定位为 controlled mechanistic / diagnostic pilot；这里的 mechanistic 不表示已建立因果解释，也不表示完整建模真实 RAG failure distribution。

本项目研究：在初次 RAG 回答已被独立确认错误后，生成后的 LLM 内部状态能否区分“证据不足”和“证据充分但仍答错”，并帮助选择额外检索或基于证据的重新推理 / 验证。

当前阶段：已有具体 Proposal 和文献阅读记录，正在准备可执行实验协议。
**No implementation/experimental result has been verified yet.**

## 项目事实源

`docs/PROJECT_CONTEXT.md`、`docs/PROGRESS.md`、`docs/NEXT_STEPS.md` 是项目状态的 **canonical source of truth**，供 ChatGPT、Codex 与未来 GitHub 协作共同使用。开始工作前阅读，完成工作后按证据更新。区分 CONFIRMED、USER-CONFIRMED、WORKING HYPOTHESIS、OPEN QUESTION；不得把计划写成成果。

本仓库已建立本地 Git 和 origin remote（https://github.com/elon9527666-maker/Adaptive-RAG-Research.git）。当前分支 main 与本地 origin/main 均指向基线提交 7efe5f6。用户于 2026-09-07 确认：GitHub 仓库为 private、default branch 为 main、基线已 push，且 ChatGPT 已成功读取 PROJECT_CONTEXT.md 与 NEXT_STEPS.md；这些远端属性及读取验证本轮未独立重验。状态维护遵循根目录 AGENTS.md；只有明确授权才 push。

## 目录

| 路径 | 用途 |
|---|---|
| docs/PROJECT_CONTEXT.md | 稳定背景、当前提案设计、假设和未决问题 |
| docs/PROGRESS.md | 已发生的工作、实际实现与结果 |
| docs/NEXT_STEPS.md | 当前最重要的 3–5 项行动 |
| docs/DECISIONS.md | 重要研究决策及其证据 |
| proposal/ | 从指定源 A 原样复制的 LaTeX 提案、bibliography 和模板；入口 main.tex |
| experiments/ | 后续实验协议、配置和运行记录，当前无实验 |
| src/ | 后续研究实现，当前无代码 |
| results/ | 后续可追溯实验结果，当前无结果 |

空目录中的 .gitkeep 仅使目录可被 Git 跟踪，不代表已有实现。
资料来源、版本差异及解释边界见 PROJECT_CONTEXT.md；原始 A/B 文件均未改动。

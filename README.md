# Adaptive-RAG-Research

**Umbrella project:** Adaptive RAG / adaptive external-knowledge access

**Current focused study:** Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States

当前研究不是泛泛比较 Adaptive-RAG 策略，而是在已知错误的 RAG attempts 中研究 EI / EU 区分及 recovery-action selection。当前 pilot 定位为 controlled mechanistic / diagnostic pilot；这里的 mechanistic 不表示已建立因果解释，也不表示完整建模真实 RAG failure distribution。

本项目研究：在初次 RAG 回答已被独立确认错误后，生成后的 LLM 内部状态能否区分“证据不足”和“证据充分但仍答错”，并帮助选择额外检索或基于证据的重新推理 / 验证。

当前阶段：proposal v1.4 已形成并完成文稿 QA，实验协议仍在准备中。
**No implementation/experimental result has been verified yet.**

## 项目事实源

`docs/PROJECT_CONTEXT.md`、`docs/PROGRESS.md`、`docs/NEXT_STEPS.md` 是项目状态的 **canonical source of truth**，供 ChatGPT、Codex 与未来 GitHub 协作共同使用。开始工作前阅读，完成工作后按证据更新。区分 CONFIRMED、USER-CONFIRMED、WORKING HYPOTHESIS、OPEN QUESTION；不得把计划写成成果。

本仓库已建立本地 Git 和 origin remote（https://github.com/elon9527666-maker/Adaptive-RAG-Research.git）。GitHub `main` 是共享协作分支；当前提交与同步状态应以 `git log`、`git status` 和远端 ref 的实时检查为准，不从文档中的历史快照推断。状态维护遵循根目录 AGENTS.md；只有明确授权才 push。

## 目录

| 路径 | 用途 |
|---|---|
| docs/PROJECT_CONTEXT.md | 稳定背景、当前提案设计、假设和未决问题 |
| docs/PROGRESS.md | 已发生的工作、实际实现与结果 |
| docs/NEXT_STEPS.md | 当前最重要的 3–5 项行动 |
| docs/DECISIONS.md | 重要研究决策及其证据 |
| proposal/ | 当前 v1.4 LaTeX 源码、PDF、bibliography、模板及 v1.2--v1.4 修订记录；入口 main.tex |
| experiments/ | 后续实验协议、配置和运行记录，当前无实验 |
| src/ | 后续研究实现，当前无代码 |
| results/ | 后续可追溯实验结果，当前无结果 |

空目录中的 .gitkeep 仅使目录可被 Git 跟踪，不代表已有实现。
资料来源、版本差异及解释边界见 PROJECT_CONTEXT.md；原始 A/B 文件均未改动。

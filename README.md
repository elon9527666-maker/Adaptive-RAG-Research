# Adaptive-RAG-Research

**Umbrella project:** Adaptive RAG / adaptive external-knowledge access

**Current focused study:** Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States

2026-09-10：当前版本为 `proposal/v2/`，入口 `v2.tex`，用户提供的 PDF 原样归档为 `manuscript_v2.pdf`（8 页）。本轮整合 Abstract、Introduction / Contributions、Preliminaries 和 Proposed Method 的逐模块审查稿。归档来源与已知排版问题见该目录 `REPOSITORY_RELEASE.md`。v1.6pro-r1、v1.6pro、v1.5 及原 PDF 均保留；v2 基于 v1.6pro，不表示已合并全部 r1 改动。GitHub 根目录仍是 v1.4 历史版本。

当前研究不是泛泛比较 Adaptive-RAG 策略，而是在已知错误的 RAG attempts 中研究 EI / EU 区分及 recovery-action selection。当前 pilot 定位为 controlled mechanistic / diagnostic pilot；这里的 mechanistic 不表示已建立因果解释，也不表示完整建模真实 RAG failure distribution。

本项目研究：在初次 RAG 回答已被独立确认错误后，生成后的 LLM 内部状态能否区分“证据不足”和“证据充分但仍答错”，并帮助选择额外检索或原证据核对与答案修正（EVAR，候选定义）。

当前阶段：v2 源码与用户 PDF 已归档；8 页 PDF 已逐页检查，图 1 标签重叠及末页留白仍待排版修订。用户于 2026-09-24 确认 presentation 已完成，希望继续研究工程并更新 GitHub。正式实验协议仍未冻结；近期顺序见 [docs/POST_PRESENTATION_RESEARCH_PLAN.md](docs/POST_PRESENTATION_RESEARCH_PLAN.md) 与 [docs/NEXT_STEPS.md](docs/NEXT_STEPS.md)。已有文献阅读记录、工程可行性证据和待审核协议草案。
**No formal EI/EU research pipeline or experimental result has been verified yet.**

2026-09-08 已建立项目独立 GPU 环境，通过 CUDA 和小型 NF4 算子检查。2026-09-09 已完成固定 revision 的 Qwen2.5-7B-Instruct 下载/哈希校验与 NF4 离线工程 smoke；512/1024/2048-token 虚构短答案案例的加载、生成、full-forward 状态形状/有限性和保存读取通过，最大 PyTorch reserved peak 约 6.02 GiB。另已测量 cached-generation 与 full-forward / identical-prefix states：高度相似但不逐值等价，正式提取路径仍须冻结。6 题 synthetic decoding behavior check 中 greedy 与三个 sampling seeds 轨迹完全相同，只排除了明显终止/截断问题，不能选择正式 decoding。上述结果不冻结正式模型、量化、decoding 或状态提取协议，也没有生成 EI/EU 研究数据。环境与模型证据见 [docs/ENVIRONMENT.md](docs/ENVIRONMENT.md) 和 [docs/MODEL_FEASIBILITY.md](docs/MODEL_FEASIBILITY.md)，最新交接见 [docs/HANDOFF.md](docs/HANDOFF.md)。

## 项目事实源

`docs/PROJECT_CONTEXT.md`、`docs/PROGRESS.md`、`docs/NEXT_STEPS.md` 是项目状态的 **canonical source of truth**，供 ChatGPT、Codex 与未来 GitHub 协作共同使用。开始工作前阅读，完成工作后按证据更新。区分 CONFIRMED、USER-CONFIRMED、WORKING HYPOTHESIS、OPEN QUESTION；不得把计划写成成果。

本仓库已建立本地 Git 和 origin remote（https://github.com/elon9527666-maker/Adaptive-RAG-Research.git）。初始基线提交为 7efe5f6；当前 HEAD 和同步状态以实际 git status / git log 为准。用户于 2026-09-07 确认：GitHub 仓库为 private、default branch 为 main、基线已 push，且 ChatGPT 已成功读取 PROJECT_CONTEXT.md 与 NEXT_STEPS.md；这些远端属性及读取验证本轮未独立重验。状态维护遵循根目录 AGENTS.md；只有明确授权才 push。

## 目录

| 路径 | 用途 |
|---|---|
| docs/PROJECT_CONTEXT.md | 稳定背景、当前提案设计、假设和未决问题 |
| docs/PROGRESS.md | 已发生的工作、实际实现与结果 |
| docs/NEXT_STEPS.md | 当前最重要的 3–5 项行动 |
| docs/DECISIONS.md | 重要研究决策及其证据 |
| docs/ENVIRONMENT.md | 已验证的软件环境、使用方法与重建步骤 |
| docs/environment_checks/ | 小型基础设施检查的可追溯证据，不是研究结果 |
| docs/model_checks/ | 候选模型下载及离线工程 smoke 摘要，包括保留的失败尝试 |
| scripts/ | 环境安装与验证工具，当前不含研究实验管线 |
| pyproject.toml / uv.lock / .python-version | 已锁定的 Windows GPU 依赖和 Python 版本 |
| proposal/ | v2/ 为当前源稿与用户 PDF；v1.6pro-r1/、v1.6pro/、v1.5/ 和根目录保留历史版本 |
| experiments/ | 后续实验协议、配置和运行记录，当前无实验 |
| src/ | 后续研究实现，当前无代码 |
| results/ | 本地 raw 工程 artifacts 与后续实验结果目录；当前没有正式研究结果 |

空目录中的 .gitkeep 仅使目录可被 Git 跟踪，不代表已有实现。
资料来源、版本差异及解释边界见 PROJECT_CONTEXT.md；原始 A/B 文件均未改动。

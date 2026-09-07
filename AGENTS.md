# Project State Protocol

目标：让 Codex 的实际工程进展能够通过 GitHub 被 ChatGPT 可靠恢复，而不是依赖会话记忆。

## At the beginning of substantial work

在开始涉及研究设计、代码、实验、数据、结果或项目方向的重要任务前，先阅读：

- docs/PROJECT_CONTEXT.md
- docs/PROGRESS.md
- docs/NEXT_STEPS.md
- docs/DECISIONS.md

以它们作为项目当前状态的 canonical source of truth。

如果这些文档与实际代码、实验输出或 Git 状态发生冲突：

- 不要静默覆盖；
- 优先核实实际证据；
- 明确指出冲突；
- 更新状态文档时保留证据来源。

## During work

严格区分：

- CONFIRMED：可以从代码、实验、文档或用户明确确认中验证
- WORKING HYPOTHESIS：研究假设
- OPEN QUESTION：尚未解决的问题
- USER-CONFIRMED：用户明确给出、但没有其他独立证据

仅有用户确认而无独立证据时，使用更具体的 USER-CONFIRMED 标签，并记录确认日期。

不得把计划写成已完成工作。
不得把 proposal 中的设计写成已经运行的实验。
不得把模型推测写成研究结论。

## After substantial work

如果本轮实际改变了项目状态，在任务结束前检查是否需要更新：

### docs/PROGRESS.md

记录实际已经发生的事情，例如：

- 新实现
- 新实验
- 实验结果
- bug / failed attempt
- 数据处理
- 验证结果
- 已完成的研究工作

不要记录纯粹未来计划。

### docs/NEXT_STEPS.md

只维护当前最高优先级的 3–5 个近期任务。
完成的任务要删除或转入 PROGRESS.md。
避免无限增长的长期 todo list。

### docs/DECISIONS.md

只有发生重要研究或工程决策时才更新，例如：

- 选择模型
- 选择 dataset
- 冻结 evaluation rule
- 改变实验协议
- 放弃某个方案

使用：

Date:
Decision:
Reason:
Evidence:
Alternatives considered:

### docs/PROJECT_CONTEXT.md

只在相对稳定的项目事实发生变化时更新，例如：

- research question
- scope
- dataset
- model
- evaluation protocol
- confirmed constraints

不要把每天的工作日志写进 PROJECT_CONTEXT.md。

## Evidence requirements

实验结果必须尽量关联：

- script / notebook
- config
- dataset or split
- model
- relevant output/result file

不要只写“experiment succeeded”。

如果某项信息无法验证，明确标记 OPEN QUESTION 或 NEEDS CONFIRMATION。

## Git / synchronization rule

不要仅因为完成一次普通对话就修改状态文件。
只有项目事实发生实质变化时才更新。

修改完成后：

1. 展示修改了哪些状态文件；
2. 展示 git status；
3. 建议一个简洁、具体的 commit message。

不要自行 push，除非用户明确要求。

## Current infrastructure status

截至 2026-09-07：

- CONFIRMED：Local Git repository 已建立。
- CONFIRMED：当前本地分支为 main；USER-CONFIRMED：default branch 为 main。
- CONFIRMED：GitHub remote 已建立，origin 为 https://github.com/elon9527666-maker/Adaptive-RAG-Research.git。
- USER-CONFIRMED：private repository 为 elon9527666-maker/Adaptive-RAG-Research。
- CONFIRMED：初始项目基线已 commit，提交为 7efe5f6（Initialize research context and proposal baseline），本地 main 与 origin/main 指向同一提交。
- USER-CONFIRMED：初始项目基线已经 push 到 GitHub；本地 remote-tracking ref 与此一致，本轮未联网重新验证远端。
- USER-CONFIRMED：ChatGPT 已验证可以从该 GitHub 仓库读取 PROJECT_CONTEXT.md 和 NEXT_STEPS.md；本轮未重新执行该读取验证。

证据：2026-09-07 用户明确确认；本地 git status、git branch -avv、git remote -v、git log -1 --oneline。后续基础设施变化应按实际证据更新，不将本快照视为永久状态。

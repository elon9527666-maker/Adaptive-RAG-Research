# New conversation handoff

Updated: 2026-09-10

## Current version — v1.6pro-r1, 2026-09-10

当前入口 proposal/v1.6pro-r1/main.tex，对应六页 PDF 已编译并逐页检查。METHOD_REVIEW.md 说明监督/训练/阈值细化及 Figure 1 → Table I/III-C → Figure 2 的联动。标题、RQ 和 bibliography 保留；之前三项 PDF 问题已修复。阅读当前四份状态文档；下方旧“不生成 PDF / 未 push”仅描述历史轮次。

前次归档已发布 c5d20a2。本轮沿用其独立发布副本；原 Adaptive-RAG-Research 工作目录仍保留旧 HEAD 与未提交文件，不能假定已经自动合并。实验继续暂停、协议仍未冻结；不要重复工程检查/模型下载。用户已允许继续文稿修改，并已有 GitHub 上传授权。

---

## Latest PDF review / publication instruction — 2026-09-10

用户要求重新检查两份 PDF 并允许上传 GitHub。已识别 v1.5 与 v1.6pro，各 6 页，全页检查完成；原样归档至各版本目录。当前讨论稿入口 proposal/v1.6pro/main.tex / manuscript_v1.6pro.pdf。检查问题见 docs/PDF_REVIEW_v1.6pro.md；未改正文或重编 PDF。

本轮已查明远端 e18f859 包含 v1.4；发布副本以其为基础，保留远端历史，原本地 bfc9546 工作目录未提交修改不动。GitHub 与原本地工作目录不能假定自动一致。继续本地工程前比较并整合；避免旧 HEAD 覆盖发布内容。

下面“未生成 PDF/未 push”的旧记录描述之前轮次，已由本节更新；实验暂停及未冻结协议继续有效。上传授权不等于导师批准。小型工程源文件/配置/检查摘要随状态归档，模型权重、环境和 raw artifacts 仍留本地。

---

## Active user direction — supersedes the older queue below

**USER-CONFIRMED**：用户要求形成 v1.6pro，批判性整合已有研究和本研究延伸；已继续授权源稿实施。此前“先记录、不改写”已经被此指令取代。仍不生成 PDF，实验继续暂停，不 commit/push。

**CONFIRMED**：当前源稿 proposal/v1.6pro/main.tex / proposal_body.tex。R1–R5 已落实：Intro 差异、两项贡献、已有组件的 Preliminaries、两幅关联图、两张表、同源 hard-distractor 审核和断桥例子。22 项静态检查通过，未运行 TeX或检查排版。先读该目录 REVISION_NOTES、SOURCE_AUDIT、OPEN_ITEMS。v1.5 和根目录 v1.3 保留。

**PROPOSED / OPEN QUESTION**：整段替换是当前文稿推荐，执行粒度尚未批准；BM25 是参考候选，不是已决定的最优 miner。完整 B+d 审核决定 S，不靠无答案词、非 gold ID 或模型答错。新增 correctness-trained 分数、文本与 pre+post 对照仍待落实定义。PRE_SAMPLE_PROTOCOL_DRAFT.md 未改，需在恢复实验后与新稿协调，不能把源稿当作自动批准。

当前 next steps 是审阅 v1.6pro 内容。A/S、EOS/token/layer/state 路径、模型/解码、样本规模和 recovery 参数仍开放。不要催办此前 10 题/24 小时方案。较低成本工作助手的选择与研究 checkpoint 是两件事；既有模型下载和工程检查不要重复。

本地 main HEAD 为 bfc9546；新稿和既有工作均未提交，本轮未 push，不能假定 GitHub 已有 v1.6pro。

## Read first

Read AGENTS.md, docs/PROJECT_CONTEXT.md, docs/PROGRESS.md, docs/NEXT_STEPS.md, docs/DECISIONS.md, docs/ENVIRONMENT.md, docs/MODEL_FEASIBILITY.md and docs/PRE_SAMPLE_PROTOCOL_DRAFT.md. These files and actual evidence take precedence over conversation memory. Historical dated progress entries describe their own time, not current download status; the pre-sample file is a review draft, not an approved decision record.

## Current state

- Repository: C:\Users\35526\Documents\Adaptive-RAG-Research. Preserve all uncommitted work, including proposal v1.3; do not commit or push without explicit instruction.
- Current title: Distinguishing Evidence Insufficiency from Evidence-Sufficient Errors in RAG Using Post-Generation LLM States.
- Study: EI/EU classification among independently known incorrect RAG attempts, followed by recovery-action selection. Separability is not causal attribution. No formal research experiment has been verified.
- USER-CONFIRMED hardware: i7-13650HX, 32 GB RAM, RTX 4060 Laptop 8 GB. GPU independently verified as 8188 MiB.
- CONFIRMED: isolated Python 3.12.14 environment; locked dependencies; small CUDA/FP16/NF4 checks passed. Use .venv/Scripts/python.exe, not bare python (previously resolved to LibreOffice).
- CONFIRMED: Qwen/Qwen2.5-7B-Instruct revision a09a35458c702b33eeacc393d103063234e8bc28 downloaded and hash verified. Evidence: docs/model_checks/2026-09-09-download.json. Local model directory: models/Qwen2.5-7B-Instruct/a09a35458c702b33eeacc393d103063234e8bc28/.
- CONFIRMED: engineering scripts and configs/local_model_smoke.json prepared; tokenizer input construction checked at 512/1024/2048 tokens. The final input token was a newline, not the last evidence token.
- CONFIRMED: the complete offline engineering smoke passed for the fixed revision and NF4/FP16 candidate configuration. All parameters were on cuda:0; 512/1024/2048-token cases generated the synthetic answer and passed hidden-state shape/finiteness plus safetensors round-trip checks. Evidence: docs/model_checks/2026-09-09-smoke.json and docs/MODEL_FEASIBILITY.md.
- CONFIRMED: maximum PyTorch reserved memory in the tested cases was about 6.02 GiB; this does not establish the envelope for longer answers/contexts, batch>1 or formal samples.
- Two script/reporting failures were retained as docs/model_checks/2026-09-09-smoke-attempt1-failed.json and ...attempt2-failed.json. They were caused by a missing optional hf_device_map attribute and relative-path handling, not by OOM or non-finite model states; both code paths were corrected before the passing run.
- CONFIRMED: cached-generation versus forward-state alignment was measured on one 512-token synthetic trajectory. Prompt prefill matched an identical-prefix forward exactly across all 29 returned indices, but generated-token Transformer states were not bitwise equal to non-cached states. Worst observed relative L2 was about 0.002403 in the identical-prefix comparison; no research tolerance was set. Evidence: docs/model_checks/2026-09-09-cache-alignment.json, ...cache-prefix-alignment.json and docs/MODEL_FEASIBILITY.md.
- CONFIRMED: generation hidden-state step 0 is prompt prefill; step i>0 contains generated token i-1. The final newly generated EOS has no cached state unless another decode step is run. Do not shift token labels by one position.
- CONFIRMED: a separate synthetic decoding-behavior check ran 6 fictional prompts under two greedy repetitions and sampling seeds 11/22/33. All 30 trajectories terminated normally without truncation or repeated trigrams, but every setting produced the same trajectory per case. This set cannot select decoding. The minimal engineering reference match was 4/6 per run because two supported outputs used expanded surface forms. Evidence: docs/model_checks/2026-09-09-decoding-behavior.json and docs/MODEL_FEASIBILITY.md.
- CONFIRMED（文档核对）: `docs/PRE_SAMPLE_PROTOCOL_DRAFT.md` 已复核至 v0.2，固定了 HotpotQA evaluator revision/hash，分开 resolved correctness 与 unresolved/abstention/invalid statuses，补充 A/S 盲审和最小 audit manifests，并按本机 Transformers 5.16.1 源码澄清 returned-state indices。所有内容仍是 PROPOSED / OPEN QUESTION；DECISIONS 未更新，未生成正式样本。

## Historical experiment queue — paused; not the current next action

历史实验队列（v0.3，2026-09-09；当前暂停）：用户确认每天可人工审核 30–60 分钟。PRE_SAMPLE_PROTOCOL_DRAFT.md 附录 B 已提出 10 题/20 contexts、先用 2 题计时、至少隔 24 小时、S/A 全量复查和歧义处理；正在等待对该具体工作量流程的答复，不能视为已批准。此前 bfc9546 已提交 v0.2；当前 v0.3 和状态同步未提交，未 push，未运行新实验。仅在用户恢复实验且批准后落实题单与审核材料，不重复建立环境或下载模型。

最新更新（2026-09-09）：用户指定说明的本地草案提交已完成：main / bfc9546 / Draft pre-sample evaluation and extraction protocol，仅包含 PRE_SAMPLE_PROTOCOL_DRAFT.md。其他改动仍未提交，本轮未 push。用户明确只有本人可审核；草案附录 A 已补充单人审核流程及 13 个虚构规则案例。下一步按这个资源约束审核并固定 A/S 及提取规则，不能要求未提供的独立审核人员，也不能把单人复查称作双审。

2026-09-09 更新：`docs/PRE_SAMPLE_PROTOCOL_DRAFT.md` 已复核至 v0.2。下一步由用户/研究者逐项批准、修订或拒绝第 2–4 节的 A/aliases/unresolved、abstention/parser、S 盲审与替代路径、prompt-only pre-answer、answer token span 和 returned-state index 语义；只有这些决定记录到 DECISIONS 后，才固定独立 preflight 题单及接受标准。草案不是批准，尚未生成正式数据。用户确认 GitHub 已更新；本地 main 仍为 4242341 且有未提交更改，私有远端内容未在本轮核验。

Do not repeat the model download or overwrite the preserved smoke/alignment/decoding evidence. Review and freeze the pre-sample research protocol: A(q,y), aliases, S/OTHER, final model/numerical configuration, formal decoding-preflight set and acceptance criteria, token/EOS/layer/padding/pooling/storage semantics, and recovery details. The synthetic decoding check was deliberately too small/easy to select a setting. The engineering alignment comparison shows high similarity without bitwise equivalence; choose one state path for all formal splits rather than assuming the paths are interchangeable.

The passing engineering check can be reproduced to separate rerun paths from the repository root:

```powershell
& .\.venv\Scripts\python.exe -u -B .\scripts\check_model_feasibility.py --config .\configs\local_model_smoke.json --download-manifest .\docs\model_checks\2026-09-09-download.json --output .\tmp\candidate-model-check.rerun.json --artifacts .\results\raw\model_smoke\rerun
```

The engineering candidate uses NF4 double quantization, FP16 compute, batch 1, GPU 0, 512/1024/2048 input tokens and at most 32 greedy-generated tokens. These are passed trial settings, not the approved research protocol. Cached and non-cached states have now been compared on one 512-token synthetic trajectory and were not bitwise equivalent; no formal tolerance or extraction path was selected. Transformers also warned that sampling-only flags such as temperature/top-p/top-k are inactive under greedy generation; no decoding comparison or formal selection has been made.

## Boundaries and unresolved items

- No formal EI/EU sample generation, probe training or recovery evaluation yet. Do not broaden research scope.
- A(q,y), resolved/unresolved/abstention handling, S/OTHER labeling, dataset/split, answer aliases, audit manifests, EOS/pooling/returned-state-index conventions, final decoding and budgets remain open. Freeze correctness and evidence-adjudication rules before formal samples.
- B in v1.3 is candidate evidence verification and answer revision (EVAR): one call using original q, C and y; no new evidence, gold answer or explicit error feedback. A adds retrieval with matched revision conditions; identical retry is an auxiliary comparator. Review the proposal for exact draft wording.
- Do not infer that the user's change of chat model changes the research checkpoint.
- The engineering results have been recorded in PROGRESS, NEXT_STEPS, PROJECT_CONTEXT, ENVIRONMENT and MODEL_FEASIBILITY. Future work should update only facts that materially change and preserve the engineering/research boundary; show git status and suggest a commit message. Do not commit/push automatically.
- Current local updates are uncommitted and must not be assumed readable from GitHub. A local Codex conversation can read them directly; a GitHub-only conversation needs explicit synchronization or supplied files.

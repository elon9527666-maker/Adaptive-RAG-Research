# Candidate Model Engineering Check

Date: 2026-09-09
Status: **ENGINEERING SMOKE PASSED / FORMAL PROTOCOL OPEN** — 下载和哈希校验证据为 `docs/model_checks/2026-09-09-download.json`；完整离线工程检查证据为 `docs/model_checks/2026-09-09-smoke.json`（status: passed）。本文件不冻结研究实验协议，也不包含 EI/EU 正式实验结果。

## Fixed candidate for this check

- Model: `Qwen/Qwen2.5-7B-Instruct`
- Revision: `a09a35458c702b33eeacc393d103063234e8bc28`
- Source: [固定版本的官方模型仓库](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28)
- 原始权重四个分片约 15.23 GB（14.19 GiB）；配置、tokenizer、LICENSE、模型卡等一起约 15.24 GB。权重在加载时量化，不是下载后即为 4-bit 文件。
- 本地位置：`models/Qwen2.5-7B-Instruct/a09a35458c702b33eeacc393d103063234e8bc28/`，被 Git 忽略。
- 固定检查配置：`configs/local_model_smoke.json`。这只是本轮工程选择，不是最终研究 checkpoint/量化/解码/提取协议的批准。

## Scope of the completed check

现有 Python/CUDA/NF4 小型算子验证见 ENVIRONMENT.md；不将其重复计为研究结果。

本轮已验证：

1. 下载文件大小与官方 LFS SHA256，固定 tokenizer/config revision。
2. NF4 + double quantization、FP16 compute、SDPA、batch=1，显式放在 GPU 0；不允许静默 CPU offload。
3. 三条虚构、无 benchmark 来源的输入，实际长度分别为 512/1024/2048 tokens。完整保留 “Mira was born in Luma” 及问题，填充内容仅用于工程长度检查。
4. Greedy、repetition_penalty=1.05、最多 32 个新 token；此选择仅用于工程 smoke，不代表贪心优于采样，也不是正式答案预算。
5. 对实际生成的完整序列再运行 backbone forward，关闭 KV cache 和词表 logits 输出，查看返回状态的数量、形状、数值和 token 位置。随后已另行完成与生成时 cached states 的工程对照，结果见下方专节；两条路径不逐值等价。
6. 保存少量逐层向量到 `results/raw/model_smoke/`，检查序列化后逐值一致；只把配置、脚本、JSON 摘要及哈希纳入 Git。

工程脚本：`scripts/download_candidate.py`、`scripts/check_model_feasibility.py`。它们不生成正式 EI/EU 数据、不调用评测 judge、不训练 probe、不执行恢复动作。

## Completed engineering results

**CONFIRMED（2026-09-09，本机离线检查）**：固定 revision 的 Qwen2.5-7B-Instruct 在 RTX 4060 Laptop 8 GB 上以 NF4 double quantization、FP16 compute、SDPA、batch 1、GPU 0 完成加载、生成、完整序列 backbone hidden-state 检查及向量保存/读取。最终摘要为 `docs/model_checks/2026-09-09-smoke.json`，其 `source_sha256` 与本轮脚本、配置、lock、下载 manifest 相匹配。

- 加载耗时约 8.80 s；全部参数设备检查结果为 `cuda:0`，`is_loaded_in_4bit=true`，未发现 CPU offload。当前 Transformers 模型实例不暴露 `hf_device_map`，因此脚本直接核对参数设备。
- `model.get_memory_footprint()` 为 5,443,300,864 bytes（约 5.07 GiB）；加载峰值 allocated / reserved 分别约 5.30 / 5.33 GiB。约 0.5 s 间隔的整卡采样峰值为 6,288 MiB，进程 RSS 采样峰值约 13.28 GiB；整卡数字包含其他应用，采样器不是精确 allocator trace。
- 512 / 1024 / 2048 个输入 token 均生成 `Luma` 加 EOS，共 3 个 generated token，未触及 32-token 上限；生成分别约 0.75 / 0.64 / 1.20 s。
- 对完整生成序列返回 29 个 FP16 hidden-state tensors，形状分别为 `1×515×3584`、`1×1027×3584`、`1×2051×3584`，全部有限。按本机 Transformers 5.16.1 实现，返回索引 0 为首个 decoder block 的 embedding 输入，索引 1–27 为对应 blocks 输出，索引 28 为 block 28 后再经 final RMSNorm 的 `last_hidden_state`；标准 tuple 不保留 raw block-28 output。工程检查已验证索引 0 与 embedding 输出逐值相等、索引 28 与 `last_hidden_state` 逐值相等。该源码语义不等于研究已选择主分析层，升级依赖后须重新核对。
- 三条输入的最后输入 token 都是换行符 `Ċ`，不是最后一个 evidence token；最后生成 token 是 `<|im_end|>`。工程提取中每例有 2 个 nonterminal answer tokens；这些观察不冻结 pre-answer、EOS、pooling 或 layer numbering 语义。
- 每个长度保存四类 `29×3584` FP16 向量，每个 safetensors 文件 831,864 bytes；脚本内逐值 round trip 通过。本轮另行核对报告中的 token/vector SHA256 与磁盘文件一致，并重新加载三个 safetensors，shape、dtype、有限性均符合报告。
- hidden-state 阶段最大 PyTorch reserved memory 出现在 2048-token 案例，为约 6.02 GiB；该案例 allocated peak 约 5.88 GiB。运行结束后 `nvidia-smi` 显示进程已释放显存。

**记录的失败与修复**：首次尝试在模型已经加载后因直接访问不存在的 `model.hf_device_map` 报 `AttributeError`；第二次已成功报告加载信息并进入 512-token hidden-state 阶段，但因相对 artifact 路径不能直接 `relative_to(root)` 报 `ValueError`。脚本现改为兼容缺失的 `hf_device_map` 并把输入/输出路径统一解析到仓库根目录。两次失败摘要分别保存在 `docs/model_checks/2026-09-09-smoke-attempt1-failed.json` 与 `docs/model_checks/2026-09-09-smoke-attempt2-failed.json`，未伪装为显存或模型失败。

## Cached-generation versus forward-state alignment

**CONFIRMED（2026-09-09，工程诊断）**：在同一 512-token 虚构 prompt 和相同 NF4 smoke 配置下，`generate(return_dict_in_generate=True, output_hidden_states=True)` 返回 3 个 step，每个 step 有 29 个状态；embedding shape 依次为 `1×512×3584`、`1×1×3584`、`1×1×3584`。生成 token 为 `L`、`uma`、`<|im_end|>`。

正确的时序解释是：step 0 包含 prompt prefill 并预测 `L`；step 1 消费 `L` 并预测 `uma`；step 2 消费 `uma` 并预测 EOS。因此可直接对齐 prompt 末位、`L` 和 `uma` 的状态；最后新生成的 EOS 没有自己的 cached state，除非再执行一个 decode step。不能把 step 0 末位错当成第一个 generated token 的状态。

- 与一次包含完整 515-token 序列的 `use_cache=false` forward 比较时，共有 87 个位置×层索引比较：3 个 embedding 对应逐值相等；以仅作诊断、未冻结的 `rtol=1e-3, atol=1e-3` 判断有 11 项 allclose。最坏绝对差为 0.25；最坏相对 L2 约 0.002898，出现在 prompt 末位的返回索引 28；最低 cosine 约 0.9999958。证据：`docs/model_checks/2026-09-09-cache-alignment.json`。
- 为拆分序列长度与 cache 影响，又将每个 cached state 与恰好相同 token prefix 的独立 `use_cache=false` forward 末位比较。prompt prefill 的 29 个返回索引全部逐值相等；总计 87 项中 31 项逐值相等、35 项通过上述诊断 allclose。生成 token 的 embedding 相等，但 Transformer layer outputs 仍非逐值相同；最坏绝对差 0.25（`L`，返回索引 27），最坏相对 L2 约 0.002403（`L`，返回索引 20），最低 cosine 约 0.9999971。证据：`docs/model_checks/2026-09-09-cache-prefix-alignment.json`。

**Interpretation limit**：这些值显示两条路径高度相似但并非逐值等价；本轮没有设定科研可接受误差，也没有证明 probe 结果对该差异不敏感。工程结果要求正式协议选择并固定一种提取路径，不能在训练/验证/测试之间混用 cached-generation 与 full-forward states。是否需要 EOS state、如何获取以及是否值得额外 forward，仍是 OPEN QUESTION。

对应脚本为 `scripts/check_cached_state_alignment.py` 和 `scripts/check_prefix_state_alignment.py`。两份 JSON 都记录自身及依赖脚本、配置、lock 和下载 manifest 的 SHA256；status 为 `completed`，不是“研究等价性通过”。

## Synthetic decoding-behavior check

**CONFIRMED（2026-09-09，工程诊断；不是正式 preflight）**：新增 6 条无 benchmark 来源、答案可由虚构上下文直接读取或简单组合的短输入。固定同一模型、NF4/FP16/SDPA、chat template、prompt 和 32-token 上限，运行 greedy 2 次，以及上游 sampling 候选参数 `temperature=0.7`、`top_p=0.8`、`top_k=20` 配合预声明 seeds 11/22/33，共 30 条轨迹。配置：`configs/synthetic_decoding_check.json`；脚本：`scripts/check_decoding_behavior.py`；结果：`docs/model_checks/2026-09-09-decoding-behavior.json`（status: completed）。

- 30/30 输出均非空、单行、内容不超过 8 tokens，并以 EOS 正常结束；0 条触及 32-token 上限，0 条出现重复 trigram。greedy / sampling 平均生成 token 都为 4。每次生成的最大 PyTorch reserved memory 约 5.34 GiB。
- 每个案例的 2 次 greedy 与 3 个 sampling seeds 均产生同一 token trajectory；六个案例的 sampling unique trajectory count 都为 1。这只能说明这组输入在当前短答案指令下过于确定，不能证明 sampling 普遍稳定，也无法支持在 greedy 与 sampling 中择优。
- 极简工程匹配在每轮只匹配 4/6：`Ember laboratory` 相对 reference `Ember`，`The silver bell.` 相对 reference `silver bell` 被判不匹配，但输出仍直接受虚构上下文支持。这里不事后修改规则来提高计数；该观察说明 trim/casefold 类规则不能自动替代正式 aliases / A(q,y) 协议。
- 有效生成配置已写入结果：greedy `do_sample=false` 且 sampling-only fields 为 null；sampling `do_sample=true`、0.7/0.8/20。Transformers 仍打印 sampling-only flag 校验提示；实际 effective config 与逐条轨迹已保存。
- greedy / sampling 平均单条生成时间约 0.235 / 0.209 s，但样本极少、sampling 在后运行且可能受 warm-up/cache 影响，不据此作速度优劣结论。

**Interpretation limit**：这是 synthetic behavior check，不是 v1.3 所要求的正式独立 preflight。正式 preflight 的问题数、重复数、A(q,y)、aliases、有效格式与接受标准仍须在运行前冻结；不得用本轮全部轨迹相同来选择 decoding，也不得把这里的工程 reference match 计为研究正确率。

## Observations already verified

- **CONFIRMED**：固定版本的 tokenizer 已下载并能离线加载；输入构造检查得到恰好 512、1024、2048 tokens，必要证据和问题均保留。
- **CONFIRMED**：这三条模板化输入的最后一个输入 token 为换行符（tokenizer 显示 `Ċ`）。它不是“最后一个证据文本 token”；正式 pre-answer token 定义仍需明确。
- 原生 Xet 下载在未完成时被主动中止，随后改为官方 HTTPS。Windows 目录列表对打开中的临时文件大小/修改时间可能滞后，后续通过实际打开文件取得长度；不能仅凭目录列表断言 Xet 下载完全没有进展。
- 普通 HTTPS 通过同一固定 revision 完成下载及文件校验；传输切换不改变模型选择。上述 manifest 记录文件大小、SHA256 及权重分片的上游 LFS SHA256。

## Reproduce the offline engineering check

从项目根目录运行，使用 ENVIRONMENT.md 中已经锁定的环境：

```powershell
& .\.venv\Scripts\python.exe -u -B .\scripts\check_model_feasibility.py --config .\configs\local_model_smoke.json --download-manifest .\docs\model_checks\2026-09-09-download.json --output .\tmp\candidate-model-check.rerun.json --artifacts .\results\raw\model_smoke\rerun
```

该命令使用已下载并验证的本地模型，脚本强制 Hugging Face offline mode；输出写入 rerun 路径，不覆盖本轮保存的历史证据。只有在本地模型损坏或明确需要重新核验上游文件时，才需要另行运行联网下载/校验命令。

## Interpretation limits

- 本轮没有正式数据集、A(q,y)/S(q,C) 标注、EI/EU 条件或模型准确率结果。
- 三个长度的短答案 smoke 不能证明长答案、更长上下文、batch>1 或全部正式样本都可运行。
- 保存了哪些工程向量，不等于采用它们作为论文最终表征；EOS、embedding、层编号、padding 和 pooling 语义仍需冻结。
- 固定 NF4 配置下的可行性不能自动外推到未量化模型。
- `transformers` 在 greedy smoke 中提示 `temperature`、`top_p`、`top_k` 等非采样 flag 不生效；本轮没有据此比较或选择正式 decoding。正式生成前的独立 decoding preflight 仍未运行。
- cached-generation 与 full-forward / identical-prefix forward 的工程差异已测量，但正式状态来源与数值接受标准尚未冻结；不得把高 cosine 单独解释为科研等价。
- synthetic greedy/sampling 检查未发现终止、截断或重复问题，但题目过于容易且两种模式轨迹完全相同，不能替代正式 decoding preflight 或配置选择。

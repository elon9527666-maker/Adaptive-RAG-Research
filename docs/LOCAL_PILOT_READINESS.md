# Local Pilot Readiness

Date: 2026-09-09
Status: **CONFIRMED** 独立环境、小型 CUDA/NF4 算子、固定 revision 下载、完整模型 smoke、状态路径对齐及 synthetic decoding behavior check 已完成。正式模型数值配置、状态提取语义和 decoding preflight 仍为 **PROPOSED / OPEN QUESTION**。不是研究实验结果或最终模型选型。

当前环境证据与使用方法见 [ENVIRONMENT.md](ENVIRONMENT.md)，已安装版本以 pyproject.toml/uv.lock 为准。第 1 节保留安装前的历史观察，不代表当前仍缺依赖。

## 1. 初始只读检查（安装前）

| 项目 | 证据与边界 |
|---|---|
| 当前算力来源 | **USER-CONFIRMED**：暂时仅能使用个人电脑；i7-13650HX、32 GB RAM、64 位 x64 系统。 |
| 独显 | **CONFIRMED**：nvidia-smi 返回 RTX 4060 Laptop GPU、8188 MiB 总显存、驱动 592.00（前一轮同日检查）。 |
| 磁盘 | **CONFIRMED**：本轮 Get-PSDrive 返回 C 盘空闲约 242.9 GiB；瞬时读数。 |
| 默认 Python | 当前 Codex 进程的 Get-Command python 指向 LibreOffice 自带解释器；实查版本 3.12.13。不要将其改作项目环境。 |
| 应用自带 Python | Codex 缓存解释器版本 3.12.14；是应用依赖，不是项目独立环境。 |
| 依赖 | 两个解释器的 importlib.metadata 均未发现 torch、transformers、accelerate、bitsandbytes、safetensors、huggingface-hub。没有可用于本轮 CUDA import/模型推理验证的已确认环境。 |
| 项目环境与缓存 | 仓库根目录未见 .venv；用户默认 .cache/huggingface/hub 不存在。常见用户/ProgramData 下 miniconda3、anaconda3 路径未见目录。 |
| 查找局限 | py -0p 在当前 Codex 执行账号下报告 No installed Pythons found；未遍历全部磁盘、其他账号注册表、WSL 或自定义环境。因此不能断言整台电脑未安装 Python 或没有任何模型缓存。 |

检查方式：Get-Command、Get-PSDrive、Test-Path、py -0p，以及两个解释器的 `-B` 只读版本/包元数据查询。没有安装软件、下载模型、创建实验代码或运行模型。

## 2. 优先候选及选择理由

**CONFIRMED（工程候选） / PROPOSED（正式研究）**：`Qwen/Qwen2.5-7B-Instruct` 固定 revision 已完成本机工程验证，但不是最终研究协议选型。

- **CONFIRMED（官方模型卡）**：7.61B 参数、28 层、instruction-tuned causal LM、Apache-2.0；提供 Transformers 和聊天模板用法。
- **CONFIRMED（官方 config）**：hidden_size=3584，28 个 query heads、4 个 KV heads。这些用于资源估算，不替代真实 hidden-state 返回值检查。
- **推断/选择理由**：符合现有 7–8B 范围，模型接口可用于逐层表征研究；本轮将其作为常规指令模型候选，以降低额外长 thinking 输出的协议复杂度。模型依然可能输出解释或推理，不能直接假定只有短答案。
- **CONFIRMED / OPEN QUESTION**：工程检查固定 revision `a09a35458c702b33eeacc393d103063234e8bc28`、同 revision tokenizer/chat template、NF4/FP16 与锁定运行库，并已验证本机可运行。是否将这些值用于正式研究、贪心或采样适用性及量化表征影响仍未决定。

来源：[模型卡](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)、[config.json](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/config.json)、`model_checks/2026-09-09-download.json` 与 `MODEL_FEASIBILITY.md`。原始权重已经按固定 revision 下载和校验；不得以可变化的 main 分支替代该复现标识。

## 3. 候选运行配置（未冻结）

| 项目 | 候选方案 | 仍需验证 |
|---|---|---|
| 环境 | **已建立并锁定**项目专用 Python 3.12.14 x64 / GPU PyTorch / Transformers / bitsandbytes 环境，见 ENVIRONMENT.md | 小型算子与完整模型工程检查已通过；正式配置仍待冻结 |
| 权重 | 工程检查已使用 bitsandbytes 4-bit NF4 + double quantization | 本机可运行已验证；数值配置对研究结论的影响仍未知 |
| 计算精度 | 工程检查使用 FP16 compute；不混同于 4-bit 权重精度 | 状态有限性已通过；正式精度仍待定 |
| batch size | 工程检查使用 1 | 正式吞吐与更大 batch 未验证 |
| 长度 | 已检查 512、1024、2048 个实际输入 token，工程 max_new_tokens=32 | 不是正式上下文/答案上限；长答案与更长上下文未验证，不得截掉必要支持证据以求装入显存 |
| 设备 | 优先检查能否完全使用独显推理 | 记录实际 device map，不能自动 CPU offload 后宣称 8 GB GPU 全驻留可行；offload 是单独记录的备选 |
| 状态 | 形状、有限性、token 时序、保存读取及 cached/full-forward 数值差异已检查 | 正式路径、pooling、EOS、layer numbering、padding 及持久化语义尚未冻结 |

**CONFIRMED（官方文档支持范围）**：bitsandbytes 文档列出 Windows x86-64 / NVIDIA CUDA 构建和 NF4/FP4 支持，最低要求 Python 3.10、PyTorch 2.4。属于平台支持信息，不表示本机组合已测试。来源：[安装指南](https://huggingface.co/docs/bitsandbytes/main/en/installation)、[Transformers 量化说明](https://huggingface.co/docs/transformers/main/en/quantization/bitsandbytes)。执行前核对选定稳定版本的要求，不直接将 main 文档等同于已安装版本。

**理论估算，不是显存实测**：7.61B 参数若全部用 16-bit 表示，权重约 15.22 GB；若全部理想化为 4-bit，约 3.81 GB。但部分模块可能不量化，还有量化元数据、KV cache、激活、输出 logits 和采集张量，因此不能以 3.81 GB 断言能够运行。在 28 层、hidden_size=3584、2048 tokens、FP16、batch=1 条件下，仅一份全部层/token 的表示就约 392 MiB（不含 embedding、额外复制或缓存）。此算式也不保证生成接口只保留一份张量。

量化可能改变答案和内部表示。正式报告必须写清 checkpoint、revision、量化和 compute dtype；不能声称量化模型的结果自动代表未量化模型。

## 4. 分两阶段检查，避免先做正式实验

### Stage A：环境与采集 smoke check（已完成）

1. **已完成**：建立独立环境，固定依赖版本；CUDA 可用性、设备型号与小型 NF4 算子已验证。证据：`environment_checks/2026-09-08.json`。
2. **已完成**：固定 Qwen2.5-7B-Instruct revision，下载并校验模型/tokenizer 文件。证据：`model_checks/2026-09-09-download.json`。
3. **已完成**：用虚构短输入验证生成、停止、hidden-state 形状、有限值、token 对齐与 safetensors 回读；这些不是 EI/EU 数据。
4. **已完成**：检查 512/1024/2048 输入长度，记录 GPU/RAM、加载/生成/forward 时间和状态文件大小；最大 PyTorch reserved peak 约 6.02 GiB。证据：`MODEL_FEASIBILITY.md` 与 `model_checks/2026-09-09-smoke.json`。
5. **已完成且保留限制**：未发生 OOM/NaN/生成循环；cached/full-forward 状态高度相似但不逐值等价，最后生成 EOS 无 cached state。Stage A 只证明指定工程配置可运行，不批准正式数值或提取协议。

### Stage B：正式解码预检查（未来计划）

2026-09-09 已先运行一个更窄的 6 题 synthetic behavior check：30 条轨迹均正常结束，但 greedy 与三个 sampling seeds 对每题输出完全相同，无法选择 decoding；工程 reference match 还暴露了 aliases/表面形式问题。它不满足下列正式 Stage B 所需的预冻结问题集、A(q,y) 和接受标准，不能替代正式 preflight。证据：`model_checks/2026-09-09-decoding-behavior.json`。

- 暂拟 20 个独立开发问题，按原问题划分，C+/C− 同组；不得再用于正式 train/validation/test 任一分区。该数量只能发现明显问题，不能证明两种解码统计等效。
- **先确定预检查的 A(q,y) 评分规则和证据标注流程**，再对比正确率；正式 A 规则仍须在正式样本生成前冻结。
- G：greedy，do_sample=false、num_beams=1，清除不适用的 temperature/top_p/top_k 设置；其余处理与 S 一致。
- S：以官方 generation_config 为参照，do_sample=true、temperature=0.7、top_p=0.8、top_k=20、repetition_penalty=1.05；拟使用三个预先指定种子 11/22/33。G 也保留相同 repetition_penalty。这些值是候选和上游配置事实，不是本项目已冻结协议。
- 固定模型/量化/模板/输入/输出预算与停止规则；保存完整有效 generation config，防止库默认值影响比较。种子控制不保证跨版本或环境逐字一致。
- 检查重复/循环、截断、格式、正确率、弃答、生成 token 数、耗时及采样波动；报告所有检查样本，不先按 A=0 筛选后再比较解码表现。
- 不用 EI/EU probe 分数选择解码设置。可接受的退化幅度尚未定义；在正式选择前明确，不根据结果倒推标准。
- 此阶段不执行 recovery A/B、不训练 probe；本轮没有任何运行结果。

来源：[上游 generation_config](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/generation_config.json)、[生成参数与状态输出](https://huggingface.co/docs/transformers/main_classes/text_generation)。

## 5. 下一项实际工作与边界

独立环境、固定 checkpoint 下载/校验、完整模型 smoke、状态对齐和 synthetic decoding behavior check 已完成。下一项是在正式数据生成前冻结 A(q,y)/aliases、正式 preflight 集与接受标准，并据此选择 decoding；同时选择统一的 cached 或 full-forward 状态路径。不是开始大规模数据生成。

模型、量化、解码、样本量和 hidden-state 提取语义均保留 OPEN QUESTION。若后续采纳此方案，应把已决定事项写入 DECISIONS.md，记录完整证据和变更理由；本候选报告不替代最终协议。

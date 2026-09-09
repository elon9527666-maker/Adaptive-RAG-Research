# Local GPU Environment

Verified: 2026-09-08; model feasibility updated 2026-09-09

**CONFIRMED**：项目独立环境已建立，并通过依赖完整性、CUDA FP16 计算与小型 NF4 量化算子检查。这是基础设施验证，不是研究实验。其后固定 revision 的 Qwen2.5-7B-Instruct 已下载、校验并完成离线工程 smoke；模型结果与限制见 `docs/MODEL_FEASIBILITY.md`。正式数据集、EI/EU 样本与研究 hidden-state 采集协议仍未建立或冻结。

## Installed configuration

| Component | Verified version / setting |
|---|---|
| OS | Windows 11 x64；检查报告的 platform 字段记录具体 build |
| GPU | NVIDIA GeForce RTX 4060 Laptop GPU，8188 MiB |
| NVIDIA driver | 592.00 |
| Python | 3.12.14，项目 `.python/` 下的 uv-managed CPython |
| Environment manager | uv 0.12.10 |
| PyTorch | 2.14.0+cu130，CUDA runtime 13.0 |
| Transformers | 5.16.1 |
| Accelerate | 1.14.0 |
| bitsandbytes | 0.50.2 |
| Safetensors | 0.8.0 |
| huggingface-hub | 1.30.0 |

直接依赖和专用 PyTorch CUDA 下载源在 `pyproject.toml`；完整解析版本、来源及文件哈希在 `uv.lock`；Python patch 版本在 `.python-version`。当前 lock 专用于 Windows x64 / Python 3.12，不能声称跨平台已验证。

uv 引导 wheel 来源为官方 PyPI，版本及 SHA256 固定在 `scripts/setup_environment.ps1`。uv-managed Python 使用 Astral 的 python-build-standalone 分发，不依赖 LibreOffice 或 Codex 缓存里的 Python。未修改系统 PATH、系统 Python、显卡驱动或系统 CUDA Toolkit；PyTorch wheel 提供所需的 CUDA 运行库。

## Use the existing environment

在项目根目录运行以下命令，无需激活环境，也不要使用可能指向 LibreOffice 的裸 `python`：

```powershell
& .\.venv\Scripts\python.exe --version
& .\.venv\Scripts\python.exe -B .\scripts\check_environment.py --output .\tmp\environment-check.latest.json
```

第二条仅检查软件和小型合成张量，不下载模型。它返回非零退出码表示检查失败，并在 JSON 中记录 failed_stage/error。新检查输出写入被忽略的 tmp，避免自动覆盖已保存的历史证据。

## Recreate the environment

保留 `pyproject.toml`、`uv.lock`、`.python-version` 和 scripts 后，从项目根目录运行：

```powershell
& .\scripts\setup_environment.ps1
```

此脚本下载经固定 SHA256 验证的 uv、安装固定 Python、按 lock 同步依赖并检查兼容性；不下载模型/数据、不修改 Git、不更新锁文件、不改系统 Python。已有同版本环境会复用。需要联网，首次 PyTorch GPU wheel 下载约 1.9 GiB，另需其他依赖和解压空间。

- `.python/`：独立基础解释器；`.venv/` 依赖它，不能只保留 `.venv/` 然后删除 `.python/`。
- `.venv/`：项目依赖。
- `.tools/`：固定版本的引导工具。
- `tmp/uv-cache/`：安装缓存。
- 以上目录均被 `.gitignore` 忽略；small manifests、脚本、说明和验证摘要纳入版本控制。
- 对外分享或移动仓库后应使用脚本重建环境，不能复制现有 `.venv/` 当作可移植安装。

## Actual verification evidence

脚本：`scripts/check_environment.py`。

已保存结果：`docs/environment_checks/2026-09-08.json`，UTC 时间 2026-09-08T11:10:32.182991+00:00。

对应脚本、配置、锁文件及结果的 SHA256，连同 uv 下载来源，保存在 `docs/environment_checks/2026-09-08.manifest.json`；用于识别这次检查的具体版本。

- `uv sync --locked --no-dev` 再次执行成功，38 个已安装依赖通过 `uv pip check`。
- `torch.cuda.is_available()` 为 true，设备为 RTX 4060 Laptop，compute capability 8.9。
- 小型 FP16 GPU identity matmul 通过，与预期结果最大绝对误差 0。
- 小型 64×64 NF4 linear（double quantization，FP16 compute）运行成功，输出 4×64 且为有限值；相对 FP16 参考的 L2 误差约 0.024725。该数字仅来自确定的小张量检查，**不是模型准确率损失**；脚本中的 0.25 是粗略算子 smoke 阈值，不是研究接受标准。
- Transformers 的 Qwen2 模型类可导入，BitsAndBytesConfig 可构造；没有实例化或加载预训练模型。
- 检查输出一条缺少 Triton 的 FLOP 计数提示；本轮未使用 Triton kernel 或 FLOP 计数，检查通过。未为了该提示安装额外编译环境。

**CONFIRMED / OPEN QUESTION**：现有 NF4 工程配置已证明固定 Qwen2.5-7B-Instruct revision 能在本机对 512/1024/2048-token 虚构短答案输入生成并完成 full-forward 状态提取；最大 PyTorch reserved peak 约 6.02 GiB。cached-generation 与 full-forward / identical-prefix forward 的工程对照也已完成，结果高度相似但不逐值等价，尚未设科研接受标准或选定正式路径。现有检查没有验证更长答案/上下文、batch>1 或正式样本吞吐。量化对研究结论的影响、正式 compute dtype、解码设置、token/EOS/layer/pooling 语义仍未验证或冻结。详见 MODEL_FEASIBILITY.md、LOCAL_PILOT_READINESS.md 和 PROJECT_CONTEXT.md。

## Sources

- [PyTorch 安装说明](https://pytorch.org/get-started/locally/)
- [PyTorch 官方 CUDA 13.0 wheel index](https://download.pytorch.org/whl/cu130/torch/)
- [uv Python 分发与版本说明](https://docs.astral.sh/uv/concepts/python-versions/)
- [bitsandbytes 安装支持](https://huggingface.co/docs/bitsandbytes/main/en/installation)
- [Transformers PyPI](https://pypi.org/project/transformers/5.16.1/)

联网文档用于选型；本机已安装版本与检查报告是当前环境状态的直接证据。

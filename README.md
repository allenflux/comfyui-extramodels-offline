<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="ExtraModels · 按模型架构搭配文本编码器与采样条件"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/025-pixart-resolution.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

为 DiT、HunyuanDiT、PixArt 和 Sana 等架构补充模型加载、文本编码与潜空间初始化工具。搭建工作流时，按模型架构选用对应的编码器和条件节点。

## 使用示例

![载入混元扩散模型 → 选择匹配的文本编码器 → 编码提示词 → 连接采样器](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.4**　·　**31** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-extramodels-offline@1.0.4 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **ExtraVAELoader**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ExtraVAELoader](docs-cn/ports-01.md#node-1) | `ExtraVAELoader` | 3 / 0 | `VAE` |
| [DitCheckpointLoader](docs-cn/ports-01.md#node-2) | `DitCheckpointLoader` | 3 / 0 | `MODEL` |
| [DiTCondLabelEmpty](docs-cn/ports-01.md#node-3) | `DiTCondLabelEmpty` | 1 / 0 | `CONDITIONING` |
| [DiTCondLabelSelect](docs-cn/ports-01.md#node-4) | `DiTCondLabelSelect` | 2 / 0 | `CONDITIONING` |
| [Gemma Loader](docs-cn/ports-01.md#node-5) | `GemmaLoader` | 3 / 0 | `GEMMA` |
| [Gemma Text Encode](docs-cn/ports-01.md#node-6) | `GemmaTextEncode` | 2 / 0 | `CONDITIONING` |
| [Hunyuan DiT Checkpoint Loader](docs-cn/ports-01.md#node-7) | `HYDiTCheckpointLoader` | 2 / 0 | `MODEL` |
| [Hunyuan DiT Size Conditioning (advanced)](docs-cn/ports-01.md#node-8) | `HYDiTSrcSizeCond` | 3 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode](docs-cn/ports-01.md#node-9) | `HYDiTTextEncode` | 4 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode (simple)](docs-cn/ports-01.md#node-10) | `HYDiTTextEncodeSimple` | 3 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encoder Loader](docs-cn/ports-02.md#node-11) | `HYDiTTextEncoderLoader` | 4 / 0 | `CLIP` · `T5` |
| [MiaoBi Checkpoint Loader (Diffusers)](docs-cn/ports-02.md#node-12) | `MiaoBiDiffusersLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [MiaoBi CLIP Loader](docs-cn/ports-02.md#node-13) | `MiaoBiCLIPLoader` | 1 / 0 | `CLIP` |
| [PixArt Checkpoint Loader](docs-cn/ports-02.md#node-14) | `PixArtCheckpointLoader` | 2 / 0 | `MODEL` |
| [PixArt Checkpoint Loader (auto)](docs-cn/ports-02.md#node-15) | `PixArtCheckpointLoaderSimple` | 1 / 0 | `MODEL` |
| [PixArt ControlNet Conditioning](docs-cn/ports-02.md#node-16) | `PixArtControlNetCond` | 2 / 0 | `CONDITIONING` |
| [PixArt Load LoRA](docs-cn/ports-02.md#node-17) | `PixArtLoraLoader` | 3 / 0 | `MODEL` |
| [PixArt Resolution Conditioning](docs-cn/ports-02.md#node-18) | `PixArtResolutionCond` | 3 / 0 | `CONDITIONING` |
| [PixArt Resolution Select](docs-cn/ports-02.md#node-19) | `PixArtResolutionSelect` | 2 / 0 | `INT` |
| [PixArt T5 from SD3 CLIP](docs-cn/ports-02.md#node-20) | `PixArtT5FromSD3CLIP` | 2 / 0 | `CLIP` |
| [PixArt T5 Text Encode \[Reference\]](docs-cn/ports-03.md#node-21) | `PixArtT5TextEncode` | 2 / 0 | `CONDITIONING` |
| [Empty Sana Latent Image](docs-cn/ports-03.md#node-22) | `EmptySanaLatentImage` | 3 / 0 | `LATENT` |
| [Sana Checkpoint Loader](docs-cn/ports-03.md#node-23) | `SanaCheckpointLoader` | 2 / 0 | `MODEL` |
| [Sana Resolution Conditioning](docs-cn/ports-03.md#node-24) | `SanaResolutionCond` | 3 / 0 | `CONDITIONING` |
| [Sana Resolution Select](docs-cn/ports-03.md#node-25) | `SanaResolutionSelect` | 2 / 0 | `INT` |
| [Sana Text Encode](docs-cn/ports-03.md#node-26) | `SanaTextEncode` | 2 / 0 | `CONDITIONING` |
| [T5 Text Encode](docs-cn/ports-03.md#node-27) | `T5TextEncode` | 2 / 0 | `CONDITIONING` |
| [T5v1.1 Loader](docs-cn/ports-03.md#node-28) | `T5v11Loader` | 5 / 0 | `T5` |
| [Force/Set CLIP Device](docs-cn/ports-03.md#node-29) | `OverrideCLIPDevice` | 2 / 0 | `CLIP` |
| [Force/Set VAE Device](docs-cn/ports-03.md#node-30) | `OverrideVAEDevice` | 2 / 0 | `VAE` |
| [Empty DCAE Latent Image](docs-cn/ports-04.md#node-31) | `EmptyDCAELatentImage` | 3 / 0 | `LATENT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-extramodels-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_ExtraModels](https://github.com/city96/ComfyUI_ExtraModels) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`2` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `10` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>

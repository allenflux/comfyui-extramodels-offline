# ExtraModels

简体中文 · [English](README.en.md)

## 简介

为 DiT、HunyuanDiT、PixArt 和 Sana 等架构补充模型加载、文本编码与潜空间初始化工具。

**主要功能**

- 为 DiT、HunyuanDiT、PixArt 和 Sana 提供专用加载器
- 支持 CLIP、T5 与 Gemma 文本编码
- 按 PixArt 和 Sana 模型选择分辨率条件

<details>
<summary>常用参数的可选值</summary>

- [Hunyuan DiT Text Encoder Loader](docs-cn/ports-02.md#node-11) · `dtype`  
  `default` · `auto (comfy)` · `FP32` · `FP16` · `BF16`

</details>

<a name="catalog"></a>

[查看全部 31 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>为混元模型编码提示词</summary>

按模型架构选择加载器、文本编码器和潜变量初始化节点。搭建混元工作流时，先用配套编码器处理提示词，再将条件与模型送入采样器。

相关节点　[Hunyuan DiT Checkpoint Loader](docs-cn/ports-01.md#node-7) · [Hunyuan DiT Text Encoder Loader](docs-cn/ports-02.md#node-11) · [Hunyuan DiT Text Encode](docs-cn/ports-01.md#node-9)

![为混元模型编码提示词](docs-cn/art/workflow.svg)

![Hunyuan DiT Checkpoint Loader 接线图](docs-cn/art/node-007.svg)

</details>

<details>
<summary>查找方形画幅预设</summary>

按 `PixArtMS_XL_2` 模型和 `1.00` 的宽高比查询预设分辨率，预览宽度。

示例节点　[PixArt Resolution Select](docs-cn/ports-02.md#node-19)

![查找方形画幅预设](docs-cn/art/node-019.svg)

</details>

## ComfyUI 工作流

[查找方形画幅预设 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/025-pixart-resolution.json)

预览文本应包含 `1024`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-extramodels-offline@1.0.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Hunyuan DiT Checkpoint Loader`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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

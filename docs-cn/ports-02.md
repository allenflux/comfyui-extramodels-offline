# ComfyUI\_ExtraModels · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Hunyuan DiT Text Encoder Loader](#node-11) | `HYDiTTextEncoderLoader` | 4 / 0 | `CLIP` · `T5` |
| [MiaoBi Checkpoint Loader (Diffusers)](#node-12) | `MiaoBiDiffusersLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [MiaoBi CLIP Loader](#node-13) | `MiaoBiCLIPLoader` | 1 / 0 | `CLIP` |
| [PixArt Checkpoint Loader](#node-14) | `PixArtCheckpointLoader` | 2 / 0 | `MODEL` |
| [PixArt Checkpoint Loader (auto)](#node-15) | `PixArtCheckpointLoaderSimple` | 1 / 0 | `MODEL` |
| [PixArt ControlNet Conditioning](#node-16) | `PixArtControlNetCond` | 2 / 0 | `CONDITIONING` |
| [PixArt Load LoRA](#node-17) | `PixArtLoraLoader` | 3 / 0 | `MODEL` |
| [PixArt Resolution Conditioning](#node-18) | `PixArtResolutionCond` | 3 / 0 | `CONDITIONING` |
| [PixArt Resolution Select](#node-19) | `PixArtResolutionSelect` | 2 / 0 | `INT` |
| [PixArt T5 from SD3 CLIP](#node-20) | `PixArtT5FromSD3CLIP` | 2 / 0 | `CLIP` |

<a name="node-11"></a>

### Hunyuan DiT Text Encoder Loader

工作流标识 `HYDiTTextEncoderLoader`　·　菜单 `ExtraModels/HunyuanDiT`

```mermaid
flowchart LR
    N["Hunyuan DiT Text Encoder Loader"]
    A["clip_name · COMBO<br/>device · COMBO<br/>dtype · COMBO<br/>mt5_name · COMBO"] -->|必填| N
    N -->|输出| Z["CLIP<br/>T5"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `mt5_name` | `COMBO` | 下拉选项 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 2 | `T5` | `T5` | — |

<a name="node-12"></a>

### MiaoBi Checkpoint Loader (Diffusers)

工作流标识 `MiaoBiDiffusersLoader`　·　菜单 `ExtraModels/MiaoBi`

```mermaid
flowchart LR
    N["MiaoBi Checkpoint Loader (Diffusers)"]
    A["model_path · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_path` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-13"></a>

### MiaoBi CLIP Loader

工作流标识 `MiaoBiCLIPLoader`　·　菜单 `ExtraModels/MiaoBi`

```mermaid
flowchart LR
    N["MiaoBi CLIP Loader"]
    A["clip_name · COMBO"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-14"></a>

### PixArt Checkpoint Loader

工作流标识 `PixArtCheckpointLoader`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt Checkpoint Loader"]
    A["ckpt_name · COMBO<br/>model · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-15"></a>

### PixArt Checkpoint Loader (auto)

工作流标识 `PixArtCheckpointLoaderSimple`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt Checkpoint Loader (auto)"]
    A["ckpt_name · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-16"></a>

### PixArt ControlNet Conditioning

工作流标识 `PixArtControlNetCond`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt ControlNet Conditioning"]
    A["cond · CONDITIONING<br/>latent · LATENT"] -->|必填| N
    N -->|输出| Z["cond · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-17"></a>

### PixArt Load LoRA

工作流标识 `PixArtLoraLoader`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt Load LoRA"]
    A["lora_name · COMBO<br/>model · MODEL<br/>strength · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength` | `FLOAT` | -20.0 ～ 20.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-18"></a>

### PixArt Resolution Conditioning

工作流标识 `PixArtResolutionCond`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt Resolution Conditioning"]
    A["cond · CONDITIONING<br/>height · INT<br/>width · INT"] -->|必填| N
    N -->|输出| Z["cond · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `height` | `INT` | 0 ～ 8192 |
| 必填 | `width` | `INT` | 0 ～ 8192 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-19"></a>

### PixArt Resolution Select

工作流标识 `PixArtResolutionSelect`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt Resolution Select"]
    A["model · COMBO<br/>ratio · COMBO"] -->|必填| N
    N -->|输出| Z["width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |

<a name="node-20"></a>

### PixArt T5 from SD3 CLIP

工作流标识 `PixArtT5FromSD3CLIP`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt T5 from SD3 CLIP"]
    A["padding · INT<br/>sd3_clip · CLIP"] -->|必填| N
    N -->|输出| Z["t5 · CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `padding` | `INT` | 1 ～ 300 |
| 必填 | `sd3_clip` | `CLIP` | 文本编码器 |
| 输出 1 | `t5` | `CLIP` | 文本编码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

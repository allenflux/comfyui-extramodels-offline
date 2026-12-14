# ComfyUI\_ExtraModels · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ExtraVAELoader](#node-1) | `ExtraVAELoader` | 3 / 0 | `VAE` |
| [DitCheckpointLoader](#node-2) | `DitCheckpointLoader` | 3 / 0 | `MODEL` |
| [DiTCondLabelEmpty](#node-3) | `DiTCondLabelEmpty` | 1 / 0 | `CONDITIONING` |
| [DiTCondLabelSelect](#node-4) | `DiTCondLabelSelect` | 2 / 0 | `CONDITIONING` |
| [Gemma Loader](#node-5) | `GemmaLoader` | 3 / 0 | `GEMMA` |
| [Gemma Text Encode](#node-6) | `GemmaTextEncode` | 2 / 0 | `CONDITIONING` |
| [Hunyuan DiT Checkpoint Loader](#node-7) | `HYDiTCheckpointLoader` | 2 / 0 | `MODEL` |
| [Hunyuan DiT Size Conditioning (advanced)](#node-8) | `HYDiTSrcSizeCond` | 3 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode](#node-9) | `HYDiTTextEncode` | 4 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode (simple)](#node-10) | `HYDiTTextEncodeSimple` | 3 / 0 | `CONDITIONING` |

<a name="node-1"></a>

### ExtraVAELoader

工作流标识 `ExtraVAELoader`　·　菜单 `ExtraModels`

```mermaid
flowchart LR
    N["ExtraVAELoader"]
    A["dtype · COMBO<br/>vae_name · COMBO<br/>vae_type · COMBO"] -->|必填| N
    N -->|输出| Z["VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dtype` | `COMBO` | `auto` / `FP32` / `FP16` / `BF16` |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_type` | `COMBO` | 下拉选项 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-2"></a>

### DitCheckpointLoader

工作流标识 `DitCheckpointLoader`　·　菜单 `ExtraModels/DiT`

```mermaid
flowchart LR
    N["DitCheckpointLoader"]
    A["ckpt_name · COMBO<br/>image_size · COMBO<br/>model · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-3"></a>

### DiTCondLabelEmpty

工作流标识 `DiTCondLabelEmpty`　·　菜单 `ExtraModels/DiT`

```mermaid
flowchart LR
    N["DiTCondLabelEmpty"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["empty · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `empty` | `CONDITIONING` | 条件数据 |

<a name="node-4"></a>

### DiTCondLabelSelect

工作流标识 `DiTCondLabelSelect`　·　菜单 `ExtraModels/DiT`

```mermaid
flowchart LR
    N["DiTCondLabelSelect"]
    A["label_name · COMBO<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["class · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `label_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `class` | `CONDITIONING` | 条件数据 |

<a name="node-5"></a>

### Gemma Loader

工作流标识 `GemmaLoader`　·　菜单 `ExtraModels/Gemma`

```mermaid
flowchart LR
    N["Gemma Loader"]
    A["device · COMBO<br/>dtype · COMBO<br/>model_name · COMBO"] -->|必填| N
    N -->|输出| Z["GEMMA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `cuda` |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `GEMMA` | `GEMMA` | — |

<a name="node-6"></a>

### Gemma Text Encode

工作流标识 `GemmaTextEncode`　·　菜单 `ExtraModels/Gemma`

```mermaid
flowchart LR
    N["Gemma Text Encode"]
    A["GEMMA<br/>text · STRING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `GEMMA` | `GEMMA` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### Hunyuan DiT Checkpoint Loader

工作流标识 `HYDiTCheckpointLoader`　·　菜单 `ExtraModels/HunyuanDiT`

```mermaid
flowchart LR
    N["Hunyuan DiT Checkpoint Loader"]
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

<a name="node-8"></a>

### Hunyuan DiT Size Conditioning (advanced)

工作流标识 `HYDiTSrcSizeCond`　·　菜单 `ExtraModels/HunyuanDiT`

```mermaid
flowchart LR
    N["Hunyuan DiT Size Conditioning (advanced)"]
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

<a name="node-9"></a>

### Hunyuan DiT Text Encode

工作流标识 `HYDiTTextEncode`　·　菜单 `ExtraModels/HunyuanDiT`

```mermaid
flowchart LR
    N["Hunyuan DiT Text Encode"]
    A["CLIP<br/>T5<br/>text · STRING<br/>text_t5 · STRING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `CLIP` | `CLIP` | 文本编码器 |
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `text_t5` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-10"></a>

### Hunyuan DiT Text Encode (simple)

工作流标识 `HYDiTTextEncodeSimple`　·　菜单 `ExtraModels/HunyuanDiT`

```mermaid
flowchart LR
    N["Hunyuan DiT Text Encode (simple)"]
    A["CLIP<br/>T5<br/>text · STRING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `CLIP` | `CLIP` | 文本编码器 |
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

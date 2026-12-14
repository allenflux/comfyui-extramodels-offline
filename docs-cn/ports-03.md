# ComfyUI\_ExtraModels · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [PixArt T5 Text Encode \[Reference\]](#node-21) | `PixArtT5TextEncode` | 2 / 0 | `CONDITIONING` |
| [Empty Sana Latent Image](#node-22) | `EmptySanaLatentImage` | 3 / 0 | `LATENT` |
| [Sana Checkpoint Loader](#node-23) | `SanaCheckpointLoader` | 2 / 0 | `MODEL` |
| [Sana Resolution Conditioning](#node-24) | `SanaResolutionCond` | 3 / 0 | `CONDITIONING` |
| [Sana Resolution Select](#node-25) | `SanaResolutionSelect` | 2 / 0 | `INT` |
| [Sana Text Encode](#node-26) | `SanaTextEncode` | 2 / 0 | `CONDITIONING` |
| [T5 Text Encode](#node-27) | `T5TextEncode` | 2 / 0 | `CONDITIONING` |
| [T5v1.1 Loader](#node-28) | `T5v11Loader` | 5 / 0 | `T5` |
| [Force/Set CLIP Device](#node-29) | `OverrideCLIPDevice` | 2 / 0 | `CLIP` |
| [Force/Set VAE Device](#node-30) | `OverrideVAEDevice` | 2 / 0 | `VAE` |

<a name="node-21"></a>

### PixArt T5 Text Encode \[Reference\]

工作流标识 `PixArtT5TextEncode`　·　菜单 `ExtraModels/PixArt`

```mermaid
flowchart LR
    N["PixArt T5 Text Encode  Reference"]
    A["T5<br/>text · STRING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-22"></a>

### Empty Sana Latent Image

工作流标识 `EmptySanaLatentImage`　·　菜单 `ExtraModels/Sana`

```mermaid
flowchart LR
    N["Empty Sana Latent Image"]
    A["batch_size · INT<br/>height · INT<br/>width · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-23"></a>

### Sana Checkpoint Loader

工作流标识 `SanaCheckpointLoader`　·　菜单 `ExtraModels/Sana`

```mermaid
flowchart LR
    N["Sana Checkpoint Loader"]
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

<a name="node-24"></a>

### Sana Resolution Conditioning

工作流标识 `SanaResolutionCond`　·　菜单 `ExtraModels/Sana`

```mermaid
flowchart LR
    N["Sana Resolution Conditioning"]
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

<a name="node-25"></a>

### Sana Resolution Select

工作流标识 `SanaResolutionSelect`　·　菜单 `ExtraModels/Sana`

```mermaid
flowchart LR
    N["Sana Resolution Select"]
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

<a name="node-26"></a>

### Sana Text Encode

工作流标识 `SanaTextEncode`　·　菜单 `ExtraModels/Sana`

```mermaid
flowchart LR
    N["Sana Text Encode"]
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

<a name="node-27"></a>

### T5 Text Encode

工作流标识 `T5TextEncode`　·　菜单 `ExtraModels/T5`

```mermaid
flowchart LR
    N["T5 Text Encode"]
    A["T5<br/>text · STRING"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-28"></a>

### T5v1.1 Loader

工作流标识 `T5v11Loader`　·　菜单 `ExtraModels/T5`

```mermaid
flowchart LR
    N["T5v1.1 Loader"]
    A["device · COMBO<br/>dtype · COMBO<br/>path_type · COMBO<br/>t5v11_name · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["T5"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `path_type` | `COMBO` | 下拉选项 |
| 必填 | `t5v11_name` | `COMBO` | 下拉选项 |
| 必填 | `t5v11_ver` | `COMBO` | 下拉选项 |
| 输出 1 | `T5` | `T5` | — |

<a name="node-29"></a>

### Force/Set CLIP Device

工作流标识 `OverrideCLIPDevice`　·　菜单 `ExtraModels/other`

```mermaid
flowchart LR
    N["Force/Set CLIP Device"]
    A["clip · CLIP<br/>device · COMBO"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-30"></a>

### Force/Set VAE Device

工作流标识 `OverrideVAEDevice`　·　菜单 `ExtraModels/other`

```mermaid
flowchart LR
    N["Force/Set VAE Device"]
    A["device · COMBO<br/>vae · VAE"] -->|必填| N
    N -->|输出| Z["VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

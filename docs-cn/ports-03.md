# ExtraModels · 接线图册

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

![PixArt T5 Text Encode (Reference) · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-22"></a>

### Empty Sana Latent Image

工作流标识 `EmptySanaLatentImage`　·　菜单 `ExtraModels/Sana`

![Empty Sana Latent Image · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-23"></a>

### Sana Checkpoint Loader

工作流标识 `SanaCheckpointLoader`　·　菜单 `ExtraModels/Sana`

![Sana Checkpoint Loader · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-24"></a>

### Sana Resolution Conditioning

工作流标识 `SanaResolutionCond`　·　菜单 `ExtraModels/Sana`

![Sana Resolution Conditioning · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `height` | `INT` | 0 ～ 8192 |
| 必填 | `width` | `INT` | 0 ～ 8192 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-25"></a>

### Sana Resolution Select

工作流标识 `SanaResolutionSelect`　·　菜单 `ExtraModels/Sana`

![Sana Resolution Select · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |

<a name="node-26"></a>

### Sana Text Encode

工作流标识 `SanaTextEncode`　·　菜单 `ExtraModels/Sana`

![Sana Text Encode · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `GEMMA` | `GEMMA` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-27"></a>

### T5 Text Encode

工作流标识 `T5TextEncode`　·　菜单 `ExtraModels/T5`

![T5 Text Encode · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-28"></a>

### T5v1.1 Loader

工作流标识 `T5v11Loader`　·　菜单 `ExtraModels/T5`

![T5v1.1 Loader · 接线图](art/node-028.svg)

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

![Force/Set CLIP Device · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-30"></a>

### Force/Set VAE Device

工作流标识 `OverrideVAEDevice`　·　菜单 `ExtraModels/other`

![Force/Set VAE Device · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

# ExtraModels · 接线图册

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

![Hunyuan DiT Text Encoder Loader · 接线图](art/node-011.svg)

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

![MiaoBi Checkpoint Loader (Diffusers) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_path` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-13"></a>

### MiaoBi CLIP Loader

工作流标识 `MiaoBiCLIPLoader`　·　菜单 `ExtraModels/MiaoBi`

![MiaoBi CLIP Loader · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-14"></a>

### PixArt Checkpoint Loader

工作流标识 `PixArtCheckpointLoader`　·　菜单 `ExtraModels/PixArt`

![PixArt Checkpoint Loader · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-15"></a>

### PixArt Checkpoint Loader (auto)

工作流标识 `PixArtCheckpointLoaderSimple`　·　菜单 `ExtraModels/PixArt`

![PixArt Checkpoint Loader (auto) · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-16"></a>

### PixArt ControlNet Conditioning

工作流标识 `PixArtControlNetCond`　·　菜单 `ExtraModels/PixArt`

![PixArt ControlNet Conditioning · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-17"></a>

### PixArt Load LoRA

工作流标识 `PixArtLoraLoader`　·　菜单 `ExtraModels/PixArt`

![PixArt Load LoRA · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength` | `FLOAT` | -20.0 ～ 20.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-18"></a>

### PixArt Resolution Conditioning

工作流标识 `PixArtResolutionCond`　·　菜单 `ExtraModels/PixArt`

![PixArt Resolution Conditioning · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `height` | `INT` | 0 ～ 8192 |
| 必填 | `width` | `INT` | 0 ～ 8192 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-19"></a>

### PixArt Resolution Select

工作流标识 `PixArtResolutionSelect`　·　菜单 `ExtraModels/PixArt`

![PixArt Resolution Select · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |

<a name="node-20"></a>

### PixArt T5 from SD3 CLIP

工作流标识 `PixArtT5FromSD3CLIP`　·　菜单 `ExtraModels/PixArt`

![PixArt T5 from SD3 CLIP · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `padding` | `INT` | 1 ～ 300 |
| 必填 | `sd3_clip` | `CLIP` | 文本编码器 |
| 输出 1 | `t5` | `CLIP` | 文本编码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

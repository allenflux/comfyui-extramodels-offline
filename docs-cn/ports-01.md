# ExtraModels · 接线图册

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

![ExtraVAELoader · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dtype` | `COMBO` | `auto` / `FP32` / `FP16` / `BF16` |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `vae_type` | `COMBO` | 下拉选项 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-2"></a>

### DitCheckpointLoader

工作流标识 `DitCheckpointLoader`　·　菜单 `ExtraModels/DiT`

![DitCheckpointLoader · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-3"></a>

### DiTCondLabelEmpty

工作流标识 `DiTCondLabelEmpty`　·　菜单 `ExtraModels/DiT`

![DiTCondLabelEmpty · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `empty` | `CONDITIONING` | 条件数据 |

<a name="node-4"></a>

### DiTCondLabelSelect

工作流标识 `DiTCondLabelSelect`　·　菜单 `ExtraModels/DiT`

![DiTCondLabelSelect · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `label_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `class` | `CONDITIONING` | 条件数据 |

<a name="node-5"></a>

### Gemma Loader

工作流标识 `GemmaLoader`　·　菜单 `ExtraModels/Gemma`

![Gemma Loader · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `cuda` |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `GEMMA` | `GEMMA` | — |

<a name="node-6"></a>

### Gemma Text Encode

工作流标识 `GemmaTextEncode`　·　菜单 `ExtraModels/Gemma`

![Gemma Text Encode · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `GEMMA` | `GEMMA` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### Hunyuan DiT Checkpoint Loader

工作流标识 `HYDiTCheckpointLoader`　·　菜单 `ExtraModels/HunyuanDiT`

![Hunyuan DiT Checkpoint Loader · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-8"></a>

### Hunyuan DiT Size Conditioning (advanced)

工作流标识 `HYDiTSrcSizeCond`　·　菜单 `ExtraModels/HunyuanDiT`

![Hunyuan DiT Size Conditioning (advanced) · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond` | `CONDITIONING` | 条件数据 |
| 必填 | `height` | `INT` | 0 ～ 8192 |
| 必填 | `width` | `INT` | 0 ～ 8192 |
| 输出 1 | `cond` | `CONDITIONING` | 条件数据 |

<a name="node-9"></a>

### Hunyuan DiT Text Encode

工作流标识 `HYDiTTextEncode`　·　菜单 `ExtraModels/HunyuanDiT`

![Hunyuan DiT Text Encode · 接线图](art/node-009.svg)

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

![Hunyuan DiT Text Encode (simple) · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `CLIP` | `CLIP` | 文本编码器 |
| 必填 | `T5` | `T5` | — |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

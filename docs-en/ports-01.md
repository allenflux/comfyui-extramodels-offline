# ExtraModels · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ExtraVAELoader` · Menu `ExtraModels`

![ExtraVAELoader · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dtype` | `COMBO` | `auto` / `FP32` / `FP16` / `BF16` |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `vae_type` | `COMBO` | Dropdown |
| Output 1 | `VAE` | `VAE` | VAE |

<a name="node-2"></a>

### DitCheckpointLoader

Workflow ID `DitCheckpointLoader` · Menu `ExtraModels/DiT`

![DitCheckpointLoader · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-3"></a>

### DiTCondLabelEmpty

Workflow ID `DiTCondLabelEmpty` · Menu `ExtraModels/DiT`

![DiTCondLabelEmpty · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `empty` | `CONDITIONING` | Conditioning |

<a name="node-4"></a>

### DiTCondLabelSelect

Workflow ID `DiTCondLabelSelect` · Menu `ExtraModels/DiT`

![DiTCondLabelSelect · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `label_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `class` | `CONDITIONING` | Conditioning |

<a name="node-5"></a>

### Gemma Loader

Workflow ID `GemmaLoader` · Menu `ExtraModels/Gemma`

![Gemma Loader · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `device` | `COMBO` | `auto` / `cpu` / `cuda` |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `GEMMA` | `GEMMA` | — |

<a name="node-6"></a>

### Gemma Text Encode

Workflow ID `GemmaTextEncode` · Menu `ExtraModels/Gemma`

![Gemma Text Encode · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `GEMMA` | `GEMMA` | — |
| Required | `text` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-7"></a>

### Hunyuan DiT Checkpoint Loader

Workflow ID `HYDiTCheckpointLoader` · Menu `ExtraModels/HunyuanDiT`

![Hunyuan DiT Checkpoint Loader · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-8"></a>

### Hunyuan DiT Size Conditioning (advanced)

Workflow ID `HYDiTSrcSizeCond` · Menu `ExtraModels/HunyuanDiT`

![Hunyuan DiT Size Conditioning (advanced) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `CONDITIONING` | Conditioning |
| Required | `height` | `INT` | 0 to 8192 |
| Required | `width` | `INT` | 0 to 8192 |
| Output 1 | `cond` | `CONDITIONING` | Conditioning |

<a name="node-9"></a>

### Hunyuan DiT Text Encode

Workflow ID `HYDiTTextEncode` · Menu `ExtraModels/HunyuanDiT`

![Hunyuan DiT Text Encode · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `CLIP` | `CLIP` | Text encoder |
| Required | `T5` | `T5` | — |
| Required | `text` | `STRING` | Text |
| Required | `text_t5` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-10"></a>

### Hunyuan DiT Text Encode (simple)

Workflow ID `HYDiTTextEncodeSimple` · Menu `ExtraModels/HunyuanDiT`

![Hunyuan DiT Text Encode (simple) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `CLIP` | `CLIP` | Text encoder |
| Required | `T5` | `T5` | — |
| Required | `text` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Next](ports-02.md)

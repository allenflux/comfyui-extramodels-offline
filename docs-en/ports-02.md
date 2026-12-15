# ExtraModels · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `HYDiTTextEncoderLoader` · Menu `ExtraModels/HunyuanDiT`

![Hunyuan DiT Text Encoder Loader · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `mt5_name` | `COMBO` | Dropdown |
| Output 1 | `CLIP` | `CLIP` | Text encoder |
| Output 2 | `T5` | `T5` | — |

<a name="node-12"></a>

### MiaoBi Checkpoint Loader (Diffusers)

Workflow ID `MiaoBiDiffusersLoader` · Menu `ExtraModels/MiaoBi`

![MiaoBi Checkpoint Loader (Diffusers) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_path` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-13"></a>

### MiaoBi CLIP Loader

Workflow ID `MiaoBiCLIPLoader` · Menu `ExtraModels/MiaoBi`

![MiaoBi CLIP Loader · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_name` | `COMBO` | Dropdown |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-14"></a>

### PixArt Checkpoint Loader

Workflow ID `PixArtCheckpointLoader` · Menu `ExtraModels/PixArt`

![PixArt Checkpoint Loader · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-15"></a>

### PixArt Checkpoint Loader (auto)

Workflow ID `PixArtCheckpointLoaderSimple` · Menu `ExtraModels/PixArt`

![PixArt Checkpoint Loader (auto) · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-16"></a>

### PixArt ControlNet Conditioning

Workflow ID `PixArtControlNetCond` · Menu `ExtraModels/PixArt`

![PixArt ControlNet Conditioning · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `CONDITIONING` | Conditioning |
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `cond` | `CONDITIONING` | Conditioning |

<a name="node-17"></a>

### PixArt Load LoRA

Workflow ID `PixArtLoraLoader` · Menu `ExtraModels/PixArt`

![PixArt Load LoRA · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength` | `FLOAT` | -20.0 to 20.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-18"></a>

### PixArt Resolution Conditioning

Workflow ID `PixArtResolutionCond` · Menu `ExtraModels/PixArt`

![PixArt Resolution Conditioning · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `CONDITIONING` | Conditioning |
| Required | `height` | `INT` | 0 to 8192 |
| Required | `width` | `INT` | 0 to 8192 |
| Output 1 | `cond` | `CONDITIONING` | Conditioning |

<a name="node-19"></a>

### PixArt Resolution Select

Workflow ID `PixArtResolutionSelect` · Menu `ExtraModels/PixArt`

![PixArt Resolution Select · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `ratio` | `COMBO` | Dropdown |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |

<a name="node-20"></a>

### PixArt T5 from SD3 CLIP

Workflow ID `PixArtT5FromSD3CLIP` · Menu `ExtraModels/PixArt`

![PixArt T5 from SD3 CLIP · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `padding` | `INT` | 1 to 300 |
| Required | `sd3_clip` | `CLIP` | Text encoder |
| Output 1 | `t5` | `CLIP` | Text encoder |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

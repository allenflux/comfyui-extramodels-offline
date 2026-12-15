# ExtraModels · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `PixArtT5TextEncode` · Menu `ExtraModels/PixArt`

![PixArt T5 Text Encode (Reference) · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `T5` | `T5` | — |
| Required | `text` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-22"></a>

### Empty Sana Latent Image

Workflow ID `EmptySanaLatentImage` · Menu `ExtraModels/Sana`

![Empty Sana Latent Image · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `width` | `INT` | 16 to 16384 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-23"></a>

### Sana Checkpoint Loader

Workflow ID `SanaCheckpointLoader` · Menu `ExtraModels/Sana`

![Sana Checkpoint Loader · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-24"></a>

### Sana Resolution Conditioning

Workflow ID `SanaResolutionCond` · Menu `ExtraModels/Sana`

![Sana Resolution Conditioning · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond` | `CONDITIONING` | Conditioning |
| Required | `height` | `INT` | 0 to 8192 |
| Required | `width` | `INT` | 0 to 8192 |
| Output 1 | `cond` | `CONDITIONING` | Conditioning |

<a name="node-25"></a>

### Sana Resolution Select

Workflow ID `SanaResolutionSelect` · Menu `ExtraModels/Sana`

![Sana Resolution Select · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `ratio` | `COMBO` | Dropdown |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |

<a name="node-26"></a>

### Sana Text Encode

Workflow ID `SanaTextEncode` · Menu `ExtraModels/Sana`

![Sana Text Encode · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `GEMMA` | `GEMMA` | — |
| Required | `text` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-27"></a>

### T5 Text Encode

Workflow ID `T5TextEncode` · Menu `ExtraModels/T5`

![T5 Text Encode · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `T5` | `T5` | — |
| Required | `text` | `STRING` | Text |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-28"></a>

### T5v1.1 Loader

Workflow ID `T5v11Loader` · Menu `ExtraModels/T5`

![T5v1.1 Loader · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `path_type` | `COMBO` | Dropdown |
| Required | `t5v11_name` | `COMBO` | Dropdown |
| Required | `t5v11_ver` | `COMBO` | Dropdown |
| Output 1 | `T5` | `T5` | — |

<a name="node-29"></a>

### Force/Set CLIP Device

Workflow ID `OverrideCLIPDevice` · Menu `ExtraModels/other`

![Force/Set CLIP Device · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `device` | `COMBO` | Dropdown |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-30"></a>

### Force/Set VAE Device

Workflow ID `OverrideVAEDevice` · Menu `ExtraModels/other`

![Force/Set VAE Device · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `device` | `COMBO` | Dropdown |
| Required | `vae` | `VAE` | VAE |
| Output 1 | `VAE` | `VAE` | VAE |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

# ExtraModels · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<details>
<summary>跳转到菜单分组</summary>

- [ExtraModels](#group-1) (1)
- [ExtraModels/DiT](#group-2) (3)
- [ExtraModels/Gemma](#group-3) (2)
- [ExtraModels/HunyuanDiT](#group-4) (5)
- [ExtraModels/MiaoBi](#group-5) (2)
- [ExtraModels/PixArt](#group-6) (8)
- [ExtraModels/Sana](#group-7) (5)
- [ExtraModels/T5](#group-8) (2)
- [ExtraModels/other](#group-9) (2)
- [latent](#group-10) (1)

</details>

<a name="group-1"></a>

### ExtraModels

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ExtraVAELoader](ports-01.md#node-1) | `ExtraVAELoader` | 3 / 0 | `VAE` |

<a name="group-2"></a>

### ExtraModels/DiT

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [DitCheckpointLoader](ports-01.md#node-2) | `DitCheckpointLoader` | 3 / 0 | `MODEL` |
| [DiTCondLabelEmpty](ports-01.md#node-3) | `DiTCondLabelEmpty` | 1 / 0 | `CONDITIONING` |
| [DiTCondLabelSelect](ports-01.md#node-4) | `DiTCondLabelSelect` | 2 / 0 | `CONDITIONING` |

<a name="group-3"></a>

### ExtraModels/Gemma

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Gemma Loader](ports-01.md#node-5) | `GemmaLoader` | 3 / 0 | `GEMMA` |
| [Gemma Text Encode](ports-01.md#node-6) | `GemmaTextEncode` | 2 / 0 | `CONDITIONING` |

<a name="group-4"></a>

### ExtraModels/HunyuanDiT

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Hunyuan DiT Checkpoint Loader](ports-01.md#node-7) | `HYDiTCheckpointLoader` | 2 / 0 | `MODEL` |
| [Hunyuan DiT Size Conditioning (advanced)](ports-01.md#node-8) | `HYDiTSrcSizeCond` | 3 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode](ports-01.md#node-9) | `HYDiTTextEncode` | 4 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encode (simple)](ports-01.md#node-10) | `HYDiTTextEncodeSimple` | 3 / 0 | `CONDITIONING` |
| [Hunyuan DiT Text Encoder Loader](ports-02.md#node-11) | `HYDiTTextEncoderLoader` | 4 / 0 | `CLIP` · `T5` |

<a name="group-5"></a>

### ExtraModels/MiaoBi

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiaoBi Checkpoint Loader (Diffusers)](ports-02.md#node-12) | `MiaoBiDiffusersLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [MiaoBi CLIP Loader](ports-02.md#node-13) | `MiaoBiCLIPLoader` | 1 / 0 | `CLIP` |

<a name="group-6"></a>

### ExtraModels/PixArt

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [PixArt Checkpoint Loader](ports-02.md#node-14) | `PixArtCheckpointLoader` | 2 / 0 | `MODEL` |
| [PixArt Checkpoint Loader (auto)](ports-02.md#node-15) | `PixArtCheckpointLoaderSimple` | 1 / 0 | `MODEL` |
| [PixArt ControlNet Conditioning](ports-02.md#node-16) | `PixArtControlNetCond` | 2 / 0 | `CONDITIONING` |
| [PixArt Load LoRA](ports-02.md#node-17) | `PixArtLoraLoader` | 3 / 0 | `MODEL` |
| [PixArt Resolution Conditioning](ports-02.md#node-18) | `PixArtResolutionCond` | 3 / 0 | `CONDITIONING` |
| [PixArt Resolution Select](ports-02.md#node-19) | `PixArtResolutionSelect` | 2 / 0 | `INT` |
| [PixArt T5 from SD3 CLIP](ports-02.md#node-20) | `PixArtT5FromSD3CLIP` | 2 / 0 | `CLIP` |
| [PixArt T5 Text Encode \[Reference\]](ports-03.md#node-21) | `PixArtT5TextEncode` | 2 / 0 | `CONDITIONING` |

<a name="group-7"></a>

### ExtraModels/Sana

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Empty Sana Latent Image](ports-03.md#node-22) | `EmptySanaLatentImage` | 3 / 0 | `LATENT` |
| [Sana Checkpoint Loader](ports-03.md#node-23) | `SanaCheckpointLoader` | 2 / 0 | `MODEL` |
| [Sana Resolution Conditioning](ports-03.md#node-24) | `SanaResolutionCond` | 3 / 0 | `CONDITIONING` |
| [Sana Resolution Select](ports-03.md#node-25) | `SanaResolutionSelect` | 2 / 0 | `INT` |
| [Sana Text Encode](ports-03.md#node-26) | `SanaTextEncode` | 2 / 0 | `CONDITIONING` |

<a name="group-8"></a>

### ExtraModels/T5

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [T5 Text Encode](ports-03.md#node-27) | `T5TextEncode` | 2 / 0 | `CONDITIONING` |
| [T5v1.1 Loader](ports-03.md#node-28) | `T5v11Loader` | 5 / 0 | `T5` |

<a name="group-9"></a>

### ExtraModels/other

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Force/Set CLIP Device](ports-03.md#node-29) | `OverrideCLIPDevice` | 2 / 0 | `CLIP` |
| [Force/Set VAE Device](ports-03.md#node-30) | `OverrideVAEDevice` | 2 / 0 | `VAE` |

<a name="group-10"></a>

### latent

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Empty DCAE Latent Image](ports-04.md#node-31) | `EmptyDCAELatentImage` | 3 / 0 | `LATENT` |

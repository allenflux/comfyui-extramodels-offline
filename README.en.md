# ExtraModels

[简体中文](README.md) · English

## About

Load DiT, HunyuanDiT, PixArt and Sana models with architecture-specific text encoders, conditioning and latent initialization.

**Features**

- Load DiT, HunyuanDiT, PixArt and Sana checkpoints
- Encode prompts with CLIP, T5 or Gemma
- Set resolution conditioning for PixArt and Sana models

<details>
<summary>Supported options for common parameters</summary>

- [Hunyuan DiT Text Encoder Loader](docs-en/ports-02.md#node-11) · `dtype`  
  `default` · `auto (comfy)` · `FP32` · `FP16` · `BF16`

</details>

<a name="catalog"></a>

[Browse all 31 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Encode prompts for HunyuanDiT</summary>

1. Load a HunyuanDiT model.
2. Select the matching text encoder.
3. Encode the prompt.
4. Connect the sampler.

Nodes · [Hunyuan DiT Checkpoint Loader](docs-en/ports-01.md#node-7) · [Hunyuan DiT Text Encoder Loader](docs-en/ports-02.md#node-11) · [Hunyuan DiT Text Encode](docs-en/ports-01.md#node-9)

![Encode prompts for HunyuanDiT (Chinese diagram)](docs-cn/art/workflow.svg)

![Hunyuan DiT Checkpoint Loader wiring diagram](docs-cn/art/node-007.svg)

</details>

<details>
<summary>Square PixArt preset</summary>

The workflow looks up the width for `PixArtMS_XL_2` at an aspect ratio of `1.00`.

Example node · [PixArt Resolution Select](docs-en/ports-02.md#node-19)

![Square PixArt preset](docs-cn/art/node-019.svg)

</details>

## ComfyUI workflow

[Square PixArt preset · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/025-pixart-resolution.json)

The preview should contain `1024`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-extramodels-offline@1.0.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Hunyuan DiT Checkpoint Loader`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)

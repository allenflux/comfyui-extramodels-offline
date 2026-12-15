# ExtraModels · Node reference

[Node index](nodes.md) · [Previous](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Empty DCAE Latent Image](#node-31) | `EmptyDCAELatentImage` | 3 / 0 | `LATENT` |

<a name="node-31"></a>

### Empty DCAE Latent Image

Workflow ID `EmptyDCAELatentImage` · Menu `latent`

![Empty DCAE Latent Image · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `width` | `INT` | 16 to 16384 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-03.md)

# ExtraModels · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Empty DCAE Latent Image](#node-31) | `EmptyDCAELatentImage` | 3 / 0 | `LATENT` |

<a name="node-31"></a>

### Empty DCAE Latent Image

工作流标识 `EmptyDCAELatentImage`　·　菜单 `latent`

![Empty DCAE Latent Image · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)

# ComfyUI\_ExtraModels · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Empty DCAE Latent Image](#node-31) | `EmptyDCAELatentImage` | 3 / 0 | `LATENT` |

<a name="node-31"></a>

### Empty DCAE Latent Image

工作流标识 `EmptyDCAELatentImage`　·　菜单 `latent`

```mermaid
flowchart LR
    N["Empty DCAE Latent Image"]
    A["batch_size · INT<br/>height · INT<br/>width · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)

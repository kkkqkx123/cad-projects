# 04 拉伸与减料特征实现

## 总表

| 特征 | 类型 | 轮廓 | 基体 | 长度 | 类型 | 反向 | 法向 | 中面 | 细化 | 多面 | 可见 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Pad` | `PartDesign::Pad` | `Sketch` | 无 | `100` | `Length` | 是 | 是 | 否 | 是 | 否 | 否 |
| `Pocket` | `PartDesign::Pocket` | `Sketch001` | `Pad` | `15` | `Length` | 否 | 是 | 否 | 否 | 是 | 否 |
| `Pocket001` | `PartDesign::Pocket` | `Sketch003` | `Pocket` | `50` | `Length` | 否 | 是 | 否 | 否 | 是 | 否 |
| `Pocket002` | `PartDesign::Pocket` | `Sketch002` | `Pocket001` | `5` | `ThroughAll` | 是 | 是 | 否 | 否 | 是 | 是 |

补充：四个特征的 `ReferenceAxis` 均为各自轮廓草图的法向轴，`UseCustomVector=False`，`Offset=0`，`TaperAngle=0`，`Suppressed=False`。

## 逐个说明

* `Pad` 从 `Sketch` 单侧拉伸，因 `Reversed=True` 朝负向生成主体，外加 `Refine=True` 清理共面边。
* `Pocket` 从 `Sketch001` 在主体顶面下切 `15`，允许复合面。
* `Pocket001` 从 `Sketch003` 圆形下切 `50`，形成圆孔，与 `Sketch` 圆弧同心。
* `Pocket002` 从 `XZ` 面的梳形轮廓做通透减料，`ThroughAll` 下长度值仅占位，`Reversed=True` 决定切割方向，是 `Tip`。

## 形状意义

* `Pad` 给出毛坯，三个 `Pocket` 依次做减法，`Body.Shape` 体积逐级收敛到 `Tip`。
* 中间形状不可见是正常状态，校验应以 `Tip` 与 `Body` 的体积、面积、面边点数为准。

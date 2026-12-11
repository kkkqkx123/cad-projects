# 03 剖面与二维投影

## 剖切平面

| 对象 | 状态 | 属性 |
| --- | --- | --- |
| `Section001`（Label “Section”） | 使用中，隐藏 | `Objects=[BuildingPart007]`，`OnlySolids=True`，`Clip=False`，`Depth=0`，Placement `(4697.34, 9345.70, 39875)`，Euler `(-90, 0, 90)`；切面位于 `X=4697.34`，法向 `-X` |
| `Section`（Label “Elevation”） | 未使用，隐藏 | 同样只针对 `BuildingPart007`，Placement 在 `Y=11745.70`，Euler `(180, 0, 90)`；没有任何 2D 视图引用它 |
| `WPProxy`（“Detail view WP”） | 辅助对象，可见 | 工作平面位于 `(3694.29, 11041.5, 35745)`，供 Draft 绘制用 |

`Section001` 的切面位于 `X=4697.34`（块厚中部），平面法向为世界 `-X`；`Shape2DView` 的 `Projection=(0,0,1)` 是平面局部坐标，经 `(0, 90, 180)` 旋转后投影轴同样为 `-X`，结果放在 `X=3694.288` 的平面。

## 两种 Shape2DView

| 对象 | ProjectionMode | 几何量 | 作用 |
| --- | --- | --- | --- |
| `Shape2DView002`“Cutlines” | `Cutfaces` | 181 个面、1572 条边，面积约 2.81 m² | 只保留被剖切面切到的截面，作为填充底图 |
| `Shape2DView003`“Viewed lines” | `Solid` | 1602 条边、0 个面 | 投影全部实体轮廓，补出剖切面之外的窗框、龙骨等背景线 |

两者属性一致：`Base=Section001`，`HiddenLines=False`，`OnlySolids=False`，`FuseArch=False`，Placement 为 `(3694.288, 0, 0)`、Euler `(0, 90, 180)`，即结果落在 `X=3694.288` 的竖直平面内。

分工方式：

* `Cutfaces` 只取切面，所以能直接用于 Hatch，不会把背景轮廓也填上。
* `Solid` 取全部投影边，保留未被切到的构件（例如位于块体内部的框架），形成“切面线 + 背景线”的二维详图。
* 两者共享同一个剖切面，因此任何构件位置调整都会同时影响切面与背景线，不会出现两套不一致的投影。
* 实测 131 个 Structure 中 114 个被 `X=4697.34` 的平面切到；未切到的 17 个里有 2 个是隐藏残留，其余 15 个（框架、屋面压条等）正好构成背景线。

## Hatch

| 属性 | 值 |
| --- | --- |
| Base | `Shape2DView002` |
| Pattern | `Diagonal4` |
| Scale | `9.375` |
| Rotation | `90°` |
| 结果 | 1256 条边，范围与切面一致 |

Hatch 只基于 Cutlines，因此填充严格限制在剖切到的材料截面内。图案为斜线（`Diagonal4`，绕自身旋转 90°），没有按材料区分填充样式——所有被切材料共用同一图案，材料区分依靠颜色与引线标签。

## 生成链

```
BuildingPart007（128 个 Structure）
        │
        ├── Section001（剖切面）
        │       ├── Shape2DView002（Cutfaces）── Hatch
        │       └── Shape2DView003（Solid）
        │
        └── Group002 “Section elements”
                → Group001 “Annotations”（再加入 Labels、Dimensions）
                → DraftView（TechDraw::DrawViewDraft，1:48）
                → Page（A3 横向模板）
```

整条链里没有 `TechDraw::DrawViewSection` 或 `DrawViewPart`；图纸完全由 Draft 对象经 `DrawViewDraft` 渲染，属于“Draft 详图 → TechDraw 图框”的混合出图方式。

## 投影坐标与范围

* 二维结果保留模型毫米坐标：Y 方向 `7650–11042`（跨度 3392 mm），Z 方向 `35745–44005`（跨度 8260 mm）。
* 图纸比例 1:48（0.0208333），因此在 A3 上约占据 `70.7 × 172.1 mm`。
* 二维视图本身不做缩放，缩放只发生在 TechDraw `DraftView` 的 `Scale` 属性中；修改比例不会改动 Draft 几何。

## 观察

* `Section`“Elevation” 是早期尝试留下的第二个剖切面，位置在 `Y=11745.7`，与最终视图无关，可删除。
* `Shape2DView003` 没有下游消费者（Hatch 只用 002），它通过 `Group002 → Group001 → DraftView` 间接进入图纸，因此不能按“有没有被 Base 引用”判断其是否有效。
* 剖切面在 `X=4697.34`，而两个 Shape2DView 放在 `X=3694.288`，两者相差约 `1003 mm`。投影内容由剖切面决定，显示位置由 2D 视图自己的 Placement 决定；移动剖切面后需要重新检查 2D 视图是否仍在预期位置。
* `Cutlines` 与 `Viewed lines` 都处于可见状态，且位于同一平面；3D 中会看到两套线重合，这是正常现象，不需要只保留一套。

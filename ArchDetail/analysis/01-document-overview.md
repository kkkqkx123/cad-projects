# 01 文档与对象构成

## 文档身份

* 文档名 `ArchDetail`，标签 `ArchDetail`，文件 `ArchDetail.FCStd`。
* 打开时活动视图是 **TechDraw 页面**（图纸页），不是 3D 视图；因此直接截取模型视图会提示当前视图不可截图。
* 单位制为 `Construction US (ft-in, sqft, cft)`，但所有几何坐标、参数值都以 mm 存储；尺寸标注按美制英尺-英寸格式显示。
* 图纸内容是一段约 8.26 m 高的墙体剖面详图，包含地坪、两层窗、二层楼板、屋面、天窗与高檐口收边。

## 对象类型分布

| TypeId | 数量 | 用途 |
| --- | --- | --- |
| `Part::FeaturePython` | 137 | 131 个 Arch Structure，3 个 Draft Array，2 个 Draft Clone，1 个 Hatch |
| `Part::Part2DObjectPython` | 122 | 80 个 Wire、36 个 Rectangle、4 个 Clone2D、2 个 Shape2DView |
| `App::FeaturePython` | 86 | 63 个 Label、20 个 LinearDimension、2 个 SectionPlane、1 个 WorkingPlaneProxy |
| `App::MaterialObjectPython` | 40 | 材料容器中的 40 种材料 |
| `Part::Offset2D` | 22 | 金属泛水、收边线脚的偏移轮廓 |
| `Part::Feature` | 8 | 参考拱线 1 个、面/线辅助体 5 个（Face005/009/010、Wire003/008）、线脚镜像体 2 个 |
| `App::DocumentObjectGroup` | 6 | 顶层与注释分组 |
| `Part::Compound` | 5 | 导入的门窗/天窗型材 |
| `Part::Cut` | 3 | 未使用的二维布尔 |
| `App::GeometryPython` | 1 | BuildingPart “Section L1” |
| `Sketcher::SketchObject` | 1 | backrod 的垫杆轮廓 |
| `App::DocumentObjectGroupPython` | 1 | MaterialContainer |
| `TechDraw::DrawPage` / `DrawSVGTemplate` / `DrawViewDraft` | 各 1 | 图纸、模板、注释视图 |

## 顶层组织

| 容器/组 | 成员数 | 说明 |
| --- | --- | --- |
| `BuildingPart007`（“Section L1”） | 129 | 128 个 Structure + 1 个未使用的 `Offset2D020070`；承担整体标签与显示 |
| `Construction` | 3 | 2 个隐藏残留构件 + 1 个窗型材 Compound |
| `Reference drawings` | 1 | `Shape018`“L1 arch”，建筑拱形参考线 |
| `MaterialContainer` | 40 | 材料对象容器，与构件 `Material` 属性相互引用 |
| `Annotations`（`Group001`） | 3 | 下辖 Section elements / Labels / Dimensions |
| `Section elements`（`Group002`） | 3 | Cutlines、Hatch、Viewed lines |
| `Labels`（`Group003`） | 63 | 材料标注 |
| `Dimensions`（`Group004`） | 20 | 线性尺寸 |
| `Section` / `Section001` | — | 剖切平面；`Section001` 被使用，`Section` 未使用 |
| `Page` / `Template` / `DraftView` | — | 出图页面、A3 模板、注释视图 |

## 关键对象索引

| 对象 | 类型 | 作用 |
| --- | --- | --- |
| `BuildingPart007` | App::GeometryPython | “Section L1”，全部可见构件的容器，3D 中显示标签 |
| `Section001` | Arch SectionPlane | 真正参与出图的剖切面，`Objects=[BuildingPart007]` |
| `Shape2DView002` | Shape2DView (Cutfaces) | 切面轮廓，提供 Hatch 的底图 |
| `Shape2DView003` | Shape2DView (Solid) | 全部实体的投影线，补足背景轮廓 |
| `Hatch` | Draft Hatch | 基于 Cutlines 的切面填充 |
| `Group001` | 注释总组 | `DraftView.Source` 指向它 |
| `Shape018` | Part::Feature | 拱形参考线，仅用于建模参照，不参与页面输出 |
| `Page` / `Template` / `DraftView` | TechDraw | A3 图框与 1:48 注释视图 |

## 可见性

* 可见对象 269 个，其几何部分主要是：128 个 Structure、1 个 Hatch、2 个 Shape2DView、2 个仍可见的底图轮廓 Wire、1 个参考拱线、1 个未使用的 Offset2D，以及 40 个材料对象、63 个标签、20 个尺寸、容器与页面对象。
* 隐藏对象主要是二维底图轮廓（122 个 Part2D 中的大多数，其中 49 个位于 `Z=0` 的绘图区）、两个剖切面，以及 3 个残留 Structure。
* 隐藏的 3 个构件：
  * `Structure`“Blocking003”：与 `Blocking035` 同高、同材料，沿 Y 向略短，是备用/重复垫块，归入 `Construction`。
  * `Structure308`“Soffit003”：位于 `X≈12.4 m`、`Y≈-5.3 m`，远离详图，归入 `Construction`。
  * `Structure011`“Structure”：位于 `Y≈2.1 m`，`IfcType=Column`，无材料、无 `IfcUID`，未分组，明显是试验残留。

## 文档设置与命名痕迹

* `BuildingPart007` 的 `ShowLabel=True`，`FontName=Gnuolane`，因此 3D 场景左下会出现 “Section L1” 字样；换机后字体可能缺失。
* 构件名大量形如 `Structure668093`、`Structure361013`，底层轮廓名形如 `Wire169002067031`，是复制/导入历史留下的编号痕迹，和构造语义无关。
* 材料对象的名称同样由编号构成（`Material123`、`Material201` 等），语义只存在于 `Label`。
* 图框中的信息来自模板的可编辑文本：作者 `OpeningDesign`、标题 `Architectural detail`、日期 `15.07.2024`、版本 `REV A`、比例 `1/4" = 1'`、图幅 `A3`。

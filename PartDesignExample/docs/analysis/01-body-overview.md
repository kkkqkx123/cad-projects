# 01 Body 容器总览

## 对象身份

* 名称：`Body`，标签 `Body`，类型 `PartDesign::Body`
* 位置：`Placement Pos=(0,0,0), Yaw-Pitch-Roll=(0,0,0)`
* 容器开关：`AllowCompound=True`
* 基准：`BaseFeature=None`，表示从草图从零开始，无外部基体
* 原点链接：`Origin=Origin`
* 可见性：`Visibility=True`

## 成员顺序

`Group` 按建模历史有序排列，共 8 个：

1. `Sketch (Sketcher::SketchObject)`
2. `Pad (PartDesign::Pad)`
3. `Sketch001 (Sketcher::SketchObject)`
4. `Sketch002 (Sketcher::SketchObject)`
5. `Sketch003 (Sketcher::SketchObject)`
6. `Pocket (PartDesign::Pocket)`
7. `Pocket001 (PartDesign::Pocket)`
8. `Pocket002 (PartDesign::Pocket)`

注意草图与特征交错存放，但按依赖看是安全的拓扑序：被引用的草图先于引用它的特征出现，`Sketch` 先于 `Sketch003` 的外部引用，`Pad` 先于 `Pocket` 的基体引用，依此类推。

## 形状出口

* `Tip=Pocket002`，`Body.Shape` 即 `Tip` 形状的呈现。
* 实测 `Tip` 统计与 `Body` 一致：体积约 `583719.367`，面积约 `62664.426`。
* 中间特征默认 `Visibility=False`，仅 `Pocket002 Visibility=True`，符合 `PartDesign` 仅显示 `Tip` 的惯例。

## 对照 Body001

* 名称：`Body001`，类型同样 `PartDesign::Body`
* 当前 `Group=[]`，`Tip=None`，无形状
* 原点链接：`Origin=Origin002`，与 `Body.Origin` 同构但实例独立
* 具备承接完整历史的条件，无需重建原点，只需按顺序加入新特征并在末尾重设 `Tip`。

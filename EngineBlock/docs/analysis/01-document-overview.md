# 01 文档容器总览

## 对象身份

* 文档：`EngineBlock`，文件 `EngineBlock.FCStd`，共 36 个对象。
* 建模范式：`Part` 参数体加布尔，无 `PartDesign::Body`，无 `App::Origin`，无 `Tip` 语义。
* 坐标原点为绝对坐标，所有放置均为绝对位置，不依赖附件引擎的活动面。

## 数量构成

* 参数基体 8 个：`Part::Box` 5 个，`Part::Cylinder` 3 个。
* 布尔 9 个：`Part::Cut` 5 个，`Part::MultiFuse` 3 个，`Part::MultiCommon` 1 个。
* 挤出 7 个：`Part::Extrusion` 6 个螺栓孔加 1 个散热挤出。
* 镜像 3 个：`Part::Mirroring` 3 个螺栓对称源。
* 二维轮廓 8 个：`Part::Part2DObjectPython` 3 圆加 4 多边形加 1 样条。
* 分组 1 个：`App::DocumentObjectGroup` 即 `Construction`。

## 形状出口

* 可见实体 2 个：`Cut003/Crankcase` 与 `Common/Engine block`，`Visibility=True`。
* 中间体 26 个全部 `Visibility=False`，仅保留可重算历史。
* 二维轮廓 8 个全部 `Visibility=True`，呈蓝色半透明叠加在顶面。
* 实测最终形状：`Crankcase` 体积约 `553867.3`，22 面；`Engine block` 体积约 `185125.0`，11 面。
* 中间形状校验以各 `Cut/Fuse/Common` 的体积与面数为准，不以单一 `Tip` 为准。

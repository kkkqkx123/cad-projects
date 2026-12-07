# EngineBlock 实现拆解（总览）

> 文档来源：经 MCP 直连 FreeCAD `EngineBlock.FCStd` 实测。
> 路径：`C:/Users/Administrator/AppData/Local/Programs/FreeCAD 1.1/data/examples/EngineBlock.FCStd`
> 日期：2026-12-07。截图与对象清单以 Isometric 视图为准。

本目录是对 `EngineBlock` 实现的拆解记录：

* `01-document-overview.md`：文档属性与总体形态
* `02-placement.md`：坐标系与关键放置
* `03-sketches.md`：八个二维轮廓实现
* `04-features.md`：挤出与布尔特征实现
* `05-dependencies.md`：依赖关系与最终形状链
* `06-comparison.md`：与 `PartDesignExample` 的区别分析

核心结论：

* `EngineBlock` 是 `Part` 工作台多实体文档，共 36 个对象，无 `PartDesign::Body` 与 `Origin`。
* 最终可见实体 2 个：`Cut003/Crankcase` 体积约 `553867.3`，22 面；`Common/Engine block` 体积约 `185125.0`，11 面。
* 其余 26 个参数体与布尔中间件全部隐藏，仅保留历史；8 个二维轮廓全部可见。
* 缸体分支走 `Billet - Cylinders - boreholes` 再与散热挤出取交集，曲轴箱分支走 `Billet - Bearing - Journals - Box carvers` 三级 `Cut`。

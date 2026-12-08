# AssemblyExample 实现拆解（总览）

> 文档来源：经 MCP 直连 FreeCAD `AssemblyExample.FCStd` 实测。
> 路径：`C:/Users/Administrator/AppData/Local/Programs/FreeCAD 1.1/data/examples/AssemblyExample.FCStd`
> 日期：2026-12-07。截图与对象清单以 Isometric 视图为准，上半为装配结果，下半为爆炸分解。

本目录是对 `AssemblyExample` 实现的拆解记录：

* `01-assembly-overview.md`：装配容器与总体形态
* `02-datum.md`：原点系构成
* `03-parts.md`：零件几何实现
* `04-links.md`：链接实例实现
* `05-joints.md`：约束关系与求解链
* `06-bucket-construction.md`：铲斗实测数与钣金焊件推断示例

核心结论：

* `AssemblyExample` 是 `Assembly` 工作台示例，共 54 个对象，以小型挖掘机动臂机构为演示。
* 几何源 13 个 `Part::Feature` 收纳于 `Group/CAD`，装配侧 13 个 `App::Link` 一一引用，最终由 `Assembly/Assembly` 统一求解。
* 约束 17 个：`Grounded` 1 个锚定 `BasePin`，`Revolute` 9 个、`Slider` 3 个、`Cylindrical` 4 个构成动臂油缸连杆链。
* 视图同时呈现求解装配与爆炸分解，属同一装配的两种表达，不存在两套机构。

# ArchDetail 实现拆解（总览）

> 来源：通过 MCP 直连 FreeCAD 打开 `ArchDetail.FCStd` 实测。
> 本机路径：`D:/softwares/FreeCAD/data/examples/ArchDetail.FCStd`（FreeCAD 自带示例，作者 OpeningDesign）。
> 单位制：`Construction US (ft-in, sqft, cft)`，模型长度在文档内以 mm 存储。
> 实测日期：2026-12-11。

本目录拆解 `ArchDetail` 的组织方式与出图链路；通用的图纸类文档读取方法、绘制顺序与接口坑点见 `../../archive/archdetail/`。它不是参数化建筑信息模型，而是一份用 Arch/Draft 工具逐块搭出的**墙体剖面详图**：二维轮廓挤出为构件，剖切平面投影为二维线，Hatch 填充切面，Draft 标签与尺寸排版，最后由 TechDraw 页面把注释组按 1:48 输出到 A3 图框。

## 图像

| 文件 | 内容 |
| --- | --- |
| `3d-isometric.png` | 3D 场景等轴测；可见 2 m 厚的剖切块、屋面与两侧注释文字 |
| `section-geometry.png` | 从剖切面一侧正视，仅保留构件与切面填充线；可读材料分层 |
| `techdraw-page.png` | TechDraw 页面截图；A3 图框、标题栏与注释排版 |

图像在分析时临时调整过可见性，截取后已恢复；未保存对文档的修改。

## 分册

* `01-document-overview.md`：对象构成、分组、可见性与关键对象索引
* `02-modeling.md`：二维轮廓到 Arch Structure 的建模方式、深度约定与主要构造分区
* `03-section.md`：剖切平面、两种 Shape2DView 与 Hatch
* `04-annotations.md`：63 个材料标签、20 个线性尺寸、断链标签
* `05-sheet.md`：A3 页面、模板、DraftView 与排版
* `06-materials.md`：40 种材料、用量与标签关系
* `07-findings.md`：残留数据、断链、命名与可复用结论

## 核心结论

* 文档共 **435 个对象**，其中 **131 个 Arch Structure**，128 个收在 BuildingPart “Section L1” 中，另外 3 个是不在 BuildingPart 中或隐藏的残留构件。
* 建模方式是 **Draft 二维轮廓 + Arch Structure 挤出**：66 个构件直接以 Part2D 轮廓为 Base，37 个是构件克隆，12 个基于 Offset2D，5 个基于阵列/克隆，4 个基于导入的 Compound 窗型材，1 个基于 Sketch。
* **2 m 的挤出深度是出图约定，不是材料厚度**：绝大多数构件 `Height≈2000 mm`，剖切面在 `X=4697.34 mm`（2 m 厚块体的中部），二维视图再放到 `X=3694.29 mm` 的平面上。
* 剖面分为两层表达：`Cutlines`（ProjectionMode=Cutfaces，切面）用于 Hatch，`Viewed lines`（ProjectionMode=Solid，全部实体投影）用于背景线；两者都基于 `Section001`。
* 标注不是 TechDraw 原生标注，而是 Draft 的 63 个 Material 标签与 20 个线性尺寸；`DraftView` 直接把 `Annotations` 组按 **1:48（1/4"=1'）** 渲染到 A3 图框。
* 材料共 40 种、128 次赋值，仅保存颜色/透明度，不含物理性能；4 个标签因目标构件无材料而显示为 `Material not available for object`。
* 图纸名称为 “A4 sheet”，但模板与图框实际为 **A3 横向 420×297 mm**；模板路径指向作者本机 Linux 路径，本机不存在。
* 文件保留了大量草稿数据：3 个未使用的 2D 布尔、4 个未使用的 2D 克隆、10 个未使用的 Offset2D、1 个未使用的 Elevation 剖切面，以及 3 个不在 BuildingPart 中的残留构件。
* 模型没有 IFC 语义：130 个构件 `IfcType=Undefined`，唯一的 `Column` 属于隐藏残留 `Structure011`；所有 `GlobalId` 为空，仅 130 个在 `IfcUID` 中保留导入标识。

## 数量快照

| 类别 | 数量 |
| --- | --- |
| 文档对象总数 | 435 |
| Arch Structure | 131（128 入 BuildingPart，3 个残留） |
| BuildingPart | 1（“Section L1”，含 129 个直属成员） |
| 材料对象 | 40 |
| Draft 材料标签 | 63（35 左列 / 28 右列） |
| 线性尺寸 | 20 |
| Shape2DView | 2（Cutlines / Viewed lines） |
| Hatch | 1 |
| Offset2D | 22（12 被使用，10 未使用） |
| 阵列 | 3（百叶片 22 根、两处玻璃各 2 块） |
| 3D Clone | 2（窗型材镜像） |
| 2D Clone | 4（全部未使用） |
| Part::Compound | 5（天窗 3、窗 2） |
| Part::Cut | 3（全部未使用） |
| 剖切平面 | 2（1 个使用，1 个未使用） |
| TechDraw 页面 | 1（A3 横向，1:48） |

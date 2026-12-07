# 06 与 PartDesignExample 的区别分析

> 对照基准：`PartDesignExample/docs/analysis/` 的 `Body` 单实体复刻。
> 本篇只记录范式差异与新增演示，不重复尺寸。

## 范式差异

* `Body` 是 `PartDesign::Body` 单实体容器，`Group` 有序 8 个，以 `Tip=Pocket002` 为唯一出口；`EngineBlock` 是 `Part` 多实体文档，共 36 个对象，无 `Body`、无 `Origin`、无 `Tip`，以 `Cut003` 与 `Common` 双终件并置为出口。
* `Body` 靠 `Origin` 两套七件套定位，草图贴 `XY/XZ_Plane`；`EngineBlock` 靠绝对 `Placement` 定位，缸体占 `0~110`，曲轴箱占 `-85~0`，在 `Z=0` 对接。
* `Body` 草图为 `Sketcher` 全约束 4 个，几何加约束加外部几何；`EngineBlock` 轮廓为 `Draft` 非约束 8 个，圆加多边形加样条，直接给出绝对坐标。
* `Body` 成形为 `Pad` 加三级 `Pocket`，经 `Profile` 与 `BaseFeature` 串联；`EngineBlock` 成形为 `Box/Cylinder` 毛坯加 5 个 `Cut`、3 个 `MultiFuse`、1 个 `MultiCommon`，经 `Base/Tool/Shapes` 关联。

## 新增演示

* 参数基体直接建模：缸体与曲轴箱毛坯、缸孔与轴颈刀具、两侧箱壁刀具，体现 `Box/Cylinder` 组合。
* 多体并集与交集：双缸并集、双箱刀具并集、六孔并集、散热柱与带孔缸体取交集，超出单链减料范围。
* 向量挤出：7 个 `Extrusion` 共用 `Dir=(0,0,-110)`，圆挤出成孔、样条挤出成散热柱。
* 镜像补孔：3 个 `Mirroring` 对前三圆做对称，补齐六孔，替代对称约束做法。
* 自由外形：`R30/N14` 与 `R45/N22` 多边形作定位线，36 点闭合样条作散热外形。
* 构造分组：`Construction` 组收纳 4 个多边形，与参建链解耦，体现 `Group` 只组织不参算的用法。

## 场景选择

* `PartDesign/Body` 适合单实体精密零件：草图全约束驱动，`Pad/Pocket` 线性历史，`Tip` 唯一出口便于回滚与编辑，宜用于支架、壳体、打孔开槽类机加工件，以及需要长期参数维护的零件。
* `Part` 适合多实体组合与布尔构形：毛坯加刀具直接拼减，多分支并行再对接，绝对坐标便于分块建模，宜用于发动机这类上下箱拼合、散热外形与孔系独立演化的部件，以及概念拼合、夹具、模具分块场合。
* 混合判断：以外形是否同属一体且需约束联动为准，需联动选前者，需分块拼合或引用自由曲线选后者。

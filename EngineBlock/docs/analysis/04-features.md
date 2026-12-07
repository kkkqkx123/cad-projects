# 04 挤出与布尔特征实现

## 总表

| 特征 | 类型 | 基面或输入 | 结果体积 | 可见 |
|---|---|---|---|---|
| `Fusion/Cylinders` | `MultiFuse` | `Cylinder+Cylinder001` | `431969.0` | 否 |
| `Cut/Bored Block` | `Cut` | `Box-Fusion` | `800031.0` | 否 |
| `Fusion002/Head bolt boreholes` | `MultiFuse` | 6 个螺栓挤出 | `12959.1` | 否 |
| `Cut004/Block with headbolts` | `Cut` | `Cut-Fusion002` | `787071.9` | 否 |
| `Extrude006/Extruded spline` | `Extrusion` | `BSpline001` | `445650.2` | 否 |
| `Common/Engine block` | `MultiCommon` | `Extrude006∩Cut004` | `185125.0` | 是 |
| `Cut001/Carved crankcase` | `Cut` | `Box001-Box002` | `854000.0` | 否 |
| `Cut002/with journals` | `Cut` | `Cut001-Cylinder002` | `766035.4` | 否 |
| `Fusion001/Box carvers` | `MultiFuse` | `Box003+Box004` | `275000.0` | 否 |
| `Cut003/Crankcase` | `Cut` | `Cut002-Fusion001` | `553867.3` | 是 |

补充：7 个挤出方向均为 `(0,0,-110)`，单孔体积约 `2159.8`；3 个镜像仅作对称源，无实体体积。

## 逐个说明

* 缸体侧先以双缸并集挖出缸孔，再以 6 孔并集挖出缸盖螺栓孔，最后以散热柱体取交集收敛为 `Engine block`。
* 曲轴箱侧先挖轴承槽，再挖曲轴通道，最后以双箱刀具并集挖出两侧空间，收敛为 `Crankcase`。
* 螺栓孔中前三孔直引圆轮廓，后三孔引镜像轮廓，六孔挤出再并集，保证一次切除。
* 散热挤出为实心柱体，与带孔缸体取交集后自然保留缸孔与螺栓孔。

## 形状意义

* 缸体体积由 `1232000` 经三次布尔收敛到 `185125`，曲轴箱由 `1190000` 经三次 `Cut` 收敛到 `553867`。
* 中间体不可见属正常状态，校验以各节点体积与面数为准。

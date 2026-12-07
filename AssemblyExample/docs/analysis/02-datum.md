# 02 原点系构成

## Assembly.Origin

名称 `Origin`，类型 `App::Origin`，含 7 个基准特征：

| 实例名 | 类型 | 标签 | 角色 |
|---|---|---|---|
| `X_Axis` | `App::Line` | `X-axis` | `X_Axis` |
| `Y_Axis` | `App::Line` | `Y-axis` | `Y_Axis` |
| `Z_Axis` | `App::Line` | `Z-axis` | `Z_Axis` |
| `XY_Plane` | `App::Plane` | `XY-plane` | `XY_Plane` |
| `XZ_Plane` | `App::Plane` | `XZ-plane` | `XZ_Plane` |
| `YZ_Plane` | `App::Plane` | `YZ-plane` | `YZ_Plane` |
| `Origin001` | `App::Point` | `Ursprung` | `Origin` |

## 关键点

* 原点随 `Assembly` 存在，与零件几何无直接引用，关节定位使用零件自身面边作为参考，不依赖该原点平面。
* 三轴三面均 `Visibility=True`，属示例默认显示状态，重建时可按需隐藏。
* 与 `PartDesignExample` 的 `Origin/Origin002` 同构但实例独立，不可跨文档复用。

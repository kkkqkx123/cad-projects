# 02 原点系构成与对照

## Body.Origin

名称 `Origin`，类型 `App::Origin`，含 7 个 `OriginFeatures`：

| 实例名 | 类型 | 标签 | 角色 | 位置摘要 |
|---|---|---|---|---|
| `X_Axis` | `App::Line` | `X_Axis` | `X_Axis` | 零位，方向角 `(0,0,0)` |
| `Y_Axis` | `App::Line` | `Y_Axis` | `Y_Axis` | 零位，方向角约 `(90,0,90)` |
| `Z_Axis` | `App::Line` | `Z_Axis` | `Z_Axis` | 零位，方向角约 `(0,-90,270)` |
| `XY_Plane` | `App::Plane` | `XY_Plane` | `XY_Plane` | 零位，方向角 `(0,0,0)` |
| `XZ_Plane` | `App::Plane` | `XZ_Plane` | `XZ_Plane` | 零位，方向角 `(0,0,90)` |
| `YZ_Plane` | `App::Plane` | `YZ_Plane` | `YZ_Plane` | 零位，方向角约 `(90,0,90)` |
| `Origin001` | `App::Point` | `Ursprung` | `Origin` | 原点 |

## Body001.Origin002

名称 `Origin002`，类型 `App::Origin`，同样 7 个：

| 实例名 | 类型 | 标签 | 角色 | 对应旧实例 |
|---|---|---|---|---|
| `X_Axis001` | `App::Line` | `X轴` | `X_Axis` | `X_Axis` |
| `Y_Axis001` | `App::Line` | `Y轴` | `Y_Axis` | `Y_Axis` |
| `Z_Axis001` | `App::Line` | `Z轴` | `Z_Axis` | `Z_Axis` |
| `XY_Plane001` | `App::Plane` | `XY平面` | `XY_Plane` | `XY_Plane` |
| `XZ_Plane001` | `App::Plane` | `XZ平面` | `XZ_Plane` | `XZ_Plane` |
| `YZ_Plane001` | `App::Plane` | `YZ平面` | `YZ_Plane` | `YZ_Plane` |
| `Origin003` | `App::Point` | `原点` | `Origin` | `Origin001` |

## 关键点

* 两套原点位置全零，姿态按角色一一对应，实例名与标签不同但 `Role` 稳定。
* 复刻时草图附件支撑必须按角色映射到新平面，不可沿用旧平面，否则形成跨 `Body` 引用。
* 原点单点与轴线无需复制，随 `Body001` 自动存在。
* `Z_Axis001` 与 `Z_Axis` 在方向角第三分量上有数值差异，但属同角色正交表达，不影响草图贴平面逻辑。

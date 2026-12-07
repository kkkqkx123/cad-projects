# 01 装配容器总览

## 对象身份

* 文档：`AssemblyExample`，文件 `AssemblyExample.FCStd`，共 54 个对象。
* 装配容器：`Assembly/Assembly`，类型 `Assembly::AssemblyObject`，`Visibility=True`。
* 成员共 31 个：`Joints` 组 1 个、13 个 `App::Link` 链接实例、17 个关节约束。
* 几何源：`Group/CAD`，类型 `App::DocumentObjectGroup`，收纳 13 个 `Part::Feature` 零件，与装配容器平级存放。
* 求解形态：上半装配体为约束求解结果，下半为同批零件的爆炸分解表达，零件集合完全一致。

## 数量构成

* 零件几何 13 个：动臂、斗杆、铲斗、连杆与油缸内外筒。
* 链接实例 13 个：与零件一一对应，详见 `04-links.md`。
* 关节 17 个：`GroundedJoint` 1 个，`Revolute` 9 个，`Slider` 3 个，`Cylindrical` 4 个。
* 基准 8 个：`Origin` 容器加三轴三面一点，详见 `02-datum.md`。

## 形状出口

* 装配无单一实体出口，形状由 13 个链接实例的求解位置共同呈现。
* 零件本体全部 `Visibility=True`，关节中仅 `GroundedJoint` 与 `Joints` 组可见，其余关节默认隐藏。
* 校验以链接姿态与关节连接是否闭环为准，不以体积收敛为准。

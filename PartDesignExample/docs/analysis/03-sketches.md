# 03 草图实现

四个草图均为 `Sketcher::SketchObject`，`MapMode=FlatFace`，`MapReversed=False`，`AttachmentOffset` 与 `Placement` 为零位，全约束。

## Sketch（Pad 轮廓）

* 支撑：`XY_Plane`
* 几何 4 个：3 段直线围出 U 形开口轮廓，1 段圆弧收口，外圆弧圆心约 `(55,15,0)`，半径 `35`
* 约束 12 个：水平、竖直、重合、相切、对称各若干，另有半径约束 `35`，`DistanceX 110`，`DistanceY 40`
* 外部几何：无
* 用途：`Pad.Profile`

## Sketch001（Pocket 轮廓）

* 支撑：`XY_Plane`
* 几何 4 个：矩形闭环，直线首尾重合
* 约束 11 个：重合、水平、竖直、对称，`DistanceY 20` 定宽，`DistanceX 55/45` 定长与定位
* 外部几何：无
* 用途：`Pocket.Profile`

## Sketch002（Pocket002 轮廓，梳形）

* 支撑：`XZ_Plane`
* 几何 12 个：连续折线梳形，左右对称
* 约束 32 个：大量重合、水平、竖直、相切、等长、对称，`DistanceX 80` 定总宽，`DistanceY 20/10/10` 定高度与齿深
* 自身 `Placement` 带 `(0,0,90)` 旋转，源于贴 `XZ` 平面的坐标系表达，重建时需原样保留贴平面后的解算姿态，不可手动清零
* 外部几何：无
* 用途：`Pocket002.Profile`，虽在 `Group` 中排位靠前，但实际最后被使用

## Sketch003（Pocket001 轮廓，圆）

* 支撑：`XY_Plane`
* 几何 1 个：圆，圆心 `(55,15,0)`，直径 `50`
* 约束 2 个：圆心与外部几何重合，直径约束 `50`
* 外部几何 1 组：`Sketch.Edge4`，即引用 `Sketch` 的圆弧边做同心定位
* 用途：`Pocket001.Profile`，是唯一的草图间引用点，复刻时必须先复制 `Sketch` 再映射该引用

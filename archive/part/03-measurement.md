# 03 哑实体测量方法

> 对象：`AssemblyExample Group/CAD` 下 13 个 `Part::Feature`，以 `Shape015/Bucket` 为例实测。
> 结论：该类零件无参数历史，只能几何测量 + 名称语义推断构造，不可参数化重建。

## 为何不可还原

* `PropertiesList` 仅 `ExpressionEngine,Label,Label2,Placement,Shape,ShapeMaterial,Visibility`，无 `Profile/Base/Tool`。
* `InList=[Group,Link]`，`OutList=[]`，无上游草图可追溯。
* `MCP` 再深挖也只能细化测量，不能变出历史，此为文档范式决定，与通道无关。

## 确认有效的测量步骤

1. 基本取证：`TypeId/Label/Placement` 置零与否，`Volume/Area/V-E-F/Solids/Shells/Closed`，`V/A` 判薄壁或实心。
2. 包络与对称：`BoundBox Dx/Dy/Dz/对角线`，`CenterOfMass` 是否落 `BBox` 中点平面，如 `Bucket X中点5.1=质心X` 即左右对称。
3. 面类型直方图：`Plane/Cylinder/Cone/Sphere/Toroid/Spline` 计数 + 面积占比，如 `Bucket Plane69占93%+Cylinder22` 即板焊件而非铸件。
4. 圆柱聚类：按 `半径+轴向+圆心` 分组，如 `R10+R11.5同心X轴` 为主铰孔，`R7.5+R4.0两组X轴` 为连杆铰耳，`R1.5x12` 为齿边倒角。
5. 平面聚类：按 `法向+面积` 分组，如最大两面 `8273/8085` 法向 opposite 即底板内外壁，`5098` 法向 `±X` 即两侧板，厚度由圆心差得出 `1.5`。
6. 边类型与长度：`Line/Circle/Ellipse` 计数，最长边即板长，`Bucket Line201+最长100` 对应斗宽 `103`。
7. 装配交叉确认：查 `Link.LinkedObject+Placement` 得求解位姿，查 `Joint Reference1/2+Placement1/2` 得铰接面边，如 `Revolute007 Edge139 + Revolute008 Face65` 锁定两个铰轴，与步骤 4 的孔轴吻合才算闭环。
8. 视图确认：`Isometric` 看整体开合，必要时补 `Front/Top` 看对称。

## 后续处理原则

* 保留源哑实体不动用于对照，重建走重新建模而非历史回放。
* 校验以 `体积/面数/BBox/铰轴距` 为准，不以草图约束为准。
* 推断结论写入对应任务 `docs/analysis`，方法结论只留本目录，不写模型专属尺寸。

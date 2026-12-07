# 05 约束关系与求解链

17 个约束收纳于 `Joints/Joints`，类型 `Assembly::JointGroup`。

## 接地

* `GroundedJoint` 锚定 `ObjectToGround=BasePin`，为全机构唯一固定点，截图中红色锁标记即该约束的可视化。

## 转动副 9 个

* `Revolute`：`BasePin <-> Base`，底座回转。
* `Revolute001`：`Boom <-> Base`，动臂根铰。
* `Revolute002`：`BoomCylinderOuter <-> Base`，动臂油缸尾铰。
* `Revolute003`：`StickCylinderOuter <-> Boom`，斗杆油缸尾铰。
* `Revolute004`：`Stick <-> Boom`，斗杆铰。
* `Revolute005`：`BucketCylinderOuter <-> Stick`，铲斗油缸尾铰。
* `Revolute006`：`BucketLink2 <-> Stick`，连杆铰。
* `Revolute007`：`Bucket <-> Stick`，铲斗根铰。
* `Revolute008`：`BucketLink1 <-> Bucket`，连杆与斗铰。

## 滑动与柱面副

* `Slider` 3 个：`Boom`、`Stick`、`Bucket` 三组内外筒之间，约束伸缩自由度。
* `Cylindrical` 4 个：`BoomCylinderInner<->Boom`、`Stick<->StickCylinderInner`、`BucketLink1<->BucketLink2`、`BucketCylinderInner<->BucketLink2`，约束连杆与油缸的转动加滑动复合运动。

## 求解语义

* 链路为基座经动臂到斗杆再到铲斗的主链，加三条油缸支链与一组连杆闭环。
* 关节参考均为链接的面边对，如 `Face` 定轴、`Edge` 定心，重建时须按面边重映射，不可仅按零件映射。
* 校验以机构闭环无断链、接地唯一、滑动副可伸缩为准。

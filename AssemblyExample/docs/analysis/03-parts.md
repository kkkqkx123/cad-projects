# 03 零件几何实现

13 个零件均为 `Part::Feature` 成品实体，收纳于 `Group/CAD`，全部 `Visibility=True`。

## 动臂链

* `Shape/Boom`：动臂主体，体积约 `1204575.2`，31 面，为全装配最大件。
* `Shape001/Base`：回转座，体积约 `241280.9`，44 面。
* `Shape012/BasePin`：基座销轴，体积约 `31415.9`，3 面，为接地锚点。
* `Shape013/Stick`：斗杆，体积约 `333942.2`，24 面。
* `Shape015/Bucket`：铲斗，体积约 `58312.1`，97 面，面数最多，细节最密。

## 连杆与油缸

* `Shape014/BucketLink1 V12304.4 22面` 与 `Shape019/BucketLink2 V17079.3 23面`：铲斗连杆组。
* 外筒三件：`Shape020/BoomCylinderOuter V48197.4`，`Shape021/StickCylinderOuter V48197.4`，`Shape022/BucketCylinderOuter V16011.7`。
* 内筒三件：`Shape016/BoomCylinderInner V22989.4`，`Shape017/StickCylinderInner V22989.4`，`Shape018/BucketCylinderInner V9045.6`，均为 6 面柱体。
* 内外筒按动臂、斗杆、铲斗三组配对，分别由滑动副连接。

## 关键点

* 零件为只读几何源，不直接参入约束，参入约束的是其链接实例。
* 重建时保持 `CAD` 组 13 件齐套，内外筒不可混用，铲斗高面数特征不可简化。

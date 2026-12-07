# 05 依赖关系与 Tip 链

## 三层依赖

1. 基体链：`Pad -> Pocket -> Pocket001 -> Pocket002`，经 `BaseFeature` 串联，缺一即断链。
2. 轮廓链：`Sketch->Pad`，`Sketch001->Pocket`，`Sketch003->Pocket001`，`Sketch002->Pocket002`，经 `Profile` 关联。
3. 附件与外部链：三个草图贴 `XY_Plane`，一个贴 `XZ_Plane`；`Sketch003` 额外依赖 `Sketch.Edge4`。

## Tip 语义

* `Body.Tip=Pocket002`，`Body.Shape` 即该特征形状。
* `Body001` 当前 `Tip=None`，复刻完成后应指向新链尾，不可提前指定中间特征为 `Tip` 做校验以外的常驻状态。
* `BaseFeature=None` 保持不变，不引入外部基体，保持与原设计一致的从零开始语义。

## 单属原则

* 每个草图与特征只属于一个 `Body`，由归属关系与 `_Body` 表达。
* 旧特征不可直接加入 `Body001`，旧平面与旧草图不可被新特征引用。
* 正确做法是新建实例并逐项重映射引用，旧 `Body` 保持不动用于对照。

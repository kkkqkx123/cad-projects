# 04 链接实例实现

13 个实例均为 `App::Link`，与 13 个零件一一对应，全部归属 `Assembly` 并 `Visibility=True`。

| 链接实例 | 引用零件 |
|---|---|
| `BasePin/BasePin001` | `Shape012/BasePin` |
| `Base/Base001` | `Shape001/Base` |
| `Boom/Boom001` | `Shape/Boom` |
| `Stick/Stick001` | `Shape013/Stick` |
| `Bucket/Bucket001` | `Shape015/Bucket` |
| `BucketLink1/BucketLink004` | `Shape014/BucketLink1` |
| `BucketLink2/BucketLink003` | `Shape019/BucketLink2` |
| `BoomCylinderOuter/BoomCylinderOuter001` | `Shape020` |
| `BoomCylinderInner/BoomCylinderInner001` | `Shape016` |
| `StickCylinderOuter/StickCylinderOuter001` | `Shape021` |
| `StickCylinderInner/StickCylinderInner001` | `Shape017` |
| `BucketCylinderOuter/BucketCylinderOuter001` | `Shape022` |
| `BucketCylinderInner/BucketCylinderInner001` | `Shape018` |

## 关键点

* 链接为装配的参约束体，关节的 `Reference1/Reference2` 指向链接及其面边，而非指向源零件。
* 实例名与标签经装配自动编号，如 `BucketLink003` 对应 `BucketLink2`，映射键以实例名为准。
* 重建时先建链接再建关节，顺序不可颠倒，源零件保持不动用于对照。

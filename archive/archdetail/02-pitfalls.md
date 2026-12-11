# 02 图纸类文档的接口坑点

## 全量对象清单不可用

* 现象：对 435 个对象直接拉清单，输出约 55 万 token、4.4 万行后被截断。
* 原因：每个对象都附带 `Shape2DView.Symbol`（约 1.1 MB SVG）和阵列的 `PlacementList`。
* 处理：复杂文档只用代码执行通道做聚合统计；单对象细读时点名取属性，避免整表序列化。

## 活动视图可能不是 3D

* 现象：普通视图截图接口报“当前视图类型不可截图”。
* 原因：打开后的活动视图就是 TechDraw 页面，不是 3D 视图。
* 处理：先判断活动视图类型；需要模型截图时直接取 3D 视图对象，不要依赖“当前视图”。

## 切换视图没有直接接口

* 现象：`setActiveView` 不存在；设置 MDI 子窗口为活动后，`ActiveView` 仍是页面。
* 处理：用 `mdiViewsOfType('Gui::View3DInventor')` 取 3D 视图，再调用视图自身的相机与 `saveImage`。页面截图则对 TechDraw 的 MDI 子窗口做 Qt 抓取。

## 图幅不能按名称判断

* 现象：页面叫 `A4 sheet`，模板缓存文件名含 `A4`，但实际是 A3 横向 420×297。
* 原因：页面名称是早期遗留；模板缓存名不等于模板尺寸。
* 处理：以模板对象的 `Width/Height`、导出 SVG 的根 `viewBox`、页面/模板路径的实际内容三方核对。不要用对象名或缓存名下结论。

## 剖切面位置 ≠ 二维视图位置

* 现象：两个 Shape2DView 都在 `X=3694.288`，容易误判切面就在 3694.29。
* 原因：`Section001` 的切面在 `X=4697.34`，二维结果只是被放在 3694.29 的显示平面上，两者相差约 1003 mm。
* 处理：分别读 `SectionPlane.Placement`、`Shape.BoundBox`、`Shape.Face.normalAt`，再读 `Shape2DView.Placement`；用包围盒判断哪些构件真正被切到。

## “被切到”要用几何验证

* 做法：用剖切面 X 与每个构件 `Shape.BoundBox` 的 X 区间求交，得到“切到/未切到”两组；再剔除隐藏残留，剩下的未切构件才是背景线来源。
* 本次结果：131 个构件中 114 个被切到，17 个未切到（2 个隐藏残留 + 15 个框架/压条等背景件）。
* 注意：包围盒相交是近似，但对“沿 X 等截面挤出”的构件足够；若构件是斜向或局部挖空，需要进一步检查实际截面。

## 旋转视图的左右会反

* 现象：按模型 Y 大小判断标签在左列还是右列，容易反。
* 原因：本次二维视图带 90° 旋转，模型 +Y 映射到页面 -X，Y 越大越靠左；换一份图可能不同。
* 处理：从 `DraftView.Symbol` 的文本锚点或导出 SVG 的变换矩阵换算页面坐标，再判断左右。不要凭 3D 视角猜测。

## 标签的属性形态

* `Label.Target` 是元组：第一个元素是对象，第二个是面/边子元素列表，不是单个对象。
* `Label.Text` 是字符串列表，不是字符串。
* `LabelType=Material` 时文字自动取目标构件的材料名；目标没有材料就显示 `Material not available for object`，这是数据问题，不是渲染错误。
* 读标签前先判空 `Material`，否则取 `.Label` 会报错。

## Source 不一定是列表

* `DraftView.Source`、`Offset2D.Source` 都是单个对象；直接迭代会报“不可迭代”。
* 需要列表的地方先判断类型；`Draft Clone` 的源在 `Objects` 列表里，而 Structure 的克隆关系在 `CloneOf` 里。
* `CloneOf` 的实体类型也不一定是 `Part::Feature`：本次实际是 `Part::FeaturePython`（另一个 Structure），但 `repr` 会显示成 `<Part::Feature>`。判断类型必须读 `TypeId`，不能看 repr。

## TypeId 会混淆角色

* `Part::FeaturePython` 同时容纳 Structure、Array、Clone、Hatch；只看 TypeId 无法区分。
* 处理：同时读取 `Proxy` 的类名（`ArchStructure._Structure`、`draftobjects.array.Array`、`draftobjects.clone.Clone`、`draftobjects.hatch.Hatch` 等），再归类。

## 尺寸对象没有 Placement

* `LinearDimension` 用 `Start`、`End`、`Dimline` 表达位置，没有常规 `Placement`；按通用对象读 Placement 会报错。
* 长度用 `End - Start` 计算；图面显示值与几何值可能不同，本次按 1/8 in 取整，最大约 1.6 mm 偏差。
* 不要把图面文字当精确尺寸，也不要用显示值反推建模输入。

## 大属性不要转字符串

* `Shape2DView.Symbol`（约 1.1 MB）、阵列 `PlacementList`、导入 Compound 的几何串都可能非常大。
* 处理：只取长度、包围盒、面/边数、首尾几个元素；确需全文时写入临时文件再分段读，不要直接回传。

## 可见对象不等于有效对象

* 两块仍可见的底图轮廓 `Wire169002067031/032` 是有效构件的 Base；`Offset2D020070` 则是无人引用的残留。
* 处理：先查“谁以它为 Base/Source/CloneOf”，再决定隐藏或删除；不要按可见性直接清理。

## 分组不改变几何坐标

* BuildingPart/Group 是组织关系，不会把子对象从绘图区坐标变换到剖面位置；构件的最终位置由各自 `Placement` 与 Base 决定。
* 处理：不要用容器的 Placement 去推算子构件位置；逐个读构件 Placement 与 Base 的包围盒。

## 模板路径与字体不可移植

* `Template.Template` 可能指向作者本机绝对路径；本机不存在时页面仍可能靠缓存/默认模板渲染。
* `BuildingPart` 的 3D 标签使用 `Gnuolane` 等字体，换机可能回退。
* 处理：文档中标注路径缺失与字体依赖；复刻时替换为本机模板与通用字体。

## 临时改动要可恢复

* 为了干净截图临时隐藏标签、尺寸、参考线时，先备份所有 `ViewObject.Visibility` 与 `ShowLabel`，截取后逐项恢复。
* **不要保存文档**；分析产物只写 Markdown 与图片。若必须保存，应单独说明改了什么。

## 页面导出的坐标换算

* `TechDrawGui.exportPageAsSvg` 导出的根节点以 0.1 mm 为单位（420×297 页面为 4200×2970）；`DrawingContent` 的矩阵含 1:48 缩放与 90° 旋转。
* 页面坐标由矩阵中的 90° 旋转、1:48 缩放和平移共同决定；用它可以精确算出视图范围、文字列位置和标题栏重叠，比截图目测可靠。
* `Page`/`DraftView` 的 `X/Y` 是视图在页面上的定位点（通常为视图中心），Y 以左下角为原点；最终范围仍以导出 SVG 的几何为准，不要按左上角解释。

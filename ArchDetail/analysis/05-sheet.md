# 05 TechDraw 图纸

## 页面与模板

| 项目 | 值 |
| --- | --- |
| 页面对象 | `Page`，Label 为 `A4 sheet` |
| 实际图幅 | A3 横向，`420 × 297 mm`（模板与 `PageResult` 均为 420×297） |
| 模板 | `DrawSVGTemplate`，`Template=/home/yorik/Apps/FreeCAD/share/Mod/TechDraw/Templates/A3_Landscape_ISO7200TD.svg` |
| 模板文件状态 | 本机不存在该 Linux 路径；页面仍按 A3 横向渲染，标题栏文字来自文档内保存的 `EditableTexts` |
| 页面 `Scale` | `1.0`（页面本身不缩放，缩放由视图控制） |
| 投影类型 | `First angle`（本页只有一个 Draft 视图，实际不起作用） |
| 视图 | `DraftView`（`TechDraw::DrawViewDraft`，Label “Annotated detail”） |
| `KeepUpdated` | `True` |

页面名称 “A4 sheet” 与图幅 A3 不一致，属于命名遗留；标题栏中的 `FC-SI` 与 “Size: A3” 均显示 A3。

## 标题栏内容

模板可编辑文本：

| 字段 | 值 |
| --- | --- |
| `AUTHOR_NAME` | `OpeningDesign` |
| `DRAWING_TITLE` | `Architectural detail` |
| `FC-DATE` | `15.07.2024` |
| `FC-REV` | `REV A` |
| `FC-SC` | `1/4" = 1'` |
| `FC-SI` | `A3` |
| `FreeCAD_DRAWING` | `An example architectural detail` |
| `SI-4` | `https://github.com/OpeningDETAIL/` |
| `SI-5` | `Newport_Beach_CA_Residence` |
| `SI-6` | `Attribution 4.0 International (CC BY 4.0)` |

这是一份公开示例图，来自 OpeningDesign 的 Newport Beach 住宅项目，采用 CC BY 4.0 许可。

## DraftView

| 属性 | 值 |
| --- | --- |
| `Source` | `Group001`“Annotations” |
| `ScaleType` | `Custom` |
| `Scale` | `0.020833333333333332`，即 `1:48`（1/4" = 1'） |
| `FontSize` | `4.0 mm` |
| `LineWidth` | `0.07 mm` |
| `X` / `Y` | `228.72 / 105.18 mm` |
| `Symbol` | 约 1.11 MB 的 SVG 缓存 |
| 输出内容 | 剖面切面线、背景线、Hatch、63 个标签、20 个尺寸 |

`DraftView` 不是 `DrawViewPart` 或 `DrawViewSection`，它把 Draft 组整体转为 SVG 符号。因此：

* 图纸不直接引用 3D 模型，而是引用 Draft 注释组；模型变化后需更新 Draft 视图再更新页面。
* 页面显示的线条、文字与 3D 场景中的 Draft 对象一致，不存在独立于模型的第二套二维数据。
* 1:48 的缩放只发生在 `DraftView`；Draft 几何仍是 1:1 的毫米坐标。

## 版面

* 剖面几何范围约 `Y 7650–11042`、`Z 35745–44005`，在 1:48 下约 `70.7 × 172.1 mm`；含左右文字列后的整体外廓约 `88 × 179 mm`。
* 视图中心位于页面坐标 `(228.7, 105.2) mm`（左下角为原点），几何上缘距页顶约 106 mm、下缘距页底约 19 mm。
* 右下角文字列（`5/8" GYPSUM BOARD`、`WOOD BLOCKING AS REQUIRED` 等）与标题栏区域重叠；页面截图中可直接看到文字压在标题栏上。
* 右上区域还有 4 条 `Material not available for object`，来自天窗型材的断链材料标签（详见 `04-annotations.md`）。
* 这属于排版遗留问题，不是显示错误：标签位置固定在模型坐标系中，标题栏位置由模板决定，两者没有避让逻辑。

## 保存状态

* 文档打开时活动视图为 TechDraw 页面；3D 视图仍是完整的剖面场景。
* `Page.Visibility=True`，`DraftView.Visibility=True`，页面刷新由 `KeepUpdated=True` 驱动。
* 模板路径是作者本机的绝对路径，迁移到其他机器后虽然本示例仍能出图，但不应依赖该路径；复刻时应改为本机模板或相对资源。

# Body 实现拆解（总览）

> 文档来源：经 MCP 直连 FreeCAD `PartDesignExample.FCStd` 实测。
> 路径：`C:/Users/Administrator/AppData/Local/Programs/FreeCAD 1.1/data/examples/PartDesignExample.FCStd`
> 日期：2026-12-07。截图与对象清单以 Isometric 视图为准。

本目录是对 `Body` 实现的拆解记录：

* `01-body-overview.md`：容器属性与总体形态
* `02-origin.md`：原点系构成与 `Body001` 原点对照
* `03-sketches.md`：四个草图实现
* `04-features.md`：一个拉伸与三个减料特征实现
* `05-dependencies.md`：依赖关系与 `Tip` 链

核心结论：

* `Body` 是 `PartDesign::Body` 单实体容器，`Group` 有序 8 个特征，`Tip=Pocket002` 决定最终形状。
* 最终形状统计：体积约 `583719.367`，面积约 `62664.426`，面 23、边 63、顶点 42。
* `Body001` 当前为空包，`Group=[]`，`Tip=None`，自带 `Origin002`，具备承接复刻的条件。
* 复刻必须走参数化重建并做引用重映射，不可直接复用旧引用或复制结果形状。详见 `../plan/`。

# 06 材料

## 材料对象

* 40 个 `App::MaterialObjectPython`，统一收在 `MaterialContainer`（Label “Materials”）中。
* 每个材料只保存 `Label`、`Color`、`Transparency`、`StandardCode`、`Description`、`ProductURL` 等显示与描述字段，**没有密度、导热、强度等物理参数**；Thermal/Structural 分析不能依赖这些材料。
* 构件通过 `Material` 属性引用材料对象；材料标签（Draft Label）通过 `LabelType=Material` 读取 `Material.Label`。
* 131 个构件中 128 个已赋材料；`Structure011`、`Structure066`、`Structure067` 三个没有材料。

## 用量表

| 材料（Label 全文） | 使用构件数 |
| --- | --- |
| WOOD BLOCKING AS REQUIRED | 21 |
| CDX PLYWOOD - SEE STRUCTURAL DWGS | 10 |
| WOOD FRAMING (SEE STRUCT DWGS) | 10 |
| 5/8" GYPSUM BOARD | 6 |
| BATT INSULATION (U-FACTOR = 0.065 MIN.) OVER CLASS II VAPOR RETARDER (TOWARDS INTERIOR) | 6 |
| 7/8" SMOOTH TROWEL EXTERIOR STUCCO OVER (2) LAYERS OF ORGANIC FELT | 5 |
| CORNER BEAD | 5 |
| 16 GA. COPPER VENTED T REVEAL BEAD | 5 |
| STANDING SEAM METAL ROOF FOLLOW MANU. RECOMMENDED EDGE/TRANSITION DETAILS | 5 |
| 2 LAYERS NO. 30 ASTM D226 ASPHALT SATURATED ORGANIC FELT | 4 |
| STRUCTURAL MEMBER (SEE STRUCTURAL DWGS) | 4 |
| FLEETWOOD SERIES 250 (SEE ELEVATIONS FOR OPERABILITY) | 4 |
| SEALANT JOINT | 4 |
| STRUCTURAL MEMBER (SEE DWGS) | 3 |
| ALUMINIUM LOUVRE - TBD | 3 |
| 16 GA. COPPER SOFFIT VENT - VERIFY W/ ARCHITECT ON LOCATION | 3 |
| WINDOW GLASS | 2 |
| BASE MATERIAL PER SCHEDULE | 2 |
| WOOD FLOORING (SPEC TBD) | 2 |
| WHITE OAK (SPEC T.B.D.) OVER BUILDING WRAP | 2 |
| 3" POLYURETHANE SPRAY FOAM UNDER ROOF SUBSTRATE | 2 |
| SEALANT AND BACKROD WHERE NECESSARY | 2 |
| 16 GA. COPPER SOFFIT DRIP SCREED | 1 |
| 1" INSULATED GLAZING | 1 |
| 16 GA. COPPER WEEP SCREED W/ MIN 3 1/2" ATTACHMENT FLANGE - LAP UNDERLAYMENT OVER WEED SCREED | 1 |
| CONCRETE EXPANSION JOINT - MINERAL FIBER | 1 |
| 4" CONCRETE SLAB - SEE CIVIL DWGS | 1 |
| 2" SAND LAYER | 1 |
| 4" MIN. CRUSHED GRAVEL (NO FINES) | 1 |
| 3/4" TREATED CDX PLYWOOD OVER 6 MIL POLYETHYLENE VAPOR BARRIER | 1 |
| CONCRETE SLAB W/ GRADE BEAM (SEE STRUCT DWGS) | 1 |
| TREATED 2x SILL PLATE - SEE STRUCT. DWGS FOR ATTACHMENT | 1 |
| ZEE CLOSURE TRIM | 1 |
| HIGH EAVE FLASHING | 1 |
| ANGLE TRIM | 1 |
| BATT INSULATION AT CEILING/ROOF (R-FACTOR = R30 MIN) OVER CLASS II VAPOR RETARDER (TOWARD INTERIOR) | 1 |
| SOUND BATT INSULATION | 1 |
| 16 GA. COPPER BRAKE METAL FLASHING | 1 |
| SILL SEALER | 1 |
| BRAKE METAL FLASHING TO MATCH STOREFRONT | 1 |

合计 128 次赋值、40 种材料。

## 按工种归纳

| 类别 | 材料（摘要） |
| --- | --- |
| 混凝土/基层 | 4" 混凝土板、带地梁混凝土板、砂层、碎石、伸缩缝 |
| 木结构 | 木砖/垫块 21 处、结构板 10 处、木龙骨 10 处、结构构件 7 处、防腐底梁、木地板、白橡木、结构板（带隔汽膜） |
| 保温/隔声 | 外墙保温毡、屋面/天花保温（R30）、隔声毡、聚氨酯喷涂 |
| 饰面/防水 | 外饰面灰泥、石膏板、有机毡防水、密封胶、止水条、背衬棒 |
| 门窗/幕墙 | Fleetwood 250 系列、铝百叶、窗玻璃、1" 中空玻璃、天窗玻璃/型材 |
| 金属收边 | 铜质 T 型收边、窗台泛水、滴水线、角护条、Z 型收口、高檐泛水、店面泛水 |

## 材料与图形的关系

* 材料颜色直接在 3D 场景中区分构造层：木构件偏棕、保温偏黄绿、石膏/玻璃偏浅，配合剖切块的颜色可快速读层。
* 图纸中不按材料设置填充样式，所有切面共用 `Diagonal4` 斜线；材料识别完全依赖引线标签与颜色。
* 材料 `Label` 同时承担“规格说明”的作用，因此文字很长，且同一种材料在图上重复出现多次。这是这份图纸信息密度高的主要原因。
* 标签使用 `LabelType=Material` 自动取文字；新增构造层时只要赋同一种材料，标签文字会自动一致，不需要复制文字。

## 缺材料与断链

| 构件 | 说明 |
| --- | --- |
| `Structure011`“Structure” | 隐藏的试验柱，`IfcType=Column`，无材料 |
| `Structure066`“Skylight profile” | 天窗上框型材，导入 Compound，无材料，无标签 |
| `Structure067`“Skylight profile001” | 天窗下框型材，导入 Compound，无材料；4 个标签指向它，因而在图上显示 4 次 `Material not available for object` |

补材料时只需给 `Structure067` 指定材料，4 条断链标签会同时恢复；`Structure066` 可一并补齐，避免以后新增标签时再出现空文字。

# SilentFlow_PCB_WZL_v2（阶段一主交付：可打开 V4.1.126 `P1 + PCB1` 未布线摆位双文档工程）

> 对应原理图同步工程：[`../../schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3`](../../schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3)
> 附赠阶段二实铜布线参考版：[`../SilentFlow_PCB_WZL_v2_布线参考版/`](../SilentFlow_PCB_WZL_v2_布线参考版/README.md)
> 工作说明与一页结论：[`../../../handoff/WZL_v2_工作说明.md`](../../../handoff/WZL_v2_工作说明.md)
> 坐标源：[`../布局坐标_WZL_v2.csv`](../布局坐标_WZL_v2.csv)｜布线参考图：[`../布线参考_WZL_v2.png`](../布线参考_WZL_v2.png)

## 1. 工程结构修复与冷启验收摘要（2026-12-09）

- **工具**：嘉立创 EDA 专业版 **V4.1.126**；本目录为完整可打开原生 `.eprj3` 双文档工程（[`SilentFlow_PCB_WZL_v2.eprj3`](SilentFlow_PCB_WZL_v2.eprj3) + `sch/Schematic1/P1.esch2` + `sch/Schematic1/Schematic1.ecfg` + `pcb/PCB1.epcb2` + `panel/Panel1.epan2`）。
- **已根治 P0 工程挂载问题**：已在 V4.1.126 GUI 内原生创建并挂载 `P1`（uuid `5ae57f84c2ce8937`）至 `Schematic1`（uuid `12fdb7f1580a99c6`），全量嵌入 28/28 符号与器件库（0 缺失）、将 `R1P (5.11M)` 设为正常装配（`AddIntoBom=true`）并将全部 54 个网络端口/GND 替换为原生对象，ERC 实测 **0 fatalError / 0 error / 2 非电气 `ATTRMATCHCODE` warn**。
- **关闭软件 → 复制到新目录冷启实测通过**：
  - `eda.dmt_Schematic.getAllSchematicPagesInfo()` 返回 **`1` 页**（`P1`, uuid `5ae57f84c2ce8937`, `parentSchematicUuid: "12fdb7f1580a99c6"`）；
  - `eda.dmt_Pcb.getAllPcbsInfo()` 返回 **`1` 板**（`PCB1`, uuid `5c0c42dd4a72b01c`, `parentBoardName: "Board1"`）。
- **叠层、摆位与 15×15 核心实测**：
  - **4 层板**、`30.0 × 24.0 mm` 板框、4 × `Ø2.2 mm` NPTH 安装孔（`MH1–MH4`）；
  - 全部 **54 颗** v2 元件（已删 `J1/J3`，仅留 `J2/J4` 2.54 mm；12 颗测试点已叠加 `Ø1.20 mm` 顶层探针焊盘）与 [`布局坐标_WZL_v2.csv`](../布局坐标_WZL_v2.csv) **1:1 同步**，异网焊盘最小间距 `≥ 0.23 mm`（0 碰撞）；
  - `Document` 层 `(7.50,4.50)→(22.50,19.50)` 框内 26 颗核心器件（含核心 DNP）实际焊盘最外包络 **`14.41 × 14.44 mm ≤ 15.00 × 15.00 mm`**；
  - 实板为**未布线摆位状态**（0 铜箔走线 / 0 过孔 / 0 铺铜，19 组网络蓝色飞线完整清晰可见），见实板截图 [`SilentFlow_PCB_WZL_v2.png`](SilentFlow_PCB_WZL_v2.png)。

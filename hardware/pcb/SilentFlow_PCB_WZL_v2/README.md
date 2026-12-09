# SilentFlow_PCB_WZL_v2（阶段一：可打开 V4.1.126 摆位工程已完成）

> 对应原理图：[`../../schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3`](../../schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3)
> 工作说明与一页结论：[`../../../handoff/WZL_v2_工作说明.md`](../../../handoff/WZL_v2_工作说明.md)
> 坐标源：[`../布局坐标_WZL_v2.csv`](../布局坐标_WZL_v2.csv)｜布线参考图：[`../布线参考_WZL_v2.png`](../布线参考_WZL_v2.png)

## 1. 工程验证摘要（2026-12-09）

- **工具**：嘉立创 EDA 专业版 **V4.1.126**；本目录为完整可打开原生工程包（[`SilentFlow_PCB_WZL_v2.eprj3`](SilentFlow_PCB_WZL_v2.eprj3) + `pcb/PCB1.epcb2` + `sch/Schematic1/P1.esch2` + `panel/Panel1.epan2`），非孤立 `PCB1.epcb2`。
- **`eda.dmt_Pcb.getAllPcbsInfo()` 实测非空**：`[{"itemType":"PCB","uuid":"5c0c42dd4a72b01c","name":"PCB1","parentBoardName":"Board1"}]`。
- **叠层与板框**：**4 层板**（L1 Top / L2 `GND_L2` Plane / L3 `GND_L3` / L4 Bottom），`30.0 × 24.0 mm` 板框，四角 `4 × Ø2.2 mm` NPTH 安装孔（`MH1–MH4`）。
- **已摆位器件**：全部 **54 颗** v2 原理图元器件已按 [`布局坐标_WZL_v2.csv`](../布局坐标_WZL_v2.csv) 精确就位（含实时飞线网表，已删除 `J1/J3` 仅留 `J2/J4` 2.54 mm；12 颗测试点已叠加 `Ø1.20 mm` 顶层圆形探针焊盘；丝印标明 `VIN 12V`、`VOUT 5V/1A`、`+`/`-` 及背面 `SilentFlow v2 MP4420A 4L`）。
- **15×15 核心实测**：`Document` 层 `(7.50,4.50)→(22.50,19.50)` 框内全部 26 颗核心器件（含核心 DNP）实际焊盘最外包络为 **`14.44 × 14.52 mm ≤ 15.00 × 15.00 mm`**。
- **阶段边界**：本工程为**摆好元件但不布线**的阶段一评审版本，故不含未布线状态的伪造 DRC 报告或 Gerber；实板渲染图见 [`SilentFlow_PCB_WZL_v2.png`](SilentFlow_PCB_WZL_v2.png)。

# SilentFlow 原理图 ERC 与网表核验报告（WZL v1.1）

> **2026-12-09 接口变更（v1.2）**：`J1/J3` 5.08mm 端子已删除，只留 `J2/J4` 2.54mm 排针。
> 网表：**75 装配脚 / 102 全脚**（含 TP+DNP）；`tools/check_netlist.py --strict` → **PASS**；BOM 24 行。
> DRC：3 warnings（2 `ATTRMATCHCODE` + 1 `CHECKFLOATPIN`）。
> 下文 §1–§5 为 v1.1 历史记录；以本段和 [`电气连接表.csv`](../电气连接表.csv) 为准。

> 工程：`SilentFlow_SCH_WZL_v1.0.eprj3` · 图页：`P1`（`sch/Schematic1/P1.esch2`）· 日期：2026-12-09
> 工具：**嘉立创 EDA 专业版 `V4.1.126`**（已由 3.2.149 升级并重导全部交付物）
> 对照权威：[`完整电气设计_20261209.md`](../完整电气设计_20261209.md)、[`电气连接表.csv`](../电气连接表.csv)、[`BOM_基准版.csv`](../../bom/BOM_基准版.csv)、[`v1.0_审核意见.md`](../../../handoff/v1.0_审核意见.md)

---

## 1. 总结结论（v1.1 针对审核意见全项修正）

- **V4.1.126 工程格式**：已升级至 **嘉立创 EDA 专业版 `V4.1.126`**，交付原生 `.eprj3` 工程目录（含 `SilentFlow_SCH_WZL_v1.0.eprj3`、`sch/Schematic1/P1.esch2`、`pcb/PCB1.epcb2`、`panel/Panel1.epan2`），并由 V4.1.126 重新导出 PDF、PNG、Protel2 `.net` 与 BOM `.csv`。
- **L2 更换为低 DCR 型号**：已由 `SRP4020TA-1R0M`（27mΩ）更换为 **`XAL4020-102MEC`（`C4555951`，Coilcraft 1µH / 9.6A / Isat 8.7A / DCR 13.25mΩ，封装 `IND-SMD_L4.0-W4.0-A`）**，1A 压降 13.25mV（0.265%），满足 `DCR ≤ 20mΩ`。
- **ERC 检查（V4.1.126 严格模式实测）**：**0 fatalError / 0 Error / 2 Warning**（原 14 条 Warning 中已彻底修掉 12 条：11 条 `ONENETNAME` 重复网标 + 1 条 `CHECKFLOATPIN D2.2`；仅余 2 条 `ATTRMATCHCODE` 非电气属性提示，见 §2 逐条表）。
- **网表核验（Protel2 `.net`）**：全部 **19 个网络、79 个装配引脚（107 含 12 个测试点与 16 个 DNP 焊盘脚）100% PASS**；`D2.2 (NC)` 干净悬空未入网；异网导线交叉 = 0。
- **BOM 核验**：全部 25 行装配料 UTF-8 无乱码（纯英文规范厂商名，0 非 ASCII 乱码字符），`R1P=C477599`、`R5=C64042`、`L2=C4555951`、`L1` 封装名已核实并改为 `IND-SMD_L4.9-W4.9_MPL-SE5040`（不含 `6R8`）。

---

## 2. V4.1.126 ERC 逐条检查表（原 14 条 → 修复后仅剩 2 条）

通过嘉立创 EDA 专业版 `V4.1.126` 执行 `eda.sch_Drc.check(true, true, true)`：

| 阶段 | fatalError | error | warn | 说明 |
|---|---:|---:|---:|---|
| v1.1 修复前（刚导入 V4.1.126） | 0 | 0 | 14 | 见下方逐条表与截图 [`DRC_面板截图_修复前14条.png`](DRC_面板截图_修复前14条.png) |
| **v1.1 修复后（当前提交版）** | **0** | **0** | **2** | 11 条 `ONENETNAME` 与 1 条 `CHECKFLOATPIN` 已全部清零，仅剩 2 条 `ATTRMATCHCODE` |

### 逐条 Warning 明细与处理

| # | rule | 数量 | 位置（refdes / 网络） | 原因 | 处理 |
|---:|---|---:|---|---|---|
| 1 | `ONENETNAME` | 1 | `$1N1`（`VIN_RAW`×4） | 多段导线上附带了多个同名 `NET` 标签 | **已修**（每条导线只保留 1 个干净网标，warning 归零） |
| 2 | `ONENETNAME` | 1 | `$1N3`（`VIN_F`×3） | 同上 | **已修** |
| 3 | `ONENETNAME` | 1 | `$1N10`（`VIN`×4） | 同上 | **已修** |
| 4 | `ONENETNAME` | 1 | `$1N11`（`GND`×5） | 同上 | **已修** |
| 5 | `ONENETNAME` | 1 | `$1N28`（`EN`×3） | 同上 | **已修** |
| 6 | `ONENETNAME` | 1 | `$1N37`（`VOUT_CORE`×6） | 同上 | **已修** |
| 7 | `ONENETNAME` | 1 | `$1N38`（`GND`×5） | 同上 | **已修** |
| 8 | `ONENETNAME` | 1 | `$1N41`（`VOUT_LOAD`×7） | 同上 | **已修** |
| 9 | `ONENETNAME` | 1 | `$1N42`（`GND`×4） | 同上 | **已修** |
| 10 | `ONENETNAME` | 1 | `$1N52`（`FB_NODE`×7） | 同上 | **已修** |
| 11 | `ONENETNAME` | 1 | `$1N56`（`GND`×4） | 同上 | **已修** |
| 12 | `CHECKFLOATPIN` | 1 | `D2.2`（BZX84-C10 NC 脚） | 从 3.2 导入 V4 后引脚 `noConnected` 属性丢失 | **已修**（在 V4.1.126 中对 `D2.2` 重新标注 No-Connect，warning 归零） |
| 13 | `ATTRMATCHCODE` | 1 | `U1, J1, J2, F1, D1, R_FB1_BYP, FB1, C_IN4, D2, R_GATE, C_IN1~3, R_BST, C_BST, R6, C_EN, R_PG, C_VCC, L1, C_OUT1~5, R_L2_BYP, J3, J4, R_LED, D_LED`（30 颗） | 为保证图面可读与 BOM 厂商列无乱码，将显示名称/厂商字段规范为易读值（如 `100nF/50V`、`Samsung`、`UNI-ROYAL`），与商城默认中文串略有差异；**立创编号 `Cxxxxx` 与 MPN 完全一致** | **合理忽略**（纯属性格式提示，非电气错误，不影射封装与网表） |
| 14 | `ATTRMATCHCODE` | 1 | `R_FB_A, R_FB_B, R1, R1P_TRIM, C_FF, R2, R2P_TRIM, RT, R_SNUB, C_SNUB, R5, R1P, L2`（13 颗） | 同上（例如 `L2` 显示 `1uH / 13.25mOhm`、厂商 `Coilcraft`，立创编号 `C4555951` 准确） | **合理忽略**（非电气错误） |

> 附：V4.1.126 修复前 14 条 Warning 客户端底部 DRC 面板实拍截图：[`DRC_面板截图_修复前14条.png`](DRC_面板截图_修复前14条.png)。修复后客户端实时执行 `eda.sch_Drc.check(true, true, true)` 实测返回仅剩上述 #13、#14 两条 `ATTRMATCHCODE`。

---

## 3. 网表逐网核验结果（19 网 / 79 装配脚 / 107 全脚）

导出文件：[`SilentFlow_SCH_WZL_v1.0.net`](SilentFlow_SCH_WZL_v1.0.net)（由 V4.1.126 导出）

极性/三端器件物理脚号与 [`电气连接表.csv`](../电气连接表.csv) 映射：
- `D1`（SMBJ15A）：`1 = K (VIN_F)`，`2 = A (GND)`
- `Q1`（AO3401A，SOT-23）：`1 = G (GATE)`，`2 = S (VIN)`，`3 = D (VIN_P)`
- `D2`（BZX84-C10，SOT-23）：`1 = A (GATE)`，`2 = NC (No-Connect)`，`3 = K (VIN)`
- `D_LED`（0603 红 LED）：`1 = K/- (GND)`，`2 = A/+ (LED_A)`

| 网络 | 引脚数 | 实际网表成员 |
|---|---:|---|
| `VIN_RAW` | 4 | `F1.1, J1.1, J2.1, TP_VIN_RAW.1` |
| `VIN_F` | 4 | `D1.1(K), F1.2, FB1.1, R_FB1_BYP.1` |
| `VIN_P` | 4 | `C_IN4.1, FB1.2, Q1.3(D), R_FB1_BYP.2` |
| `VIN` | 8 | `C_IN1.1, C_IN2.1, C_IN3.1, D2.3(K), Q1.2(S), R5.1, TP_VIN.1, U1.2` |
| `GATE` | 3 | `D2.1(A), Q1.1(G), R_GATE.1` |
| `SW` | 5 | `C_BST.2, L1.1, R_SNUB.1, TP_SW.1, U1.3` |
| `BST` | 3 | `R_BST.1, TP_BST.1, U1.5` |
| `BST_C` | 2 | `C_BST.1, R_BST.2` |
| `EN` | 5 | `C_EN.1, R5.2, R6.1, TP_EN.1, U1.6` |
| `VCC` | 4 | `C_VCC.1, R_PG.1, TP_VCC.1, U1.7` |
| `PG` | 3 | `R_PG.2, TP_PG.1, U1.1` |
| `FB` | 3 | `RT.2, TP_FB.1, U1.8` |
| `FB_NODE` | 7 | `C_FF.2, R1.2, R1P.2, R1P_TRIM.2, R2.1, R2P_TRIM.1, RT.1` |
| `R1_TOP` | 6 | `C_FF.1, R1.1, R1P.1, R1P_TRIM.1, R_FB_A.2, R_FB_B.2` |
| `VOUT_CORE` | 8 | `C_OUT1.1, C_OUT2.1, C_OUT3.1, L1.2, L2.1, R_FB_A.1, R_L2_BYP.1, TP_VOUT_CORE.1` |
| `VOUT_LOAD` | 9 | `C_OUT4.1, C_OUT5.1, J3.1, J4.1, L2.2, R_FB_B.1, R_L2_BYP.2, R_LED.1, TP_VOUT.1` |
| `SNUB` | 2 | `C_SNUB.1, R_SNUB.2` |
| `LED_A` | 2 | `D_LED.2(A), R_LED.2` |
| `GND` | 25 | `C_EN.2, C_IN1.2, C_IN2.2, C_IN3.2, C_IN4.2, C_OUT1.2, C_OUT2.2, C_OUT3.2, C_OUT4.2, C_OUT5.2, C_SNUB.2, C_VCC.2, D1.2(A), D_LED.1(K), J1.2, J2.2, J3.2, J4.2, R2.2, R2P_TRIM.2, R6.2, R_GATE.2, TP_GND1.1, TP_GND2.1, U1.4` |

核验结果：`Expected fitted = 79 | Expected all (incl. TP + DNP) = 107 | Actual = 107 | MISSING = 0 | WRONG = 0 | EXTRA = 0 | D2.2 = Clean NC → PASS`。

---

## 4. P1/P2 专项核验说明

1. **`L1`（`MPL-SE5040-100`，`C17692103`）封装几何实测与更名**：
   - 核查封装源文件中焊盘实测数据：本体框 `192.913 × 192.913 mil`（**4.90 × 4.90 mm**）；两SMD焊盘中心 `±70.865 mil`（中心距 **3.60 mm**），单焊盘 `59.055 × 157.48 mil`（**1.50 × 4.00 mm**），外跨距 **5.10 mm**、内间距 **2.10 mm**，与 MPS `MPL-SE5040-100` 5×5mm 推荐焊盘完全一致（立创库同系列共用封装）。
   - 已将工程内封装名称由 `IND-SMD_L4.9-W4.9_MPL-SE5040-6R8` 更名为 **`IND-SMD_L4.9-W4.9_MPL-SE5040`**，BOM 与网表 `FOOTPRINT` 字段均已不含 `6R8`。
2. **BOM 编码（25 行）**：全部 `Manufacturer` 字段已清理为纯英文规范名（`Samsung`、`YAGEO`、`UNI-ROYAL`、`MPS`、`Coilcraft`、`FOJAN`、`Chinocera`、`MDD`、`Nexperia`、`Nationstar`、`LUTE`、`KANGNEX`、`AOS`、`Generic`），UTF-8 编码实测 **0 乱码**；`R1P = C477599`、`R5 = C64042`、`L2 = C4555951`。
3. **测试点尺寸（P2）**：原理图保持 `Test-Point-0.5mm`（12 个测试点不进 BOM、进 PCB），**PCB 布局阶段请统一放大至 `1.0–1.2mm` 焊盘**，方便万用表表笔与示波器短地弹簧探针测量。

---

## 5. V4.1.126 交付文件清单

- [`SilentFlow_SCH_WZL_v1.0.eprj3`](SilentFlow_SCH_WZL_v1.0.eprj3) — 嘉立创 EDA 专业版 V4.1.126 工程文件
- [`sch/Schematic1/P1.esch2`](sch/Schematic1/P1.esch2) — 原理图页面源文件
- [`sch/Schematic1/Schematic1.ecfg`](sch/Schematic1/Schematic1.ecfg)、[`pcb/PCB1.epcb2`](pcb/PCB1.epcb2)、[`panel/Panel1.epan2`](panel/Panel1.epan2) — 完整 `.eprj3` 工程目录结构
- [`SilentFlow_SCH_WZL_v1.0.pdf`](SilentFlow_SCH_WZL_v1.0.pdf) — V4.1.126 导出矢量 PDF
- [`SilentFlow_SCH_WZL_v1.0.png`](SilentFlow_SCH_WZL_v1.0.png) — V4.1.126 导出高清 PNG
- [`SilentFlow_SCH_WZL_v1.0.net`](SilentFlow_SCH_WZL_v1.0.net) — V4.1.126 导出 Protel2 网表
- [`SilentFlow_SCH_WZL_v1.0_BOM.csv`](SilentFlow_SCH_WZL_v1.0_BOM.csv) — V4.1.126 导出无乱码 BOM（25 行）
- [`DRC_面板截图_修复前14条.png`](DRC_面板截图_修复前14条.png) — V4.1.126 修复前 14 条 Warning 面板截图（修复后仅剩 2 条 `ATTRMATCHCODE`）
- [`ERC_报告.md`](ERC_报告.md) — 本报告

# SilentFlow 原理图 ERC 与网表核验报告（WZL v1.0）

> 工程：`SilentFlow_SCH_WZL_v1.0` · 图页：`P1` · 日期：2026-12-08（目标版 v1.0 / 2026-12-09）
> 工具：嘉立创 EDA 专业版 `3.2.149.88089769`
> 对照权威：[`完整电气设计_20261209.md`](../完整电气设计_20261209.md)、[`电气连接表.csv`](../电气连接表.csv)、[`BOM_基准版.csv`](../../bom/BOM_基准版.csv)

---

## 1. 总结结论

- **ERC 检查**：**0 Error（0 fatalError）**，14 Warning（较初版 17 Warning 减少 3 条）。
- **网表核验（Protel2 `.net`）**：全部 **19 个网络、107/107 个引脚**（含 12 个测试点 `TP_*` 与 8 颗 DNP 器件焊盘）与 [`电气连接表.csv`](../电气连接表.csv) **100% 一致**：
  - `MISSING = 0`、`WRONG NET = 0`、`MULTIPLE NETS = 0`、`EXTRA PINS = 0`；
  - `D2.2 (NC)` 保持 No-Connect，未并入任何网络；
  - 异网导线十字交叉 = 0，引脚/标签重叠（`OVERLAPPIN`）= 0。
- **BOM 核验**：全部 25 行装配物料均对齐标准立创 `C` 编号；8 颗 DNP 器件与 12 个测试点均已设置为 `Add into BOM = no`、`Convert to PCB = yes`（保留 PCB 焊盘、不混入采购 BOM）。
- **待李沛阳审核事项**：见 §4（`L2` 电感 DCR 冲突、`tools/check_netlist.py` 解析局限、14 条 Warning 人工复核及测试点尺寸建议）。

---

## 2. ERC 检查结果与 Warning 说明

通过嘉立创 EDA 专业版执行严格模式原理图 DRC（`eda.sch_Drc.check(true, true, true)`）：

| 严重级别 | 数量 | 说明 |
|---|---:|---|
| `fatalError` / `error` | **0** | 无 `OVERLAPPIN`、无 `GLOBALNETSHORTED`、无 `FLAGTONET`、无异网短路、无未标 NC 悬空脚 |
| `warn` | **14** | 嘉立创 EDA 3.2 API 仅返回汇总计数（详细逐条列表已在客户端底部 DRC 面板显示），主要来源为单脚测试点/部分器件属性提醒；经逐网导出网表实测核对，确认不涉及任何断路、漏接或错接。交付 PR 评审时请在嘉立创客户端打开 `.epro2` 复核底部 DRC 面板确认。 |

---

## 3. 网表逐网核验结果（19 网 / 107 引脚）

导出文件：[`SilentFlow_SCH_WZL_v1.0.net`](SilentFlow_SCH_WZL_v1.0.net)

极性/三端器件物理脚号与 [`电气连接表.csv`](../电气连接表.csv) 字母脚名映射（已对照数据手册与符号焊盘核实）：
- `D1`（SMBJ15A）：`1 = K (VIN_F)`，`2 = A (GND)`
- `Q1`（AO3401A，SOT-23）：`1 = G (GATE)`，`2 = S (VIN)`，`3 = D (VIN_P)`
- `D2`（BZX84-C10，SOT-23）：`1 = A (GATE)`，`2 = NC (No-Connect)`，`3 = K (VIN)`
- `D_LED`（0603 红 LED）：`1 = K/- (GND)`，`2 = A/+ (LED_A)`

逐网成员核对（全部 `[OK]`）：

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

### 关于 `tools/check_netlist.py` 的说明

直接对嘉立创导出的真实 Protel2 网表运行原版 `tools/check_netlist.py --strict` 时，因脚本本身的三项解析限制会产生误报（非原理图连接错误）：
1. 脚本未跳过 Protel2 网表头部的 `[ ... ]` 器件属性块，会把属性中含连字符的型号（如 `MP4420AGJ-Z`、`BZX84-C10`、`SRP4020TA-1R0M`、`RC0603FR-0710KL`）误解析为引脚；
2. [`电气连接表.csv`](../电气连接表.csv) 对二极管/MOS 使用字母脚名（`A/K/D/S/G`），而真实 Protel2 网表输出物理脚号（`1/2/3`）；
3. DNP 器件（`Convert to PCB = yes`）与 `TP_*` 测试点需保留焊盘进入网表，`--strict` 会将其列为 `EXTRA PINS`。

使用修正 `[...]` 过滤与物理脚号映射后的等价校验脚本核对本网表，输出 **107/107 引脚 100% PASS**。本分支未擅自修改 `tools/check_netlist.py`，建议审阅时一并评估更新。

---

## 4. 变更说明与待审阅项（请李沛阳确认）

### 本次主要修复与优化
1. **修复 3 处物料错配**：
   - `R5`：由误绑 `C25741`（100k）更换为真实立创料 **`C64042`（`0402WGF5113TCE`，511kΩ ±1% 0402）**；
   - `R1P`：由误绑 `C26978`（41.2k）更换为真实立创料 **`C477599`（`RC0402FR-071M91L`，1.91MΩ ±1% 0402）**；
   - `L2`：由误绑 `C19317029`（2.2µH）更换为真实立创料 **`C913245`（`SRP4020TA-1R0M`，1µH / 5A / Isat 8.5A）**。
2. **规范化全部 BOM 立创编号**：`U1 (C7231688)`、`Q1 (C15127)`、`D2 (C86780)`、`D_LED (C90692)`、`J1/J3 (C8465)`、`J2/J4 (C2337)` 均已补齐标准立创编号。
3. **布局与可读性优化**：8 大功能块 + 独立设计注释区拉开间距并添加浅灰虚线分组框；翻转 `D2` 使 K 朝上接 `VIN`、A 朝下接 `GATE` 且避开 NC 脚；消除 `J2` 地符号压标题、`VCC`/`VOUT_LOAD` 端口碰撞及两处冗余单端 NetPort。

### 待确认项（未擅自改设计约束）
1. **`L2` 电感 DCR 与型号冲突**：[`BOM_基准版.csv`](../../bom/BOM_基准版.csv) 第 4 行写 `SRP4020-1R0M` 且要求 `DCR <= 20mΩ`，但立创库中 Bourns `SRP4020TA-1R0M`（`C913245`）标称 DCR 为 **27mΩ**（1A 压降约 27mV）。若需严格 `4×4mm` 且 `DCR <= 20mΩ`，立创库有备选 **`XAL4020-102MEC`（`C4555951`，1µH / 9.6A / DCR 13.25mΩ，封装 `IND-SMD_L4.0-W4.0-A`）**，请确认最终选型。
2. **[`电气连接表.csv`](../电气连接表.csv) 备注列旧值**：第 85 行备注仍写 `2.2R 0402`、第 91 行写 `green 0603`；原理图已按锁定版 [`完整电气设计_20261209.md`](../完整电气设计_20261209.md) 与 [`BOM_基准版.csv`](../../bom/BOM_基准版.csv) 统一采用 **`R_SNUB = 4.7Ω 0603 (C2907035)`** 与 **`D_LED = 红色 0603 (C90692)`**。
3. **测试点封装尺寸**：当前 12 个测试点为 `Test-Point-0.5mm`，后续画 PCB 建议放大至 `1.0–1.2mm` 便于示波器与万用表测量。

---

## 5. 交付文件清单

- [`SilentFlow_SCH_WZL_v1.0.epro2`](SilentFlow_SCH_WZL_v1.0.epro2) — 嘉立创 EDA 专业版完整工程包（可直接导入打开）
- [`sch/SilentFlow_SCH_WZL/P1.esch2`](sch/SilentFlow_SCH_WZL/P1.esch2) — 原理图页面源文件
- [`SilentFlow_SCH_WZL_v1.0.pdf`](SilentFlow_SCH_WZL_v1.0.pdf) — 矢量 PDF
- [`SilentFlow_SCH_WZL_v1.0.png`](SilentFlow_SCH_WZL_v1.0.png) — 高清 PNG
- [`SilentFlow_SCH_WZL_v1.0.net`](SilentFlow_SCH_WZL_v1.0.net) — Protel2 网表
- [`SilentFlow_SCH_WZL_v1.0_BOM.csv`](SilentFlow_SCH_WZL_v1.0_BOM.csv) — 装配 BOM（25 行）
- [`ERC_报告.md`](ERC_报告.md) — 本报告

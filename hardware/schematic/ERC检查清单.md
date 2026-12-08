# SilentFlow 原理图 ERC 检查清单

> 对应设计：`hardware/schematic/完整电气设计_20261209.md` · v0.1 · 2026-12-09
> 用法：在嘉立创 EDA 画完原理图后逐项勾；任何一项不过，不导出正式 PDF。

## 1. 电源与地

- [ ] U1.2 IN = `VIN`，U1.4 GND = `GND`，没有把 IN/GND 画反。
- [ ] `VIN_RAW` → F1 → `VIN_F` → D1/Q1 → `VIN` 的网络连续。
- [ ] Q1 的 D 接 `VIN_P`、S 接 `VIN`、G 接 `GATE`；没有把 D/S 画反。
- [ ] D2 的 K 接 `VIN`、A 接 `GATE`；没有把 Zener 方向画反。
- [ ] 所有 GND 符号同名同网络；没有 `GND1/GND2` 分裂。
- [ ] `VOUT_CORE` 与 `VOUT_LOAD` 没有短接；`R_L2_BYP` 为 DNP。
- [ ] `R_FB_A` 装、`R_FB_B` DNP；反馈只取一个点。

## 2. U1 引脚

- [ ] PG（1）有 100k 上拉到 `VCC`，没有上拉到 `VIN`。
- [ ] IN（2）接 `VIN`。
- [ ] SW（3）接 L1、C_BST、R_SNUB；SW 没有接 FB/EN。
- [ ] GND（4）接地。
- [ ] BST（5）经 R_BST 20Ω、C_BST 0.1µF 到 SW。
- [ ] EN（6）接 R5 511k 到 VIN、R6 100k 到 GND；没有直接接 12V。
- [ ] VCC（7）有 C_VCC 0.1µF 到 GND。
- [ ] FB（8）经 RT 52.3k 到 `FB_NODE`；没有直接接 `VOUT`。

## 3. 反馈与微调

- [ ] `R1_TOP` → R1 41.2k → `FB_NODE` → R2 7.68k → GND。
- [ ] `FB_NODE` → RT 52.3k → `FB`。
- [ ] R1P 1.91M 与 R1 并联（`R1_TOP` 到 `FB_NODE`）。
- [ ] R1P_TRIM/R2P_TRIM/C_FF 标 DNP，且封装/焊盘存在。
- [ ] R_FB_A（VOUT_CORE）与 R_FB_B（VOUT_LOAD）二选一，0Ω 标注清楚。

## 4. 输出 LC / snubber / LED

- [ ] `VOUT_CORE` → L2 1µH → `VOUT_LOAD`。
- [ ] C_OUT4 10µF、C_OUT5 0.1µF 在 `VOUT_LOAD` 到 GND。
- [ ] R_L2_BYP 0Ω DNP 跨接 L2；标注“拆 L2 时装”。
- [ ] R_SNUB 2.2Ω 与 C_SNUB 220pF 串联，从 SW 到 GND；回路短。
- [ ] R_LED 1k + D_LED 绿，从 `VOUT_LOAD` 到 GND；LED 方向正确。

## 5. 网络名与 DNP

- [ ] 网络名拼写一致：`VOUT_CORE`、`VOUT_LOAD`、`R1_TOP`、`FB_NODE`、`BST_C`、`SNUB`、`LED_A`、`GATE`。
- [ ] 所有 DNP 在原理图有文字标注：FB1、C_IN4、C_EN、R1P_TRIM、R2P_TRIM、C_FF、R_FB_B、R_L2_BYP。
- [ ] 所有 0Ω 有标注：R_FB1_BYP、R_FB_A、R_L2_BYP。
- [ ] 测试点/连接器/安装孔齐全，无单端网络。
- [ ] 输入/输出端子丝印 `VIN 12V`、`VOUT 5V/1A`、`+/-`。

## 6. 与 netlist 对网

- [ ] 用 `hardware/schematic/电气连接表.csv` 逐行核对每个 `refdes.pin → net`。
- [ ] 重点核对：Q1.D/S/G、D2.K/A、U1.1–8、R1/R2/RT/R1P、R_FB_A/B、L1/L2、C_IN/COUT。
- [ ] 导出网表后，与 CSV 做一次差异清单；所有差异必须有理由并回写设计文档。

## 7. 导出前

- [ ] ERC 0 error（warning 逐条解释）。
- [ ] 标题栏：SilentFlow、12V→5V/1A、MP4420A、v0.1、2026-12-09、李沛阳/王政淋。
- [ ] 导出 PDF + PNG；文件名含版本和日期。
- [ ] 保存嘉立创 EDA 工程源文件；不要只留 PDF/PNG。

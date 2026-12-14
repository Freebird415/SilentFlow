# v3 原理图电气核验 · 2026-12-14

嘉立创 EDA 专业版 4.1.126，工程 `silentflow_2`，图页 Schematic1 / P1。严格 ERC 返回空列表，**0 错误、0 警告**。关闭并重开原工程图页后复核通过，导出时再次检查结果一致。

## 网表

[连接表](电气连接表_v3.csv)依据[重画方案第 3 节](../../../handoff/现有元件重画方案_20261214.md)整理。第 1 列为位号，第 2 列为检查脚名或脚号，物理编号保留在 `pad_number` 列。RV1.1 到 R_BOTTOM.2 的局部网命名为 FB_TRIM。

在仓库根目录运行下列命令复核 [Protel2 网表](SilentFlow_SCH_WZL_v3.net)。

```sh
python tools/check_netlist.py --strict --csv hardware/schematic/incoming/电气连接表_v3.csv --netlist hardware/schematic/incoming/SilentFlow_SCH_WZL_v3.net
```

结果为 `RESULT: PASS`，18 网、74 个接线脚全部匹配。另核对 D2.2 为原生 NC，合计 75 脚。

| 位置 | 核对结果 |
|---|---|
| J2 / J4 | 1 脚分别接 VIN_RAW / VOUT_LOAD，2 脚均为 GND |
| Q1 | 3 脚 D 接 VIN_F，2 脚 S 接 VIN，1 脚 G 接 GATE |
| D1 / D2 / D_LED | 阴极依次接 VIN_F、VIN、GND |
| RV1 | 1 脚接 FB_TRIM，2、3 脚接 GND |
| U1 | 1 至 8 脚依次接 PG、VIN、SW、GND、BST、EN、VCC、FB |

## PCB 限制

PCB1 已重开复核，33 件的唯一 ID、焊盘和网络与 P1 一致。严格 DRC 仅报告未连接，18 网共 74 个焊盘。走线和铺铜尚待完成，无法据此判定底层地连续、环路稳定或可生产。

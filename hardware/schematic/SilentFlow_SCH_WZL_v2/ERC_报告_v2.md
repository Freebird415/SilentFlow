# SilentFlow v2 原理图 ERC 与网表核验报告

> 工程：`SilentFlow_SCH_WZL_v2`（[`SilentFlow_SCH_WZL_v2.eprj3`](SilentFlow_SCH_WZL_v2.eprj3)）
> 工具：嘉立创 EDA 专业版 **V4.1.126**（本地导出原生 `.eprj3` + `sch/Schematic1/P1.esch2` + PDF/PNG/Protel2 `.net`/BOM）
> 日期：2026-12-09
> 结论：**ERC 0 fatalError / 0 error / 2 非电气 warning**；`tools/check_netlist.py --strict`（含/不含测试点）均 **RESULT: PASS**。

---

## 1. v2 相对 v1.1 的原理图变更

| 变更项 | v1.1 | v2 | 理由与依据 |
|---|---|---|---|
| 输入/输出端子 | 含 `J1`/`J3`（5.08 mm）与 `J2`/`J4`（2.54 mm） | **仅保留 `J2`/`J4`（2.54 mm 2P）**，彻底删除 `J1`/`J3` | 满足 `v2_重做任务书.md` §1.1 硬约束，减小板面积 |
| `R_SNUB` | `4.7Ω`（E24，C2907035） | **`4.75Ω ±1% 0603 E96`**（`FRC0603F4R75TS` / `C5126125`） | 满足 1% E96 采购合规，保持相同 snubber 阻尼特性 |
| `R1P` | `1.91MΩ`（C477599，按 `VFB=0.800V` 计算） | **`5.11MΩ ±1% 0402 E96`**（`0402WGF5114TCE` / `C407678`） | `MP4420A.pdf` p.4 电气表及 p.16 式(1) 明确 `VFB` 典型值为 **`0.792V`**；v1.1 的 `1.91MΩ` 在 `0.792V` 下输出 `4.951V`（偏低 49 mV 越界）；改为 `5.11MΩ` 后 `VOUT_CORE=5.007V`（0A）、`VOUT_LOAD=4.989V`（1A，含 L2 DCR），空载/满载均落在 `4.975–5.025V` 正中 |
| 测试点标注 | `0.5mm pad` | 图面标明 `1.2mm pad (PCB)` | 对应 v2 PCB 采用 1.2 mm SMD 探针焊盘（全部位于 15×15 核心区外） |
| DNP 厂商字段 | 8 个 DNP 器件含中文编码乱码 | 全部清理为规范纯 ASCII | 防止导出 BOM/网表乱码 |
| 标题栏与设计注释 | v1.0/v1.1 标题 | 更新为 `SilentFlow / MP4420A / 12V->5V/1A / v2 / 2026-12-09` 及 L2 样品/DNP 口径说明 | 满足 `v2_重做任务书.md` §4 要求 |

---

## 2. 嘉立创 EDA 专业版 V4.1.126 ERC 实测结果

调用 `eda.sch_Drc.check(true, true, true)`（严格全项检查）实测统计：

| 级别 | 数量 | 说明 |
|---|---:|---|
| Fatal Error（致命错误） | **0** | 全部通过 |
| Error（错误） | **0** | 无悬空电源、无引脚冲突、无单端网络 |
| Warning（警告） | **2** | 均为非电气 `ATTRMATCHCODE`（属性文本与立创默认模板微调提示） |

### 逐条 Warning 明细

| 序号 | 级别 | 规则代码 | 涉及位号 | 原因与处理结论 |
|---:|---|---|---|---|
| 1 | Warning | `ATTRMATCHCODE` | `U1, J2, F1, D1, R_FB1_BYP, FB1, C_IN4, D2, R_GATE, C_IN1, C_IN2, C_IN3, R_BST, C_BST, R6, C_EN, R_PG, C_VCC, L1, C_OUT1, C_OUT2, C_OUT3, R_L2_BYP, C_OUT4, C_OUT5, J4, R_LED, D_LED, R_FB_A, R_FB_B`（30 个器件） | 为消除 BOM 乱码并提高原理图可读性，已将 `Manufacturer`（去除中文括号）、`Value`/`Comment` 规范为纯 ASCII，且 `L1` 封装重命名为 `IND-SMD_L4.9-W4.9_MPL-SE5040`（实测焊盘 4.9×4.9 mm 匹配 `MPL-SE5040-100`）；所有 `Supplier Part (Cxxxxx)` 与实际封装焊盘 100% 匹配，**非电气风险，允许豁免**。 |
| 2 | Warning | `ATTRMATCHCODE` | `R1, R1P_TRIM, C_FF, R2, R2P_TRIM, RT, R_SNUB, C_SNUB, R5, L2, R1P`（11 个器件） | 同上，系规范化 `Value`/`Manufacturer` 字段触发的属性文本比对提示；其中 `R_SNUB=C5126125`、`R1P=C407678`、`L2=C4555951` 均已逐项核对立创库及封装，**非电气风险，允许豁免**。 |

> 已确认 **0 条** `ONENETNAME`（重复网络名）、**0 条** `CHECKFLOATPIN`（悬空引脚，`D2.2` 已挂 No-Connect 标记）、**0 条** `OBJECTOUTSIDESHEET`。

---

## 3. 网表逐脚核验（`tools/check_netlist.py --strict`）

对照同步更新后的 [`../电气连接表.csv`](../电气连接表.csv)，在本地 Python 3.14 环境执行官方脚本实测结果：

1. **装配引脚严格校验**（`python tools/check_netlist.py --netlist hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.net --strict`）：
   - `pins : expected 75 / actual 103`（其余 28 脚为 12 个测试点 + 8 个 DNP 预留焊盘的 16 脚）
   - 0 MISSING、0 WRONG NET、0 MULTIPLE NETS、0 EXTRA PINS
   - 17 条关键网络全部 `[OK]`
   - **`RESULT: PASS`**
2. **含测试点严格校验**（增加 `--include-testpoints`）：
   - `pins : expected 87 / actual 103`（其余 16 脚为 8 个 DNP 预留焊盘）
   - 17 条关键网络全部 `[OK]`
   - **`RESULT: PASS`**

---

## 4. 导出文件清单

| 文件 | 说明 |
|---|---|
| [`SilentFlow_SCH_WZL_v2.eprj3`](SilentFlow_SCH_WZL_v2.eprj3) + [`sch/Schematic1/P1.esch2`](sch/Schematic1/P1.esch2) | 嘉立创 EDA 专业版 V4.1.126 原生工程 |
| [`SilentFlow_SCH_WZL_v2.pdf`](SilentFlow_SCH_WZL_v2.pdf) | 矢量原理图 PDF |
| [`SilentFlow_SCH_WZL_v2.png`](SilentFlow_SCH_WZL_v2.png) | 高清原理图 PNG（已人工目检确认无重叠、无乱码） |
| [`SilentFlow_SCH_WZL_v2.net`](SilentFlow_SCH_WZL_v2.net) | Protel2 格式网表（103 脚） |
| [`SilentFlow_SCH_WZL_v2_BOM.csv`](SilentFlow_SCH_WZL_v2_BOM.csv) | EDA 导出单板装配 BOM（24 行，纯 ASCII，0 乱码） |

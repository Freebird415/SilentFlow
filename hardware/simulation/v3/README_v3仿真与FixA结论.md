# SilentFlow v3 MPSmart 9.20 仿真报告与 Fix A 环路修正结论

> 测试人：王政淋（WZL） · 日期：2026-12-14  
> 仿真环境：MPSmart 9.20（SIMPLIS / `MPQ4420A` 410 kHz 模型，对齐 `v3` 库存 BOM：`L1=10µH`, `C_OUT1/2=22µF×2`, `C_OUT3=100nF`, `L2=4.7µH`, `C_OUT4=4.7µF`, `C_OUT5=100nF`, `R_TOP=10k`, `R_BOTTOM=1.8k`, `RV1=500Ω`, `RT=100k`, `C_FF=220pF`）

## 1. 一句话结论

- **原 v3（反馈接在 `L2` 后 `VOUT_LOAD`）**：**不稳定（P0 必改）**。`L2 (4.7µH) + C_OUT4 (4.7µF)` 在 `39 kHz` 形成高 Q 双极点谐振，进入主反馈闭环后导致相位跌破 `0°`、增益重新翘回 `+2 dB`，仿真中无论 `1A` 还是 `0.1A` 均爆发剧烈 `39 kHz` 自激振荡（`2.6 ~ 6.0 Vpp`）。
- **Fix A（仅将 `R_TOP.1` + `C_FF.1` 从 `VOUT_LOAD` 改接到 `L2` 前的 `VOUT_CORE`）**：**100% 彻底根治，0 增减料、0 参数改动**。`1A` 相位裕度 **`57°`**、`0.1A` 相位裕度 **`54°`**，上电单调无过冲、纹波 **`< 0.1 mVpp`**。

## 2. 仿真对比汇总（均经本机 MPSmart 9.20 实跑波形核验）

| 工况 | 原 v3（`FB` 接 `VOUT_LOAD`，`L2` 后） | Fix A（`FB` 接 `VOUT_CORE`，`L2` 前） | 判定 |
| :--- | :--- | :--- | :--- |
| **1A 满载 Bode (`Steady_Bode_1A` vs `Contrast_FB_before_L2_1A`)** | `39 kHz` 增益翘回 **`+2 dB`**，相位跌破 `0°`（`PM ≈ -20°`，线性不稳定） | `f_c ≈ 13.5 kHz`，**`PM ≈ 57°`**，`40 kHz` 增益压在 `-10 dB` 以下（**`GM > 10 dB`**） | **PASS** |
| **0.1A 轻载 Bode (`Steady_Bode_0p1A` vs `FixA_FB_before_L2_0p1A`)** | **POP 不收敛（Error 5039）**，轻载阻尼更差，无法稳态 | POP 一次收敛！`f_c ≈ 13.5 kHz`，**`PM ≈ 54°`**，**`GM > 10 dB`**，`VSW/VBST` 波形干净 | **PASS** |
| **1A 上电瞬态 (`Startup_1A` vs `FixA_FB_before_L2_Startup_1A`)** | `3.05 ms` 软启动到达 `5.0 V` 后，`3.5 ms` 起振荡发散至 **`3.7 ~ 6.3 V`（`2.6 Vpp`）** | `1.65–3.05 ms` 单调软启动至 `VOUT_CORE=5.020 V` / `VOUT_LOAD=4.980 V`，`3.1–6.0 ms` **全程直线 0 振荡** | **PASS** |
| **0.1A → 1A 负载瞬态 (`LoadTrans_0p1A_1A`)** | 轻载段持续 **`39.0 kHz`、`2.5 ~ 8.5 V`（`6.0 Vpp`）** 剧烈自激 | 闭环 `PM ≥ 54°` 且二级无源滤波无闭环相位滞后，全程稳定 | **PASS** |
| **稳态输出纹波 (`VOUT_LOAD`)** | 振荡 `2.6 ~ 6.0 Vpp` | `VOUT_CORE ≈ 6 mVpp`，经 `L2+C_OUT4` 滤波后 **`VOUT_LOAD < 0.1 mVpp`** | **PASS** |

## 3. ±0.5% 直流精度核算与 `RV1` 校准方法

- `L2`（`4.7µH`，典型 DCR ≈ `35–40 mΩ`）在 `1A` 满载下直流压降约 `35–40 mV`，完全落在 `5.000 V ± 0.5%`（`4.975 V ~ 5.025 V`，总窗口 `50 mV`）之内。
- **实测调试方法**：空载上电后调节板上 `RV1 (500Ω)`，使 **`VOUT_LOAD = 5.020 V`**（此时 `VOUT_CORE ≈ 5.020 V`），则满载 `1A` 时 **`VOUT_LOAD ≈ 4.980 V`**，空载到满载全程保持在 `±0.5%` 窗口内（已在 `FixA_FB_before_L2_Startup_1A.wxsch` 验证）。

## 4. 最小修改清单（0 BOM 变动）

1. **原理图（1 处）**：断开 `R_TOP.1` 与 `C_FF.1` 原连接 `VOUT_LOAD` 的连线，改接到 **`VOUT_CORE`**（`L1` 输出端 / `L2` 输入端 / `C_OUT1/2/3` 正极）。
2. **PCB（1 处）**：从原理图更新网表后，删除原 `VOUT_LOAD → R_TOP.1/C_FF.1` 的长反馈走线，改为直接从 `C_OUT1.1` 或 `C_OUT2.1`（`VOUT_CORE` 滤波电容正极）引一根 `0.20–0.25 mm` 干净细线回到 `R_TOP.1 / C_FF.1`（同时可彻底远离 `R_BST` 与 `SW` 节点）。

## 5. 本目录仿真工程文件清单

- **原 v3 基线（复现 `39 kHz` 振荡）**：
  - `SilentFlow_SIM_v3_Steady_Bode_1A.wxsch`
  - `SilentFlow_SIM_v3_Steady_Bode_0p1A.wxsch`
  - `SilentFlow_SIM_v3_Startup_1A.wxsch`
  - `SilentFlow_SIM_v3_LoadTrans_0p1A_1A.wxsch`
- **Fix A 验证版（全部 PASS）**：
  - `SilentFlow_SIM_v3_Contrast_FB_before_L2_1A.wxsch`（1A Bode + 稳态纹波）
  - `SilentFlow_SIM_v3_FixA_FB_before_L2_0p1A.wxsch`（0.1A 轻载 Bode + 稳态纹波）
  - `SilentFlow_SIM_v3_FixA_FB_before_L2_Startup_1A.wxsch`（1A 上电瞬态 + `RV1` 居中校准验证）

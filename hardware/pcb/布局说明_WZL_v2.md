# SilentFlow v2 布局与电气核算设计说明

> 作者：王政淋 · 日期：2026-12-09
> 适用工程：[`SilentFlow_SCH_WZL_v2`](../schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3)｜坐标：[`布局坐标_WZL_v2.csv`](布局坐标_WZL_v2.csv)｜布板指导：[`布板指导_WZL_v2.md`](布板指导_WZL_v2.md)｜逐网连线：[`连线与走线说明_WZL_v2.md`](连线与走线说明_WZL_v2.md)
> 严谨约定：严格区分 **官方要求 / 手册事实 / 独立计算 / 仿真待证 / 实测待证**；所有参数均已核对原 PDF。

---

## 1. 手册与资料核对表（核心决策溯源）

| 决策项 | 依据（手册 / 页码 / 公式） | 核算/落地结果 | 风险与缓释措施 |
|---|---|---|---|
| **主芯片与封装** | `MP4420A.pdf` p.2（引脚图）、p.3（绝大/推荐条件）、p.20（TSOT23-8 封装图） | `MP4420AGJ-Z`，TSOT23-8，**实核 p.20 无底部裸露散热焊盘（EP）**；输入 4–36 V、输出 2 A、内部 410 kHz 同步整流 | 绝不虚构底部 EP 焊盘；通过 `Pin 4 (GND)` 外扩铜 + 9 个热过孔 + 4 层地平面散热 |
| **反馈基准 $V_{FB}$ 与分压中心值** | `MP4420A.pdf` **p.4 电气特性表**（$T_J=25^\circ\text{C}$：`780/792/804 mV`；全温：`776–808 mV`）+ **p.16 式(1)** $R_2=R_1/(V_{OUT}/0.792-1)$ + Table 1 | 沿用 `R1=41.2k`、`R2=7.68k`、`RT=52.3k`（E96 替代 51k E24），**将 `R1P` 从 v1.1 的 `1.91M` 修正为 `5.11M`（`C407678`，1% 0402 E96）** | 单芯片 $V_{FB}$ 离散高达 ±1.515%，任何固定电阻都无法保证全样本免调达 ±0.5%，必须保留 `R1P_TRIM`/`R2P_TRIM` 并逐板实测校准 |
| **EN/SYNC 分压与耐压保护** | `MP4420A.pdf` p.3（其他引脚绝对最大 **6 V**）、p.4（$V_{EN\_RISING}=1.4\text{ V}$ typ、$V_{EN\_FALLING}=1.25\text{ V}$ typ、$I_{EN}=4\mu\text{A}@2\text{V}$）、p.16 Fig.5 & 限制注入电流 `<150µA` | `R5=511k (C64042)` / `R6=100k (C25741)`，结合内部 `500kΩ` 下拉：$V_{IN,RISE}\approx 10.0\text{ V}$、$V_{IN,FALL}\approx 8.9\text{ V}$，12 V 时 $V_{EN}\approx 1.96\text{ V}$、$I_{EN,div}\approx 20\mu\text{A} \ll 150\mu\text{A}$ | 绝不可将 `EN` 直连 12 V；若 `VIN` 上电过慢导致振荡，已预留 `C_EN (DNP)` 焊盘 |
| **PG 开漏上拉电源** | `MP4420A.pdf` p.3（PG 绝大 6 V）、p.4（PG 上升 90% / 下降 84% $V_{FB}$，下沉 4 mA） | `R_PG = 100k` 上拉至内部 **`VCC`（4.9 V typ）** | 严禁上拉到 12 V |
| **主电感 `L1` 取值** | `MP4420A.pdf` p.16 式(2)(3) 及推荐范围 `1–10 µH` + `MPL-SE5040-100` 规格（10 µH / $I_{sat}=3.6\text{ A}$ / $\text{DCR}=56\text{ m}\Omega$） | 选用推荐上限 `10 µH`（MPS 申请表 3×）；$\Delta I_L = 0.711\text{ A}$，$I_{peak}=1.356\text{ A} \ll 3.6\text{ A}$ | 1A 下纹波率 71%（受 10 µH 芯片建议上限约束），由输出主电容 + 后置 LC 压低输出纹波；芯片为强制 CCM 模式，轻载不跳频 |
| **输入/输出电容** | `MP4420A.pdf` p.16–17（输入 `22µF + 0.1µF 0603`，输出 `22µF×2`）+ `CL32B226KAJNNNE`（22µF 25V X5R 1210） | 输入 `22µF×2 + 0.1µF`，输出核心 `22µF×2 + 0.1µF`，后置 `10µF 0805 + 0.1µF` | 12V 偏压下 X5R 1210 存在约 40–55% DC bias 降容，故用 2 颗并联保有效容值 `~20–26 µF` |
| **BST 与 VCC** | `MP4420A.pdf` p.17（$C_{BST}=0.1\mu\text{F}$、串联 $R_{BST}=20\Omega$ 抑 SW 尖峰；$D>65\%$ 才需外部自举二极管；$C_{VCC}=0.1\mu\text{F}$） | `R_BST=20Ω (C2909334)` + `C_BST=0.1µF`；`C_VCC=0.1µF`；本项目 $D=5/12\approx 41.7\%$，无需外部 BST 二极管 | `R_BST` 与 `C_BST` 必须紧贴 `U1.5/U1.3`，环路 `<3.5 mm` |
| **EVB 与仿真模型边界** | `EV4420A-J-00A` p.1/3/8（默认 3.3V/2A、63.5×63.5 mm 4 层、BOM 写 `MPQ4420AGJ`）+ `AN214` p.11（库截图标示 `MPQ4420A`） | 借鉴 EVB 的 4 层完整地与布局顺序，但参数按 5V/1A 重算；明确记录 `MPQ4420A` 与 `MP4420A` 仿真模型核对项 | 正式报告中的仿真波特图须先在 MPSmart 核验模型一致性再出图 |
| **赛题与采购硬约束** | `赛题原文.md`、`采购规则_20261208.md`、`v2_重做任务书.md` §1 | 15×15 核心实测 `14.30×14.40 mm`；仅留 `J2/J4` 2.54 mm；全电阻 1% E96（`R_SNUB=4.75Ω C5126125`）；`U1/L1` 走 MPS 表；`L2` 走自购/样品 + 0Ω 兜底 | 若 `L2` 样品未及时到位，直接焊 `R_L2_BYP=0Ω` 无缝运行 |

---

## 2. 独立关键工程计算

### 2.1 反馈分压、误差预算与校准方向修正（纠正 v1.1 两处重大偏差）

T 型网络直流传递函数（忽略 $I_{FB}\approx 10\text{ nA}$ 在 $R_T=52.3\text{ k}\Omega$ 上产生的 $0.5\text{ mV}$ 微小压降）：

$$V_{OUT,CORE} = V_{FB} \times \left(1 + \frac{R_{1,\text{eff}}}{R_{2,\text{eff}}}\right), \quad R_{1,\text{eff}} = R_1 \parallel R_{1P} \parallel R_{1P\_TRIM}, \quad R_{2,\text{eff}} = R_2 \parallel R_{2P\_TRIM}$$

**v1.1 偏差核查与 v2 修正**：
1. **基准中心值偏差**：`MP4420A.pdf` p.4 标明 $V_{FB}$ 典型值为 **`0.792 V`**（非 `0.800 V`）。
   - 不装 `R1P`（`R1=41.2k, R2=7.68k`）：$V_{OUT,CORE} = 0.792 \times (1 + 41.2/7.68) = \mathbf{5.0408\text{ V}}$（`+0.815%`，超上限 `5.025 V`）。
   - v1.1 的 `R1P = 1.91 MΩ`（按 `0.800 V` 算）：$R_{1,\text{eff}}=40.330\text{ k}\Omega$，在真实典型值 `0.792 V` 下仅输出 **$4.9510\text{ V}$**（1A 经 L2 后跌至 `4.933 V`，偏低 `67 mV`，**直接出界**）。
   - **v2 选定 `R1P = 5.11 MΩ`（`0402WGF5114TCE` / `C407678`，1% 0402 E96）**：
     $$R_{1,\text{eff}} = \frac{41.2 \times 5110}{41.2 + 5110} = 40.8705\text{ k}\Omega$$
     $$V_{OUT,CORE}(0\text{ A}) = 0.792 \times \left(1 + \frac{40.8705}{7.68}\right) = \mathbf{5.0068\text{ V}} \quad (+0.136\%)$$
   - 计入 `L2`（$13.25\text{ m}\Omega$）+ 输出路径走线铜阻（~`5 mΩ`，总约 `18.3 mΩ`）压降：
     - `0 A`：$V_{OUT,LOAD} = \mathbf{5.007\text{ V}}$（`+7 mV`）
     - `0.1 A`：$V_{OUT,LOAD} = \mathbf{5.005\text{ V}}$（`+5 mV`）
     - `0.5 A`：$V_{OUT,LOAD} = \mathbf{4.998\text{ V}}$（`-2 mV`）
     - `1.0 A`：$V_{OUT,LOAD} = \mathbf{4.989\text{ V}}$（`-11 mV`）
     - 即使 `L2` 旁路（`R_L2_BYP=0Ω`）：`0 A → 1 A` 为 **`5.007 V → 5.002 V`**，依然居中！
2. **±0.5%（±25 mV）误差预算**：
   - 芯片 $V_{FB}$ 批次离散（25 °C）：`780–804 mV` → **±1.515%（±76 mV）**；
   - 1% 电阻最坏失配（未筛选）：$R_1/R_2$ 比例误差最高约 **±1.7%（±85 mV）**；通过万用表从 16 颗 `R1`/`R2` 中配对筛选，可将电阻比例误差压到 **< ±0.15%（±7.5 mV）**；
   - `L2` + 走线满载压降：**-18 mV**（0A→1A 单向偏移，已通过 `5.007 V` 中心偏置折半为 `+7 / -11 mV`）；
   - **结论**：因芯片 $V_{FB}$ 离散远大于 ±0.5%，**必须每块板实测后做一次固定电阻微调**。
3. **纠正 v1.1 的微调方向错误**（v1.1 `完整电气设计_20261209.md` §3.1 写反了方向！）：
   - 若实测 $V_{OUT}$ **偏高**（如 `5.045 V`）：在 **`R1P_TRIM`** 焊盘并联 1% 电阻 → 减小 $R_{1,\text{eff}}$ → **$V_{OUT}$ 降低**；
   - 若实测 $V_{OUT}$ **偏低**（如 `4.955 V`）：在 **`R2P_TRIM`** 焊盘并联 1% 电阻 → 减小 $R_{2,\text{eff}}$ → **$V_{OUT}$ 升高**；
   - 校准目标：在 $0.5\text{ A}$ 下调至 `5.000 V`（对应 $0\text{ A}\approx 5.009\text{ V}$、$1\text{ A}\approx 4.991\text{ V}$，4 个负载点均留 `>14 mV` 安全余量）。

### 2.2 主电感 `L1` 与电流纹波核算（p.16 式 2/3）

给定 $V_{IN}=12\text{ V}$、$V_{OUT}=5\text{ V}$、$f_{SW}=410\text{ kHz}$、$L_1=10\mu\text{H}$：

$$\Delta I_L = \frac{V_{OUT}\cdot(V_{IN}-V_{OUT})}{V_{IN}\cdot L_1 \cdot f_{SW}} = \frac{5 \times 7}{12 \times 10\times 10^{-6} \times 410\times 10^3} = \mathbf{0.711\text{ A}}$$

- 1A 满载峰值电流：$I_{L,\text{peak}} = 1.0 + 0.711/2 = \mathbf{1.356\text{ A}}$（远低于 `MPL-SE5040-100` 饱和电流 `3.6 A` 及芯片最小限流 `3.4 A`，安全系数 **2.65×**）；
- 有效值电流：$I_{L,\text{RMS}} = \sqrt{1.0^2 + \frac{0.711^2}{12}} = \mathbf{1.021\text{ A}}$；
- 电感直流铜损：$P_{L1,\text{DC}} = 1.021^2 \times 0.056 = \mathbf{58.4\text{ mW}}$。

### 2.3 输入电容与输出电容核算（p.16–17）

1. **输入电容 RMS 电流与纹波**：
   $$I_{CIN,\text{RMS}} = I_{OUT}\sqrt{\frac{V_{OUT}}{V_{IN}}\left(1 - \frac{V_{OUT}}{V_{IN}}\right)} = 1.0\sqrt{0.417\times 0.583} = \mathbf{0.493\text{ A}}$$
   - 选 2 颗 `22µF 25V X5R 1210`（12V 直流偏置下按保守降容 50% 计，有效总容值 $C_{IN,\text{eff}}\approx 22\mu\text{F}$）+ 1 颗 `0.1µF 50V X7R 0603` 高频旁路：
   $$\Delta V_{IN} \approx \frac{I_{OUT}}{f_{SW}\cdot C_{IN,\text{eff}}}\cdot D(1-D) = \frac{1.0}{410\text{k}\times 22\mu}\times 0.243 \approx \mathbf{27\text{ mV}_{pp}}$$
2. **输出核心电容纹波（`L2` 前）与后置 LC 衰减**：
   - 2 颗 `22µF 25V X5R 1210` 在 5V 偏压下保守按 75% 容值计，$C_{OUT,\text{eff}}\approx 33\mu\text{F}$，并联 $\text{ESR}\approx 2\text{ m}\Omega$：
   $$\Delta V_{OUT,CORE} \approx \frac{\Delta I_L}{8 f_{SW} C_{OUT,\text{eff}}} + \Delta I_L\cdot \text{ESR} = \frac{0.711}{8\times 410\text{k}\times 33\mu} + 0.711\times 0.002 \approx 6.6 + 1.4 = \mathbf{8.0\text{ mV}_{pp}}$$
   - 经后置 LC（$L_2=1\mu\text{H}$、$C_{OUT4,\text{eff}}\approx 7.5\mu\text{F}$）：谐振频率 $f_c = \frac{1}{2\pi\sqrt{1\mu\times 7.5\mu}} \approx \mathbf{58.1\text{ kHz}}$，在 $410\text{ kHz}$ 基频处衰减比 $(410/58.1)^2 \approx 50\times$（~`34 dB`），理论输出基波纹波可压至 **`<1 mVpp`**（实际以示波器 20 MHz 带宽短地弹簧实测为准，预计 `<5–10 mVpp`）。

### 2.4 SW RC Snubber 核算

- 选定 `R_SNUB = 4.75Ω 1% 0603 E96 (C5126125)` + `C_SNUB = 220pF 50V C0G 0603 (C106210)`；
- RC 时间常数 $\tau = 4.75\times 220\text{ pF} = 1.05\text{ ns}$，针对 50–150 MHz 寄生开关振铃提供有效阻尼；
- 稳态损耗估算（每周期充放电 2 次）：
  $$P_{\text{snub}} \approx C_{SNUB}\cdot V_{IN}^2\cdot f_{SW} = 220\text{ pF}\times 12^2\times 410\text{ kHz} = \mathbf{13.0\text{ mW}}$$
  仅占 `0603` 100 mW 额定功率的 `13%`，热余量充足。

### 2.5 EN/SYNC UVLO 与 BST 核算（p.16–17）

- **EN/SYNC**：内部下拉 $R_{EN,int}=500\text{ k}\Omega$（p.16 Fig.5）与外部 $R_6=100\text{ k}\Omega$ 并联得 $R_{6,\text{eff}}=83.33\text{ k}\Omega$，配 $R_5=511\text{ k}\Omega$：
  - $V_{IN,\text{RISING}} = \left(1 + \frac{511}{83.33}\right)\times 1.4\text{ V} = \mathbf{9.98\text{ V}}$
  - $V_{IN,\text{FALLING}} = \left(1 + \frac{511}{83.33}\right)\times 1.25\text{ V} = \mathbf{8.92\text{ V}}$（迟滞 `1.06 V`）
  - 12 V 稳态 $V_{EN} = 12 \times \frac{83.33}{511+83.33} = \mathbf{1.68\text{ V}}$（若忽略 500k 为 `1.96 V`），均远低于 `6 V` 绝对最大耐压；经 $R_5$ 电流 $(12-1.68)/511\text{k} = \mathbf{20.2\ \mu\text{A}} \ll 150\ \mu\text{A}$ 上限。
- **BST**：$C_{BST}=0.1\mu\text{F}/50\text{V}$、$R_{BST}=20\Omega$（与手册 p.17 推荐完全一致）；$V_{BST,\max}\approx V_{IN}+V_{CC}\approx 16.9\text{ V} \ll 50\text{ V}$ 额定耐压。

### 2.6 保护链、整机效率与热预算（12V → 5V / 1A = 5.0 W）

| 损耗项 | 计算依据 | 1A 估算损耗 |
|---|---|---:|
| `F1` (`1206L150/30NR`) | 输入平均电流 $I_{IN}\approx 0.46\text{ A}$，典型内阻 ~`0.15 Ω` | ~`32 mW` |
| `Q1` (`AO3401A` 防反接) | $V_{GS}\approx -10\text{ V}$（`D2` 钳位），$R_{DS(on)}\le 50\text{ m}\Omega$，$0.46^2\times 0.05$ | ~`11 mW` |
| `U1` 导通损耗 | $R_{ON,HS}=90\text{ m}\Omega$ ($D=0.417$) + $R_{ON,LS}=55\text{ m}\Omega$ ($1-D=0.583$)，$I_{RMS}=1.021\text{ A}$：$1.021^2\times(0.0375+0.0321)$ | ~`73 mW` |
| `U1` 开关 + 栅驱 + 静态 | 410 kHz 12V→5V/1A 估算（对照手册 p.1 效率曲线 12V→5V/1A 约 92–93%） | ~`180–230 mW` |
| `L1` 总损耗 | 直流铜损 `58 mW` + 磁芯/交流损耗 ~`35 mW` | ~`93 mW` |
| `R_SNUB` + `L2` + `LED` + 反馈/分压 | `13 mW` + `13 mW` + `15 mW` + `1 mW` | ~`42 mW` |
| **整机总损耗 / 估算效率** | **合计 ~`0.43–0.48 W`（含输入保护 + 后置 LC + LED）** | **整机效率 ~`91.2–92.1%`** |

- **`U1` 结温估算**：$P_{U1}\approx 0.28\text{ W}$，4 层板 $R_{\theta JA}\approx 100^\circ\text{C/W}$ → 温升 **$\Delta T_J \approx +28^\circ\text{C}$**（$25^\circ\text{C}$ 环境下 $T_J\approx 53^\circ\text{C}$，距 $125^\circ\text{C}$ 推荐上限有 `>70 °C` 余量）。

---

## 3. 风险、假设与未决项清单

| 类别 | 项目 | 当前状态与处理方式 |
|---|---|---|
| **已量化风险** | $V_{FB}$ 离散导致单板出厂偏差超 ±0.5% | 已修正 `R1P=5.11M` 居中 `0.792V`，且保留 `R1P_TRIM`/`R2P_TRIM` 焊盘，**待实物上电后用六位半/高精度表实测校准** |
| **供应链风险** | `L2`（Coilcraft `XAL4020-102MEC`）不可进普通采购表 | 已分流至自购/原厂样品通道，并做好 `R_L2_BYP=0Ω` 零改板兜底 |
| **仿真待证** | MPSmart 波特图与负载瞬态（`RT=52.3k` + 后置 LC 启动） | 待核对 MPSmart 中 `MP4420A` / `MPQ4420A` 模型并补跑环路/启动仿真写入最终报告 |
| **实测待证** | 0A/1A 启动波形、1A/15min 芯片与电感温升、20MHz 输出纹波 | 按首次上电 0.2A 限流规程实测取证 |

---

## 4. v2 相对 v1.1 的核心设计变更汇总

1. **修正 `R1P`（`1.91M` → `5.11M / C407678`）并纠正校准方向**：修复 v1.1 误用 `VFB=0.800V` 导致 `0.792V` 下偏低 49 mV 的问题，并纠正 v1.1 `R1P_TRIM`/`R2P_TRIM` 升降压方向写反的错误。
2. **合规化 `R_SNUB` 与 `L2` 通道**：`R_SNUB` 锁定 `4.75Ω 1% 0603 E96 (C5126125)`；`L2` 从普通采购剥离为自购/样品 + 0Ω 兜底。
3. **升级为 4 层板（`30.0 × 24.0 mm`）并彻底重摆坐标**：解决 v1.1 2 层草图坐标中存在的 `C_IN1/2`、`Q1/D2`、`C_IN3/R1P`、`F1/R_GATE` 碰撞与缺漏 8 颗 DNP 的问题，经脚本证明全板 58 项 **0 碰撞**且核心区外包络 **`14.30 × 14.40 mm ≤ 15.00 × 15.00 mm`**。
4. **反馈网络移至 `U1` 右上角紧贴 `U1.8 (FB)`**，彻底隔离下方 `SW/L1`；12 颗测试点全部放大至 `1.2 mm` 并移出 15×15 核心区。
5. **删除 `J1/J3` 5.08 端子**，仅保留对称左右边缘的 `J2/J4` 2.54 mm 排针。

# v3 两层板打板前复核任务卡（最多 2 轮）

> 发起：李沛阳 · 日期：2026-12-14
> 复核对象：`hardware/pcb/exchange/SilentFlow_v3_2L_20261214.epro2`
> 来源：桌面 `SilentFlow_v3_2L.epro2`（247066 bytes）
> 目标：**两轮内打板**；先由 WZL 检查“致命问题 + 建议问题”，李沛阳改，再复核。

## 0. 边界

- 只评审，不重画；
- 只给 P0 最小修法和建议项；
- 不修改原 epro2，不直接覆盖 main；
- 有 P0 才打回；无 P0 直接打板；
- 最多 2 轮：v3_2L 第 1 轮 → 修 v2 → 第 2 轮 → 打板。

## 1. 已知信息（李沛阳侧解析，待 WZL 确认）

```text
2 层：Top + Bottom，无内层
Top/Bottom 各 1 个 GND 铺铜
器件 33 件，板框 22×18mm，15×15 核心
0402 只有 R_BST / R_SNUB 两个 20Ω
无 0Ω、无测试点、无 DNP
防反接、LED、两级 LC、500Ω 电位器保留
```

过孔分布：

```text
GND 23
VOUT_CORE 18
VOUT_LOAD 4
VIN 2
VIN_F 2
EN 1
SW/FB/BST 未见过孔
```

已知风险（请复核，不是结论）：

```text
1. DRC 1oz 规则里线-线仍是 4.0157mil（0.102mm），不是 0.18mm
2. 还有 1 个 PROHIBIT COPPER 在层 12（多层）
3. SW 主干 0.3mm（出口 0.22mm）
4. VIN 只有 2 个过孔、VIN_F 2 个
5. VOUT_LOAD 有 0.4mm 段
6. FB 从 VOUT_LOAD 长线回来，第二级 LC 在环路内
```

## 2. 必须查的 P0

### 2.1 电气/制造

- [ ] VIN/VOUT/GND 无短路、无错网；
- [ ] 19 网连通，无未连接；
- [ ] 2 层：无内层铜；Top/Bottom GND 连续；
- [ ] DRC 1oz 间距改到 **0.18mm** 后重跑，0 error；
- [ ] 全板 `<0.127mm` 异网间距 = 0；
- [ ] 无 via-in-pad（细脚/0402 不允许）；
- [ ] `PROHIBIT` 多层区域是否切到 U1/FB/C_IN/C_OUT 的 Bottom GND；如切到，改顶层或删除；
- [ ] VIN/VOUT 功率过孔是否够（2–4 个/处）；
- [ ] L1/L2 下方 Top 禁铺；Bottom GND 是否保留；
- [ ] 15×15 核心（除 J2/J4 外）；
- [ ] 无 0Ω/测试点/DNP；0402 只有两个 20Ω；
- [ ] 防反接、LED、RV1、两级 LC 存在。

### 2.2 关键信号

- [ ] SW 是否只在 Top，且未从 FB/L1/L2 旁绕；
- [ ] FB/FB_NODE/R_TOP 是否短、不过孔、不铺铜；
- [ ] FB 长 sense 是否远离 SW/L1/L2，采样点在 L2.2/C_OUT4；
- [ ] RV1 的 FB_TRIM 过孔是否在 R_BOTTOM 附近，不在 U1.FB 旁；
- [ ] BST 环路短；
- [ ] VCC/EN/PG 正常。

## 3. 建议项（不阻塞，但值得改）

- [ ] SW 出 U1 后加到 0.5–1.0mm；
- [ ] VIN/VIN_F 过孔补到 3–4 个；
- [ ] GND 过孔重点补：U1.4、C_IN1/2、C_OUT1/2、L1/L2、J1/J2/J4；
- [ ] VOUT_LOAD 主路径 0.4mm 段适当加粗；
- [ ] 板边/空闲区 GND 缝合孔；
- [ ] 丝印/装配/极性确认。

## 4. 交付

报告填：

```text
handoff/PCB布线评审_WZL_v3_2L_20261214.md
```

结论：

```text
PASS / PASS WITH NOTES / FAIL (P0)
```

- 无 P0：写 **NO FATAL CHANGE**，不改 epro2，直接打板；
- 有 P0：列 `位置 / 现象 / 证据 / 最小修法`；李沛阳改 v2，第 2 轮复核；
- **两轮内解决，不再无限优化。**

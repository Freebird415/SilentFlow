# simulation —— 仿真

> 放 MPSmart 工程、模型版本、仿真波形/截图、仿真报告。
> 当前状态：**已完成 SilentFlow v2 的 MPSmart 9.20（`MPQ4420A`）核心仿真**，详见 [`SilentFlow_SIM_WZL_v2.md`](SilentFlow_SIM_WZL_v2.md) 与 [`waveforms/`](waveforms/)。
>
> 最后更新：2026-12-09 · v2.0

## 放什么

| 文件 | 说明 |
|---|---|
| `SilentFlow_SIM_vX.Y.<mpsmart>` | MPSmart 工程（按实际扩展名） |
| `SilentFlow_SIM_vX.Y.md` | 仿真报告：模型/版本/条件/结果/结论 |
| `waveforms/` | 启动、SW、纹波、负载瞬态截图/CSV |
| `loss/` | 损耗分解/效率估算（如可导出） |

## 仿真矩阵（最低）

| ID | 仿真 | 条件 | 输出 |
|---|---|---|---|
| S01 | 启动 0A | 12V → 5V，0A | VIN/VOUT/SW/IIN 波形；启动时间/过冲 |
| S02 | 启动 1A | 12V → 5V，1A | 同上；有无掉压/重启 |
| S03 | 稳态 SW | 0 / 0.1 / 0.5 / 1A | SW 波形、频率、占空比、振铃 |
| S04 | 输出纹波 | 0 / 0.1 / 0.5 / 1A | VOUT 纹波 mVpp |
| S05 | 负载瞬态 | 0.1↔1A | 过冲/下冲/恢复时间 |
| S06 | 效率/损耗 | 0.1 / 0.5 / 1A | η + 损耗分解 |
| S07 | 环路/AC（如可用） | 额定工况 | 相位裕度/穿越频率 |

## 必须记录

- MPSmart 版本；MP4420A 模型版本。
- 仿真条件：VIN、负载、温度、元件模型（理想/实际）、开关频率。
- 与 datasheet/计算的对照；差异解释。
- 截图/数据文件名与报告一致。

## 命名

```text
SilentFlow_SIM_v0.1.<ext>
SilentFlow_SIM_v0.1.md
waveforms/S01_startup_0A.png
waveforms/S04_ripple_1A.png
```

## 不放什么

- 安装包/许可证/模型库大文件 → 本机/外部存储。
- 原始工程缓存 → `.gitignore`。
- 把仿真写成实测 → 结论必须标“仿真”。

## 相关文档

- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 工具链：[`../../docs/工具链与环境.md`](../../docs/工具链与环境.md)
- 测试取证：[`../../docs/测试与取证.md`](../../docs/测试与取证.md)
- MPS 官方链接：[`../../参考资料/README.md`](../../参考资料/README.md)

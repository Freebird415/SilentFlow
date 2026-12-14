# schematic —— 原理图

> 放 EDA 原理图源文件、导出的 PDF、网表与 ERC 报告。
> 当前状态：**v2 已 PASS 并归档；v3 基于现有元件重画，交付入口 `incoming/`**。
>
> 最后更新：2026-12-14 · v1.3

## v3 接收

- 任务书：[`../../handoff/v3_重画交接.md`](../../handoff/v3_重画交接.md)
- 交付入口：[`incoming/README.md`](incoming/README.md)
- 旧 v2 PDF 归档：[`archive/SCH_Schematic1_2026-12-13.pdf`](archive/SCH_Schematic1_2026-12-13.pdf)（4 层旧版，只读参考，不要照抄）
- 旧 v0.1 失败稿：[`SilentFlow_SCH_20261209/`](SilentFlow_SCH_20261209/)（只读）
- 验收：`python tools/check_netlist.py --netlist <net> --strict` 必须输出 `RESULT: PASS`。

## 当前文件

| 文件 | 说明 |
|---|---|
| [`完整电气设计_20261209.md`](完整电气设计_20261209.md) | **电气连接唯一出处**：逐引脚、全部器件、计算、BOM、风险 |
| [`电气连接表.csv`](电气连接表.csv) | 机器可读 netlist：`refdes.pin → net` |
| [`ERC检查清单.md`](ERC检查清单.md) | 画完原理图后逐项检查 |
| [`原理图说明.md`](原理图说明.md) | EDA 工程/导出说明；**当前为 DRAFT，未过 ERC** |
| [`ERC报告_20261209.md`](ERC报告_20261209.md) | 47 条 DRC/ERC 结果与网表异常 |
| [`SilentFlow_SCH_20261209/`](SilentFlow_SCH_20261209/) | 嘉立创 EDA V4.1.126 工程源（`.eprj3`） |
| [`SilentFlow_SCH_v0.1.pdf`](SilentFlow_SCH_v0.1.pdf) | 原理图 PDF（初稿） |
| [`SilentFlow_SCH_v0.1.png`](SilentFlow_SCH_v0.1.png) | 原理图 PNG（初稿） |
| [`基准设计.md`](基准设计.md) | 早期草稿；冲突以完整电气设计为准 |

## 放什么

| 文件 | 说明 |
|---|---|
| `SilentFlow_SCH_vX.Y.<eda>` | EDA 原理图源文件（嘉立创 EDA / KiCad 等） |
| `SilentFlow_SCH_vX.Y.pdf` | 导出的原理图 PDF（评审/报告用） |
| `SilentFlow_netlist_vX.Y.net` | 网表（如可导出） |
| `ERC_vX.Y.md` / 截图 | ERC 结果与处理记录 |

## 不放什么

- datasheet / EVB 资料 → `../../参考资料/`。
- 自动保存、备份、临时文件 → `.gitignore` 已忽略。
- PCB 文件 → `../pcb/`。
- 仿真工程 → `../simulation/`。

## 命名

```text
SilentFlow_SCH_v0.1.epro2
SilentFlow_SCH_v0.1.pdf
SilentFlow_netlist_v0.1.net
ERC_v0.1.md
```

## 导出/评审清单

- [ ] 原理图完整（输入/输出/反馈/使能/保护/测试点）。
- [ ] 所有器件有位号/型号/关键参数。
- [ ] 器件值有出处（datasheet/EVB/计算/仿真）。
- [ ] 极性/耐压/电流正确。
- [ ] 网络命名清楚；电源/地符号明确。
- [ ] ERC 通过；无悬空关键引脚。
- [ ] PDF/网表与源版本一致。
- [ ] 评审意见已处理并记录。

## 相关文档

- 完整电气设计：[`完整电气设计_20261209.md`](完整电气设计_20261209.md)
- 电气连接表：[`电气连接表.csv`](电气连接表.csv)
- ERC 清单：[`ERC检查清单.md`](ERC检查清单.md)
- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 技术约定：[`../../docs/技术约定.md`](../../docs/技术约定.md)
- BOM：[`../bom/README.md`](../bom/README.md)
- 接口与测试点：[`../接口与测试点.md`](../接口与测试点.md)

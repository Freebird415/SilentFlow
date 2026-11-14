# schematic —— 原理图

> 放 EDA 原理图源文件、导出的 PDF、网表与 ERC 报告。
> 当前状态：**空**（尚未开始原理图）。
>
> 最后更新：2026-11-15 · v1.0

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

- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 技术约定：[`../../docs/技术约定.md`](../../docs/技术约定.md)
- BOM：[`../bom/README.md`](../bom/README.md)
- 接口与测试点：[`../接口与测试点.md`](../接口与测试点.md)

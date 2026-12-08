# bom —— BOM 与物料

> 放 BOM、替代料、物料来源、装配说明。
> 当前状态：**基准 BOM 已有；立创编号待填/核对**；采购规则见 [`采购规则_20261208.md`](采购规则_20261208.md)。
>
> 最后更新：2026-12-08 · v1.1

## BOM 列定义

| 列 | 说明 |
|---|---|
| `item` | 序号 |
| `refdes` | 位号（R1/C1/U1…） |
| `qty` | 数量（含备件） |
| `value` | 阻值/容值/电感量 |
| `description` | 器件描述 |
| `mpn` | 完整型号 |
| `package` | 封装 |
| `rating` | 耐压/电流/精度/温度 |
| `tolerance` | 公差（电阻/电容/电感） |
| `alternate` | 替代料 |
| `source` | 供应商/链接/MPS 提供 |
| `notes` | 极性/方向/特殊工艺 |

## 模板（CSV）

```csv
item,refdes,qty,value,description,mpn,package,rating,tolerance,alternate,source,notes
1,U1,1,MP4420A,2A 36V synchronous buck,MP4420AGJ-Z,TSOT23-8,VIN 36V/IOUT 2A,-,-,MPS,主芯片
```

> 模板只示列；实际型号/封装/参数以 datasheet 与采购件为准。不要直接把模板当 BOM 使用。

## 物料来源

- MPS 为赛道提供芯片样品和报销支持；具体采购/发放方式见官方通知。
- 其他器件：实验室库存/嘉立创/立创商城/淘宝等；记录来源与替代料。
- 关键器件（电感、电容、反馈电阻、保护器件）优先选有 datasheet 的型号。

## 装配注意

- 极性元件：电容、二极管、TVS、连接器。
- TSOT23-8：pin 1 标记、热焊盘、连锡风险。
- 电感：饱和电流/方向/屏蔽。
- 连接器：针序/防呆/焊盘加固。
- 备件：至少 1–2 套关键器件，防止焊接损坏。

## 检查清单

- [ ] 位号与原理图/PCB 一致。
- [ ] 型号/封装/参数完整。
- [ ] 耐压/电流/精度/温度满足设计。
- [ ] 替代料可用。
- [ ] 来源/交期/成本记录。
- [ ] 极性/方向/特殊工艺标注。
- [ ] 版本号/日期与设计文件一致。

## 相关文档

- 采购规则：[`采购规则_20261208.md`](采购规则_20261208.md)
- 基准 BOM：[`BOM_基准版.csv`](BOM_基准版.csv)
- 原理图基准：[`../schematic/基准设计.md`](../schematic/基准设计.md)
- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 原理图：[`../schematic/README.md`](../schematic/README.md)
- PCB：[`../pcb/README.md`](../pcb/README.md)
- 交付与开源：[`../../docs/交付与开源.md`](../../docs/交付与开源.md)

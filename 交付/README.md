# 交付

> 放设计报告、图片、嘉立创开源工程说明、发布/提交材料。
> 当前状态：**空**（尚未开始交付）。
>
> 最后更新：2026-11-15

## 目录建议

```text
交付/
├── README.md
├── 报告/          ← 设计报告源文件/PDF
├── 图片/          ← 原理图、PCB、仿真、实物、波形、热像
├── 开源/          ← 嘉立创开源工程说明、链接、发布文案
└── 发布/          ← 最终提交包（按官方要求）
```

## 交付物清单

| # | 交付物 | 状态 |
|---|---|---|
| D1 | 设计报告（原理图/PCB/仿真/设计说明/测试/损耗分析） | ⬜ |
| D2 | 电源模块实物 | ⬜ |
| D3 | 嘉立创开源工程 + 链接 | ⬜ |
| D4 | 测试数据/波形/热像 | ⬜ |
| D5 | 推广材料（帖子/图片/视频） | ⬜ |

## 命名

| 类型 | 命名 |
|---|---|
| 报告 | `SilentFlow_设计报告_vX.Y_YYYYMMDD.pdf` |
| 原理图 | `SilentFlow_SCH_vX.Y.pdf` |
| PCB | `SilentFlow_PCB_vX.Y.pdf` |
| Gerber | `SilentFlow_vX.Y_gerber.zip` |
| BOM | `SilentFlow_BOM_vX.Y.csv` |
| 开源说明 | `SilentFlow_开源说明_vX.Y.md` |
| 提交包 | `SilentFlow_提交包_vX.Y_YYYYMMDD.zip` |

## 提交前检查

- [ ] 报告完整、目录/页码/图表编号正确。
- [ ] 原理图/PCB/仿真/BOM/测试数据与报告一致。
- [ ] 嘉立创链接可访问。
- [ ] 实物能工作；关键测试已复现。
- [ ] 文件名/版本号统一。
- [ ] 没有个人信息/密钥/未授权素材。
- [ ] 备份：本地 + GitHub + 外部存储。
- [ ] 提交渠道/格式/截止时间已确认。

详细要求见 [`../docs/交付与开源.md`](../docs/交付与开源.md)。

## 相关文档

- 交付与开源：[`../docs/交付与开源.md`](../docs/交付与开源.md)
- 测试报告：[`../test/reports/README.md`](../test/reports/README.md)
- 发布包：[`../hardware/release/README.md`](../hardware/release/README.md)

# 交付

2026 年 12 月 23 日完成报告定稿并向嘉立创提交开源工程，状态以平台审核结果为准。验收日期为 2026 年 12 月 27 日。赛方线上提交入口待公布。

## 参赛报告

- [参赛 PDF 定稿（XeLaTeX）](报告/SilentFlow_v3_电源设计与实验报告_含纹波分析.pdf)
- [ElegantPaper 源码](报告/latex/main.tex) 在报告的 latex 目录连续运行两次 xelatex main.tex 即可生成 main.pdf，图片和原理图使用仓库相对路径。
- [原 Word 版（排版前存档）](报告/SilentFlow_v3_电源设计与实验报告.docx)
- 第 2 页为可点击目录。第 8、9 页收录空载两级滤波、探头短接、同点接地与平均次数对照，原图见[示波器记录](图片/示波器/)。
- 直流实测采用更换短粗导线后在导线端头直接测得的三档数据。空载为 4.9982 V，0.5 A 为 4.9735 V，1 A 为 4.9484 V。
- 本次沿用已有 MPSmart 仿真并在图注中标明负载和反馈下臂。仿真中的 1.67 kΩ 等效指示灯支路和实物的 LED 串联 8.3 kΩ 分别记录。
- 未带“含纹波分析”后缀的七页 PDF、报告初稿、旧图纸和补测单保留为历史资料。

## 嘉立创开源资料

[SilentFlow 无澜 v3](https://oshwhub.com/freebird_415/project_lzpjvqon)已提交审核。公开页面署名 Acacia、Tasty Mowan，采用 CERN-OHL-S-2.0。

| 内容 | 仓库归档 |
| --- | --- |
| 发布正文和配图 | [审定版正文](开源/嘉立创开源说明_发布版.md) |
| 可编辑工程 | [SilentFlow_v3.epro2](开源/SilentFlow_v3.epro2) |
| 原理图 | [最终图纸 PDF](开源/SilentFlow_v3_Schematic.pdf) |
| 物料清单 | [最终 BOM](开源/SilentFlow_v3_BOM.csv) |
| PCB 制造 | [Gerber 与钻孔文件](开源/SilentFlow_v3_Gerber.zip) |
| 模型与波形 | [仿真图及说明](开源/SilentFlow_v3_Simulation.zip) |

平台的 `SilentFlow_v3_Documents.zip` 包含原理图 PDF 及仿真原图和说明。参赛报告保存在私有仓库。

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
| D1 | 设计报告（原理图/PCB/仿真/设计说明/测试/损耗分析） | 已定稿，待赛方提交入口 |
| D2 | 电源模块实物 | ⬜ |
| D3 | 嘉立创开源工程 + 链接 | 已提交，待平台审核 |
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

# 参考资料

> 放赛题、datasheet、EVB、官方链接与外部资料索引。
> **原文件只读**；解析产物放 `临时解析文件/`（不入库，`.gitignore` 已忽略）。
>
> 最后更新：2026-11-15 · v1.0

---

## 1. 赛题

| 资料 | 位置/链接 | 说明 |
|---|---|---|
| 2026 年“芯生杯”电子设计竞赛电源赛道 · 赛题与答疑 | <https://docs.qq.com/doc/p/3c14a8f7bc713ed4761c40f1503dd1e0e844a02b> | 官方腾讯文档；**以原文为准** |
| 赛题原文（转写） | [`原文件/赛题原文.md`](原文件/赛题原文.md) | 本地转写；含评分表/测试说明 |

> 赛题页面可能更新；关键结论以官方最新原文为准，转写只作离线参考。

---

## 2. MP4420A / MPS

| 资料 | 链接 | 用途 |
|---|---|---|
| MP4420A 产品页 | <https://www.monolithicpower.com/en/mp4420a.html> | 速览：2A/36V、410kHz、VFB 0.79V、TSOT23-8 |
| MP4420A datasheet | <https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP4420A/document_id/1041/> | **设计依据**；待下载入库 |
| EV4420A-J-00A 评估板 | <https://www.monolithicpower.com/en/ev4420a-j-00a.html> | 官方 EVB：原理图/BOM/布局参考 |
| MPSmart v9 | <https://www.monolithicpower.com/en/mpsmart-v9.html> | 仿真工具；待确认 MP4420A 模型 |
| MPS 官网 | <https://www.monolithicpower.com/en/> | 产品/资料入口 |

> datasheet/EVB 文件下载后放 `原文件/`；在文件名或 README 记录版本/日期。

---

## 3. EDA / 打样 / 开源

| 资料 | 链接 | 用途 |
|---|---|---|
| 嘉立创 EDA | <https://lceda.cn/> | 原理图/PCB（候选） |
| 嘉立创开源广场 | <https://oshwhub.com/> | 开源工程/推广（赛题要求） |
| KiCad | <https://www.kicad.org/> | 开源 EDA（候选） |

---

## 4. 目录

```text
参考资料/
├── README.md
├── 原文件/                 ← 只读：赛题、datasheet、EVB、手册
│   ├── README.md
│   └── 赛题原文.md
└── 临时解析文件/           ← 解析/转换中间产物（不入库）
```

---

## 5. 规则

- 原文件只读；不要在原文件上改。
- 下载的资料记录：名称、版本/日期、来源链接、用途。
- 大文件（>20MB）不入库；放外部存储/Release，README 留链接。
- 不复制大段受版权保护的手册；给链接 + 关键摘录。
- 外部图片/代码/模型要标来源与许可。

---

## 6. 待补资料

- [ ] MP4420A datasheet（PDF）
- [ ] EV4420A-J-00A 原理图/BOM/布局（PDF/文件）
- [ ] MPSmart 安装包/模型（本机，不入库）
- [ ] 嘉立创 EDA 使用/开源规范
- [ ] 仪器手册（电源/负载/示波器/万用表/热像仪）
- [ ] 竞赛官方答疑/通知

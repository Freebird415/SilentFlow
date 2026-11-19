# 参考资料

> 放赛题、datasheet、EVB、官方链接与外部资料索引。
> **原文件只读**；解析产物放 `临时解析文件/`（不入库，`.gitignore` 已忽略）。
>
> 最后更新：2026-11-19 · v1.2（补低噪声布局经验参考）

---

## 1. 赛题

| 资料 | 位置/链接 | 说明 |
|---|---|---|
| 2026 年“芯生杯”电子设计竞赛电源赛道 · 赛题与答疑 | <https://docs.qq.com/doc/p/3c14a8f7bc713ed4761c40f1503dd1e0e844a02b> | 官方腾讯文档；**以原文为准** |
| 赛题原文（转写） | [`原文件/赛题原文.md`](原文件/赛题原文.md) | 本地转写；含评分表/测试说明 |
| 2026-11-18 宣讲会 · 腾讯会议回顾 | <https://meeting.tencent.com/crm/lROpZa83d3> | 官方宣讲会；含赛程/电源赛题/物料支持 |
| 宣讲会纪要（本地摘要） | [`会议纪要_20261118.md`](会议纪要_20261118.md) | 二次摘录；AI 摘要，关键参数以官方/datasheet 为准 |

> 赛题页面可能更新；关键结论以官方最新原文为准，转写只作离线参考。

---

## 2. MP4420A / MPS

| 资料 | 链接 | 用途 |
|---|---|---|
| MP4420A 产品页 | <https://www.monolithicpower.com/en/mp4420a.html> | 速览：2A/36V、410kHz、VFB 0.79V（产品页）/0.8V（datasheet）、TSOT23-8 |
| MP4420A datasheet（本地） | [`原文件/MP4420A.pdf`](原文件/MP4420A.pdf) | **设计依据**；Rev. 1.0（2016-04-26），已入库 |
| MP4420A datasheet（官方） | <https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP4420A/document_id/1041/> | 官方下载页 |
| “MPS杯”赛题解析 PPT（本地） | [`原文件/“MPS杯”基础DC-DC电源设计赛题解析 .pptx`](原文件/“MPS杯”基础DC-DC电源设计赛题解析%20.pptx) | 官方宣讲 PPT：赛程/测试/学习路径 |
| 低噪声电源布局经验（参考） | [`原文件/低噪声电源布局设计经验.md`](原文件/低噪声电源布局设计经验.md) | B 站 UP 主经验；**boost+LDO 案例，非官方**，只借鉴判断依据 |
| EV4420A-J-00A 评估板 | <https://www.monolithicpower.com/en/ev4420a-j-00a.html> | 官方 EVB：原理图/BOM/布局参考 |
| MPSmart v9 | <https://www.monolithicpower.com/en/mpsmart-v9.html> | 仿真工具；待确认 MP4420A 模型 |
| MPS 官网 | <https://www.monolithicpower.com/en/> | 产品/资料入口 |

> datasheet/EVB 文件下载后放 `原文件/`；在文件名或 README 记录版本/日期。

> 低噪声布局经验是 B 站 UP 主的 **boost + LDO** 案例，非官方；只能借鉴判断依据，不能照抄坐标/数值。详见 `原文件/低噪声电源布局设计经验.md`。

---

## 3. EDA / 打样 / 开源

| 资料 | 链接 | 用途 |
|---|---|---|
| 嘉立创 EDA | <https://lceda.cn/> | 原理图/PCB；会议建议用**专业版** |
| 嘉立创开源广场 | <https://oshwhub.com/> | 开源工程/推广（赛题要求） |
| KiCad | <https://www.kicad.org/> | 开源 EDA（候选） |

---

## 4. 目录

```text
参考资料/
├── README.md
├── 会议纪要_20261118.md     ← 宣讲会二次摘录（AI 摘要，非原始规则）
├── 原文件/                 ← 只读：赛题、datasheet、EVB、手册
│   ├── README.md
│   ├── 赛题原文.md
│   ├── MP4420A.pdf
│   └── “MPS杯”基础DC-DC电源设计赛题解析 .pptx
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

- [x] MP4420A datasheet（PDF，Rev. 1.0）
- [x] 官方赛题解析 PPT
- [x] 宣讲会纪要（本地摘要）
- [ ] EV4420A-J-00A 原理图/BOM/布局（PDF/文件）
- [ ] MPSmart 安装包/模型（本机，不入库）
- [ ] 嘉立创 EDA 使用/开源规范
- [ ] 仪器手册（电源/负载/示波器/万用表/热像仪）
- [ ] 报名二维码/问卷/QQ 群/规则答疑表格
- [ ] 竞赛官方答疑/通知

# SilentFlow 原理图交接 · 王政淋 / Codex

> 状态：**v2 重做中（王政淋/Codex）** · 2026-12-09
> 交接人：李沛阳 · 接手人：王政淋
> 目标：**v2 原理图 + PCB + 坐标表 + 高可读 SVG**
> 入口：先读 [`v2_重做任务书.md`](v2_重做任务书.md)；v1.1 只作参考，不要照抄。
>
> v2 任务书：[`v2_重做任务书.md`](v2_重做任务书.md) · 留言板：[`留言板.md`](留言板.md)

## 互传格式（2026-12-09 起）

- 嘉立创工程统一 **`.epro2`**，放 [`../hardware/pcb/exchange/`](../hardware/pcb/exchange/)；
- 不再发 `.eprj3` 文件夹、自己压的 `.zip`、单独的 `.epcb2`；
- 命名：`SilentFlow_<内容>_<YYYYMMDD>.epro2`；
- 上传后在本文件/留言板写：谁、什么内容、commit；
- 对方 `git pull` 后直接双击/导入 `.epro2`。
- **最新板（2026-12-10 v2 = 修改后 v2）**：[`../hardware/pcb/exchange/ProPrj_SilentFlow_PCB_WZL_v2_2026-12-10_v2.epro2`](../hardware/pcb/exchange/ProPrj_SilentFlow_PCB_WZL_v2_2026-12-10_v2.epro2)；WZL 第 2 轮复核，v2 无显著问题即打板。
- **复核任务**：[`PCB布线评审_复核_任务卡.md`](PCB布线评审_复核_任务卡.md) · 复核报告：[`PCB布线评审_WZL_复核_20261210.md`](PCB布线评审_WZL_复核_20261210.md)

## v1.1 历史参考（不要照抄）

以下为 v1.1 任务，不是 v2 必做项；v2 以 [`v2_重做任务书.md`](v2_重做任务书.md) 为准。

用 **嘉立创 EDA 专业版 V4.1.126** 新建工程，按
[`完整电气设计_20261209.md`](../hardware/schematic/完整电气设计_20261209.md)
和
[`电气连接表.csv`](../hardware/schematic/电气连接表.csv)
画一张 MP4420A、12V→5V/1A 的原理图；ERC 0 error；导出工程源、PDF、PNG、Protel2 网表、BOM、ERC 报告，提交到：

```text
hardware/schematic/SilentFlow_SCH_WZL_v1.0/
```

## 当前状态（2026-12-14）

- **v3 重画准备中**：v2 已 PASS 但实验室缺件；v3 只允许用现有元件，按 [`v3_重画交接.md`](v3_重画交接.md) 执行。
- **v3 两层板复核**：[`../hardware/pcb/exchange/SilentFlow_v3_2L_v2_20261214.epro2`](../hardware/pcb/exchange/SilentFlow_v3_2L_v2_20261214.epro2)；任务卡 [`PCB布线评审_v3_2L_v2_任务卡.md`](PCB布线评审_v3_2L_v2_任务卡.md) · 报告 [`PCB布线评审_WZL_v3_2L_v2_20261214.md`](PCB布线评审_WZL_v3_2L_v2_20261214.md)；第 2/2 轮，无 P0 即打板。
- **v3 参考方案**：[`现有元件重画方案_20261214.md`](现有元件重画方案_20261214.md)（不强制照抄）
- **v3 技术交接**：[`硬件技术交接_20261214.md`](硬件技术交接_20261214.md)
- **v3 交付入口**：[`../hardware/schematic/incoming/README.md`](../hardware/schematic/incoming/README.md)
- 桌面资料已归档：现有元件清单、焊接清单、旧 v2 PDF、重画方案、技术交接。
- 旧 v2 记录保留；**v3 交 incoming，不直接覆盖 main**。

## 历史状态（2026-12-09）

- **v2 重做中**：王政淋/Codex 按 [`v2_重做任务书.md`](v2_重做任务书.md) 重做原理图、PCB 摆位工程、坐标表、布板指导、连线与走线说明、布线参考图、SVG；可用 GPT 原生图解释。
- 本轮只要求阶段一：**可打开的原理图 + 可打开的 PCB 摆位工程 + 坐标 + 布线参考图**；实际铜箔布线可选，不要求 DRC/Gerber。
- 独立 `PCB1.epcb2` 不算交付；必须工程内有 PCB 文档，`dmt_Pcb.getAllPcbsInfo()` 非空。
- **工作说明**：[`WZL_v2_工作说明.md`](WZL_v2_工作说明.md)（模板已建，WZL 填写；一页结论 + 变更 + 证据 + 风险 + 下一步）。
- **最终交付清单**：[`v2_最终交付清单.md`](v2_最终交付清单.md)（交付前逐项打勾；原理图页/PCB 工程必须都能打开）。
- **WZL 执行单**：[`WZL_v2_执行单.md`](WZL_v2_执行单.md)（按顺序做；与最终清单配套）。
- **收到成果后的验收流程**：[`v2_收到成果后的验收流程.md`](v2_收到成果后的验收流程.md)（李沛阳内部用）。
- 只写死硬约束（MP4420A、12V→5V/1A、±0.5%、15×15、只留 J2/J4、1% E96、MPS 表、ERC 0）；L2/输出 LC、R_SNUB、反馈值、叠层、坐标、布线由王政淋决策。
- v1.1（`1ba9f86`）保留为参考；**不要照抄 v1.1 的坐标/值**。
- 双方留言：[`留言板.md`](留言板.md)

## 为什么必须重画

李沛阳用 EasyEDA Source API 自动生成过 v0.1 / v0.2 / v0.3 / v1.1，全部因为**标签/导线交叉并网**失败：

- `GND` 把反馈网络 R1/R2/RT/R1P 并进去；
- `VIN` 缺 C_IN2/C_IN3/U1.IN/R5；
- `VIN_F` 缺 D1.K；
- `SW` / `BST` / `EN` 互相并；
- C_IN/C_OUT 两个脚都被并到 `GND`。

**旧工程 `hardware/schematic/SilentFlow_SCH_20261209/` 只作失败案例，不要接着修。**
必须新建工程，从空白页开始。

## v1.1 历史阅读（v2 见任务书）

1. [`原理图任务卡.md`](原理图任务卡.md) —— 任务、固定值、连接表、交付物、验收
2. [`绘图注意事项.md`](绘图注意事项.md) —— 嘉立创 EDA 的坑、U1 扇出、标签/导线规则
3. [`../hardware/schematic/完整电气设计_20261209.md`](../hardware/schematic/完整电气设计_20261209.md) —— **电气权威**
4. [`../hardware/schematic/电气连接表.csv`](../hardware/schematic/电气连接表.csv) —— **逐脚连接权威**
5. [`../hardware/bom/BOM_基准版.csv`](../hardware/bom/BOM_基准版.csv) —— 器件、值、封装、立创编号、DNP
6. [`../hardware/schematic/ERC检查清单.md`](../hardware/schematic/ERC检查清单.md) —— 导出前检查
7. [`../参考资料/原文件/MP4420A.pdf`](../参考资料/原文件/MP4420A.pdf) —— datasheet
8. [`验收清单.md`](验收清单.md) —— 交付前逐项打勾
9. [`Codex提示词.md`](Codex提示词.md) —— 如果让 Codex 接手，直接复制

发生冲突时，优先级：

```text
赛题原文 > 完整电气设计/电气连接表 > BOM > 本交接文档
```

不要自己改拓扑或器件值；发现冲突先问李沛阳。

## 交付物

必须全部放进 `hardware/schematic/SilentFlow_SCH_WZL_v1.0/`：

```text
SilentFlow_SCH_WZL_v1.0.eprj3          # 嘉立创 EDA 工程源（或工程目录 zip）
sch/SilentFlow_SCH_WZL/P1.esch2       # 页面源文件
SilentFlow_SCH_WZL_v1.0.pdf
SilentFlow_SCH_WZL_v1.0.png
SilentFlow_SCH_WZL_v1.0.net           # Protel2 网表
SilentFlow_SCH_WZL_v1.0_BOM.csv
ERC_报告.md
```

命名可以按嘉立创实际导出名微调，但**必须能看出是 v1.0、王政淋、20261209**。

## Git 流程

```bash
git pull
git switch -c feat/schematic-wzl
# 画图、导出、跑验收
git add hardware/schematic/SilentFlow_SCH_WZL_v1.0 handoff
git commit -m "hw: 王政淋原理图 v1.0（ERC 0/网表待审）"
git push -u origin feat/schematic-wzl
```

然后开 PR 让李沛阳审；不要直接覆盖 `main`，不要动旧工程。
如果只改交接文档/验收记录，可直接在 `main` 提交，但要先 `pull`。

## 验收命令

```bash
python tools/check_netlist.py --netlist <你的.net> --strict
python tools/check_repo.py --strict
python -m unittest discover -s tools/tests -v
```

`check_netlist.py` 输出 `RESULT: PASS` 才算网表对齐；ERC 报告必须是 **0 error**。
warning 可以存在，但要逐条解释“为什么不是电气错误”。

## 当前仓库状态

- 设计文档、BOM、采购规则、layout 资料包：已完成；
- 原理图：**没有可投产版本**，本交接就是 P0；
- PCB：未开始，等原理图 ERC/网表通过后再画；
- 旧原理图 v0.1/v0.2/v0.3/v1.1：只读归档，不要继续修。

## 沟通

- 仓库 issue / 群里直接 @ 李沛阳；
- 值/封装/网络有冲突：先停，附上 CSV 行号和 datasheet 页码；
- 不要为了让 ERC 过而删网络、改网络名、短接电源。

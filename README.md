<h1 align="center">SilentFlow · 无澜</h1>

<p align="center"><b>12V → 5V / 1A 同步降压电源模块</b><br>
2026 年“芯生杯”电子设计竞赛 · 电源赛道</p>

<p align="center">
  <img alt="chip" src="https://img.shields.io/badge/MPS-MP4420A-red?style=flat-square">
  <img alt="input" src="https://img.shields.io/badge/VIN-12V_DC-blue?style=flat-square">
  <img alt="output" src="https://img.shields.io/badge/VOUT-5V_%2F_1A-green?style=flat-square">
  <img alt="status" src="https://img.shields.io/badge/status-立项准备-yellow?style=flat-square">
  <img alt="repo" src="https://img.shields.io/badge/GitHub-private-lightgrey?style=flat-square">
</p>

---

## 这是什么

**SilentFlow（无澜）** 是 2026 年“芯生杯”电子设计竞赛电源赛道的参赛作品：基于 MPS **MP4420A** 同步降压芯片，设计一块 **12V DC 输入、5V/1A 输出** 的电源模块。

“无澜”取“无波无澜”之意：目标不是做一个“能亮”的降压板，而是把**低纹波、低噪声、可复现、可测试、可开源**做扎实——输入 12V，输出 5V，满载 1A，输出电压误差 ≤ ±0.5%，并完成启动、稳态、效率、温升、防护与开源交付。

> 当前状态：**仓库骨架 / 立项准备**。尚未开始原理图、PCB 与仿真；所有器件参数、布局尺寸与测试数据均待设计后填写。**不要把本文档中的“目标”当成“已实现”。**

## 赛题目标（摘自官方赛题）

| 项目 | 要求 | 来源 |
|---|---|---|
| 电源芯片 | **仅限 MP4420A**，除此之外器件选型与 PCB 设计一般不作限制 | 赛题 §五(3) |
| 输入 | 12V DC | 赛题 §二 |
| 输出 | 5V / 1A | 赛题 §二 |
| 启动 | 0A、1A 上电启动正常；无异响、无发烫、无短路；VOUT 稳定，无回勾、无重启、无打嗝、无掉压锁死 | 赛题 §二 1(1) |
| 稳态 | 0A / 0.1A / 0.5A / 1A 下 SW 波形与输出纹波稳定 | 赛题 §二 1(2) |
| 电压精度 | 0A / 0.1A / 0.5A / 1A 下输出误差 **≤ ±0.5%** | 赛题 §二 1(3) |
| 效率 | 0.1A / 0.5A / 1A 下测量，须提供 VIN、IIN、VOUT、IOUT | 赛题 §二 1(4) |
| 温升 | 1A 连续工作 15 分钟，芯片无异常高温、无烧毁 | 赛题 §二 1(5) |
| 布局 | PCB 紧凑小型化（参考 EVB 15mm × 15mm）；标准接口通用电压模块板 | 赛题 §二 2(2) |
| 防护 | 增加防反接、滤波、保护电路 | 赛题 §二 2(3) |
| 开源 | 设计报告完整，嘉立创开源工程；推广效果（浏览量、收藏量） | 赛题 §二 2(4) |
| 测试接口 | PCB 需提供便于测试的输入输出接口（排针或杜邦线转换） | 赛题 §五(4) |

完整的赛题原文、评分表与测试说明见 [`参考资料/原文件/赛题原文.md`](参考资料/原文件/赛题原文.md)。

## 当前状态

| 项 | 状态（2026-12-09） |
|---|---|
| 仓库骨架 | ✅ 已建立（docs / hardware / test / tools / 项目记录 / 计划和任务 / 参考资料 / 交付 / logs） |
| GitHub 私有仓库 | ✅ 已创建并推送 `main` [`Freebird415/SilentFlow`](https://github.com/Freebird415/SilentFlow)（private） |
| 赛题原文 | ✅ 已转写入库，原始链接见参考资料 |
| 官方赛程 | ✅ 11/13 启动；**11/25 报名截止**；11/30 规则答疑；**12/20 线下评审** |
| 报名 | ✅ 已完成（采购已启动） |
| 设计 / 采购 | 🟡 **12/09 冲刺**：原理图 + PCB + PCB 图片 + 元件清单/采购表 + MPS 申请 |
| 原理图交接 | ✅ **2026-12-09 交接王政淋（Codex）**：[`handoff/README.md`](handoff/README.md)；旧 v0.1/v0.2/v0.3/v1.1 只读归档 |
| 分工 | 🟡 王政淋重画原理图；李沛阳负责验收/网表/采购/PCB；待 12/20 前收口 |
| 官方资料 | ✅ MP4420A datasheet Rev1.0、官方 PPT、宣讲会纪要、低噪声经验 |
| 器件 / 工具 | 🟡 嘉立创 EDA 专业版 V4.1.126；MPS 申请/采购表待填 |
| 方案与仿真 | ⬜ 未开始 |
| 原理图 / PCB | 🟡 原理图无可投产版本（交接中）；PCB 未开始 |
| 打样 / 焊接 | ⬜ 未开始 |
| 测试 / 报告 / 开源 | ⬜ 未开始 |

## 仓库结构

```text
SilentFlow/
├── README.md                 ← 你在这里：项目介绍、目标、状态、文档地图
├── AGENTS.md                 ← 给 AI/未来的自己：开工顺序、导航、硬规则
├── docs/                     ← 跨阶段规范：技术约定 / 硬件设计 / 测试取证 / 文档维护 / 交付开源
├── hardware/                 ← 原理图、PCB、仿真、BOM、设计计算、打样发布包
├── test/                     ← 测试计划、数据、报告
├── tools/                    ← 仓库自检与后续测量/分析脚本
├── 项目记录/                 ← 决策登记、进度、经验与踩坑、风险与待确认
├── 计划和任务/               ← 谁·什么时候·交什么（当前分工待定）
├── 参考资料/                 ← 赛题、datasheet、EVB、官方链接（原文件只读）
├── 交付/                     ← 设计报告、图片、开源工程与提交清单
└── logs/                     ← 本机原始测量日志（不入库；摘要可入库）
```

每个目录的职责与“唯一出处”见 [`docs/README.md`](docs/README.md)。

## 快速开始

### 1. 新开对话 / 换 agent

先读：

1. [`AGENTS.md`](AGENTS.md) — 开工顺序与硬规则；
2. [`docs/agent对接.md`](docs/agent对接.md) — 当前状态、环境、已知事实、坑；
3. [`项目记录/决策登记.md`](项目记录/决策登记.md) — 已拍板 / 待定事项；
4. [`项目记录/风险与待确认.md`](项目记录/风险与待确认.md) — 当前最可能翻车的地方。

### 2. 本地自检

```bash
python tools/check_repo.py --strict
```

检查项：必备文件、Markdown 相对链接、疑似秘密、超大文件、构建/EDA 临时产物、占位符、UTF-8 编码、TODO。

### 3. 当前能跑什么

目前有仓库级工具与 Windows 一键脚本（`拉取.bat` / `提交.bat` / `工具箱.bat`）；没有可编译的固件或可打开的 EDA 工程。设计开始后，本节的命令会随原理图、仿真和测试脚本一起补齐。

### 4. Windows 一键脚本（给不想敲命令的人）

| 脚本 | 作用 |
|---|---|
| `拉取.bat` | 开工前与 GitHub 私有仓同步；有本地未提交改动会先警告 |
| `提交.bat` | 先跑仓库自检 → 选提交类型 → commit → push；失败会提示 |
| `工具箱.bat` | 菜单：自检 / 单元测试 / git 状态 / 打开文档 / GitHub |

> 三个脚本为 **GBK 编码 + CRLF**，Windows 双击即用；不要用 UTF-8 另存。详细说明见 [`docs/工具链与环境.md`](docs/工具链与环境.md) §6.1。

## 文档地图

| 你想做什么 | 先读 |
|---|---|
| 新开对话 / 换 agent / 接手 | [`AGENTS.md`](AGENTS.md) · [`docs/agent对接.md`](docs/agent对接.md) |
| 看赛题原文与评分 | [`参考资料/原文件/赛题原文.md`](参考资料/原文件/赛题原文.md) |
| 写原理图 / 选器件 / 画 PCB | [`docs/硬件设计规范.md`](docs/硬件设计规范.md) · [`docs/技术约定.md`](docs/技术约定.md) |
| 做仿真 / 看 MPSmart | [`hardware/simulation/README.md`](hardware/simulation/README.md) · [`docs/工具链与环境.md`](docs/工具链与环境.md) |
| 设计测试 / 写验收报告 | [`docs/测试与取证.md`](docs/测试与取证.md) · [`test/plan/测试计划.md`](test/plan/测试计划.md) |
| 改文档 / 出现结论冲突 | [`docs/文档维护.md`](docs/文档维护.md) |
| 准备提交 / 开源 / 报告 | [`docs/交付与开源.md`](docs/交付与开源.md) · [`交付/README.md`](交付/README.md) |
| **12/09 冲刺** | [`计划和任务/12月09日冲刺.md`](计划和任务/12月09日冲刺.md) |
| **采购规则 / 基准 BOM** | [`hardware/bom/采购规则_20261208.md`](hardware/bom/采购规则_20261208.md) · [`hardware/bom/BOM_基准版.csv`](hardware/bom/BOM_基准版.csv) |
| **基准原理图 / PCB 计划** | [`hardware/schematic/基准设计.md`](hardware/schematic/基准设计.md) · [`hardware/pcb/布局计划_20261209.md`](hardware/pcb/布局计划_20261209.md) |
| **Layout 资料包** | [`hardware/pcb/MP4420A_手册摘要.md`](hardware/pcb/MP4420A_手册摘要.md) · [`hardware/pcb/布局坐标_20261209.md`](hardware/pcb/布局坐标_20261209.md) · [`hardware/pcb/走线规范_20261209.md`](hardware/pcb/走线规范_20261209.md) · [`hardware/pcb/布局示意图_20261209.svg`](hardware/pcb/布局示意图_20261209.svg) |
| 收工前整理 | [`docs/项目整理.md`](docs/项目整理.md) |
| 看当前进度 / 风险 | [`项目记录/进度.md`](项目记录/进度.md) · [`项目记录/风险与待确认.md`](项目记录/风险与待确认.md) |

## 团队

| 成员 | 角色 | 当前分工 |
|---|---|---|
| 李沛阳 | 仓库 owner / 组长 | 仓库与规范、协调；具体设计分工待定 |
| 王政淋 | 组员 | 待定 |

> 分工确定后，写进 [`项目记录/决策登记.md`](项目记录/决策登记.md) 与 [`计划和任务/任务清单.md`](计划和任务/任务清单.md)，不要只留在聊天里。

## 仓库与协作

- **GitHub**：私有仓库 [`Freebird415/SilentFlow`](https://github.com/Freebird415/SilentFlow)（已创建并推送 `main`）。
- **仓库策略**：比赛期间保持 private；**当前不拆双仓、不改名**，比赛结束后再考虑；最终按嘉立创开源工程 + 报告交付，见 [`docs/交付与开源.md`](docs/交付与开源.md) §6。
- **提交策略**：agent 到可回滚检查点会自动 `commit`（消息注明 `[自动提交]` + 当前进度）；`push` 仍需用户确认。
- **提交信息**：`类型: 内容`，类型用 `feat` / `fix` / `docs` / `hw` / `test` / `chore`。
- **不提交**：原始测量日志、仪器安装包、EDA 自动保存/缓存、构建产物、密钥与个人信息。
- **数据与结论**：仿真 ≠ 实测；单次 ≠ 稳定；推断必须标“证据指向 / 疑似 / 待验证”。

详细规则见 [`AGENTS.md`](AGENTS.md) 与 [`docs/技术约定.md`](docs/技术约定.md)。

---

<p align="center"><sub>SilentFlow · 无澜 · 2026 芯生杯电源赛道 · MP4420A · 12V → 5V/1A</sub></p>

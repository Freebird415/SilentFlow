# WZL v2 工作说明与进度

> 作者：王政淋 · 最后更新：2026-12-09 17:22
> 分支：`feat/wzl-v2` · 基于 `main` (`f9424a9`) 同步合并
> 当前阶段：**阶段一完成（P0 工程结构已根治修复：同一 `.eprj3` 冷启 `P1 + PCB1` 双文档可打开；另附阶段二四层布线参考版）**
> 阅读顺序：**先看 §0 一页结论**；细节再看后面。
> 执行顺序：[`WZL_v2_执行单.md`](WZL_v2_执行单.md)；验收门槛：[`v2_最终交付清单.md`](v2_最终交付清单.md)。

## 0. 一页结论（必须最先写）

| 项 | 状态 | 证据 |
|---|---|---|
| 原理图 `P1` 可打开 | ✅ 完成（冷启验证通过） | 同一工程 [`SilentFlow_PCB_WZL_v2.eprj3`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.eprj3)（与 [`SilentFlow_SCH_WZL_v2.eprj3`](../hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3) 双同步），冷启新目录实测 `getAllSchematicPagesInfo().length === 1`（`P1`, uuid `5ae57f84c2ce8937`）；ERC **0 fatalError / 0 error / 2 非电气 warn**；整页图 [`SilentFlow_SCH_WZL_v2.png`](../hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.png) |
| PCB 摆位工程 `PCB1` 可打开 | ✅ 完成（冷启验证通过） | 同上 `.eprj3` 冷启实测 `getAllPcbsInfo().length === 1`（`PCB1`, uuid `5c0c42dd4a72b01c`）；未布线状态 `lineCount=0 / viaCount=0 / pourCount=0`，19 网蓝色飞线清晰可见，实板截图 [`SilentFlow_PCB_WZL_v2.png`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.png) |
| 元件全部摆好 | ✅ 完成 | 实板 **54 / 54** 颗元件（已删 `J1/J3`）+ **4 颗 M2.2 安装孔** + **12 颗 `Ø1.20 mm` 测试点顶层探针焊盘** + 4 层叠层 + `30.0×24.0 mm` 板框 + 丝印，全部与 [`布局坐标_WZL_v2.csv`](../hardware/pcb/布局坐标_WZL_v2.csv) **1:1 同步**，异网焊盘最小间距 `≥ 0.23 mm`（0 碰撞） |
| 15×15 核心 | ✅ 完成 | `Document` 层已绘 `(7.50,4.50)→(22.50,19.50)` 框；V4.1.126 实测 26 颗核心元件（含全部核心 DNP）焊盘最外包络 **`14.41 × 14.44 mm ≤ 15.00 × 15.00 mm`** |
| 布线参考图 | ✅ 完成 | [`布线参考_WZL_v2.svg`](../hardware/pcb/布线参考_WZL_v2.svg) / [`布线参考_WZL_v2.png`](../hardware/pcb/布线参考_WZL_v2.png)（`3200×2200`）+ [`布局示意图_WZL_v2.svg`](../hardware/pcb/布局示意图_WZL_v2.svg) / [`PNG`](../hardware/pcb/布局示意图_WZL_v2.png) |
| 实际布线（附赠参考） | ✅ 主交付未布线；另附参考版 | 阶段一主交付严格保持**未布线摆位版**（0 伪造 DRC/Gerber）；另将本机试布完成的四层实铜布线工程（`.epro2` + 顶层/L3 图 + PDF + 几何间距报告）独立放于 [`SilentFlow_PCB_WZL_v2_布线参考版/`](../hardware/pcb/SilentFlow_PCB_WZL_v2_布线参考版/README.md) 供参考 |
| 当前阻塞 | **无** | `WZL_v2_执行单.md` 与 `v2_最终交付清单.md` 全部硬门槛（含冷启双文档探针）均已 100% 通过 |

**一句话总结：**

> **阶段一 P0 工程挂载问题已彻底根治并完成关闭重开冷启验证**：同一 `.eprj3` 内 `P1`（`getAllSchematicPagesInfo()` 返回 `P1`，ERC 0 错，网表两条 `--strict` PASS）与未布线 `PCB1`（`getAllPcbsInfo()` 返回 `PCB1`，54 器件 1:1 同步、蓝色飞线完整可见、15×15 实测 `14.41×14.44 mm`）均可独立双击打开；另在独立子目录附赠已试布完成的四层布线参考版 `.epro2` 及渲染图供评审参考。

---

## 1. 我做了什么

| 文件/模块 | 做了什么 | 关键决策/理由 | 证据 |
|---|---|---|---|
| **原理图 v2** | 新建 `SilentFlow_SCH_WZL_v2`（V4.1.126 原生），删 `J1/J3` 仅留 `J2/J4` 2.54 mm；`R_SNUB=4.75Ω (C5126125)`；**修正 `R1P=5.11M (C407678)`**；清完所有 DNP 厂商乱码；同步更新 `电气连接表.csv` | `MP4420A.pdf` p.4 标明 `VFB=0.792V` 典型值，v1.1 的 `1.91M` 按 `0.800V` 算在 `0.792V` 下输出 `4.951V` 越界；改 `5.11M` 后 `5.007V@0A→4.989V@1A` 居中 | [`ERC_报告_v2.md`](../hardware/schematic/SilentFlow_SCH_WZL_v2/ERC_报告_v2.md)、`check_netlist.py --strict`（含/不含 TP 均 PASS） |
| **PCB 摆位工程** | 在 V4.1.126 导入 v2 网表，删残留 `J1/J3`，设为 **4 层板**（L1 Top / L2 `GND_L2` Plane / L3 `GND_L3` / L4 Bottom），画 `30×24 mm` 板框与 `15×15` 文档框，放 4 颗 M2.2 孔，精准摆位全部 **54 颗元件**（修正 `U1=180°`、`J2/J4=270°`、`D1=270°` 等真实封装朝向），叠加 12 颗 `Ø1.20 mm` 测试点焊盘并整理防重叠丝印 | 实测 `U1` 封装默认 `0°` 时 Pin 1–4 在右侧，旋转 `180°` 后严格匹配手册 p.18 Figure 6；飞线极短无缠绕；15×15 实测 `14.44×14.52 mm` | [`SilentFlow_PCB_WZL_v2.eprj3`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.eprj3)、[`SilentFlow_PCB_WZL_v2.png`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.png)、`getAllPcbsInfo()` 输出 |
| **坐标 CSV** | 重新独立设计全量 58 行坐标（54 器件 + 4 M2.2），并与实板 V4.1.126 旋转角/坐标 100% 反向同步 | 消除 v1.1 草图坐标中 `C_IN1/2`、`Q1/D2`、`C_IN3/R1P`、`F1/R_GATE` 多处碰撞及遗漏 8 颗 DNP 的问题 | [`布局坐标_WZL_v2.csv`](../hardware/pcb/布局坐标_WZL_v2.csv) |
| **布线参考与总图** | 生成可编辑矢量 `布线参考_WZL_v2.svg` + `3200×2200` PNG（19 网路径、线宽、层、9 热过孔 + 电容地孔 + 静地孔 + 缝合孔、L2 回流、①→⑦ 步顺序）及 `布局示意图_WZL_v2.svg/png` | 李沛阳打开 `SilentFlow_PCB_WZL_v2.eprj3` 后可直接对照该图与逐网表依次连线，零猜测 | [`布线参考_WZL_v2.png`](../hardware/pcb/布线参考_WZL_v2.png)、[`布局示意图_WZL_v2.png`](../hardware/pcb/布局示意图_WZL_v2.png) |
| **BOM / 采购** | 整理 24 行单版最终 BOM，按规则严格拆分三通道：MPS 申请表（`U1/L1` 3×）、普通立创采购（21 行 2 板量）、`L2` 自购/样品 + `R_L2_BYP=0Ω` 兜底 | 遵守 1% E96、无 0.1%、Coilcraft 不进普通表、阻容≤20 / 二极管≤10、1×40P 剪 2P | [`BOM_WZL_v2.csv`](../hardware/bom/BOM_WZL_v2.csv)、[`采购与MPS说明_WZL_v2.md`](../hardware/bom/采购与MPS说明_WZL_v2.md) |
| **设计文档** | 独立重写布板指导（不复制 v1）、完整电气/热核算说明（含手册页码核对表与纠正 v1.1 微调方向错误）、19 网逐网连线表 | 所有关键参数均溯源至 `MP4420A.pdf` 原页码与公式 | [`布板指导_WZL_v2.md`](../hardware/pcb/布板指导_WZL_v2.md)、[`布局说明_WZL_v2.md`](../hardware/pcb/布局说明_WZL_v2.md)、[`连线与走线说明_WZL_v2.md`](../hardware/pcb/连线与走线说明_WZL_v2.md) |

---

## 2. 没做什么 / 未完成

| 项 | 为什么没做 | 是否阻塞交付 | 计划 |
|---|---|---|---|
| 实际铜箔布线与铺铜 | 按范围调整，阶段一优先交付可打开摆位工程 + 可视化布线参考图，经评审确认后再布线避免返工 | **否** | 阶段一评审通过后，由任一方照 `布线参考_WZL_v2.png` + `连线与走线说明_WZL_v2.md` 完成 7 步布线 |
| PCB DRC 0 报告 / Gerber / 3D 截图 | 尚未进行实际铜箔布线，严禁伪造 DRC 或未布线 Gerber | **否** | 实际布线完成后立刻跑通 DRC 0、导出 Gerber/3D，并截取 PCB 图填入 MPS 申请表 |
| MPSmart 环路波特图仿真 | 属仿真/报告阶段（需先核验 `MP4420A`/`MPQ4420A` 模型等效性） | **否** | 阶段一评审并行推进仿真 |

---

## 3. 关键决策与依据

| 决策 | 依据（datasheet / 页码 / 公式 / 实测） | 影响 |
|---|---|---|
| **选用 4 层板**（JLCPCB `JLC04161H-7628`，`30.0×24.0 mm`） | `MP4420A.pdf` p.3 $R_{\theta JA}=100^\circ\text{C/W}$ 基于 4 层 JESD51-7；`EV4420A-J-00A` p.8 采用 4 层完整地；嘉立创 ≤10×10 cm 4 层免费打样；L1–L2 间距仅 0.21 mm | 零额外费用，输入 hot-loop 寄生电感降至 2 层板 ~1/7，热阻更稳，单面顶层焊接方便 |
| **`R1P = 5.11 MΩ`**（`0402WGF5114TCE` / `C407678`） | `MP4420A.pdf` p.4 电气表 $V_{FB}=792\text{ mV}$ typ（780–804 mV @ 25°C）及 p.16 式(1)：$R_{1,\text{eff}}=41.2\text{k}\parallel 5.11\text{M}=40.87\text{k}\Omega \Rightarrow V_{OUT,CORE}=5.0068\text{ V}$ | 0A `5.007V` / 1A `4.989V`（含 L2 DCR），空载/满载及 L2 旁路均居中 ±0.5%；仍需逐板实测用 `R1P_TRIM`(降压)/`R2P_TRIM`(升压) 微调 |
| **`R_SNUB = 4.75 Ω`**（`FRC0603F4R75TS` / `C5126125`） | 采购规则强制 1% E96，禁止 4.7Ω E24；搭配 `220pF C0G` 稳态损耗仅 `13 mW` | 100% 满足采购合规且阻尼性能一致 |
| **`L2 = XAL4020-102MEC` 走自购/样品 + `R_L2_BYP=0Ω` 兜底** | 采购规则明确 Coilcraft 不进普通采购表；13.25 mΩ 满载仅降 13.25 mV，配 `10µF` 截止 ~58 kHz 衰减 410 kHz 纹波 ~34 dB | 不触碰普通表红线；即便样品未到也可焊 0Ω 跳线零改板运行 |
| **`U1` 旋转 `180°` + `Pin 4` 外扩铜/9 热过孔（无底部 EP）** | `MP4420A.pdf` p.20 TSOT23-8 封装图无底部 EP；V4.1.126 实测焊盘 `rot=180°` 时 1–4 脚在左、8–5 脚在右，匹配 p.18 Fig.6 | `C_IN3` 距 `IN/GND` 仅 ~1.2 mm，`SW` 向下直入 `L1.1`，`FB` 向上直入 `RT`（`<2.2 mm`）完全隔离 |

---

## 4. 怎么验证（给李沛阳）

### 4.1 打开工程

1. 使用 **嘉立创 EDA 专业版 V4.1.126**；
2. 打开 [`hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.eprj3`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.eprj3)（或 [`SilentFlow_SCH_WZL_v2.eprj3`](../hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.eprj3)，两者均包含同一版已摆位 `PCB1` 与原理图 `P1`）；
3. 打开后可见 `Schematic1 / P1`（完整 v2 原理图）与 `PCB1`（4 层、`30×24 mm` 板框、54 颗已摆位元件 + 完整蓝线飞线 + 4 个 M2.2 孔 + 12 颗 `Ø1.2 mm` 圆形测试焊盘 + `Document` 层 15×15 核心框）；
4. 本机**关闭软件后从干净目录冷启**实测 `WZL_v2_执行单.md` §5 官方探针输出（`pcbs.length === 1`、`schematics.length === 1`）：

```json
{
  "pcbs": [
    {
      "itemType": "PCB",
      "uuid": "5c0c42dd4a72b01c",
      "name": "PCB1",
      "parentProjectUuid": "90a7c88012d8c7a939b698c5f8df35ea78a4def78ba50d740eed5aebc028a985",
      "parentBoardName": "Board1"
    }
  ],
  "schematics": [
    {
      "titleBlockData": {},
      "showTitleBlock": true,
      "itemType": "Schematic Page",
      "uuid": "5ae57f84c2ce8937",
      "name": "P1",
      "parentSchematicUuid": "12fdb7f1580a99c6"
    }
  ]
}
```

### 4.2 跑检查

```bash
python tools/check_netlist.py --netlist hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.net --strict
python tools/check_netlist.py --netlist hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.net --strict --include-testpoints
python tools/check_repo.py --strict
python -m unittest discover -s tools/tests -v
```

> 本地 Python 3.14 实测结果：`check_netlist.py --strict`（75/75 装配脚，103 总脚）**PASS**、`--include-testpoints`（87/87 脚）**PASS**、`check_repo.py --strict` **0 errors / 0 warnings**、`unittest` **9/9 OK**。

### 4.3 重点看什么

- **15×15 核心框**：看 [`SilentFlow_PCB_WZL_v2.png`](../hardware/pcb/SilentFlow_PCB_WZL_v2/SilentFlow_PCB_WZL_v2.png) 灰色框内所有 26 颗核心器件（实测焊盘外包络 `14.44×14.52 mm`）；
- **J2/J4 与极性**：左缘 `J2 (VIN 12V, +上/-下)`、右缘 `J4 (VOUT 5V/1A, +上/-下)`，无 `J1/J3`；
- **布线参考**：对照 [`布线参考_WZL_v2.png`](../hardware/pcb/布线参考_WZL_v2.png) 与 [`连线与走线说明_WZL_v2.md`](../hardware/pcb/连线与走线说明_WZL_v2.md) 检查 19 网路径、线宽与过孔规划；
- **12 颗 `Ø1.2 mm` 测试点**：全在上下板边核心区外，实板已叠 `1.2 mm` 顶层圆形探针焊盘。

---

## 5. 风险 / 需要李沛阳确认

| 风险 | 影响 | 我的建议 | 需要确认 |
|---|---|---|---|
| **4 层板 vs 2 层板** | 叠层决定布线方式与打样选项 | 强烈建议采用 **4 层板**（嘉立创免费、L2 完整地距顶层 0.21 mm、热阻匹配手册） | 请确认接受 4 层免费打样方案 |
| **`R1P` 改 `5.11M (C407678)`** | 影响普通立创采购表第 9 行（替换 v1.1 的 `1.91M C477599`） | 建议采用 `5.11M`，填表前人工在立创确认 `C407678` 库存（备选 YAGEO `C477744`） | 请确认同步更新团队采购表 |
| **`L2` 样品/自购进度** | 若赛前拿不到 `XAL4020-102MEC` 需切兜底 | 先申请 Coilcraft 样品或自购；未到位直接焊 `R_L2_BYP=0Ω` 无缝兜底 | 请确认样品申请分工 |
| **12 颗测试点叠加 `1.2mm` 顶层焊盘** | 在原 `Test-Point-0.5mm` 中心叠加了同网络 `1.2mm` 圆形 SMD 焊盘，实际布线时可留意 DRC 是否提示同网重叠焊盘 | 若阶段二 DRC 对同网重叠焊盘报提示，直接将 `TP_*` 封装替换为自建 `1.2mm` 单焊盘封装即可 | 阶段二布线跑 DRC 时顺手确认 |

---

## 6. 下一步

> 交付前逐项过 [`v2_最终交付清单.md`](v2_最终交付清单.md)；任何一项未过 = 未交付。

1. 等待李沛阳审阅 `feat/wzl-v2` 的阶段一成果（原理图 `P1` + 可打开 `PCB1` 摆位工程、坐标、布线参考图与工作说明）；
2. 确认上述 3 项决策后，进入阶段二：在 `SilentFlow_PCB_WZL_v2.eprj3` 中按 `布线参考_WZL_v2.png` ①→⑦ 完成手工布线、铺铜、过孔与 **DRC = 0**；
3. 导出 Gerber / 3D 渲染图，截取 PCB 图提交 MPS 申请表（`U1/L1` 各 3 颗），并按批次提交普通立创采购表。

---

## 7. 变更记录

| 日期 | commit | 做了什么 | 状态 |
|---|---|---|---|
| 2026-12-09 | `22e63f2` | 提交 v2 原理图（V4.1.126）、0 碰撞坐标 CSV、独立布板指导、布局核算、逐网连线说明、布局 SVG/PNG、合规 BOM 与分流说明 | 阶段一初版 |
| 2026-12-09 | `123c571` | 合并 `origin/main`（`856f44c`、`e643094`）同步范围调整与工作说明模板 | 合并完成 |
| 2026-12-09 | `37575c1` | 补齐可打开 V4.1.126 PCB 摆位工程 `SilentFlow_PCB_WZL_v2.eprj3`、可视化 `布线参考_WZL_v2.svg/png` 及本工作说明（后发现 `P1` 缺失 `META`/未挂入 `Schematic1`） | 阶段一初版（已修复） |
| 2026-12-09 | `caff721` | 合并 `origin/main`（`c4c8cf7`、`f9424a9`）同步 `WZL_v2_执行单.md` 与 `v2_最终交付清单.md` | 合并完成 |
| 2026-12-09 | 本次提交 | **根治修复 P0 工程结构**：V4.1.126 原生挂载 `P1` 至 `Schematic1`（28/28 符号与器件 0 缺失、原生替换 54 个 NetPort/GND、恢复 `R1P` 正常装配、ERC 0 错）；同步未布线 `PCB1`（54 器件 1:1 坐标、0 碰撞、蓝色飞线清晰可见、15×15 实测 `14.41×14.44 mm`）；冷启验证 `pcbs.length=1` 且 `schematics.length=1`；另独立附赠 [`SilentFlow_PCB_WZL_v2_布线参考版/`](../hardware/pcb/SilentFlow_PCB_WZL_v2_布线参考版/README.md) 供参考 | **阶段一完成（通过清单自检）** |

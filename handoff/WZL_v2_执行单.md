# WZL v2 执行单（按顺序做，做完再交付）

> 接手：王政淋（Codex） · 验收：李沛阳 · 2026-12-09
> **本执行单是顺序；[`v2_最终交付清单.md`](v2_最终交付清单.md) 是门槛。**
> 任何一项没过，不要提交、不要在留言板写“完成”。

## 0. 准备

1. `git fetch origin`，在 `feat/wzl-v2` 上 `git merge origin/main`，确保包含最新 `main`（至少 `c4c8cf7`）。
2. 读：
   - [`v2_重做任务书.md`](v2_重做任务书.md)
   - [`v2_最终交付清单.md`](v2_最终交付清单.md)
   - [`WZL_v2_工作说明.md`](WZL_v2_工作说明.md)
   - 本执行单
3. 工具：嘉立创 EDA 专业版 **V4.1.126**；本轮只交**本地可打开工程**，不要上传李沛阳账号。

## 1. 先修工程结构（当前唯一 P0）

现在 v2 的 `P1` 页没挂进 `Schematic1`，`getAllSchematicPagesInfo()` 是空的。必须：

- [ ] 在 **GUI** 里把 `P1` 页面真正挂到 `Schematic1` 下（不要只改 `.eprj3` JSON，打开会被重置）；
- [ ] 同一个 `.eprj3` 里同时有 `P1` + `PCB1`；
- [ ] `getAllSchematicPagesInfo()` 非空；
- [ ] `getAllPcbsInfo()` 非空；
- [ ] 关软件，复制工程到**新文件夹**，重新打开：P1、PCB1 仍能双击打开；
- [ ] 工程树截图（P1 + PCB1 都在）。

## 2. 原理图 P1

- [ ] P1 能打开、能编辑，不是空页；
- [ ] 内容为 v2：`R1P=5.11M (C407678)`、`R_SNUB=4.75Ω (C5126125)`、只留 `J2/J4` 2.54mm，无 J1/J3；
- [ ] DNP/测试点标注正确；
- [ ] ERC：0 fatal / 0 error；warning 逐条解释；
- [ ] 网表两条检查都 PASS：

```bash
python tools/check_netlist.py --csv hardware/schematic/电气连接表.csv \
  --netlist hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.net --strict
python tools/check_netlist.py --csv hardware/schematic/电气连接表.csv \
  --netlist hardware/schematic/SilentFlow_SCH_WZL_v2/SilentFlow_SCH_WZL_v2.net --strict --include-testpoints
```

- [ ] P1 整页截图、ERC 截图、两条命令输出。

## 3. PCB1 摆位

- [ ] PCB1 能打开，能看到蓝色飞线/ratsnest；
- [ ] 54 个 v2 器件全部摆好；含 DNP；
- [ ] 4 个 M2.2 安装孔；
- [ ] 12 个 1.2mm 测试点焊盘；
- [ ] 没有 J1/J3；
- [ ] 板框 30.0×24.0mm，4 层 `JLC04161H-7628`；
- [ ] 15×15 核心框 `(7.50,4.50)→(22.50,19.50)`，实测 ≤15.00mm；
- [ ] 坐标/旋转与 `布局坐标_WZL_v2.csv` 1:1；
- [ ] 丝印 `VIN 12V`、`VOUT 5V/1A`、`+/-`、`v2`；
- [ ] **不要求实际铜箔布线**；不布线不扣分；实布才要求 DRC 0/Gerber/3D。

证据：工程树截图、PCB1 整板截图（飞线可见）、`getAllPcbsInfo()` 输出、15×15 实测截图。

## 4. 布线参考 + 文档

- [ ] `hardware/pcb/布线参考_WZL_v2.svg` + PNG：19 网路径/层/线宽/过孔/回流；
- [ ] `hardware/pcb/布局示意图_WZL_v2.svg` + PNG；
- [ ] `hardware/pcb/布局坐标_WZL_v2.csv`；
- [ ] `hardware/pcb/布板指导_WZL_v2.md`；
- [ ] `hardware/pcb/连线与走线说明_WZL_v2.md`；
- [ ] `hardware/bom/BOM_WZL_v2.csv`；
- [ ] `hardware/bom/采购与MPS说明_WZL_v2.md`；
- [ ] `handoff/WZL_v2_工作说明.md` 填完。

## 5. 交付前自检（必须做）

1. 干净重开：关 EDA，复制工程到新目录，重新打开；P1/PCB1 都能点开。
2. 在 EDA 里跑 API 探针，把输出贴到工作说明：

```javascript
await eda.dmt_Project.waitForReady();
const project = await eda.dmt_Project.getCurrentProjectInfo();
const boards = await eda.dmt_Board.getAllBoardsInfo();
const pcbs = await eda.dmt_Pcb.getAllPcbsInfo();
const schematics = await eda.dmt_Schematic.getAllSchematicPagesInfo();
return { project, boards, pcbs, schematics };
```

必须 `pcbs.length >= 1`、`schematics.length >= 1`。

3. 仓库检查：

```bash
python tools/check_repo.py --strict
python -m unittest discover -s tools/tests -v
git diff --check
```

4. 两条 `check_netlist` 都 PASS。
5. 工作说明写清 commit、截图、命令输出、未完成项。
6. 留言板写“阶段一完成 + commit + 证据路径”。

## 6. 提交

- [ ] `git add` 所有交付物 + 工作说明；
- [ ] commit：`hw: WZL v2 阶段一（可打开 P1+PCB1 摆位工程/布线参考/工作说明）`；
- [ ] push `feat/wzl-v2`；
- [ ] **不要合并 main**；不要上传李沛阳账号；等验收。

## 7. 失败示例

出现任意一条就不算交付：

- 只给 PDF/PNG，没有 P1 页；
- P1 空页/灰的；
- 只给 PCB 工程，原理图打不开；
- 独立 `PCB1.epcb2`；
- `getAllSchematicPagesInfo()` 或 `getAllPcbsInfo()` 为空；
- v1.1 原理图 + v2 PCB 拼接；
- 54 器件少件、DNP/TP 缺失；
- 坐标与 PCB 对不上；
- 没有布线参考/工作说明；
- 没布线却写 DRC 0/Gerber。

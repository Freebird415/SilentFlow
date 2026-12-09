# Codex 提示词 · SilentFlow 原理图

> **v1 历史提示词：不要直接复制给 WZL。**
> v2 入口：[`v2_重做任务书.md`](v2_重做任务书.md) · [`WZL_v2_执行单.md`](WZL_v2_执行单.md) · [`v2_最终交付清单.md`](v2_最终交付清单.md)

> 把下面整段复制给王政淋的 Codex。
> 前提：Codex 能读仓库、能操作嘉立创 EDA 专业版；如果只能生成文本/图片，不要让它冒充工程。

```text
你接手 SilentFlow（无澜）项目的原理图绘制。

项目：2026 芯生杯电源赛道，MPS MP4420A，12V DC 输入，5V/1A 输出。
仓库：Freebird415/SilentFlow（private，你已有 collaborator 权限）。
你的分支：feat/schematic-wzl。

第一步，先读这些文件，按顺序：
1. handoff/README.md
2. handoff/原理图任务卡.md
3. handoff/绘图注意事项.md
4. hardware/schematic/完整电气设计_20261209.md
5. hardware/schematic/电气连接表.csv
6. hardware/bom/BOM_基准版.csv
7. hardware/schematic/ERC检查清单.md
8. 参考资料/原文件/MP4420A.pdf
9. handoff/验收清单.md

任务：
用嘉立创 EDA 专业版 V4.1.126 新建工程
hardware/schematic/SilentFlow_SCH_WZL_v1.0/，
按《完整电气设计》和《电气连接表.csv》画一张 MP4420A 12V→5V/1A 原理图。

硬性要求：
- 芯片只能是 MP4420A，不要换芯片。
- 不要改拓扑、不要改器件值；发现冲突先停下来问，不要自己拍。
- 新建工程，不要继续修 hardware/schematic/SilentFlow_SCH_20261209/；
  旧工程 v0.1/v0.2/v0.3/v1.1 都是失败稿，只作反面教材。
- U1 八个脚间距只有 10，不要把标签/电源符号贴在引脚上；
  先扇出 40–80 单位，再放标签；两条扇出线不要交叉。
- 块内尽量实际连线；VIN/GND/VOUT/VCC 用电源符号；
  EN/PG/FB/SW 等跨块信号用网络标签；标签放在导线末端。
- 导线交叉在嘉立创 Source 层可能被当连接；能绕就绕，不能绕就用标签跨块。
- D2.NC 标 No-Connect。
- 只留 `J2/J4` 2.54mm 排针；`J1/J3` 5.08mm 端子已删除，不要再画。
- DNP 不装配：FB1、C_IN4、R1P_TRIM、R2P_TRIM、C_FF、C_EN、R_FB_B、R_L2_BYP。
- R_FB_A、R_FB1_BYP 是 0Ω 装配。

交付到 hardware/schematic/SilentFlow_SCH_WZL_v1.0/：
- .eprj3 工程源
- P1.esch2 页面源
- PDF
- PNG
- Protel2 .net
- BOM .csv
- ERC_报告.md

验收（必须全部满足）：
1) ERC 0 error；warning 逐条解释。
2) 运行：
   python tools/check_netlist.py --netlist <你的.net> --strict
   必须输出 RESULT: PASS。
3) 运行：
   python tools/check_repo.py --strict
   python -m unittest discover -s tools/tests -v
   必须通过。
4) PDF/PNG 能看清位号、值、网络名。
5) GND 不能混入 FB/SW/VIN；VIN 不能混入 D1.A/Q1.D；
   SW/BST/EN/FB 不能互相并；C_IN/C_OUT 不能两个脚都进 GND。

Git：
git pull
git switch -c feat/schematic-wzl
git add hardware/schematic/SilentFlow_SCH_WZL_v1.0 handoff
git commit -m "hw: 王政淋原理图 v1.0（ERC 0/网表待审）"
git push -u origin feat/schematic-wzl
然后开 PR 给李沛阳审；不要直接覆盖 main。

如果你不能操作嘉立创 EDA GUI，只能生成图片/文本：
立刻停下来，向李沛阳报告“无法导出 .eprj3/.net”，不要用截图或假工程冒充交付。
```

## 使用说明

- 先让 Codex 读仓库，不要只贴这一段；它必须看 CSV。
- 要求它**每画完一个功能块就导出网表**跑一次检查，不要全画完再看。
- 如果 Codex 生成的是 KiCad/Altium 工程，只能当参考；最终必须在嘉立创 EDA 专业版重画并导出 `.eprj3`/`.net`。
- 交付前让 Codex 把 `check_netlist.py` 的完整输出贴出来；不是 `PASS` 就不算完成。

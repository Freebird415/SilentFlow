# pcb —— PCB

> 放 EDA PCB 源文件、布局图、DRC 报告、层叠/工艺说明、3D 渲染。
> 当前状态：**空**（尚未开始 PCB）。
>
> 最后更新：2026-11-15 · v1.0

## 放什么

| 文件 | 说明 |
|---|---|
| `SilentFlow_PCB_vX.Y.<eda>` | EDA PCB 源文件 |
| `SilentFlow_PCB_vX.Y.pdf` | 布局/走线 PDF（评审/报告用） |
| `SilentFlow_3D_vX.Y.png` | 3D 渲染/装配示意 |
| `DRC_vX.Y.md` / 截图 | DRC 结果与处理记录 |
| `stackup_vX.Y.md` | 层叠/板厚/铜厚/工艺（如需要） |

## 不放什么

- Gerber/钻孔/坐标 → `../release/vX.Y/`。
- 原理图 → `../schematic/`。
- EDA 自动保存/缓存 → `.gitignore` 已忽略。

## 命名

```text
SilentFlow_PCB_v0.1.epro2
SilentFlow_PCB_v0.1.pdf
SilentFlow_3D_v0.1.png
DRC_v0.1.md
```

## 布局检查清单

- [ ] Hot loop 小；输入电容紧贴 VIN/GND。
- [ ] SW 节点受控；不要大面积铺铜。
- [ ] 电感 → 输出电容 → 负载路径短而宽。
- [ ] FB 走线远离 SW/电感；采样点在输出电容之后。
- [ ] 功率地/信号地单点汇合。
- [ ] 热焊盘/热过孔按 datasheet。
- [ ] 线宽/过孔载流足够（1A）。
- [ ] 输入/输出接口、测试点、丝印、版本。
- [ ] DRC 0 error；警告逐条评估。
- [ ] Gerber 逐层检查；钻孔对齐。

## 尺寸/工艺待定

- [ ] 板子外形/尺寸：整板可 30×25mm 左右；**DCDC 核心（MP4420A+外围）压进 15×15 才满分**（不含防反接/接口）。
- [ ] 层数/板厚/铜厚/阻焊/表面处理。
- [ ] 安装孔/拼板/工艺边。
- [ ] 最小线宽/间距/过孔（按板厂能力）。

## 相关文档

- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 接口与测试点：[`../接口与测试点.md`](../接口与测试点.md)
- 发布包：[`../release/README.md`](../release/README.md)
- BOM：[`../bom/README.md`](../bom/README.md)

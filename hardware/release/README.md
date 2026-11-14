# release —— 打样/发布包

> 放每个版本的 Gerber、钻孔、坐标、BOM、装配图、发布说明与校验信息。
> 当前状态：**空**（尚未打样）。
>
> 最后更新：2026-11-15 · v1.0

## 目录约定

```text
release/
└── vX.Y/
    ├── SilentFlow_vX.Y_gerber.zip
    ├── SilentFlow_vX.Y_drill.zip
    ├── SilentFlow_vX.Y_BOM.csv
    ├── SilentFlow_vX.Y_CPL.csv
    ├── SilentFlow_vX.Y_assembly.pdf
    ├── SilentFlow_vX.Y_release_notes.md
    └── SHA256SUMS.txt
```

## 发布说明（release notes）模板

```markdown
# SilentFlow vX.Y 发布说明

- 日期：
- 板厂/工艺：
- 层数/板厚/铜厚/表面处理：
- 尺寸：
- 变更点（相对上一版）：
- 已知问题：
- 测试状态：
- 文件清单/校验：
```

## 打样前检查

- [ ] 原理图/PCB/BOM 版本一致。
- [ ] ERC/DRC 通过。
- [ ] Gerber 逐层检查；钻孔/层对齐。
- [ ] 板厂工艺/尺寸/拼板确认。
- [ ] BOM 完整；替代料/封装核对。
- [ ] 坐标文件与 PCB 一致。
- [ ] 测试点/接口/丝印可读。
- [ ] 旧版保留；新版号/日期。

## 发布后记录

- [ ] 打样订单号/日期/数量/板厂。
- [ ] 到货检查（外观/尺寸/丝印/阻抗如需要）。
- [ ] 焊接/上电/测试结果链接。
- [ ] 问题/返修/下一版计划。

## 相关文档

- PCB：[`../pcb/README.md`](../pcb/README.md)
- BOM：[`../bom/README.md`](../bom/README.md)
- 硬件设计规范：[`../../docs/硬件设计规范.md`](../../docs/硬件设计规范.md)
- 交付与开源：[`../../docs/交付与开源.md`](../../docs/交付与开源.md)

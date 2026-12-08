# tools —— 仓库工具

> 跑自检、写测量/分析脚本前读本文件。
> 原则：**工具只做可复现的事**；原始数据只读，派生数据另存；不把密钥/本机路径写死。
>
> 最后更新：2026-12-09 · v1.1

## 现有工具

### `check_repo.py`

仓库自检：

- 必备文件是否存在；
- Markdown 相对链接是否有效；
- 是否跟踪了疑似秘密文件；
- 是否跟踪了构建/EDA/编辑器临时产物；
- 是否有 >20MB 文件（>5MB 警告）；
- 是否有 `{{...}}` 占位符；
- 文本是否 UTF-8；
- 源码中是否有 TODO/FIXME（警告）。

```bash
python tools/check_repo.py
python tools/check_repo.py --links-only
python tools/check_repo.py --strict
```

退出码：`0` 无 error；`1` 有问题；`2` 无法运行。`--strict` 时 warning 也算失败。

### `check_netlist.py`

对比 EasyEDA/Protel2 网表与 [`../hardware/schematic/电气连接表.csv`](../hardware/schematic/电气连接表.csv)：

```bash
python tools/check_netlist.py --netlist path/to/SilentFlow.net --strict
```

- 默认忽略 DNP 行和 `TP_*` 测试点；`--include-testpoints` 可要求测试点；
- 检查 missing / wrong net / multiple nets / extra pins / 关键网络成员；
- 输出 `RESULT: PASS` 才算网表对齐；交接验收必须贴完整输出。

## Windows 一键脚本

| 脚本 | 用途 |
|---|---|
| `拉取.bat` | 开工前与 GitHub 私有仓同步；有本地未提交改动会先警告 |
| `提交.bat` | 先跑仓库自检 → 选提交类型 → commit → push；失败会提示 |
| `工具箱.bat` | 菜单：自检 / 单元测试 / git 状态 / 打开文档 / GitHub |

> 三个脚本按约定为 **GBK 编码 + CRLF**；`tools/tests/test_bat_scripts.py` 会校验。改动后不要用 UTF-8 另存。

## 计划中的工具（按需添加）

| 工具 | 用途 | 触发条件 |
|---|---|---|
| `analyze.py` | 从测试 CSV 计算效率/精度/纹波统计，输出 Markdown 表 | 测试数据格式确定后 |
| `scpi_*.py` | 程控电源/电子负载/万用表采集 | 仪器型号/接口确定后 |
| `plot_*.py` | 效率曲线/温升曲线/纹波图 | 有数据后 |
| `bom_check.py` | BOM 与原理图/PCB 位号一致性检查 | BOM 稳定后 |

> 新增依赖要写进 `requirements.txt` 并在本文件说明；优先标准库。

## 数据约定

- 原始数据：`logs/`（本机，不入库）。
- 清洗后的数据：`test/data/`（入库，单文件 <5MB）。
- 报告：`test/reports/`。
- CSV 列定义见 [`../test/data/README.md`](../test/data/README.md)。
- 不修改原始文件；派生数据用新文件名，并在报告里注明来源。

## 脚本约定

- 输入/输出路径用参数，不写死本机绝对路径。
- 失败要给出可读错误，不要静默跳过。
- 单位写在列名/表头（`vin_v`、`iout_a`、`vout_v`、`temp_c`）。
- 输出 Markdown/CSV，便于直接贴进报告。
- 不把仪器序列号、账号、密钥写进仓库；必要时脱敏。

## 相关文档

- 测试取证：[`../docs/测试与取证.md`](../docs/测试与取证.md)
- 工具链：[`../docs/工具链与环境.md`](../docs/工具链与环境.md)
- 文档维护：[`../docs/文档维护.md`](../docs/文档维护.md)

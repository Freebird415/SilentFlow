# test/data —— 测试数据

> 放**清洗后的、可入库的**测试数据（CSV）。原始数据放 `../../logs/`（本机，不入库）。
> 单文件 <5MB；超过就降采样/分段/放外部存储。
>
> 最后更新：2026-11-15 · v1.0

## 命名

```text
T01_startup_0A_YYYYMMDD.csv
T03_sw_1A_YYYYMMDD.csv
T04_ripple_0p5A_YYYYMMDD.csv
T05_accuracy_YYYYMMDD.csv
T06_efficiency_YYYYMMDD.csv
T07_thermal_1A_15min_YYYYMMDD.csv
```

## 通用列（按测试类型裁剪）

| 列 | 单位 | 说明 |
|---|---|---|
| `test_id` | — | T01…T11 |
| `timestamp` | ISO 8601 | 采样时间 |
| `vin_v` | V | 输入电压 |
| `iin_a` | A | 输入电流 |
| `vout_v` | V | 输出电压 |
| `iout_a` | A | 输出电流/负载 |
| `load_a` | A | 设定负载 |
| `temp_c` | °C | 温度（如适用） |
| `ripple_mvpp` | mVpp | 输出纹波 |
| `fsw_khz` | kHz | 开关频率（如适用） |
| `notes` | — | 条件/异常 |

## 元数据

每个 CSV 配一个同名 `*_meta.md`（或把元数据写在报告里），记录：

- 板号/硬件版本/原理图/PCB/BOM 版本；
- 仪器型号/序列号/量程/校准状态；
- 接线/测量点；
- 环境（温度/湿度/风况/板子方向）；
- 样本量/采样率；
- 数据来源（原始文件路径）；
- 处理步骤（清洗/降采样/剔除）。

## 数据完整性

- 原始数据只读；不要覆盖。
- 清洗后的数据另存；在 `_meta.md` 写处理步骤。
- 不手改数据点；异常值保留并标注，不要“为了好看”删掉。
- 单位写在列名；不要混用 mV/V、mA/A。

## 隐私/秘密

- 仪器序列号如敏感可脱敏；
- 不提交账号/密钥/个人信息。

## 相关文档

- 测试方法：[`../../docs/测试与取证.md`](../../docs/测试与取证.md)
- 测试计划：[`../plan/测试计划.md`](../plan/测试计划.md)
- 报告：[`../reports/README.md`](../reports/README.md)
- 原始日志：[`../../logs/README.md`](../../logs/README.md)

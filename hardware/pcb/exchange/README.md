# 嘉立创工程交换目录

> 2026-12-09 起，双方互传嘉立创工程统一用 **`.epro2`**。
> 不再发 `.eprj3` 文件夹、自己压的 `.zip`、或单独的 `.epcb2`。

## 规则

1. 嘉立创 EDA 专业版里 **另存为 / 导出 `.epro2`**；
2. 文件放本目录：

```text
hardware/pcb/exchange/
```

3. 命名：

```text
SilentFlow_<内容>_<YYYYMMDD>.epro2
```

例如：

```text
SilentFlow_PCB_2L_20261209.epro2
SilentFlow_PCB_2L_routed_20261210.epro2
```

4. 每次上传：
   - `git add` 该 `.epro2`；
   - commit 说明内容/日期；
   - 在 [`../../../handoff/留言板.md`](../../../handoff/留言板.md) 写“谁、什么内容、commit”；
   - 对方 `git pull` 后直接双击/导入 `.epro2`。

## 已有文件

| 文件 | 内容 | 来源 |
|---|---|---|
| [SilentFlow_v3_2L_v2_final_20261223.epro2](SilentFlow_v3_2L_v2_final_20261223.epro2) | **v3 两层板 v2 最终工程**：R_LED 为 8.3 kΩ，反馈取自 VOUT_CORE。按实物配置归档。 | 2026-12-23 |
| `SilentFlow_v3_2L_v2_20261214.epro2` | v3 两层板 v2 评审版（历史归档）：R_LED 为 1 kΩ，反馈取自 VOUT_CORE。 | 2026-12-14 |
| `SilentFlow_v3_2L_20261214.epro2` | v3 两层板 v1（第 1 轮复核对象，历史归档） | 2026-12-14 |
| `ProPrj_SilentFlow_PCB_WZL_v2_2026-12-10_v2.epro2` | 修改后 v2（历史归档） | 2026-12-10 |
| `ProPrj_SilentFlow_PCB_WZL_v2_2026-12-10_fixed.epro2` | 修改后 v1（P0 修正版，历史归档） | 2026-12-10 |
| `ProPrj_SilentFlow_PCB_WZL_v2_2026-12-10.epro2` | 上一版（WZL v1 P0 评审对象，历史归档） | 2026-12-10 |
| `ProPrj_SilentFlow_PCB_WZL_v2_2026-12-09.epro2` | 更早版本（历史归档） | 2026-12-09 |

## 打开方式

- 嘉立创 EDA 专业版 V4.1.126；
- `文件 → 打开` 或 `导入专业版工程`；
- 选 `.epro2`；
- 保存到个人工作区。

> `.epro2` 是单文件工程包，比 `.eprj3` 文件夹 + zip 更适合互传。

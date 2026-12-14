# incoming —— WZL v3 交付入口

> 这里只放王政淋的 v3 重画交付；审核通过后再决定是否合并 main。
> 任务书：[`../../../handoff/v3_重画交接.md`](../../../handoff/v3_重画交接.md)

## 期望文件

```text
SilentFlow_SCH_WZL_v3.epro2        可打开工程（优先 .epro2）
SilentFlow_SCH_WZL_v3.pdf          原理图 PDF
SilentFlow_SCH_WZL_v3.net          网表
SilentFlow_SCH_WZL_v3_BOM.csv      BOM（只含现有元件）
ERC_报告_v3.md                     ERC 结果
WZL_v3_工作说明.md                 做了什么/没做什么/决策/风险/下一步
```

可选：

```text
布局坐标_WZL_v3.csv                如果同时给摆位
```

## 不要放

```text
不要单独 PCB1.epcb2
不要 .eprj3 文件夹/zip
不要只交 PNG/PDF 没有工程
不要含 0Ω / 测试点 / DNP 的旧结构
```

## 交付前自检

```text
[ ] 干净目录能打开，原理图页非空
[ ] ERC 0 error
[ ] 网表与连接表一致
[ ] BOM 只含现有元件
[ ] 0402 只允许两个 20Ω（R_BST/R_SNUB）
[ ] 除 J2/J4 外全部进 15×15，双面
[ ] 500Ω/1k 电位器参与 FB
[ ] 防反接 + LED 保留
[ ] 两级滤波
[ ] 无 via-in-pad（例外说明）
[ ] WZL_v3_工作说明.md
```

交付后：

```text
1. commit + push 到 feat/wzl-v3
2. 留言板写“v3 原理图已交”+ commit
3. 等李沛阳审核，不要直接推 main
```

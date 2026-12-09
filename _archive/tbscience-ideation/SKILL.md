---
name: tbscience-ideation
description: Use when inventing or repairing a TB-Science Harbor task package for CosmosForge (new task, converting a tier-B package, or fixing a review failure), or when handing the ideation pipeline to another person. One taxonomy only: five routes A / A' / B / C plus one difficulty lever, the seven steps, the three gates, and the measured pass rates.
---

# tbscience-ideation

把一道题从「有个想法」做到「平台四项检查全过」的固定流程。
流程本身不分学科，换题源不用换流程。

**先看结论**：路线之间实测通过率差 3 倍以上（按证书精度判误差 67%，已有机制合成数据 21%）。
所以第一步不是写代码，是选对路线。A′ 的两种做法共用同一套工程流程；D 至今 0 通过，别投人；
最后一行的「机制解释与选择」不是材料，是加难手段，四条路线都能叠。

## 一、六行路线，一套编号（与文档第二节逐字一致）

| 编号 | 做法 | 数据从哪来 | 出题数 | 通过率 |
|---|---|---|---:|---:|
| A | 按证书精度判误差 | 公开标准或证书写明允许误差与换算规则（OIML R 111、CIPM-2007），读数按规则生成 | 3 | **67%** |
| A′ | 公开记录切掉后半段 | 真实公开记录，只发窗口那一段（本批还没有这种） | 4 | 25% |
| A′ | 用论文附表重延伸研究 | 论文补充材料里的「条件 × 响应」表 | （计入上行） | 25% |
| B | 预算内买观测 | 生成器 + 按次收费的实验台（compose 第二容器） | 64 | **53%** |
| C | 已有机制合成数据 | 机制取自公开文献/手册的方程，参数用公开数据标定 | 139 | 21% |
| D | 改造现成题库 | AlgoTune、竞赛题 | 0 | 0% |
| — | 机制解释与选择（加难） | 不提供材料，叠在上面任意一种上 | — | — |

本批 58 个交付包里没有真正的 A′：README 里点名 USGS／Zenodo 的包，多数是拿公开参数标定模拟，
应算 C。写题源时不要拿模拟的凑 A′ 的例子。

两条硬规矩：

1. **C 的机制不能是造题人自己拟合出来的。** 真值必须由公开方程生成，
   否则评分就变成「猜作者的模型」，谁写得像谁得分。
2. **有独立材料（证书/站点表/SOP）的题，评审才认它是「真科研」。**
   creep-regime-extrapolation 有 241 行数据仍被判「太薄」，就是因为它没有任何材料。

## 二、七步流程（与文档第三节逐行对应）

每步只回答三件事：谁做、做什么、什么算过。

| 步 | 谁做 | 什么算过 |
|---|---|---|
| 1 找数据源 | 人 | 说得出具体职业+具体决定；有 1 份独立材料；窗口 ≥50 行、≥2 个测量单元、待预测 ≥24 个 |
| 2 要模型做什么 | 人 | 窗口内形状比 ≤1.5；窗口外错机制 ≥1.6 倍门槛 |
| 3 题包的形状 | 脚本 | 本机参考解 1、空解 0；交付文件写进 `artifacts` |
| 4 四条作答路径 | 脚本 | **必须 1 / 1 / 0 / 0** |
| 5 定门槛 | 脚本 | 参考 ≤0.4、独立正确 ≤0.6、错机制 ≥1.6、最优常数 ≥1.2（都是门槛的倍数） |
| 6 写说明 | 脚本 | 校准表从 `controls.json` 渲染；重渲零变更 |
| 7 送审 | 脚本 | 三道闸门全过才提交 |

第 1、2 步是人判，判据见 [checklist/SPEC-CHECK.md](checklist/SPEC-CHECK.md)。
判不了就停案，写三行：**卡在哪一问 / 缺什么 / 补什么能复活**。

## 三、三道闸门

### 闸门 1：校准表不许手抄

```bash
python tools/render_docs.py <package>          # 写入 README（tools 指本 skill 目录）
python tools/render_docs.py <package> --check  # CI 用：会变更就退出 1
```

把探针实测的四条误差渲染成表格塞进 `## Verification`。
不这么做的代价实测过：58 个交付包里 29 个栽在「验证说明」、28 个栽在「难度说明」，
根因全是数字靠手抄、抄漏就退一轮。

表就是四行：参考解、另一条正确解、错机制、最优常数，每行给实测误差和「占门槛的倍数」。
真实样例（`titration-endpoint-indicator-error`，门槛 0.06 mL、噪声 0.03 mL）：
参考 0.15×、独立 0.15×、错机制 2.14×、最优常数 11.82×。
README 还要写清「边界被什么顶在那里」——证书题写是哪条证书指标，只有数据题写是哪列观测。
写不出这句，评审判验证说明不合格。

### 闸门 2：可见性双向检查

```bash
python tools/visibility_check.py <package>     # 本 skill 目录下
```

- **多给**：机制名或真值出现在 AI 能看到的文件里 → 泄题。
- **少给**：题面靠「证书写明……」但容器里根本没证书 → 无解。
  `stray-light` 就栽在这一类，评审判「只能靠猜」。

退出码 1 表示有错，送审脚本会因此拒发。

### 闸门 3：找数据源否决（人判）

见 [checklist/SPEC-CHECK.md](checklist/SPEC-CHECK.md)。不满足就停案，别打包。
**这条故意不写程序**：判断「太薄」需要知道真实实验长什么样，程序判不了。

## 四、送审

一条命令跑完三道闸门：powershell -File verify.ps1 -Package <package>（Linux：ash verify.sh <package>）。


```bash
python tools/tb200b/send.py <stage-dir> <label> [task-name]   # 在仓库根目录执行
```

- 默认走 k8s（80 个槽位，30–40 分钟出结果）。
- 包里有 `environment/docker-compose.yaml` 就**只能**走 docker（8 个槽位，40–90 分钟）——
  k8s 调度不了多服务拓扑，会静默回退。
- 单容器题要 `[agent] user = "root"`，否则被 `root-agent` 规则挡。

send.py 依赖 	ools/tb200b/cf_lane_b.py 与 cosmosforge CLI，所以留在仓库里不随 skill 分发；
它自带三道拦截：preflight、卡片守卫、可见性检查。任一不过就不发。
`--any` 可跳过闸门 2/3 的拦截，`--force` 可跳过 preflight——只在确认是误报时用。

## 五、判回执

- 看 **最后一次 attempt** 的 status，不看累计异常数，否则会把「重试通过」误判成失败。
- 批量 run 的 `passed: false` 是整批结论，**必须逐题看**：同批里常有一半是过的。
- 四项全过才算一道题；只有质量线过、rubrics 未过，记「潜力题」，不算产出。

## 六、常见翻车与修法

| 现象 | 原因 | 修法 |
|---|---|---|
| 本地参考解 1、平台 0 | 没在 `task.toml` 声明 `artifacts` | 声明交付路径，verifier 才拿得到文件 |
| `Cannot overwrite a value` | `task.toml` 重复键 | 删重复；preflight 有 TOML 解析检查 |
| `verification_explanation_quality` 反复挂 | README 没写实测余量 | 跑闸门 1，别再手写 |
| `graded_instances_discriminate` 挂 | 常数/零值也能过 | 收紧容差，或写 `non_discriminating.json` 说明哪些实例就是过不了 |
| `difficult` / `novel` / `scientifically_grounded` 挂 | 题材太薄，两个课本公式二选一 | **改文字没用**，回第 1 步换数据源 |
| 挑到只有主效应的源 | 组内 SD=0（Ullmann）、只 2 个因子（同质氢化）、因子均值天花板 0.888 远高于门槛（SURF Buchwald） | **改门槛没用**，换源；这类源顶多做 B 类 |
| 把模拟题写成公开记录题 | 读数由方程生成，只是参数取自公开论文 | 归 C；题源表里不要写 USGS／Zenodo 当材料 |
| 加密度后校准崩了 | 待预测点变多，错机制也跟着变准 | 别只加密；先跑四条作答路径评分，看四条倍率是否还成立 |

最后一行是 2026-12-07 实测：把 13 个待预测点加到 25 个，参考解从 0.40 倍门槛升到 0.45、
错机制从 0.58 升到 0.97——两个一起变差，比值没变。**加密不等于变难。**

## 七、验收线

一条流水线值不值得用，看三个数：

- 单题人工耗时 ≤1.2 小时；
- 首轮机审通过率 ≥80%；
- 三题试点至少两题四项全过。

达不到就别扩量，先修流程。

## 参考

- 找数据源清单：[checklist/SPEC-CHECK.md](checklist/SPEC-CHECK.md)
- 题源潜力点与搜索方法：飞书文档第五节（bench 表 + 搜法表）
- 方法登记与通过率：`handoff/board/OPERATORS.md`
- 工程流程原文（飞书）：`handoff/board/ENGINEERING-SECTION-feishu.md`

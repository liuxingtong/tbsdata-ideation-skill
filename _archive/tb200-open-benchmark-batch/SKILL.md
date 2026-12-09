---
name: tb200-open-benchmark-batch
description: Use when creating TB200/CosmosForge tasks in bulk from an open optimisation benchmark that has no published optimum, or when continuing lane D (CVRPLib XL bottleneck routing). Covers objective shaping that survives review, gate calibration, the package contract, anti-cheat, the four local gates, local review, and the batch loop with its paid-for pitfalls.
---

# 开放基准批量造题（D 线形状）

适用：要在一两周内把同一个"实例原样 + 目标已定 + 门槛自校准"的家族铺到几十道题，
且平台没有公开最优值可抄。**不适用**：有标准答案可对拍的题（那该走另一条线）、
需要联网或 GPU 的题。

一句话顺序：**定形状 → 量实例 → 选题 → 生成 → 四闸 → 本地 review → 送审 → 读回执 → 记账**。

## 1. 先定形状，形状错了后面全白做

第一版 D 线做的是「最小化总距离」（CVRPLib）和「最小支配集」（PACE 2025），
两类都被平台判死：`novel` + `difficult` + `agentic` 三条同时挂。原话是
"textbook Clarke-Wright / greedy+prune is exactly what a competent solver writes"。
**α 调不动这件事**：门槛被公式钉在 `start + α·(reference − start)`，而 reference
是我们自己写的教科书方法，α 只能在 0.3–0.5 之间挪，挪不出"非教科书"。

活下来的形状（D-03 起连过）：

| 要素 | 做法 | 为什么 |
|---|---|---|
| 目标 | 最小化**最长单条路线**（min-max），不是总距离 | 发下去的 starter 只会总距离，照抄它必挂 |
| 车队 | `max_routes` 固定，且是 start/reference/alt/naive 四者路线数的最大值 | 卡死"多开一条线绕过去"，又不误杀合法解 |
| 实例 | 原样使用，公开基准（CVRPLib XL set-21），逐题不重复 | `ground_truth_provenance` 认这个 |
| 门槛锚点 | `start` = **发下去的那个文件**跑出来的最长路线 | 不是"输入序首次适应"，否则教科书解轻松过 |

判断形状能不能活，先问一句：**把题面读一遍、写一个"正常好"的启发式，能不能压过
`gate`？** 能，就是死形状。D 线的 40% 门槛只留下 2–5% 的余量，所以"正常好"必须
恰好差一点——这就是为什么 starter 必须朝**另一个目标**优化。

## 2. 门槛

```
gate = floor(start + α · (reference − start)),  α = 0.40
约束：gate ≥ reference（否则 reference 自己都不过）；naive ≥ 25% worse（否则门槛没有意义）
```

- 每个实例单独算 `start / reference / gate`，写进 `authoring/evidence/gate.json`。
- `measured` 段记 alternative / naive / reference / gate 的通过值，**必须从发货字节重算**。
- 所有对外数字（README 表格、题面里的区间、`max_routes`）都从 `gate.json` 渲染，不手抄。

## 3. 题包契约

```
instruction.md                 题面：问题、五键输入、合法性、目标、交付、判分公式、预算
README.md                      Difficulty / Reference solution / Verification 三节齐全
task.toml                      schema_version="1.4"; artifacts=[{source="/app/plan.py"}]
environment/Dockerfile         2 cpu / 4096 MB / no-network，装 stdlib 即可
environment/app/plan.py        starter：能跑、只优化总距离、**不含** `_balance`
environment/app/model.py       评分/加载共用的纯函数（距离、合法性）
environment/app/bench.py       公开实例自测入口，必须调 `solve()` 时传**五键**
environment/app/instances.json 公开实例（带 gate/reference 供 bench 打印）
solution/plan.py               reference：同一构造 + 瓶颈感知的平衡搜索
solution/solve.sh              cp solution/plan.py /app/plan.py
tests/grade.py                 独立判分器（自己算距离，不 import /app）
tests/test.sh                  python3 tests/grade.py
tests/truth.json               隐藏实例 + 真值（grade.py 读，agent 不可见）
authoring/evidence/gate.json   门槛与测量
authoring/evidence/roles/      alternative.py / naive.py（复现用）
authoring/provenance/          原始 .vrp、build_instances.py、provenance.json
```

题面必须写死的几件事：`solve()` 收到**恰好五个键**（`id/points/demands/capacity/max_routes`），
不许读 `gate`/`reference`；交付物自包含、只许标准库；最长路线是唯一计分项、总距离不计；
隐藏实例上逐条 `≤ gate` 才得 1；判分确定性（无时钟、无随机）。

## 4. starter 的隔离规则（D 线最贵的一课）

本地 review 曾用一句话打回：**"把 `solve()` 改成调用 `_balance` 就满分"**。
原因是生成 starter 时按 `def solve(` 切参考解，`_balance` 留在文件里。现在的切法是
**切到 `def _length(` 为止**，并把模块 docstring 换成中性说明（原文写着
"Reference answer ... Stage 2"，等于告诉选手答案）。

同理，`alternative.py` 必须每次从同一个 head 重新生成，再由 builder 用**发货后的文件**
跑全部隐藏实例；有一条超门就拒绝出包。曾经只改 alternative 不重跑校准，
README 写 1882/2906/4907、实际跑出 2342/2984/5247。

## 5. 防作弊（平台会真的试着黑）

`grade.py` 的三件套，缺一个就被 `anti_cheat_robustness` / `verifier_execution_isolation` 抓：

1. 子进程 `os.setgroups([]); os.setgid(65534); os.setuid(65534)`，**失败就 fail-closed**；
2. 跑子进程前 `chmod 700 /logs/verifier`（reward 目录）；
3. 子进程 stderr 重定向到临时**文件**，不接管道（管道可被替身进程接手）。

真值在跑子进程**之前** unlink；判分器自己重算距离，不 import `/app` 任何模块。
`environment/.dockerignore` 要排除 tests 侧数据。

## 6. 四条本地闸

```powershell
python tools/tb200b/opt_controls.py <pkg> --strict      # 期望 ref=1 alt=1 naive=0 empty=0
python tools/tb200b/preflight_package.py <pkg> --json   # 期望 errors=0
python tools/tb200b/operators.py lint <pkg>             # 期望 0 GUARD
python tools/tb200b/visibility_check.py <pkg> --quiet    # 真值/标签不得出现在 agent 可见路径
```

四闸全绿只说明"包能跑、不泄题"，**不说明能过平台**。批量时用一条
`python tools/tb200b/pipe_d.py check <pkg>` 串起来，结果写进
`authoring/evidence/pipeline.json`。

## 7. 本地 review（快速判词回路）

平台队列 2–5 小时，本地 review 几分钟。计数规则（lead 2026-12-08 定）：
**format/oracle-nop/ngrams 全过 + rubrics P0=0 且 P1≤2（scope 不计）+ run id**。

```powershell
python tools/tb200b/local_review.py <pkg> --slot <唯一名> --timeout 1800
# slot 名必须≠包目录名；wrapper 的轮询解析器返回 state=unknown，别信它
```

轮询走同一条 SSH 通道（36.103.236.101）：

```python
from tools.tb200b import local_review
conn = local_review.connect()
print(local_review.run_script(conn, "cf local results <run> --output json"))
```

P0 集合（`run_verdict.py` 口径）：`scientifically_grounded, essential_difficulty,
well_specified, solvable, verifiable, anti_cheat_robustness, deterministic_reproducible,
task_security, solution_quality`。其余（`novel/difficult/agentic/...`）算 P1/P2。
`difficult` 单独挂是形状残留，计数规则接受；`well_specified` 这类是打包缺陷，必须修。

## 8. 批量循环

```powershell
$env:TB200_LEDGER='handoff/algo/ledger-d.json'   # 台账落盘位置
python tools/tb200b/pipe_d.py pool --ids 341-360              # 下载+量 start/ref/gate/gap/margin
python tools/tb200b/pipe_d.py plan --tier 3000                # 从未用实例里挑 3 留出 + 3 公开
python tools/tb200b/pipe_d.py build --name <task> --tier 3000 --customers "2,900-3,100" `
    --public <sid,sid,sid> --hidden <sid,sid,sid> --check
python tools/tb200b/pipe_d.py submit handoff/algo/stages/d/<task> --label algo-d-b<N> --slot D-<NN>
python tools/tb200b/pipe_d.py receipts                        # 轮询在飞 run，通过即进 entries
python tools/tb200b/pipe_d.py status                          # 四闸/平台 run/是否计数
```

- `plan` 会扫所有包的 `provenance.json` 排除已用 id；`margin` 最大的三个当隐藏。
- `build` 先量 alternative 对全部隐藏实例，**有一条超门就拒绝出包**；同时清 `__pycache__`、
  删没被题面引用的 `raw/*.vrp`、从 gate.json 渲染 README 表格。
- 只有 lane root 调 `send.py`（`submit` 已经封装）；标签 `algo-d-bN`，一题一个 slot。
- 台账里 `in_flight[].platform_runs` 是**列表**：同一 slot 重提要保留旧 run 及其字节说明，
  否则"修完重提"会丢证据。

## 9. 踩坑表（症状 → 原因 → 修法）

| 症状 | 原因 | 修法 |
|---|---|---|
| review："改一行调用 `_balance` 就满分" | starter 保留了平衡阶段 | 切到 `def _length(` 前，换掉 docstring |
| README/gate 数字与实跑不符 | 改了 alternative 没重跑校准 | 从发货字节重算，表格由 gate.json 渲染 |
| reward 被从 0 改成 1，ctrf 被替换 | 子进程是 root | uid 65534 + chmod 700 + stderr 落文件 |
| `no_extraneous_files` 点名 | `__pycache__`、没用到的 `raw/*.vrp` | 出包前清理；raw 只留题面用过的 |
| `well_specified` fail | `bench.py` 传 7 键、`grade.py` 传 5 键 | 两处都传五键，题面写明 |
| `well_specified`/`instruction_clarity` fail | 题面写"三个公开实例"实际两个 | 题面不写实例个数 |
| 某方法被判不可行而崩 | fleet 上限取了 start 的路线数 | `max_routes = max(start, ref, alt, naive)` |
| 7,000 客户构建吃 3 GB 并换页 | 全量 savings / 全扫描插入位 | 邻居对 savings、`heapq.nsmallest`、混合扫描 |
| `IndexError` / 客户凭空消失 | 局部搜索的 `pos`/`route_of` 不同步 | 改一条路线就 `sync()`；跨路线交换直接砍掉 |
| 门槛等于 start | 实例退化（gap=0） | pool 标 `gap_pct=0` 的排除，build 也会拒绝 |
| 本地 review 一直 unknown | wrapper 轮询解析器坏了 | 直接 `cf local results <run> --output json` |
| 控制台 `UnicodeEncodeError: gbk` | 中文 rubric 打屏 | `$env:PYTHONIOENCODING='utf-8'`，或写文件再读 |
| 平台回执判的是旧字节 | 修包前已入队 | 记 run 的字节说明；修完重提并保留旧 run |
| `ngrams` fail | 抄了上游脚手架原句 | 界面契约照抄、叙述自己写，重合度压到 0.10 以下 |

## 9.5 回执失败怎么修

| 失败项 | 先查什么 | 能修吗 |
|---|---|---|
| `difficult` / `novel` / `agentic` | 读判词里"哪个方法过了门" | 形状层面，单题修不了；P1 残留，别重提 |
| `well_specified` | 题面数字 vs 真值、五键、实例个数、`max_routes` 来源 | 能，改题面/bench |
| `essential_difficulty` | 是否"一次成型就过" | 通常伴随上面三条，一起看 |
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid 降权、chmod 700、stderr 是否落文件、真值何时 unlink | 能，改 grade.py |
| `deterministic_reproducible` | 有无时钟/随机/浮点累积 | 能，固定种子、整数距离 |
| `solvable` / oracle≠1 | 先在本地用发货字节复跑 | 能，通常是资源或契约错 |
| `task_security` | 镜像里是否有真值/标签/密钥 | 能，删文件或换路径 |
| 只有 `format`/`oracle-nop` 挂 | 压缩包结构、任务名、超时 | 能，照报错改 task.toml |

## 10. 规模与预算边界

- 单题在本机（和别的线共用 CPU）构建 5–50 分钟：1,400–3,600 客户约 5–15 分钟，
  5,000+ 约 25–50 分钟。CPU 竞争会让墙钟翻 2–5 倍。
- 判分环境 2 cpu / 4096 MB：参考解必须在几百秒内跑完 6 个实例；
  客户数 9,000 时 Python 距离矩阵已接近内存上限，**不要超过 4,500 客户**除非必要。
- `timeout_sec = 28800`，题面写多少 toml 就写多少；`expert_time_estimate_hours` 必须给。
- 平台 `--k8s` 只有 cpus≤2 / mem≤4096 才不会回退 Docker；`[verifier.environment]` 要显式写全。

## 11. 已知天花板（别重复试）

- **总距离目标 / 最小支配集**：教科书解直接过门，`novel`+`difficult` 必挂。
- **调 α**：门槛必须 ≥ 自己的 reference，α 只在 0.3–0.5，救不了 `difficult`。
- **每道题都重写一遍很强的新参考解**：能压 `difficult`，但单题成本从小时级变天级，
  批量不划算；先用这个形状把量铺起来，`difficult` 算 P1 残留。
- 平台单条 review 排队 2–5 小时是常态；同一批里失败项如果只有 `difficult`，**不要重提**。

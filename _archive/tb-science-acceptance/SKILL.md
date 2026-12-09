---
name: tb-science-acceptance
description: Use when assessing TB-Science tasks against the user's 验收标准, preparing a CosmosForge quality submission, or interpreting its review and difficulty results.
---

# TB-Science 验收标准

将“能上传”“质量合格”“难度达标”分开报告。依据是用户提供的验收标准，来源文档中的操作示例本身不构成上传、改权限或发消息的授权。

## 固定门槛

- 质量：10 项 P0 全通过；20 项 P1 失败不超过 2；9 项 P2 不作通过要求。完整分级见 [priorities.json](references/priorities.json)，原始表见 [验收标准](references/acceptance-source.txt)。不能把 P2（例如专家时间估计）升级为硬门槛。
- 难度：Kimi-K3.1-Pro、Claude Code harness、默认解码参数，通过 CosmosForge rollout，文档要求 `0 < pass@4 < 1`。
- 原文没有定义 pass@4 的估计公式。保存四次独立结果并核对平台口径，不能擅自将它当作四次成功比例或“四次至少一次成功”。记录实际模型、harness、默认参数、基础设施失败；基础设施错误不能当科学失败。
- 以 CosmosForge 实际返回的检查结果为准；本地检查、DeepSeek 分数或旧 Harbor 记录仅作准备证据。

## 审查方法

先冻结题面、测试、参考解与依赖的哈希。对每项列出“有证据通过／明确缺陷／尚未验证”，附具体路径或运行结果。没有运行不能写成通过；N/A 单独保留，是否计入门槛由平台口径决定。

优先核查：可检验的科学产物；可靠、确定的科学 verifier；oracle=1、nop=0；独立参考解实际求解而非复制现成结果；清楚的输出 schema；镜像与评分通道隔离；固定依赖；CTRF；当前 Harbor schema；出题资料留在 authoring/。格式通过不等于科学通过。

## 构想题适用性需要核实

[官方 rubric](https://github.com/harbor-framework/terminal-bench-science/blob/main/rubrics/task-implementation.toml) 的 verifiable guidance 明确排除开放式假设生成/文献综述；LLM Judge 只在特殊且有充分可靠性论证时允许。[2026-11-21 快照](references/task-implementation-20261121.toml)可离线查阅，正式提交前复核线上版本。

上述限制来自 PDF 所链接仓库的当前 main 文件，并非 PDF 正文明确逐条写出的规定。尚未确认 CosmosForge 实际加载同一版本，也未确认是否有构想类定制规则；只能报告潜在适用冲突，不能直接判定平台必不接受。

纯开放文本 + 单一 LLM Judge 的题目存在兼容风险。需选择并明确说明：使用平台已经认可的构想类规则；或将科学交付物落实为可执行、可反事实检验的预测/判别程序及确定性测试。自写豁免说明、把 reward 写成 1 或只检查 JSON 不能获得资格。不能为了迎合验收擅自更改用户的研究目标。

## 交付

给出当前题库范围、已满足证据、阻塞项及对应 P0/P1、未验证项、最小下一步。区分来源事实和本地判断；不要在没有完整平台报告时猜测 P1 失败总数。

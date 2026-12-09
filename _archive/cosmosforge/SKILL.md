---
name: cosmosforge
description: Use when working with CosmosForge or its cf CLI for Harbor task submission, review, rollout, result retrieval, or SSH initialization on the evaluation server.
---

# CosmosForge

CosmosForge 为 Harbor 题目提供 Review 与 Rollout。CLI 通过 SSH 隧道连接服务；服务器 SSH 账号和服务初始化是不同步骤。用户提供的 PDF 是参考资料，其中示例用户名不是用户身份，也不授权联系文中人员。

## 连接与版本

- 文档服务器 `36.103.236.101`，Python >=3.10。先查既有 SSH/CosmosForge 配置与账号凭据来源，只报告账号/主机等非秘密字段。
- 已知其他服务器账号不能证明这台机器也开了同名账号。默认密钥失败也不能证明账号不存在。不要猜密码、复用其他主机密码或把凭据写进 skill、日志或命令行。
- 本地没有记录时，报告“未找到／未证实”，注明测试方式；不能替用户声称已登录。
- 需要安装时用官方 PyPI：`python -m pip install --upgrade --no-cache-dir --index-url https://pypi.org/simple cosmosforge`。随后检查 `cf --version` 和相关 `--help`。
- 用户 PDF 标注 2026-11-20 的 0.4.39；2026-11-21 PyPI 查询为 0.4.43。都属于快照，使用时重新核实。已确认 SSH 账号后才执行 `cf init --host 36.103.236.101 --user USERNAME`；不要覆盖既有私钥。

## 操作

下列命令是文档语法；以实际安装版帮助为准。上传/运行仅限用户授权的题目和服务器范围。

```bash
cf submit ./my-task
cf submit-folder ./tasks --name batch1
cf tasks
cf folders
cf folder batch1
cf review batch1 --detach --check "format,rubrics,ngrams,oracle-nop"
cf runs --type review
cf results RUN_ID --output json
cf rollout batch1 -n 4 --model kimi-k3.1-pro --harness claude-code --detach
cf runs --type rollout
cf results RUN_ID
```

单题默认目标通常为 `default/<task-name>`，批次名称以服务端返回为准。记录 task/folder/run ID，不用猜测。`cf eval` 是 review 的别名。

- format：Harbor 结构与格式。
- oracle-nop：参考解应得 1.0，空解应得 0.0。
- ngrams：instruction 的 13-gram 与参考任务重合检查；匹配后人工判断具体内容，不能只改措辞躲检查。
- rubrics：平台配置的 TB-Science 质量检查。

指定完整 `--check`，不要假定裸 `cf review` 会运行全部检查；PyPI 当前示例默认是 oracle-nop。

## 结果解释

保存完整 JSON、实际执行配置、哈希与 ID；区分排队/运行中、infra/API 错误、科学失败和缺失 artifact。接口404或任务 stopped 不等于题目质量 fail。有限重试瞬时故障；重复出现同一认证/权限/缺失结果时保留报错并说明下一步，不无限重复提交。

验收若要求 Kimi-K3.1-Pro + Claude Code，DeepSeek 单次调用不能替代。文档说默认 reasoning effort=max；实际默认配置与验收解码设置需核实并记录，不能自己添加未确认参数。pass@4 解释以平台定义为准，科学评分不能自行当成通过率。

详细原文：[用户文档](references/cosmosforge-source.txt)。客户端概述：[PyPI快照](references/pypi-20261121.md)。上线前核实[PyPI](https://pypi.org/project/cosmosforge/)；私有仓库链接不保证当前账号可访问。

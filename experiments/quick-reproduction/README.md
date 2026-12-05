# 快速验证入口 | Quick reproduction

**同一份现实材料，改变判断方式，AI 会不会发现不同的必要关系，并据此改变最终判断？**

**Can the same model identify different necessary relations and reach different judgments when only its reasoning instructions change?**

原点学 AI 运算协议 · 理论及协议原创：郭康｜2026-12-05  
本目录是研究入口，不是新协议版本、底层实现或已验证的独立功能模块。协议不是为了替代现有 AI 的全部运算。

## 1. 先看已发生的变化 | Existing evidence

| 已公开实验 | 观察结果 |
|---|---|
| 0.2 开放题 | A 8/27、G 16/27、O 17/27 有效条件；O 相对 G 新增4项、丢失3项 |
| 0.2 加载与撤除 | 7/8 答卷变化、2/8 最终答案变化；撤除后8/8逐字恢复 |
| 0.6 配对（仅公开汇总） | 8/16 有据新增、8/16 无据新增、5/16 关系变化、6/16 最终判断变化（4正向、2负向） |

来源：[0.2 实验及完整复现包](../2026-12-01-protocol-0.2/README.md)、[12月4日公开报告](../../research/2026-12-04-public-evidence/origin-ai-research-final-2026-12-04.md)。这些结果是行为观察，不证明整体优势或底层机制改变。0.6 正文不公开，不能以 0.5 代替复现其结果。更多正负例见 [comparison.md](comparison.md)。

## 2. 无需模型：复算历史数据 | Verify archived scores

克隆仓库后，在仓库根目录执行（Python 3 标准库，无需模型、API 或网络）：

```sh
python experiments/quick-reproduction/reproduce.py historical
```

调用已有 [11月30日原始答卷及复算脚本](../2026-11-30-judgment-attribution/README.md)，复核96份答卷、输入哈希及逐题对照。该历史实验是 O/P/F/S 四条件，不是 A/G/O 实验；不代表新测试已运行。如需重新生成历史答卷，按原目录固定模型及参数运行。

## 3. 使用自己的模型：12题、36份答卷 | New matched probe

本目录新编6组双分支情境（授权、资源归属、意愿与现实选项、证据范围、局部与组合、条件变化）。这是**待运行的候选验证集**，没有已测分数，不属于此前1,883次调用。可用任意支持系统提示的模型；建议先固定一个模型及解码配置，每题每组独立开新会话。

| 条件 | 输入 |
|---|---|
| A | 常规答题提示 |
| G | 通用审题提示 |
| O | 完整公开0.5中文协议 |

三组共享题面、问题及最终标签要求。O 的正文固定为仓库公开版本，生成输入前校验 SHA-256。提示长度不同，G 是一个有限对照，并非所有通用方法；该设计不能隔离所有提示长度、结构与措辞效应。

```sh
python experiments/quick-reproduction/reproduce.py prepare inputs.quick.jsonl
```

生成36条完整 messages 输入，可复制到自己的模型接口，或手工将系统消息与用户消息分别输入。不要向模型提供 expected.json、评分结果或其他组答卷。固定模型、采样参数、输出上限（须容纳协议所需分析），保留全部输出与截断状态；每次重跑另存文件，不挑选最好结果。

将真实返回原文按每行一个 JSON 对象记录到独立文件，例如以下**字段格式示例（非实验数据）**：

```json
{"id":"Q01a","arm":"A","raw":"<replace with exact model output>","finish_reason":null}
```

另记录模型标识、日期、运行环境、温度、seed（若可得）、输出上限、调用方式、协议版本与实际 Git commit；能取得时记录 token、耗时。不要将缺失字段虚构为已知。完成36份输出后：

```sh
python experiments/quick-reproduction/reproduce.py score answers.quick.jsonl
```

脚本检查完整性、重复项、最终判断标签、正反变化和 O/G 独有正确题项。输出格式失效与截断须保留；最终标签得分不等于关系级正确。

## 4. 评分与研究边界 | Evaluation

- [cases.json](cases.json)：测试题；[prompts.json](prompts.json)：共同答卷格式及各组条件。
- [expected.json](expected.json)：预先确定的判断及必要关系，运行前冻结；不输入模型。
- [review.md](review.md)：关系级人工/盲审记录口径，区分识别、执行、无据新增及遗漏。
- [results.jsonl](results.jsonl)：当前仅为空的待测记录文件；不包含历史答卷，不代表零正确率。

主要观察：原点学条件是否出现其他受测条件未能给出的有效关系，以及这些关系是否约束最终判断；同时保留反向案例。6组情境家族不是12个相互独立的样本。此套题用于快速探索，不是验证普适性、统计显著性、技术首创性或独立模块性能的正式基准。独立模块、经验安全复用、净成本收益须另行实验。

The Chinese original governs protocol interpretation. Input and output languages are unrestricted; these probes use Chinese. Archived-score verification is distinct from new model runs. No new-run results are claimed here.

研究交流与复现反馈：yuandianxue@outlook.com。著作权及研究许可见[仓库声明](../../COPYRIGHT.zh-CN.md)；本目录不修改协议正文或授权范围。

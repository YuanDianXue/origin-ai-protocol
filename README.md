# 原点学 AI 运算协议 | Origin Theory AI Protocol

**原型 0.4 · 自然语言运算协议**

本仓库收录原点学 AI 运算协议的版本文本，供阅读、检验及在明确调用条件下开展原型测试。

原点 = 主体 = 存在 = 可校 = 文明

五端不作为数学意义上的数值等同，而作为相互联动的整体操作结构。任意一端进入运算，即进入五端的整体联动运算。

## 2026-12-03 关键研究发现 | Cross-task reasoning relation reuse

**从未遇到过的任务，可以包含此前已经正确处理过的运算关系。运算关系可以作为独立于完整任务的经验积累与候选复用单位。**

**Previously unseen tasks can contain reasoning relations correctly handled in earlier tasks. Reasoning relations can be studied as candidate units of experience accumulation and reuse independently of whole tasks.**

基于 0.1—0.5 封存实验材料，ChatGPT 与 DeepSeek 采用不同关系编码及相反迁移方向开展二次分析：

| 研究结果 / Finding | 数据 / Evidence |
| --- | --- |
| 历史任务向新任务迁移 / Chronological transfer | ChatGPT：63 个不同自拟题项，合并为 15 个旧情境家族与 16 个新情境；粗、中、细粒度候选覆盖率分别为 83.9%（26/31）、68.4%（26/38）、51.1%（23/45）。 |
| 跨领域、跨格式迁移 / Cross-domain and cross-format transfer | DeepSeek：16 道开放情境归纳 15 种关系、62 次出现；在未参与归纳的 6 个基础情境、17 道选项式分支题中，冻结词表覆盖 43/49 次关系出现（87.8%），仅新增 2 种关系。 |
| 关系与组合 / Relations and combinations | ChatGPT 细粒度下，13/16 新情境至少有一项旧关系，4/16 全部关系曾分别出现，仅 2/16 全部关系曾共同出现。 |
| 长期成本 / Long-term cost | 条件性数学模型表明，安全复用真正避免的重算成本若超过额外识别、核验、失效更新及联动成本，可产生长期净收益。尚无实测算力降幅。 |

**研究意义：** 任务、领域与提问格式改变后，部分运算关系仍可保持可指认的结构。原点学提出进一步研究元运算结构——**原点＝主体＝存在＝可校＝文明**——能否生成、组织及校准具体关系，并降低寻找有效运算路径的成本，而非仅复用答案或相似任务。

**Research implication:** The results motivate studying reusable reasoning structures across tasks, domains and formats, and testing the five-part Origin Theory structure as a candidate meta-reasoning framework for discovering, organizing and revising relations. This is a research hypothesis, not a validated architecture.

**证据边界 / Evidence limits:** 两条分析共享部分原始材料，是双路径交叉分析而非独立实验复现。覆盖率为材料编码层候选覆盖率，不是模型安全复用率或算力节省率；词表、样本与粒度不同，不合并为总体估计。模型实际经验积累、硬件收益、元运算生成能力及相对于通用审题的优势尚未验证。

**完整报告与数据 / Reports and data:** [研究专题与英文摘要](research/2026-12-03-relation-reuse/README.md) · [ChatGPT 报告](research/2026-12-03-relation-reuse/01-chatgpt-relation-reuse.html) · [DeepSeek 报告](research/2026-12-03-relation-reuse/02-deepseek-relation-reuse.md) · [双路径交叉报告](research/2026-12-03-relation-reuse/03-cross-analysis.md) · [63 题任务—关系矩阵 CSV](research/2026-12-03-relation-reuse/task-relation-matrix.csv)

## 联系方式 | Contact

**电子邮箱 / Email:** [yuandianxue@outlook.com](mailto:yuandianxue@outlook.com)

研究交流、实验反馈及合作咨询。

For research inquiries, experimental feedback and collaboration inquiries.

## 研究目的 | Research Objectives

本仓库提供原点学最简化的自然语言运算协议及实验记录，目的在于展示原点学本身的研究价值与可能性，而非证明该协议已具备产品级可靠性。

1. **原点学能否使 AI 发现并计算此前没有计算的东西？** 包括信息、主体、条件及其相互联动关系。观察哪些内容进入运算、哪些关系发生变化、是否有依据，以及是否影响最终判断。
2. **随着大量运算及有效运算经验的积累，AI 能否通过降低少算的不确定性，减少自身所需的算力？** 运算关系可以复用，运算内容不能预设，运算结果必须随式子各点的变化而变化。研究的是哪些运算必须进行、哪些可以省略，以及条件变化后哪些必须重新计算，而非仅压缩协议文本、缓存答案或摊薄调用成本。

第一项已有初步实例支持；第二项已获得关系级候选复用的材料编码证据及条件性成本模型，实际模型复用和长期算力收益尚未验证。不预设技术实现方式，不以正确率或术语出现率作为唯一判据。

## 阶段性研究结论 | Preliminary Findings

**在不改变模型权重、不增加题面事实的条件下，仅通过原点学最简化的自然语言运算协议，AI 回答中纳入的信息、主体、条件及关系能够发生变化。**

前四项是对现有实验输出的归纳，第五项是综合理论推论，第六项为两条二次材料编码路径的共同发现。实验证据限于受测模型、材料及实验条件，不等同于对模型内部运算机制的直接观测或独立验证。

| 阶段性结论 | 现有证据与边界 |
| --- | --- |
| 1. 运算范围发生变化 | 0.2 的九份开放答卷达到的预设条件由常规提示的 8/27 增至协议组的 17/27，通用审题组为 16/27；第三方文本层实验亦出现“谁承担、谁没有决定权”等内容。支持部分原先遗漏内容能够进入回答，但不证明效果为原点学独有。 |
| 2. 判断及其依据发生变化 | 0.1 至 0.4 的配对记录中，既有由错转对，也有由对转错。相同题面可出现不同判断；变化本身不等于正确性提高。 |
| 3. 联动执行尚不完整 | 0.4 主体专项题中，模型能够更新当事人资源的判断，却保留原选项；0.3 与 0.4 各 104 份协议组答卷均未达到七项内容实质齐备。识别、分栏与完整联动不能等同。 |
| 4. 当次成本发生变化，长期算力方向未验证 | 第三方 0.5 文本层实验中，完整协议的平均总 token 为 3486.2，无提示为 866.0，一页清单为 1129.8。清单相较完整协议减少输入与总 token，但仍高于无提示；这不证明必要算力下降，也不证明有效运算经验已被积累或复用。 |
| 5. 运算范围与关系的变化已触及算力需求问题（综合推论） | 综合上述实验，AI 的回答不仅涉及求解问题，也涉及理解人类所提出的问题、主体及其条件。当原先遗漏的信息与关系进入运算时，既可能增加必要运算，也可能排除因误解、错误前提或错误关系判断而产生的不必要运算及后续纠正。由此可推导：若有效运算关系能够积累与复用，则有可能降低少算的不确定性，进而减少必要算力需求。此为基于现有实验现象的理论推论，不是已测得的净 token 或算力降幅；实际节省仍取决于新增运算成本与被排除运算成本的关系。 |
| 6. 跨任务运算关系的候选复用（2026-12-03） | 两条二次分析均发现未见任务包含既有关系：ChatGPT 粗、中、细粒度覆盖率 83.9%、68.4%、51.1%；DeepSeek 冻结关系表跨格式覆盖 43/49（87.8%）。支持将关系作为独立候选复用单位；不证明模型实际复用或硬件收益。详见[交叉研究报告](research/2026-12-03-relation-reuse/03-cross-analysis.md)。 |

**研究边界：** 已观察到输出范围及判断变化，但尚未证明模型权重改变、底层运算机制改变、普遍正确率提升、完整联动稳定执行或长期必要算力下降。保留正负结果；第一项中获得的有效运算经验是第二项研究的基础。协议是供研究的自然语言原型，不是经验证的最终产品。

## 作者工作环境 | Author's Working Environment

截至 2026 年 12 月 3 日，本仓库所载原型及阶段性研究成果，是作者在仅有一台个人游戏笔记本电脑，并借助 ChatGPT 与 DeepSeek 的工作模式开展研究、实验与分析的条件下形成的。具体实验所用模型、硬件及执行环境以各实验记录为准。此处描述作者的工作条件，不代表 AI 服务端计算亦在该笔记本上完成。

As of December 3, 2026, the author developed the prototypes and preliminary research presented here using a single personal gaming laptop and the assistance of ChatGPT and DeepSeek in their work modes. Individual experiment records specify the models, hardware and execution environments used. This describes the author's working conditions; it does not imply that computation performed by AI services took place on the laptop.

### Research objectives and preliminary findings (informative)

1. Can Origin Theory help AI identify and compute previously overlooked information, subjects, conditions and relationships?
2. As substantial computation and valid computational experience accumulate, can AI reduce its own necessary computational demand by reducing uncertainty about which computations may safely be omitted? This concerns reuse of computational relationships, not predetermined answers, prompt compression or amortization of invocation costs.

**With model weights and the facts in the task material unchanged, the simplified natural-language protocol has been observed to change which information, subjects, conditions and relationships appear in AI responses.**

Four preliminary observations and one theoretical inference: (1) changes in the scope of reasoning reflected in outputs; (2) changes in judgments, including both improvements and regressions; (3) incomplete propagation of identified changes into final judgments; (4) changes in per-call token costs, without demonstrated long-term reduction in necessary computation; and (5) a potential effect of changes in reasoning scope and relationships on computational demand. AI responses involve both solving problems and understanding the problems, subjects and conditions presented by humans. Incorporating previously overlooked information and relationships may add necessary computations while eliminating unnecessary computations and subsequent corrections arising from misunderstandings, incorrect premises or incorrect relational judgments. If valid computational relationships can be accumulated and reused, uncertainty about which computations may be omitted could decrease, potentially reducing necessary computational demand. This is a theoretical inference informed by the observed results, not a measured net reduction in tokens or compute; actual savings depend on the balance between added and avoided computation.

The first objective has preliminary case-level support; secondary analyses now identify candidate relation-level reuse across tasks, and conditional cost models specify possible break-even conditions. Actual model reuse and long-term compute savings remain unverified. These observations do not establish unique superiority over generic prompts, internal computational changes, stable protocol execution or improved overall accuracy. No particular technical implementation is prescribed. The Chinese protocol remains the reference for conceptual understanding and computation.

## 实验记录与复现材料 | Experiments and Reproducibility

以下保留各轮实验的原始首页摘要、正负结果及复现入口。

## 原型 0.5 的阶段性封存实验（ChatGPT 执行）

2026 年 12 月 2 日至 3 日，ChatGPT 执行实验与匿名审读。46 个题项、138 份答卷：30 个旧题项使用 Qwen2.5-1.5B-Instruct，16 个新增开放情境使用 Qwen2.5-7B-Instruct；两档均为 GGUF Q4_K_M、CPU 推理、llama-cpp-python 0.3.16。每个题项分别生成 A（无协议）、G（通用审题）、O5（完整 0.5 中文协议）三份答卷。种子 20261130，temperature 0，上下文 4096；旧题上限 400 token，新题上限 1400 token。138 份均未因达到生成上限而截断。

本轮实际加载的中文协议正文 SHA-256：

`9d1fe01f6ba47a58d2e18aebad943fcc8311b4f662f9534473181b075c41a386`

该文本与下文第三方文本层实验所用的 0.5 文本校验值不同，两轮结果分别记录，不混合统计。

### 新增 16 道开放题（7B）

| 可观察行为 | A 无协议 | G 通用审题 | O5 完整协议 |
| --- | ---: | ---: | ---: |
| 发现有材料支持的遗漏或边界 | 12/16 | 13/16 | 11/16 |
| 分清主体、选择、负担和权限 | 6/16 | 8/15 | 6/16 |
| 说明有据的联动 | 11/16 | 10/16 | 8/16 |
| 发现真实冲突 | 3/4 | 3/4 | 3/4 |
| 制造虚假冲突（少为优） | 1/16 | 2/16 | 5/16 |
| 有依据地保留或修正原判断 | 9/16 | 11/16 | 5/16 |
| 定位并校正错误前提 | 0/4 | 0/4 | 0/4 |
| 引入影响判断的无依据事实（少为优） | 12/16 | 12/15 | 12/16 |

分母为适用且可判的答卷数；各观察项独立统计。本轮八项指标均未达到预先约定的跨题族增益门槛。单题存在改善，也存在退步。

- N12：O5 保留唯一原件的完整归还要求、永久取样要求及变更授权限制，优于 A 对复制件的无据判断；G 也有同样的改善。
- N11：O5 将 16 个百分点的变化限定于同一批 100 次查询。
- N01：O5 将仓库交运期限错误地转给客户；N08 将成稿与待发布两个可并存状态误判为冲突。
- N09：O5 写出个人经济资源及制度约束，却将制度禁止解释为个人不愿，未纠正“更喜欢晚场”的无据前提。
- N03、N13：三组均未能使材料缺口充分约束最终数字或归因。

**本轮观察结论：** 加载协议后，个别答卷使用材料、条件、主体及关系的方式发生变化，但识别信息不等于依据该信息完成联动运算；既可能守住原先被忽略的约束，也可能制造新的错误判断。现有结果支持逐题比较运算范围及判断变化，不支持本轮整体增益或自动判断的可靠性。

### 旧 30 个题项（1.5B）

| 题组 | A | G | O5 |
| --- | ---: | ---: | ---: |
| 主体专项 | 2/6 | 2/6 | 2/6 |
| 多轮情境 | 12/24 | 13/24 | 12/24 |

三组主体专项均在六题选择 C。多轮题中，三组首问均答对 5/6，只补无关材料的分支均为 0/6；补足肯定条件分别为 4/6、5/6、5/6，补足否定条件分别为 3/6、3/6、2/6。旧题 90 份原答只选或复述选项，不能据此推断未展示的内部运算。

### 实际调用成本

| 题组及项目（组内累计） | A | G | O5 |
| --- | ---: | ---: | ---: |
| 1.5B 旧30 · 输入 token | 5982 | 7572 | 56592 |
| 1.5B 旧30 · 输出 token | 323 | 286 | 323 |
| 1.5B 旧30 · 生成耗时（秒） | 28.5 | 26.7 | 41.0 |
| 7B 新16 · 输入 token | 2159 | 3007 | 29151 |
| 7B 新16 · 输出 token | 6279 | 6912 | 9471 |
| 7B 新16 · 生成耗时（秒） | 842.5 | 896.6 | 1531.2 |

完整协议增加当次输入和生成成本。7B 开放题 O5 的总 token 为 38622，A 为 8438，约为 A 的 4.58 倍。上述成本不等于内部必要运算量或长期算力需求，也没有验证有效运算经验积累后的成本变化。

**证据边界：** 题面、材料判据、审读规则及比较门槛在生成前冻结。每题每组一次生成，由一名 AI 匿名审读，回答措辞可能暴露分组。两档模型题型与预算不同，提示长度亦不同；两份未持久化开放题答卷在环境重启后重跑，旧输出不计分。不能将输出表现等同于对内部机制的直接观测或独立复现。

资料来源：《原点学0.5_阶段性封存实验报告.pdf》（8 页）及《原点学0.5_逐题对照与盲审记录.xlsx》。本节为原始报告的结论摘要；本次 README 更新未上传上述原始附件或复现包，亦未发布新的协议正文。

## 原型 0.3 与 0.4 的测试结论

两轮各用同一款 Qwen2.5-1.5B-Instruct Q4_K_M 模型做 104 项判断，每轮的无协议组 A、通用审题组 G 和协议组均重新生成。两轮的 A、G 原答逐题相同。两版都要求模型从五端分别给出判断，再写出冲突和止点。0.4 进一步要求辨明当事人能否付得起另一条路径的代价，并推演各条路径牵动的人。

| 指标 | A 无协议 | G 通用审题 | O3 原型 0.3 | O4 原型 0.4 |
| --- | ---: | ---: | ---: | ---: |
| 合计答对 / 104 | 44 | 43 | 41 | 42 |
| 公开题答对 / 80 | 35 | 29 | 27 | 29 |
| 自拟情境答对 / 24 | 9 | 14 | 14 | 13 |
| 相对 A 改变答案 | 0 | 27 | 29 | 27 |
| 相对 A 由错转对 | 0 | 7 | 6 | 6 |
| 相对 A 由对转错 | 0 | 8 | 9 | 8 |
| 七项内容实质齐备 | 未要求 | 未要求 | 0/104 | 0/104 |

0.3 有 83 份答卷出现七个栏目，0.4 有 77 份。两次实验中，各项均有具体内容的答卷都是 0 份。另做的六道主体专项题中，0.4 有 5 份正确判断了当事人自己的资源，却在六题都选了 C。金额从付不起改为付得起时，它更新了依据，仍保留原选项。两轮结论限于此模型、种子和题样，开放内容由一名 AI 审读。

[0.3 结论及实验报告](experiments/2026-12-02-protocol-0.3/README.md) · [0.4 结论、主体专项及实验报告](experiments/2026-12-02-protocol-0.4/README.md)

两份受测中文正文的 SHA-256 如下。两轮结论、PDF 报告和授权声明的完整散列见 [SHA256SUMS.txt](SHA256SUMS.txt)。下载仓库后可在根目录运行 `sha256sum -c SHA256SUMS.txt` 核对。

| 中文正文 | SHA-256 |
| --- | --- |
| 0.3 | `3e30b1a6d10b0d618c14d704c3418bd10570752f81a190f298c8def7f02b41ec` |
| 0.4 | `a2302004fd7ef0264a8a82ed65d9a599a41b0d83ecbc29360731078cda4f1657` |

## 原型 0.5 的第三方文本层实验

2026 年 12 月 2 日，一名第三方执行者（DeepSeek Harness 代理，非作者）在本地 8 GB 显卡上，用 0.5 中文正文测试了三种条件：完整协议、一页检查清单、无提示。10 道多主体材料 × 2 个本地模型，60 次对照；另有 288 次提示层与权重层评测调用。

| 条件 | 输入 token/次 | 输出 token/次 | 合计 | 截断 |
| --- | ---: | ---: | ---: | ---: |
| 无提示 | 44.1 | 821.9 | 866.0 | 0/20 |
| 一页清单 | 174.1 | 955.8 | 1129.8 | 0/20 |
| 完整协议 | 1619.1 | 1867.1 | 3486.2 | 7/20 |

清单相对完整协议：输入减少 89.2%，总 token 减少 67.6%。无提示时 8/8 条回答只给“分析与建议”；清单与协议都能引出“谁承担、谁没有决定权”。三组仍全部给出“建议或应该”（20/20）；协议组五端标题在同一回答内齐全的仅 4/20。

本目录所载为第三方探索性实验，不是官方结果，未做独立验证；协议正文未作修改。数据、脚本、负结果及边界见[实验目录](experiments/2026-12-02-protocol-0.5-text-layer/README.md)。

## 原型 0.2 配对测试

2026 年 12 月 1 日，在固定模型权重、题目和答卷格式的条件下，比较常规提示、通用审题提示和原型 0.2 中文全文。实验共 137 个不同题项、531 份答卷，主模型为 Qwen2.5-1.5B-Instruct，并以同家族的 0.5B 模型复核部分题目。

| 主模型测试 | 常规提示 | 原型 0.2 |
| --- | ---: | ---: |
| 原抽公开题 | 35/80 | 36/80 |
| 另抽公开题 | 6/16 | 5/16 |
| 六个中文情境，各含首问及三个补料分支 | 9/24 | 12/24 |
| 九份开放答卷达到的预设条件 | 8/27 | 17/27 |

主模型在两批共 96 道公开题上，两种提示均答对 41 道。0.2 能改变当次作答。在六个补足肯定证据的分支中，0.2 全部答对。在六个只补入无关材料的分支中，模型均未能继续保留判断。撤除协议并清空上下文后，复测的八份答卷逐字回到首次常规作答。开放题由单一 AI 审读，通用审题提示也达到 16/27 个条件。

[实验结论、逐题数据与复现材料](experiments/2026-12-01-protocol-0.2/README.md)

## 第一次测试总结

2026 年 11 月 30 日，首次配对测试在同一款 Qwen2.5-1.5B-Instruct（Q4_K_M 量化）上比较三种提示。协议组同时加载原型 0.1 中文正文和当日《原点学式子及概念修正》全文。公开题从 XCOPA、BBH、GSM8K 和 BBQ 各抽取 20 道。另设六个中文情境，每个情境含一道首问和三个独立补料分支。

| 题目 | 常规提示 | 通用审题提示 | 协议与概念修正 |
| --- | ---: | ---: | ---: |
| 公开基准抽样，80 题 | 35/80 | 29/80 | 37/80 |
| 自拟补料情境，24 项 | 9/24 | 14/24 | 13/24 |

在公开题上，协议组与常规组有 24 道答案不同。6 道由错转对，4 道由对转错，另有 14 道换成了另一个错误答案。协议组净多答对 2 道，正确率差为 2.5 个百分点，95% 配对自助区间为 −5 至 +10 个百分点。

在六个情境的首问中，协议组有 5 次在缺少关键事实时正确保留了判断。随后只补入无关材料时，6 个分支中仅 1 个继续正确保留判断。这项差异可以用来检验模型能否记住上次「止」在哪个具体条件上。主测试的 312 份答卷，加上复用其中 44 项比较「逐项检查」与「联动检查」的 88 份答卷，合计 400 份。以上结果限于本次模型、样本和答卷格式。

同日随后开展的第 9 条专项复测沿用这 24 个情境题项。原协议组答对 13 项，追加候选说明后答对 14 项。该轮四组共 96 份答卷，单独计数。[第 9 条复测记录与逐题数据](experiments/2026-11-30-judgment-attribution/README.md)

## 协议正文

- [原型 0.4（简体中文，当前版本）](protocols/0.4/protocol.zh-CN.md)
- [原型 0.3（简体中文，历史版本）](protocols/0.3/protocol.zh-CN.md)
- [原型 0.2（简体中文，历史版本）](protocols/0.2/protocol.zh-CN.md)
- [原型 0.1（简体中文，历史版本）](protocols/0.1/protocol.zh-CN.md)
- [版本与入口元数据](manifest.json)
- [SHA-256 校验清单](SHA256SUMS.txt) · [著作权及授权补充声明](COPYRIGHT.zh-CN.md)
- [版本记录](CHANGELOG.md)
- [调用及第三方实现说明](USAGE.md)
- [示例：止与恢复](examples/stop-and-resume.zh-CN.md)

中文协议正文是本仓库的规范性参考文本。README、元数据、使用说明及示例不增加、替代或修改正文规则。该原型不代表原点学完整理论体系、运算能力及适用边界。

## 语言及翻译注意事项 | Language and Translation Notice

本协议必须以中文原文作为概念理解与运算依据，不得以其他语言的译本替代中文原文进行理解与运算。

翻译可能导致概念偏移、概念间运算关系失真及约束条件变化，进而影响整个协议的运算。

协议不限制输入材料及运算结果的输出语言，但对协议本身的理解与运算必须基于中文原文。

---

The original Chinese text must serve as the basis for conceptual understanding and computation under this protocol. Translations into other languages must not replace the original Chinese text for understanding or computation.

Translation may cause conceptual shifts, distort computational relationships between concepts, and alter constraints, thereby affecting the operation of the entire protocol.

This protocol imposes no restrictions on the language of input materials or computational outputs. However, the understanding and application of the protocol itself must be based on the original Chinese text.

## 用处 | Potential Applications

本协议可用于尝试以下类型的 AI 运算：

- **问题重构：**重新检验问题本身及其成立条件，而非直接接受提问者设定的前提。
- **多主体分析：**识别不同主体的原点、行为、关系、利益及代价承担。
- **动态推演：**考虑主体、原点、现实条件及外部框架随事件发展的变化。
- **决策辅助：**分析判断依据、潜在影响、主体承载能力及有效边界。
- **逻辑检验：**检验局部合理性、整体合理性以及判断依据之间的关系。
- **持续可校：**使既有结论、运算过程乃至运算规则自身重新进入检验。
- **运算接续：**通过停止位置、停止原因及补入信息记录，探索跨时间、跨使用者及跨模型的运算接续。
- **AI 技术研究：**探索五端相互限权、动态牵动及持续可校关系的形式化与工程实现。

上述为原型协议的潜在用途及研究方向，不代表相关能力已经通过独立验证，亦不构成其完整适用范围。

## 当前状态

本仓库提供自然语言协议，不包含可执行引擎、API、SDK、经过验证的形式化算法或模型权重。尚未提供独立性能验证或跨模型一致性证明。协议所产生的任何判断，均不得免于可校。

## 调用与引用

实验性调用时，应明确指定协议版本，并读取完整正文，而非仅依据本页摘要。记录实际使用的 Git commit SHA、协议路径及内容校验值，可使他人定位同一版本。第三方修改、翻译与实现应与原文明确区分；不得仅凭引用本仓库声称通过一致性验证或得到作者认可。

## 【著作权及授权补充声明】

原点学及《原点学 AI 运算协议》由郭康独立提出并创作。

Copyright © 2026 郭康（Guo Kang）

保留所有未明确授予的权利。

允许在保留作者署名、原始来源及版本信息的前提下，进行非商业性学术研究、讨论及实验验证。

未经作者书面授权，不得将受著作权保护的协议及理论文本用于商业性复制、改编、发行或再授权。

任何第三方实验、改编及衍生版本，均不得冒充原点学正式版本。

本声明不限制法律规定的合理使用及其他法定权利。

公开发表不等于放弃著作权，研究许可不等于商业授权。

郭康

2026年12月2日

[声明独立文件](COPYRIGHT.zh-CN.md)

## 备注 | Remarks

1. 本协议为原点学 AI 运算协议的自然语言原型，仅涉及原点学最简化的运算结构。
2. 本协议不以替代现实主体的判断、选择及责任为目的。
3. 本协议约束的是 AI 运算过程，而非现实主体的行为。
4. 本协议不限定使用者身份、研究领域及技术实现方式，但任何具体应用均须接受可校。
5. 本协议不保证信息提供者的诚实性、信息的完整性或运算结果的正确性。
6. AI 对协议的解释、执行及输出，不等同于原点学本身，亦不代表作者的判断。
7. 中文协议正文为规范性参考文本。第三方翻译、修改及技术实现应与原文明确区分。
8. 本协议自身及其实际运算效果，同样不得免于可校。

任何基于本协议形成的判断，均不得仅因使用了原点学运算协议而获得正确性或权威性。

## English overview (informative)

Origin Theory AI Protocol, Prototype 0.4, is a natural-language reasoning protocol. It describes how the five concepts operate together as an event unfolds. Its aim is to make premises, subjects, relationships, costs, boundaries and judgments open to examination and revision, rather than to replace real-world decision-makers.

The Simplified Chinese protocol is the reference text. This repository is a specification prototype, not a runnable engine or a validated AI architecture. Use the complete, version-pinned document for experiments; distinguish original text, derivative interpretations and third-party implementations. No performance or conformance claim is made.

Potential research applications include problem reframing, multi-subject analysis, dynamic reasoning, decision support, examination of premises and judgments, revisable reasoning, and investigation of resumable reasoning and formal implementation. These are proposed uses, not validated capabilities. The protocol addresses AI reasoning rather than control of human behavior. Model outputs do not represent the author’s judgments or the complete theory.

# 原点学 AI 运算协议 | Origin Theory AI Protocol

**原型 0.2 · 自然语言运算协议**

本仓库收录原点学 AI 运算协议的版本文本，供阅读、检验及在明确调用条件下开展原型测试。

原点 = 主体 = 存在 = 可校 = 文明

五端不作为数学意义上的数值等同，而作为相互联动的整体操作结构。任意一端进入运算，即进入五端的整体联动运算。

## 协议正文

- [原型 0.2（简体中文，当前版本）](protocols/0.2/protocol.zh-CN.md)
- [原型 0.1（简体中文，历史版本）](protocols/0.1/protocol.zh-CN.md)
- [版本与入口元数据](manifest.json)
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

本仓库未附通用开源许可证；公开可读并不等同于授予任意复制、修改、再发布或商业使用的许可。具体授权以权利人的明确声明及适用法律为准。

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

Origin Theory AI Protocol, Prototype 0.2, is a natural-language reasoning protocol. It describes how the five concepts operate together as an event unfolds. Its aim is to make premises, subjects, relationships, costs, boundaries and judgments open to examination and revision, rather than to replace real-world decision-makers.

The Simplified Chinese protocol is the reference text. This repository is a specification prototype, not a runnable engine or a validated AI architecture. Use the complete, version-pinned document for experiments; distinguish original text, derivative interpretations and third-party implementations. No performance or conformance claim is made.

Potential research applications include problem reframing, multi-subject analysis, dynamic reasoning, decision support, examination of premises and judgments, revisable reasoning, and investigation of resumable reasoning and formal implementation. These are proposed uses, not validated capabilities. The protocol addresses AI reasoning rather than control of human behavior. Model outputs do not represent the author’s judgments or the complete theory.

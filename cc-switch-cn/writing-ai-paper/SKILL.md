---
name: writing-ai-paper
description: 使用 WritingAIPaper 的中文研究与写作指南，处理 AI 论文选题、查新、实验设计与核查、初稿、投稿前评审和审稿回复。适用于指定 WritingAIPaper、点名其中的模块，或希望从研究贡献和证据角度独立评阅 AI 论文的请求。
---

# WritingAIPaper

先确定用户要解决的具体问题。用户指定了模块时，优先采用指定模块。否则按下表选择最贴合的指南，只读取所需的 Markdown 文件，路径相对于本 SKILL.md。每份指南都包含适用范围、判断方法和输出要求。

只在用户的需求涉及多个判断时组合指南。比如，先查新再审稿时，把查到的先例用于评估贡献，分别说明哪些判断有文献支持、哪些判断来自对论文的阅读。用户只要求评审时，保留原稿，不自行改写。

## 阅读与选题

| 用户的目标 | 读取的指南 |
| --- | --- |
| 读懂论文的方法、证据和局限 | [paper-reading](references/paper-reading.md) |
| 从已读论文中提炼可复用或可拓展的思路 | [research-insight](references/research-insight.md) |
| 把观察和矛盾提炼成值得研究的问题 | [research-taste](references/research-taste.md) |
| 评估具体研究方案是否值得投入 | [research-idea-review](references/research-idea-review.md) |
| 查找最接近的已有工作，核实创新性 | [novelty-check](references/novelty-check.md) |

## 实验与研究决策

| 用户的目标 | 读取的指南 |
| --- | --- |
| 在预算内安排对照、消融和评测 | [experiment-design](references/experiment-design.md) |
| 从历次实验中发现规律和失败条件 | [research-discovery](references/research-discovery.md) |
| 从代码、配置、数据和日志追溯报告的数值 | [experiment-audit](references/experiment-audit.md) |
| 根据初试结果决定继续、转向或暂停某个研究方向 | [early-stopping](references/early-stopping.md) |

## 写作与证据

| 用户的目标 | 读取的指南 |
| --- | --- |
| 从笔记搭建完整初稿 | [rough-first-draft](references/rough-first-draft.md) |
| 判断论文的某个结论能否由图表、实验或证明推出 | [claim-evidence-check](references/claim-evidence-check.md) |
| 核实文献真实性、条目信息及引文归属 | [citation-check](references/citation-check.md) |
| 减少套话和 AI 腔，保留作者语气 | [reduce-ai-tone](references/reduce-ai-tone.md) |
| 在字数或页数限制内压缩稿件 | [paper-compression](references/paper-compression.md) |

## 评审与投稿

| 用户的目标 | 读取的指南 |
| --- | --- |
| 从独立审稿人角度评价整体贡献、结论和可读性 | [ai-paper-review](references/ai-paper-review.md) |
| 在截稿前核对 PDF、匿名要求、投稿信息和文件 | [deadline-check](references/deadline-check.md) |
| 分析审稿意见，规划并起草作者回复 | [rebuttal](references/rebuttal.md) |

如果用户要求列出全部模块，或上表没有合适的条目，查看本技能的 `references/` 文件名和相关文件开头的 `description`，以已安装的内容为准。若指定文件缺失，说明缺少的模块。只审阅了论文正文时，区分从正文能得出的判断与仍需文献、日志或原始数据验证的结论。

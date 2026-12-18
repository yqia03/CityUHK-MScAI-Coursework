[作品集](../../README.zh-CN.md) · [English](README.md) · [切换图表指标](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#entity-evaluation)

# 哪个模型能把实体找完整？

**CS5489 · 团队项目**　BERT · Qwen2.5-7B · CoNLL-2003

在相同的 500 个测试句子上，微调 BERT 的严格实体 F1 为 0.9252，十样本提示的 Qwen 为 0.6807。两者的差距更多体现在召回率。

## 我的贡献

我负责词与子词对齐、三个随机种子下的 BERT 微调，以及 Qwen 提示与输出解析流程，并核对两种模型的句子编号。

## 实验设计

团队在英文 CoNLL-2003 上比较了五类方法。用训练与开发集选择配置，再按严格 IOB2 标准评估实体。起止位置与实体类别均匹配才算正确。

## 实验结果

| 子集 | 系统 | 精确率 | 召回率 | 实体 F1 |
| --- | --- | --- | --- | --- |
| Dev-500 | BERT | 0.9537 | 0.9570 | 0.9553 |
| Dev-500 | Qwen 10-shot | 0.7613 | 0.6454 | 0.6986 |
| Test-500 | BERT | 0.9209 | 0.9297 | 0.9252 |
| Test-500 | Qwen 10-shot | 0.7485 | 0.6242 | 0.6807 |

团队报告第 4–5 页的表 4 与分工说明。指标按实体计算，范围为 0–1。开发子集与测试子集分列。

## 结果边界

图表只使用两种系统共同评估的 Test-500 子集。二者的架构、预训练和监督方式均有差异，无法单独归因于微调。独立的 Python 教学示例使用虚构文本。

[CSV](results.csv) · [复算脚本](../verify.py) · [独立评分示例](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK/tree/main/Project/ner-span-evaluation)

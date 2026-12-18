# UWay · 人工智能作品集

**City University of Hong Kong · MSc Artificial Intelligence**　·　[English](README.md)

我关注模型在相同评价条件下的表现，以及哪些场景会让它们出错。这里选取了大模型适配、自然语言处理评估、视觉解释和传统机器学习四个实验。

**[交互式作品集](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html)**　·　[核对实验数据](work/verify.py)　·　[课程资料库](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#courses)

## 精选实验

| 项目记录 | 我的贡献 | 实测结果 | 数据 |
| --- | --- | --- | --- |
| [大模型微调](work/qa-adapters/README.zh-CN.md) | 个人 · Gemma 4 E4B、4 位 QLoRA、单张 T4 | 350 道材料问答中，完全匹配从 **180 增至 245 题**。 | [CSV](work/qa-adapters/results.csv) · [图表](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#qa-adapters) |
| [命名实体识别](work/entity-evaluation/README.zh-CN.md) | 团队 · 我负责 BERT 微调和 Qwen 评估流程。 | 同一批 500 句上的严格实体 F1 为 **0.9252 与 0.6807**。 | [CSV](work/entity-evaluation/results.csv) · [图表](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#entity-evaluation) |
| [视觉模型解释](work/bird-parts/README.zh-CN.md) | 团队 · 我负责图像与评分对齐，主导交互分析。 | 单张图像中总分上升 **4.56**，头翼交互下降 **4.31**。 | [CSV](work/bird-parts/results.csv) · [图表](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#bird-parts) |
| [核回归](work/kernel-regression/README.zh-CN.md) | 个人 · MATLAB、相同五折划分、40 次计时 | LS-SVM 拟合中位耗时 **6.41 毫秒**。ε-SVR 预测 10,201 点中位耗时 **0.91 毫秒**。 | [CSV](work/kernel-regression/results.csv) · [图表](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#kernel-regression) |

每份案例均包含方法、评价范围与局限，团队项目单独说明个人分工。CSV 只收录汇总数据。

### 从 QLoRA 实验看模型评估

我按来源划分 9,067 条标注样本，用两种冻结模型提示与秩为 8 的适配器作比较。增益最大的任务是给定材料问答，完全匹配率提升 **18.57 个百分点**。在另 330 道无材料问答中，完全匹配只增加 5 题。

[比较三项任务](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#qa-adapters) · [评价方法](work/qa-adapters/README.zh-CN.md) · [独立论文讲解](https://yqia03.github.io/qlora-paper-presentation/)

## 复核数据

在仓库根目录运行以下脚本，可用 Python 标准库复算答对题数、均值、实体 F1、分数差与耗时比。脚本仅使用四份小型 CSV，不涉及重新训练。

```sh
python3 work/verify.py
```

## 课程资料库

五个课程仓库面向后续同学，分别收录双语导航、中文手册与练习。实体评分与任务调度示例使用自拟数据。

| 独立仓库 | 网站 | 其他阅读 |
| --- | --- | --- |
| [CS5486 · 智能系统](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK) | [学习手册](https://yqia03.github.io/Intelligent-Systems-CS5486-CityUHK/) | [MATLAB 核回归对照](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/solution/assignment-2-report.md) |
| [CS5489 · 机器学习](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK) | [学习手册](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/) | [实体评分练习](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK/tree/main/Project/ner-span-evaluation) |
| [CS5494 · 生成式人工智能](https://github.com/yqia03/Topics-in-Generative-AI-CS5494-CityUHK) | [学习手册](https://yqia03.github.io/Topics-in-Generative-AI-CS5494-CityUHK/) | [QLoRA 论文展示](https://yqia03.github.io/qlora-paper-presentation/) |
| [CS5495 · 可解释人工智能](https://github.com/yqia03/Explainable-AI-CS5495-CityUHK) | [学习手册](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/) | [Seaquest 团队项目](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Project/Seaquest/) |
| [CS6480 · 多智能体经济系统中的 AI 预言机](https://github.com/yqia03/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK) | [学习手册](https://yqia03.github.io/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK/) | [调度练习](https://github.com/yqia03/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK/tree/main/Project/practice/dispatch-review-lab) |

[Platform maintenance · 平台维护](platform/README.md)

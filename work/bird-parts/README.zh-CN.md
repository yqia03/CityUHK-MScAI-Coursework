[作品集](../../README.zh-CN.md) · [English](README.md) · [切换图表指标](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#bird-parts)

# 总分升高，原有线索却变弱了？

**CS5495 · 团队作业**　CNN · XAI · Prototypes

交换海鸥的翼和尾后，目标分数从 19.41 升至 23.97。头翼交互却从 4.88 降至 0.57，一个主要原型的贡献也几乎消失。

## 我的贡献

我将编辑后的图像与评分表对齐，并主导 AI 辅助的部件交互分析。其他成员负责导出模型分数、部件编辑、对照实验与审核。

## 实验设计

团队固定目标鸟种，对比原布局与互换布局。我结合头翼二阶差分和另一种原型解释检查分数变化。20 次翼尾互换中，有 6 次使分数升高。

## 实验结果

| 布局 | 目标分数 | 头翼交互 | 原型 158 贡献 |
| --- | --- | --- | --- |
| Original | 19.41 | 4.88 | 7.07 |
| Wing-tail swap | 23.97 | 0.57 | 0.08 |

团队作业及已公开的 Bird Parts 海鸥案例。沿用公开比较中的两位小数，个人分工对应成员 C。

## 结果边界

目标分数是模型输出，不代表概率。交互项与原型贡献来自两种不同的分解，不能直接相加。单张图像的结论不能直接推广到所有鸟类识别。

[CSV](results.csv) · [复算脚本](../verify.py) · [图解案例](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Assignment/Bird-Parts/) · [字幕视频](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Assignment/Answers/Assignment2/Bird-Parts.mp4)

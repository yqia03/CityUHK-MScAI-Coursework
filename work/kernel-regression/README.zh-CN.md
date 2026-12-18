[作品集](../../README.zh-CN.md) · [English](README.md) · [切换图表指标](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html#kernel-regression)

# 训练一次，还是反复预测？

**CS5486 · 个人实验**　MATLAB · ε-SVR · LS-SVM

LS-SVM 的拟合中位耗时为 6.41 毫秒，ε-SVR 为 89.75 毫秒。整张网格预测时顺序反转，ε-SVR 为 0.91 毫秒，LS-SVM 为 4.57 毫秒。

## 我的贡献

我在 MATLAB 中搭建两组对照实验，使用相同的五折划分，在 40 次重复测量中交替安排两个模型的测试顺序。

## 实验设计

对 z = sin(x + y) 采样 100 点，固定高斯核宽度，以折外均方误差选参。在全部 100 个点上重新拟合，再评估 101 × 101 网格。每个模型先预热五次。

## 实验结果

| 模型 | 交叉验证 MSE | 网格 RMSE | 拟合 (ms) | 网格预测 (ms) |
| --- | --- | --- | --- | --- |
| ε-SVR | 0.037405 | 0.134672 | 89.75283 | 0.90608 |
| LS-SVM | 0.037464 | 0.136610 | 6.40519 | 4.57442 |

个人实验报告与已归档的比较表。时间为毫秒中位数，预测覆盖全部 10,201 个点。三个展示指标均为越低越好。

## 结果边界

网格 RMSE 分别为 0.134672 和 0.136610。计时结果依赖本次实现和批量大小，未计入选参、文件写入与绘图。

[CSV](results.csv) · [复算脚本](../verify.py) · [实验报告](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/solution/assignment-2-report.md) · [MATLAB 代码](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/code/run_assignment2.m)

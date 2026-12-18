[Portfolio](../../README.md) · [中文](README.zh-CN.md) · [Explore the chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#kernel-regression)

# Fit once or predict often?

**CS5486 · Individual**　MATLAB · ε-SVR · LS-SVM

LS-SVM took 6.41 ms to fit against 89.75 ms for ε-SVR. For predictions on the entire grid the order reversed, with ε-SVR at 0.91 ms and LS-SVM at 4.57 ms.

## My contribution

I implemented both experiments in MATLAB, shared the same five validation folds between the models and alternated the timing order across 40 repetitions.

## Method

I sampled 100 points from z = sin(x + y), fixed the Gaussian kernel width and chose parameters by out-of-fold MSE. I refit on all 100 points before evaluating a 101 × 101 grid. Each model had five warm-ups before timing.

## Results

| Model | CV MSE | Grid RMSE | Fit (ms) | Grid prediction (ms) |
| --- | --- | --- | --- | --- |
| ε-SVR | 0.037405 | 0.134672 | 89.75283 | 0.90608 |
| LS-SVM | 0.037464 | 0.136610 | 6.40519 | 4.57442 |

Individual report and archived comparison table. Times are medians in milliseconds. Prediction covers all 10,201 query points. Lower values are better for all three displayed metrics.

## What the comparison can tell us

Grid RMSE was 0.134672 for ε-SVR and 0.136610 for LS-SVM. Timings describe this implementation and batch size. Tuning, file writes and plotting were outside the timers.

[CSV](results.csv) · [Check calculations](../verify.py) · [Report](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/solution/assignment-2-report.md) · [MATLAB code](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/code/run_assignment2.m)

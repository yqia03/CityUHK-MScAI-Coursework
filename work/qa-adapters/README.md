[Portfolio](../../README.md) · [中文](README.zh-CN.md) · [Explore the chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#qa-adapters)

# Where did fine-tuning help most?

**CS5494 · Individual**　Gemma 4 E4B · QLoRA · T4

On 350 questions with a supplied passage, exact matches rose from 180 to 245. On 330 questions without a passage, they rose from 80 to 85.

## My contribution

I grouped examples by source before splitting the data, ran zero-shot and three-shot baselines, then trained and evaluated a 4-bit QLoRA adapter.

## Method

I reserved 907 of 9,067 labeled examples for validation. I froze the NF4 base model and trained rank-8 adapters on query and value projections for one epoch on 8,160 examples. I saved the final predictions before scoring all three runs on the same 1,007 questions.

## Results

| Method | QA EM | QA F1 | Passage EM | Passage F1 | Math accuracy | Mean |
| --- | --- | --- | --- | --- | --- | --- |
| 0-shot | 0.2424 | 0.3198 | 0.5143 | 0.6641 | 0.2538 | 0.4126 |
| 3-shot | 0.2515 | 0.3292 | 0.6257 | 0.7457 | 0.2813 | 0.4521 |
| QLoRA | 0.2576 | 0.3380 | 0.7000 | 0.7849 | 0.3272 | 0.4834 |

Individual experiment report, test results on page 1 and protocol on pages 2–3. EM means exact match. The mean gives equal weight to QA F1, passage F1 and math accuracy. Rates are rounded to four decimals.

## What the comparison can tell us

The passages came with the questions, so this measures answering with context. Retrieval quality was never tested. Math remained difficult at 107 correct out of 327. Each configuration ran once.

[CSV](results.csv) · [Check calculations](../verify.py) · [Related paper presentation](https://yqia03.github.io/qlora-paper-presentation/)

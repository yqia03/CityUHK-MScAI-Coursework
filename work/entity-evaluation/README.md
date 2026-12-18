[Portfolio](../../README.md) · [中文](README.zh-CN.md) · [Explore the chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#entity-evaluation)

# Which model found whole entities?

**CS5489 · Team project**　BERT · Qwen2.5-7B · CoNLL-2003

On the same 500 test sentences, fine-tuned BERT scored 0.9252 in strict entity F1. Ten-shot Qwen scored 0.6807. The larger gap was in recall.

## My contribution

I aligned words with subwords, ran BERT fine-tuning across three seeds, and built the Qwen prompting and parsing pipeline. I checked that both systems saw the same sentence IDs.

## Method

Our team compared five approaches on English CoNLL-2003. We chose configurations using training and development data, then scored complete entity spans under strict IOB2. Both boundaries and the type had to match.

## Results

| Subset | System | Precision | Recall | Entity F1 |
| --- | --- | --- | --- | --- |
| Dev-500 | BERT | 0.9537 | 0.9570 | 0.9553 |
| Dev-500 | Qwen 10-shot | 0.7613 | 0.6454 | 0.6986 |
| Test-500 | BERT | 0.9209 | 0.9297 | 0.9252 |
| Test-500 | Qwen 10-shot | 0.7485 | 0.6242 | 0.6807 |

Team report, table 4 and contribution statement on pages 4–5. All values are entity-level scores on a 0–1 scale. The development subset is reported separately.

## What the comparison can tell us

The chart uses the matched Test-500 subset. Architectures, pretraining and supervision all differ, so this comparison cannot isolate the effect of fine-tuning. The separate Python lesson uses fictional sentences.

[CSV](results.csv) · [Check calculations](../verify.py) · [Independent scoring demo](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK/tree/main/Project/ner-span-evaluation)

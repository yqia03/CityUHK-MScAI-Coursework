# UWay · AI project portfolio

**City University of Hong Kong · MSc Artificial Intelligence**　·　[中文版](README.zh-CN.md)

I compare models under the same evaluation conditions and investigate where they fail. My work spans language model adaptation, NLP evaluation, visual explanations and classical machine learning.

**[Interactive portfolio](https://yqia03.github.io/CityUHK-MScAI-Coursework/)**　·　[Check the calculations](work/verify.py)　·　[Course library](https://yqia03.github.io/CityUHK-MScAI-Coursework/#courses)

## Selected experiments

| Case notes | My contribution | Observed result | Data |
| --- | --- | --- | --- |
| [LLM fine-tuning](work/qa-adapters/README.md) | Individual · Gemma 4 E4B, 4-bit QLoRA, one T4 | Passage exact matches rose from **180 to 245 of 350**. | [CSV](work/qa-adapters/results.csv) · [Chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#qa-adapters) |
| [Named entity recognition](work/entity-evaluation/README.md) | Team · I trained BERT and built a Qwen evaluation pipeline. | Strict entity F1 on the same 500 sentences was **0.9252 vs 0.6807**. | [CSV](work/entity-evaluation/results.csv) · [Chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#entity-evaluation) |
| [Visual explanations](work/bird-parts/README.md) | Team · I aligned images and scores and led interaction analysis. | In one edited image, the class score rose **4.56** while a pair interaction fell **4.31**. | [CSV](work/bird-parts/results.csv) · [Chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#bird-parts) |
| [Kernel regression](work/kernel-regression/README.md) | Individual · MATLAB, shared folds, 40 timing repetitions | LS-SVM fit in **6.41 ms**. ε-SVR predicted 10,201 points in **0.91 ms**. | [CSV](work/kernel-regression/results.csv) · [Chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#kernel-regression) |

Each case links to its method, evaluation scope and limitations. The team studies identify my contribution. The CSVs contain aggregate measurements.

### A closer look at the QLoRA experiment

I split 9,067 labeled examples by source and compared two frozen prompts with a rank-8 adapter. The largest gain came on questions with a supplied passage, **+18.57 percentage points** in exact match. On short questions without a passage, the same change yielded just five more exact matches out of 330.

[Compare all three tasks](https://yqia03.github.io/CityUHK-MScAI-Coursework/#qa-adapters) · [Evaluation protocol](work/qa-adapters/README.md) · [Separate paper presentation](https://yqia03.github.io/qlora-paper-presentation/)

## Review the evidence

From the repository root, run the standard-library script to check the published counts, means, entity F1, score differences and timing ratios. It uses the four small CSVs and does not train models.

```sh
python3 work/verify.py
```

## Course library

The five student-facing repositories contain bilingual navigation, Chinese study notes and course-specific practice. The NER scoring and scheduling demos use synthetic examples.

| Repository | Website | More work |
| --- | --- | --- |
| [CS5486 · Intelligent Systems](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK) | [Notes](https://yqia03.github.io/Intelligent-Systems-CS5486-CityUHK/) | [MATLAB regression comparison](https://github.com/yqia03/Intelligent-Systems-CS5486-CityUHK/blob/main/Assignment/02/solution/assignment-2-report.md) |
| [CS5489 · Machine Learning](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK) | [Notes](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/) | [Entity scoring demo](https://github.com/yqia03/Machine-Learning-CS5489-CityUHK/tree/main/Project/ner-span-evaluation) |
| [CS5494 · Topics in Generative AI](https://github.com/yqia03/Topics-in-Generative-AI-CS5494-CityUHK) | [Notes](https://yqia03.github.io/Topics-in-Generative-AI-CS5494-CityUHK/) | [QLoRA paper presentation](https://yqia03.github.io/qlora-paper-presentation/) |
| [CS5495 · Explainable AI](https://github.com/yqia03/Explainable-AI-CS5495-CityUHK) | [Notes](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/) | [Seaquest team study](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Project/Seaquest/) |
| [CS6480 · AI Oracles for Multiagent Economic Systems](https://github.com/yqia03/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK) | [Notes](https://yqia03.github.io/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK/) | [Scheduling lab](https://github.com/yqia03/AI-Oracles-for-Multiagent-Economic-Systems-CS6480-CityUHK/tree/main/Project/practice/dispatch-review-lab) |

[Platform maintenance · 平台维护](platform/README.md)

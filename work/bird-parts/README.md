[Portfolio](../../README.md) · [中文](README.zh-CN.md) · [Explore the chart](https://yqia03.github.io/CityUHK-MScAI-Coursework/#bird-parts)

# A higher score with weaker evidence?

**CS5495 · Team assignment**　CNN · XAI · Prototypes

Swapping a gull’s wing and tail raised the target score from 19.41 to 23.97. The head–wing interaction fell from 4.88 to 0.57, and one prototype contribution almost disappeared.

## My contribution

I joined the edited images to the score tables and led the AI-assisted interaction analysis. Teammates exported model scores, edited the parts, ran controls and reviewed the evidence.

## Method

We kept the target species fixed and compared the original and swapped layouts. I examined a second-order difference for the head and wing alongside a separate prototype explanation. Of 20 wing–tail swaps, six raised the score.

## Results

| Layout | Target score | Head–wing interaction | Prototype 158 |
| --- | --- | --- | --- |
| Original | 19.41 | 4.88 | 7.07 |
| Wing-tail swap | 23.97 | 0.57 | 0.08 |

Team assignment and public Bird Parts analysis, gull example. Values retain the two-decimal precision of the published comparison. My contribution is identified as member C.

## What the comparison can tell us

The model reports a class score in its own units. The interaction and prototype values come from different decompositions. Adding them would be invalid. One image cannot establish a general rule about bird recognition.

[CSV](results.csv) · [Check calculations](../verify.py) · [Worked example](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Assignment/Bird-Parts/) · [Captioned video](https://yqia03.github.io/Explainable-AI-CS5495-CityUHK/Assignment/Answers/Assignment2/Bird-Parts.mp4)

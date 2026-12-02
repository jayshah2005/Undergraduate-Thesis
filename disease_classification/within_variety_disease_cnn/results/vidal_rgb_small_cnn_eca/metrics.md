# Disease CNN: CNN + ECA, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.588 [0.552, 0.624] | 0.346 [0.231, 0.462] | 0.616 [0.580, 0.656] | 0.095 [0.062, 0.128] | 0.149 [0.098, 0.202] |
| CNN + ECA, mean pool | 0.576 [0.552, 0.600] | 0.385 [0.385, 0.385] | 0.598 [0.571, 0.625] | 0.100 [0.094, 0.106] | 0.159 [0.152, 0.167] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9 | 17 | 86 | 138 |
| CNN + ECA, mean pool | 10 | 16 | 90 | 134 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.448 [0.404, 0.492] | 0.358 [0.306, 0.416] | 0.649 [0.558, 0.740] | 0.697 [0.636, 0.761] | 0.473 [0.419, 0.526] |
| CNN + ECA, mean pool | 0.460 [0.412, 0.508] | 0.387 [0.335, 0.439] | 0.623 [0.532, 0.714] | 0.698 [0.639, 0.758] | 0.498 [0.444, 0.551] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 62 | 111 | 27 | 50 |
| CNN + ECA, mean pool | 67 | 106 | 29 | 48 |

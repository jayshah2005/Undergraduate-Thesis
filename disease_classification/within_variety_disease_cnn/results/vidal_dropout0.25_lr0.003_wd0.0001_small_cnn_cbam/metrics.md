# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.548 [0.532, 0.568] | 0.192 [0.192, 0.192] | 0.589 [0.571, 0.612] | 0.052 [0.050, 0.054] | 0.081 [0.079, 0.085] |
| CNN + CBAM, mean pool | 0.720 [0.680, 0.760] | 0.231 [0.192, 0.308] | 0.777 [0.732, 0.821] | 0.107 [0.081, 0.146] | 0.146 [0.114, 0.198] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 5 | 21 | 92 | 132 |
| CNN + CBAM, mean pool | 6 | 20 | 50 | 174 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.460 [0.416, 0.504] | 0.410 [0.358, 0.462] | 0.571 [0.494, 0.649] | 0.683 [0.634, 0.728] | 0.513 [0.460, 0.560] |
| CNN + CBAM, mean pool | 0.492 [0.456, 0.528] | 0.503 [0.462, 0.543] | 0.468 [0.403, 0.532] | 0.680 [0.646, 0.711] | 0.578 [0.541, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71 | 102 | 33 | 44 |
| CNN + CBAM, mean pool | 87 | 86 | 41 | 36 |

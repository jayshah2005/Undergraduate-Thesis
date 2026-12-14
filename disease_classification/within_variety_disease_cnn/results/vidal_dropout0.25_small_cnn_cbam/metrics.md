# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.604 [0.564, 0.644] | 0.308 [0.231, 0.423] | 0.638 [0.598, 0.683] | 0.090 [0.063, 0.118] | 0.139 [0.098, 0.182] |
| CNN + CBAM, mean pool | 0.460 [0.416, 0.504] | 0.500 [0.346, 0.654] | 0.455 [0.411, 0.500] | 0.096 [0.068, 0.125] | 0.161 [0.114, 0.209] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 81 | 143 |
| CNN + CBAM, mean pool | 13 | 13 | 122 | 102 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.488 [0.444, 0.528] | 0.497 [0.451, 0.543] | 0.468 [0.377, 0.558] | 0.677 [0.634, 0.719] | 0.573 [0.531, 0.612] |
| CNN + CBAM, mean pool | 0.492 [0.452, 0.532] | 0.468 [0.416, 0.514] | 0.545 [0.481, 0.610] | 0.698 [0.658, 0.735] | 0.561 [0.514, 0.601] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 86 | 87 | 41 | 36 |
| CNN + CBAM, mean pool | 81 | 92 | 35 | 42 |

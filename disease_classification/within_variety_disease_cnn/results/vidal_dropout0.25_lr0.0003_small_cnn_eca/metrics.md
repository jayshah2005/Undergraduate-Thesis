# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.460 [0.416, 0.508] | 0.538 [0.423, 0.654] | 0.451 [0.402, 0.504] | 0.102 [0.079, 0.125] | 0.172 [0.133, 0.209] |
| CNN + ECA, mean pool | 0.688 [0.640, 0.736] | 0.385 [0.269, 0.538] | 0.723 [0.670, 0.772] | 0.139 [0.092, 0.190] | 0.204 [0.136, 0.277] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 14 | 12 | 123 | 101 |
| CNN + ECA, mean pool | 10 | 16 | 62 | 162 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.448 [0.420, 0.476] | 0.416 [0.382, 0.451] | 0.519 [0.455, 0.571] | 0.661 [0.629, 0.694] | 0.511 [0.477, 0.544] |
| CNN + ECA, mean pool | 0.476 [0.432, 0.516] | 0.451 [0.399, 0.503] | 0.532 [0.455, 0.610] | 0.684 [0.640, 0.728] | 0.544 [0.495, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72 | 101 | 37 | 40 |
| CNN + ECA, mean pool | 78 | 95 | 36 | 41 |

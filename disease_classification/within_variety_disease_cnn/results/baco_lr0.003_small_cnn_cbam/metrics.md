# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.573 [0.548, 0.597] | 0.514 [0.477, 0.551] | 0.617 [0.589, 0.645] | 0.505 [0.477, 0.532] | 0.509 [0.481, 0.540] |
| CNN + CBAM, mean pool | 0.577 [0.552, 0.601] | 0.720 [0.692, 0.748] | 0.468 [0.433, 0.504] | 0.507 [0.487, 0.527] | 0.595 [0.576, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55 | 52 | 54 | 87 |
| CNN + CBAM, mean pool | 77 | 30 | 75 | 66 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.488, 0.585] | 0.593 [0.526, 0.659] | 0.469 [0.407, 0.540] | 0.571 [0.530, 0.613] | 0.582 [0.529, 0.631] |
| CNN + CBAM, mean pool | 0.464 [0.419, 0.508] | 0.533 [0.467, 0.600] | 0.381 [0.327, 0.442] | 0.507 [0.467, 0.544] | 0.520 [0.468, 0.565] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 80 | 55 | 60 | 53 |
| CNN + CBAM, mean pool | 72 | 63 | 70 | 43 |

# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.593 [0.581, 0.609] | 0.710 [0.692, 0.720] | 0.504 [0.482, 0.532] | 0.521 [0.510, 0.535] | 0.601 [0.587, 0.614] |
| CNN + CBAM, mean pool | 0.589 [0.560, 0.617] | 0.617 [0.570, 0.664] | 0.567 [0.532, 0.603] | 0.520 [0.492, 0.547] | 0.564 [0.530, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76 | 31 | 70 | 71 |
| CNN + CBAM, mean pool | 66 | 41 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.472 [0.435, 0.508] | 0.267 [0.207, 0.326] | 0.717 [0.673, 0.761] | 0.529 [0.463, 0.594] | 0.355 [0.290, 0.415] |
| CNN + CBAM, mean pool | 0.460 [0.419, 0.504] | 0.459 [0.393, 0.526] | 0.460 [0.416, 0.504] | 0.504 [0.460, 0.545] | 0.481 [0.424, 0.534] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36 | 99 | 32 | 81 |
| CNN + CBAM, mean pool | 62 | 73 | 61 | 52 |

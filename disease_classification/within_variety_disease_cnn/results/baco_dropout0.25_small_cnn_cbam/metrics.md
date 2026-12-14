# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.589 [0.569, 0.609] | 0.692 [0.664, 0.720] | 0.511 [0.489, 0.539] | 0.517 [0.500, 0.536] | 0.592 [0.570, 0.611] |
| CNN + CBAM, mean pool | 0.585 [0.569, 0.601] | 0.720 [0.720, 0.720] | 0.482 [0.454, 0.511] | 0.513 [0.500, 0.527] | 0.599 [0.590, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74 | 33 | 69 | 72 |
| CNN + CBAM, mean pool | 77 | 30 | 73 | 68 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.472 [0.440, 0.508] | 0.504 [0.452, 0.556] | 0.434 [0.389, 0.478] | 0.515 [0.484, 0.547] | 0.509 [0.469, 0.549] |
| CNN + CBAM, mean pool | 0.403 [0.351, 0.456] | 0.222 [0.156, 0.289] | 0.619 [0.540, 0.699] | 0.411 [0.319, 0.500] | 0.288 [0.215, 0.364] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68 | 67 | 64 | 49 |
| CNN + CBAM, mean pool | 30 | 105 | 43 | 70 |

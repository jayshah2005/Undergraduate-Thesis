# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 [0.500, 0.552] | 0.462 [0.385, 0.538] | 0.531 [0.504, 0.558] | 0.103 [0.085, 0.122] | 0.168 [0.140, 0.199] |
| CNN, mean pool | 0.668 [0.644, 0.696] | 0.192 [0.115, 0.269] | 0.723 [0.696, 0.750] | 0.075 [0.045, 0.108] | 0.108 [0.065, 0.154] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12 | 14 | 105 | 119 |
| CNN, mean pool | 5 | 21 | 62 | 162 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.440 [0.392, 0.488] | 0.347 [0.295, 0.405] | 0.649 [0.558, 0.740] | 0.690 [0.626, 0.759] | 0.462 [0.405, 0.519] |
| CNN, mean pool | 0.448 [0.404, 0.496] | 0.358 [0.301, 0.416] | 0.649 [0.558, 0.740] | 0.697 [0.633, 0.763] | 0.473 [0.417, 0.529] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 113 | 27 | 50 |
| CNN, mean pool | 62 | 111 | 27 | 50 |

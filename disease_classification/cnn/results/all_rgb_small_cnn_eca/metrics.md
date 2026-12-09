# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 [0.636, 0.675] | 0.609 [0.582, 0.634] | 0.740 [0.712, 0.770] | 0.805 [0.785, 0.825] | 0.693 [0.672, 0.713] |
| CNN + ECA, mean pool | 0.652 [0.632, 0.671] | 0.601 [0.576, 0.626] | 0.742 [0.712, 0.773] | 0.805 [0.785, 0.823] | 0.688 [0.668, 0.708] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 388 | 249 | 94 | 267 |
| CNN + ECA, mean pool | 383 | 254 | 93 | 268 |

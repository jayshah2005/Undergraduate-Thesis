# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.666 [0.653, 0.679] | 0.832 [0.801, 0.859] | 0.609 [0.593, 0.623] | 0.423 [0.411, 0.436] | 0.561 [0.544, 0.577] |
| CNN, mean pool | 0.667 [0.652, 0.682] | 0.844 [0.812, 0.871] | 0.606 [0.590, 0.623] | 0.425 [0.412, 0.439] | 0.565 [0.548, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 213 | 43 | 290 | 452 |
| CNN, mean pool | 216 | 40 | 292 | 450 |

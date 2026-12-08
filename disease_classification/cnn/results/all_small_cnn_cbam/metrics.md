# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.596 [0.576, 0.616] | 0.718 [0.682, 0.753] | 0.533 [0.509, 0.560] | 0.443 [0.425, 0.461] | 0.548 [0.526, 0.568] |
| CNN + CBAM, mean pool | 0.582 [0.563, 0.599] | 0.706 [0.671, 0.737] | 0.517 [0.493, 0.540] | 0.431 [0.414, 0.446] | 0.535 [0.515, 0.555] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 183 | 72 | 230 | 263 |
| CNN + CBAM, mean pool | 180 | 75 | 238 | 255 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.675 [0.656, 0.693] | 0.614 [0.592, 0.636] | 0.784 [0.753, 0.817] | 0.834 [0.813, 0.855] | 0.707 [0.689, 0.725] |
| CNN + CBAM, mean pool | 0.683 [0.666, 0.700] | 0.634 [0.612, 0.655] | 0.770 [0.740, 0.798] | 0.830 [0.811, 0.848] | 0.719 [0.701, 0.735] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 391 | 246 | 78 | 283 |
| CNN + CBAM, mean pool | 404 | 233 | 83 | 278 |

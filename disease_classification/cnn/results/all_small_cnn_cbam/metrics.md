# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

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

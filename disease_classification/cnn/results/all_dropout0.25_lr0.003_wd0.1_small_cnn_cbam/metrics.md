# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.676 [0.658, 0.693] | 0.655 [0.634, 0.675] | 0.715 [0.681, 0.748] | 0.802 [0.783, 0.821] | 0.721 [0.705, 0.737] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 417 | 220 | 103 | 258 |

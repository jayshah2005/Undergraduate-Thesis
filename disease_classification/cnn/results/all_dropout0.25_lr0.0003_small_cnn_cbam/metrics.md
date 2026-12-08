# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.679 [0.661, 0.696] | 0.634 [0.612, 0.655] | 0.759 [0.729, 0.789] | 0.823 [0.804, 0.842] | 0.716 [0.698, 0.732] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 404 | 233 | 87 | 274 |

# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.687 [0.669, 0.705] | 0.631 [0.609, 0.653] | 0.787 [0.759, 0.814] | 0.839 [0.821, 0.859] | 0.720 [0.702, 0.738] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 402 | 235 | 77 | 284 |

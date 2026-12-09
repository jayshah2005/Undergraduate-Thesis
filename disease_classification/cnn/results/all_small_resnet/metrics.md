# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.661 [0.643, 0.678] | 0.597 [0.575, 0.617] | 0.776 [0.745, 0.806] | 0.824 [0.805, 0.844] | 0.692 [0.673, 0.710] |
| small ResNet, mean pool | 0.669 [0.651, 0.686] | 0.612 [0.587, 0.634] | 0.770 [0.742, 0.798] | 0.825 [0.807, 0.843] | 0.703 [0.683, 0.720] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 380 | 257 | 81 | 280 |
| small ResNet, mean pool | 390 | 247 | 83 | 278 |

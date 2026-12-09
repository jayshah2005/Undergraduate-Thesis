# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.652 [0.635, 0.669] | 0.576 [0.553, 0.598] | 0.787 [0.762, 0.812] | 0.827 [0.810, 0.844] | 0.679 [0.659, 0.698] |
| small ResNet + CBAM, mean pool | 0.657 [0.639, 0.674] | 0.633 [0.608, 0.655] | 0.701 [0.673, 0.729] | 0.789 [0.772, 0.805] | 0.702 [0.683, 0.719] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 367 | 270 | 77 | 284 |
| small ResNet + CBAM, mean pool | 403 | 234 | 108 | 253 |

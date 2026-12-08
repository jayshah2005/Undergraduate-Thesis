# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.614 [0.590, 0.639] | 0.591 [0.558, 0.626] | 0.639 [0.605, 0.670] | 0.648 [0.624, 0.673] | 0.618 [0.591, 0.646] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 234 | 162 | 127 | 225 |

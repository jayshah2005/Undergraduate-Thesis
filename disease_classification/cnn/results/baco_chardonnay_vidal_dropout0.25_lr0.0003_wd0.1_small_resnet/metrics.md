# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.618 [0.594, 0.640] | 0.659 [0.624, 0.694] | 0.571 [0.537, 0.602] | 0.633 [0.611, 0.654] | 0.646 [0.620, 0.670] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 261 | 135 | 151 | 201 |

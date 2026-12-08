# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.586 [0.560, 0.611] | 0.533 [0.495, 0.571] | 0.645 [0.611, 0.676] | 0.628 [0.601, 0.655] | 0.577 [0.544, 0.607] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 211 | 185 | 125 | 227 |

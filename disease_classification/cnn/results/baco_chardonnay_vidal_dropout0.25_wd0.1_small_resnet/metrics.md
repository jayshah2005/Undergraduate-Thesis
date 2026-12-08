# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.607 [0.583, 0.630] | 0.624 [0.591, 0.659] | 0.588 [0.554, 0.619] | 0.630 [0.606, 0.652] | 0.627 [0.600, 0.652] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 247 | 149 | 145 | 207 |

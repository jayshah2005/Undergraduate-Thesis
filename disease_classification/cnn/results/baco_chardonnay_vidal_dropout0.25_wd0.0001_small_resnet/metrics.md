# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.607 [0.583, 0.630] | 0.583 [0.548, 0.619] | 0.634 [0.599, 0.665] | 0.642 [0.616, 0.665] | 0.611 [0.583, 0.638] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 231 | 165 | 129 | 223 |

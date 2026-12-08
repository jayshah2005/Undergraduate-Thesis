# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.602 [0.578, 0.624] | 0.611 [0.576, 0.646] | 0.591 [0.560, 0.619] | 0.627 [0.604, 0.649] | 0.619 [0.593, 0.644] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 242 | 154 | 144 | 208 |

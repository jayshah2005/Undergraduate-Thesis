# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.604 [0.580, 0.627] | 0.639 [0.606, 0.672] | 0.565 [0.534, 0.594] | 0.623 [0.601, 0.643] | 0.631 [0.606, 0.656] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 253 | 143 | 153 | 199 |

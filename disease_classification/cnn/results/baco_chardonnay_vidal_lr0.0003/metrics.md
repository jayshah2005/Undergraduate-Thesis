# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.602 [0.578, 0.626] | 0.576 [0.540, 0.614] | 0.631 [0.597, 0.662] | 0.637 [0.612, 0.661] | 0.605 [0.577, 0.634] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 228 | 168 | 130 | 222 |

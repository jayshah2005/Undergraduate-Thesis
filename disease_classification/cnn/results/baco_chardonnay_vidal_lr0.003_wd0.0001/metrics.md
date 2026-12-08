# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.596 [0.572, 0.620] | 0.619 [0.583, 0.654] | 0.571 [0.540, 0.602] | 0.619 [0.596, 0.640] | 0.619 [0.593, 0.645] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 245 | 151 | 151 | 201 |

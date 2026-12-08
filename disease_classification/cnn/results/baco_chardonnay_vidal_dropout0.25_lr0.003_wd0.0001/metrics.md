# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.614 [0.592, 0.634] | 0.740 [0.707, 0.768] | 0.472 [0.443, 0.497] | 0.612 [0.595, 0.627] | 0.670 [0.650, 0.688] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 293 | 103 | 186 | 166 |

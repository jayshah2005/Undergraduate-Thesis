# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.671 [0.653, 0.688] | 0.641 [0.619, 0.661] | 0.726 [0.698, 0.753] | 0.805 [0.788, 0.822] | 0.713 [0.696, 0.729] |
| CNN + ECA, mean pool | 0.675 [0.660, 0.690] | 0.650 [0.630, 0.669] | 0.720 [0.695, 0.745] | 0.804 [0.789, 0.819] | 0.719 [0.704, 0.733] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 408 | 229 | 99 | 262 |
| CNN + ECA, mean pool | 414 | 223 | 101 | 260 |

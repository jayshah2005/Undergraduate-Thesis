# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.676 [0.661, 0.691] | 0.824 [0.793, 0.852] | 0.625 [0.608, 0.643] | 0.431 [0.418, 0.446] | 0.566 [0.549, 0.584] |
| CNN + ECA, mean pool | 0.667 [0.654, 0.680] | 0.844 [0.816, 0.871] | 0.606 [0.590, 0.621] | 0.425 [0.413, 0.437] | 0.565 [0.551, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 211 | 45 | 278 | 464 |
| CNN + ECA, mean pool | 216 | 40 | 292 | 450 |

# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.452 [0.404, 0.496] | 0.423 [0.308, 0.577] | 0.455 [0.402, 0.500] | 0.083 [0.058, 0.108] | 0.138 [0.097, 0.181] |
| CNN + CBAM, mean pool | 0.644 [0.600, 0.688] | 0.154 [0.077, 0.192] | 0.701 [0.652, 0.746] | 0.056 [0.030, 0.078] | 0.082 [0.043, 0.111] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11 | 15 | 122 | 102 |
| CNN + CBAM, mean pool | 4 | 22 | 67 | 157 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 [0.444, 0.516] | 0.468 [0.422, 0.514] | 0.506 [0.442, 0.571] | 0.681 [0.645, 0.714] | 0.555 [0.514, 0.594] |
| CNN + CBAM, mean pool | 0.472 [0.432, 0.512] | 0.416 [0.370, 0.462] | 0.597 [0.519, 0.675] | 0.699 [0.652, 0.743] | 0.522 [0.474, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 81 | 92 | 38 | 39 |
| CNN + CBAM, mean pool | 72 | 101 | 31 | 46 |

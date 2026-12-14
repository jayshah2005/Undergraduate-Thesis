# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.540 [0.528, 0.552] | 0.639 [0.623, 0.648] | 0.445 [0.422, 0.469] | 0.523 [0.513, 0.534] | 0.576 [0.562, 0.585] |
| CNN + CBAM, mean pool | 0.564 [0.536, 0.592] | 0.590 [0.549, 0.631] | 0.539 [0.492, 0.586] | 0.550 [0.522, 0.579] | 0.569 [0.540, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 78 | 44 | 71 | 57 |
| CNN + CBAM, mean pool | 72 | 50 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.556 [0.508, 0.604] | 0.545 [0.477, 0.614] | 0.562 [0.500, 0.623] | 0.403 [0.359, 0.452] | 0.464 [0.410, 0.514] |
| CNN + CBAM, mean pool | 0.624 [0.572, 0.672] | 0.477 [0.386, 0.568] | 0.704 [0.642, 0.765] | 0.467 [0.396, 0.534] | 0.472 [0.396, 0.539] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 40 | 71 | 91 |
| CNN + CBAM, mean pool | 42 | 46 | 48 | 114 |

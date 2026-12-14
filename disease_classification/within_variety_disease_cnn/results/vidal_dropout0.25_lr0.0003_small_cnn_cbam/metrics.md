# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.660 [0.620, 0.700] | 0.346 [0.231, 0.462] | 0.696 [0.652, 0.741] | 0.117 [0.080, 0.155] | 0.175 [0.119, 0.231] |
| CNN + CBAM, mean pool | 0.460 [0.416, 0.500] | 0.538 [0.423, 0.654] | 0.451 [0.406, 0.496] | 0.102 [0.080, 0.122] | 0.172 [0.135, 0.204] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9 | 17 | 68 | 156 |
| CNN + CBAM, mean pool | 14 | 12 | 123 | 101 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.464 [0.420, 0.512] | 0.422 [0.370, 0.480] | 0.558 [0.481, 0.636] | 0.682 [0.632, 0.730] | 0.521 [0.471, 0.574] |
| CNN + CBAM, mean pool | 0.472 [0.424, 0.516] | 0.428 [0.370, 0.480] | 0.571 [0.494, 0.649] | 0.692 [0.642, 0.739] | 0.529 [0.472, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 73 | 100 | 34 | 43 |
| CNN + CBAM, mean pool | 74 | 99 | 33 | 44 |

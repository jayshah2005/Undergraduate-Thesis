# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.584 [0.540, 0.628] | 0.346 [0.231, 0.500] | 0.612 [0.567, 0.656] | 0.094 [0.060, 0.130] | 0.148 [0.095, 0.203] |
| CNN + CBAM, mean pool | 0.484 [0.436, 0.528] | 0.577 [0.423, 0.731] | 0.473 [0.424, 0.522] | 0.113 [0.088, 0.138] | 0.189 [0.146, 0.231] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9 | 17 | 87 | 137 |
| CNN + CBAM, mean pool | 15 | 11 | 118 | 106 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 [0.456, 0.540] | 0.497 [0.451, 0.549] | 0.506 [0.429, 0.572] | 0.694 [0.654, 0.731] | 0.579 [0.537, 0.623] |
| CNN + CBAM, mean pool | 0.508 [0.456, 0.560] | 0.503 [0.439, 0.566] | 0.519 [0.429, 0.610] | 0.702 [0.653, 0.748] | 0.586 [0.529, 0.638] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 86 | 87 | 38 | 39 |
| CNN + CBAM, mean pool | 87 | 86 | 37 | 40 |

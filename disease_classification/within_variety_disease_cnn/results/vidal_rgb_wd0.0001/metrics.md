# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.408 [0.372, 0.448] | 0.500 [0.423, 0.615] | 0.397 [0.357, 0.438] | 0.088 [0.072, 0.106] | 0.149 [0.123, 0.180] |
| CNN, mean pool | 0.588 [0.556, 0.620] | 0.154 [0.115, 0.192] | 0.638 [0.607, 0.670] | 0.047 [0.034, 0.062] | 0.072 [0.052, 0.094] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 13 | 13 | 135 | 89 |
| CNN, mean pool | 4 | 22 | 81 | 143 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.424, 0.516] | 0.387 [0.335, 0.439] | 0.649 [0.558, 0.740] | 0.713 [0.656, 0.775] | 0.502 [0.448, 0.554] |
| CNN, mean pool | 0.468 [0.420, 0.516] | 0.399 [0.347, 0.457] | 0.623 [0.532, 0.714] | 0.704 [0.647, 0.762] | 0.509 [0.458, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67 | 106 | 27 | 50 |
| CNN, mean pool | 69 | 104 | 29 | 48 |

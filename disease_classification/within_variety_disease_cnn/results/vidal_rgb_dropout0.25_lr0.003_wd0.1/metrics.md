# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.452, 0.528] | 0.385 [0.269, 0.500] | 0.504 [0.464, 0.540] | 0.083 [0.057, 0.107] | 0.136 [0.095, 0.176] |
| CNN, mean pool | 0.432 [0.408, 0.460] | 0.423 [0.346, 0.462] | 0.433 [0.411, 0.460] | 0.080 [0.065, 0.089] | 0.134 [0.109, 0.149] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 111 | 113 |
| CNN, mean pool | 11 | 15 | 127 | 97 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.532 [0.484, 0.580] | 0.509 [0.451, 0.572] | 0.584 [0.506, 0.675] | 0.733 [0.688, 0.780] | 0.601 [0.549, 0.653] |
| CNN, mean pool | 0.468 [0.424, 0.516] | 0.399 [0.347, 0.451] | 0.623 [0.532, 0.714] | 0.704 [0.646, 0.761] | 0.509 [0.457, 0.561] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 88 | 85 | 32 | 45 |
| CNN, mean pool | 69 | 104 | 29 | 48 |

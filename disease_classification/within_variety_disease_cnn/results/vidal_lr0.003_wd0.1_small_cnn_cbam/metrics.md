# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.548 [0.508, 0.588] | 0.346 [0.231, 0.423] | 0.571 [0.527, 0.616] | 0.086 [0.061, 0.110] | 0.137 [0.098, 0.175] |
| CNN + CBAM, mean pool | 0.480 [0.448, 0.512] | 0.346 [0.231, 0.423] | 0.496 [0.460, 0.531] | 0.074 [0.051, 0.092] | 0.122 [0.084, 0.153] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9 | 17 | 96 | 128 |
| CNN + CBAM, mean pool | 9 | 17 | 113 | 111 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.492, 0.580] | 0.549 [0.497, 0.607] | 0.506 [0.429, 0.571] | 0.714 [0.679, 0.750] | 0.621 [0.577, 0.665] |
| CNN + CBAM, mean pool | 0.556 [0.508, 0.604] | 0.590 [0.532, 0.647] | 0.481 [0.403, 0.558] | 0.718 [0.680, 0.756] | 0.648 [0.599, 0.690] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 95 | 78 | 38 | 39 |
| CNN + CBAM, mean pool | 102 | 71 | 40 | 37 |

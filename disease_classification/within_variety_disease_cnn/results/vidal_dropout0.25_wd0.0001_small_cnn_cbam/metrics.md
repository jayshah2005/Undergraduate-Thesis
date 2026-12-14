# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.420 [0.380, 0.460] | 0.346 [0.231, 0.423] | 0.429 [0.384, 0.473] | 0.066 [0.047, 0.083] | 0.110 [0.078, 0.139] |
| CNN + CBAM, mean pool | 0.412 [0.392, 0.432] | 0.385 [0.269, 0.462] | 0.415 [0.393, 0.438] | 0.071 [0.052, 0.085] | 0.120 [0.087, 0.143] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9 | 17 | 128 | 96 |
| CNN + CBAM, mean pool | 10 | 16 | 131 | 93 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 [0.444, 0.516] | 0.468 [0.428, 0.514] | 0.506 [0.442, 0.571] | 0.681 [0.645, 0.714] | 0.555 [0.517, 0.593] |
| CNN + CBAM, mean pool | 0.488 [0.448, 0.528] | 0.462 [0.416, 0.503] | 0.545 [0.468, 0.623] | 0.696 [0.654, 0.735] | 0.556 [0.514, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 81 | 92 | 38 | 39 |
| CNN + CBAM, mean pool | 80 | 93 | 35 | 42 |

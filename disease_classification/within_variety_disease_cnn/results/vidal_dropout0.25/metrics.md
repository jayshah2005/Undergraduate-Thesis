# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.480 [0.436, 0.520] | 0.308 [0.192, 0.462] | 0.500 [0.455, 0.545] | 0.067 [0.040, 0.096] | 0.110 [0.066, 0.159] |
| CNN, mean pool | 0.388 [0.348, 0.428] | 0.385 [0.269, 0.538] | 0.388 [0.348, 0.429] | 0.068 [0.047, 0.091] | 0.116 [0.080, 0.155] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 8 | 18 | 112 | 112 |
| CNN, mean pool | 10 | 16 | 137 | 87 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.432, 0.516] | 0.451 [0.399, 0.503] | 0.532 [0.468, 0.597] | 0.684 [0.644, 0.719] | 0.544 [0.493, 0.589] |
| CNN, mean pool | 0.476 [0.432, 0.520] | 0.445 [0.387, 0.503] | 0.545 [0.468, 0.623] | 0.688 [0.643, 0.732] | 0.540 [0.489, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 95 | 36 | 41 |
| CNN, mean pool | 77 | 96 | 35 | 42 |

# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.569 [0.548, 0.589] | 0.505 [0.477, 0.542] | 0.617 [0.589, 0.638] | 0.500 [0.477, 0.523] | 0.502 [0.479, 0.532] |
| CNN + ECA, mean pool | 0.589 [0.585, 0.597] | 0.720 [0.720, 0.720] | 0.489 [0.482, 0.504] | 0.517 [0.513, 0.524] | 0.602 [0.599, 0.606] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54 | 53 | 54 | 87 |
| CNN + ECA, mean pool | 77 | 30 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.488 [0.448, 0.524] | 0.548 [0.489, 0.607] | 0.416 [0.363, 0.469] | 0.529 [0.493, 0.561] | 0.538 [0.494, 0.580] |
| CNN + ECA, mean pool | 0.492 [0.444, 0.540] | 0.459 [0.393, 0.526] | 0.531 [0.460, 0.611] | 0.539 [0.487, 0.592] | 0.496 [0.441, 0.550] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 74 | 61 | 66 | 47 |
| CNN + ECA, mean pool | 62 | 73 | 53 | 60 |

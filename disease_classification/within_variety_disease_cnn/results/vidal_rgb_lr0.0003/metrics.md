# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.536 [0.512, 0.560] | 0.423 [0.385, 0.500] | 0.549 [0.522, 0.571] | 0.098 [0.087, 0.116] | 0.159 [0.142, 0.188] |
| CNN, mean pool | 0.672 [0.648, 0.696] | 0.192 [0.115, 0.269] | 0.728 [0.701, 0.754] | 0.076 [0.045, 0.109] | 0.109 [0.065, 0.156] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11 | 15 | 101 | 123 |
| CNN, mean pool | 5 | 21 | 61 | 163 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.440 [0.392, 0.488] | 0.347 [0.295, 0.405] | 0.649 [0.558, 0.740] | 0.690 [0.626, 0.759] | 0.462 [0.405, 0.519] |
| CNN, mean pool | 0.448 [0.404, 0.496] | 0.358 [0.301, 0.416] | 0.649 [0.558, 0.740] | 0.697 [0.633, 0.763] | 0.473 [0.417, 0.529] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 113 | 27 | 50 |
| CNN, mean pool | 62 | 111 | 27 | 50 |

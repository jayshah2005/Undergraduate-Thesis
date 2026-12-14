# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.460 [0.424, 0.496] | 0.423 [0.346, 0.462] | 0.464 [0.424, 0.504] | 0.084 [0.069, 0.096] | 0.140 [0.115, 0.159] |
| CNN + CBAM, mean pool | 0.480 [0.444, 0.516] | 0.423 [0.346, 0.462] | 0.487 [0.446, 0.527] | 0.087 [0.071, 0.100] | 0.145 [0.118, 0.164] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11 | 15 | 120 | 104 |
| CNN + CBAM, mean pool | 11 | 15 | 115 | 109 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 [0.464, 0.560] | 0.462 [0.399, 0.520] | 0.623 [0.545, 0.714] | 0.734 [0.683, 0.785] | 0.567 [0.509, 0.620] |
| CNN + CBAM, mean pool | 0.504 [0.456, 0.552] | 0.439 [0.382, 0.497] | 0.649 [0.571, 0.727] | 0.738 [0.685, 0.788] | 0.551 [0.494, 0.604] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 80 | 93 | 29 | 48 |
| CNN + CBAM, mean pool | 76 | 97 | 27 | 50 |

# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.296 [0.268, 0.324] | 0.654 [0.538, 0.769] | 0.254 [0.228, 0.281] | 0.092 [0.077, 0.108] | 0.162 [0.135, 0.189] |
| small ResNet, mean pool | 0.468 [0.432, 0.508] | 0.500 [0.346, 0.654] | 0.464 [0.424, 0.504] | 0.098 [0.072, 0.125] | 0.164 [0.119, 0.209] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 17 | 9 | 167 | 57 |
| small ResNet, mean pool | 13 | 13 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 [0.448, 0.532] | 0.474 [0.422, 0.526] | 0.532 [0.455, 0.610] | 0.695 [0.653, 0.736] | 0.564 [0.518, 0.607] |
| small ResNet, mean pool | 0.488 [0.440, 0.532] | 0.457 [0.399, 0.509] | 0.558 [0.468, 0.649] | 0.699 [0.650, 0.748] | 0.552 [0.500, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 82 | 91 | 36 | 41 |
| small ResNet, mean pool | 79 | 94 | 34 | 43 |

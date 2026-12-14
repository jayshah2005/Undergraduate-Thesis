# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.444 [0.404, 0.488] | 0.385 [0.269, 0.538] | 0.451 [0.411, 0.496] | 0.075 [0.051, 0.100] | 0.126 [0.086, 0.167] |
| small ResNet + CBAM, mean pool | 0.324 [0.292, 0.356] | 0.615 [0.500, 0.731] | 0.290 [0.259, 0.326] | 0.091 [0.076, 0.109] | 0.159 [0.131, 0.190] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 123 | 101 |
| small ResNet + CBAM, mean pool | 16 | 10 | 159 | 65 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 [0.452, 0.540] | 0.451 [0.399, 0.503] | 0.597 [0.506, 0.688] | 0.716 [0.670, 0.766] | 0.553 [0.504, 0.599] |
| small ResNet + CBAM, mean pool | 0.536 [0.488, 0.580] | 0.538 [0.485, 0.590] | 0.532 [0.455, 0.610] | 0.721 [0.680, 0.760] | 0.616 [0.567, 0.660] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 78 | 95 | 31 | 46 |
| small ResNet + CBAM, mean pool | 93 | 80 | 36 | 41 |

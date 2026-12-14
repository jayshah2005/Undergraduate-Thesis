# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.440 [0.396, 0.484] | 0.308 [0.192, 0.423] | 0.455 [0.406, 0.504] | 0.062 [0.040, 0.085] | 0.103 [0.067, 0.140] |
| small ResNet + CBAM, mean pool | 0.292 [0.260, 0.324] | 0.538 [0.423, 0.654] | 0.263 [0.232, 0.299] | 0.078 [0.062, 0.094] | 0.137 [0.108, 0.164] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 8 | 18 | 122 | 102 |
| small ResNet + CBAM, mean pool | 14 | 12 | 165 | 59 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 [0.456, 0.536] | 0.486 [0.434, 0.538] | 0.519 [0.455, 0.597] | 0.694 [0.655, 0.733] | 0.571 [0.526, 0.612] |
| small ResNet + CBAM, mean pool | 0.492 [0.448, 0.532] | 0.451 [0.399, 0.503] | 0.584 [0.506, 0.662] | 0.709 [0.661, 0.755] | 0.551 [0.504, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 84 | 89 | 37 | 40 |
| small ResNet + CBAM, mean pool | 78 | 95 | 32 | 45 |

# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 [0.432, 0.504] | 0.346 [0.231, 0.500] | 0.482 [0.442, 0.518] | 0.072 [0.046, 0.100] | 0.119 [0.077, 0.167] |
| small ResNet + CBAM, mean pool | 0.340 [0.304, 0.376] | 0.615 [0.538, 0.692] | 0.308 [0.268, 0.344] | 0.094 [0.080, 0.106] | 0.162 [0.140, 0.184] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9 | 17 | 116 | 108 |
| small ResNet + CBAM, mean pool | 16 | 10 | 155 | 69 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 [0.432, 0.508] | 0.434 [0.393, 0.474] | 0.545 [0.468, 0.623] | 0.682 [0.640, 0.725] | 0.530 [0.489, 0.569] |
| small ResNet + CBAM, mean pool | 0.464 [0.420, 0.508] | 0.399 [0.347, 0.451] | 0.610 [0.532, 0.701] | 0.697 [0.644, 0.750] | 0.507 [0.455, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 75 | 98 | 35 | 42 |
| small ResNet + CBAM, mean pool | 69 | 104 | 30 | 47 |

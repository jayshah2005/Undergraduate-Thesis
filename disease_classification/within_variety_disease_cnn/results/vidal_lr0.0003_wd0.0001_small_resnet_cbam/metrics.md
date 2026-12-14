# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 [0.440, 0.512] | 0.385 [0.268, 0.538] | 0.487 [0.451, 0.522] | 0.080 [0.053, 0.110] | 0.132 [0.088, 0.183] |
| small ResNet + CBAM, mean pool | 0.336 [0.300, 0.372] | 0.577 [0.462, 0.692] | 0.308 [0.268, 0.348] | 0.088 [0.072, 0.107] | 0.153 [0.125, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 115 | 109 |
| small ResNet + CBAM, mean pool | 15 | 11 | 155 | 69 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 [0.444, 0.528] | 0.462 [0.410, 0.514] | 0.545 [0.455, 0.623] | 0.696 [0.649, 0.741] | 0.556 [0.507, 0.599] |
| small ResNet + CBAM, mean pool | 0.532 [0.484, 0.580] | 0.532 [0.474, 0.590] | 0.532 [0.455, 0.610] | 0.719 [0.678, 0.762] | 0.611 [0.562, 0.658] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 80 | 93 | 35 | 42 |
| small ResNet + CBAM, mean pool | 92 | 81 | 36 | 41 |

# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.472 [0.424, 0.524] | 0.346 [0.192, 0.500] | 0.487 [0.438, 0.540] | 0.073 [0.043, 0.103] | 0.120 [0.071, 0.171] |
| small ResNet + CBAM, mean pool | 0.372 [0.332, 0.412] | 0.500 [0.385, 0.615] | 0.357 [0.317, 0.402] | 0.083 [0.064, 0.101] | 0.142 [0.110, 0.173] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9 | 17 | 115 | 109 |
| small ResNet + CBAM, mean pool | 13 | 13 | 144 | 80 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.512 [0.472, 0.556] | 0.497 [0.445, 0.549] | 0.545 [0.480, 0.610] | 0.711 [0.669, 0.748] | 0.585 [0.538, 0.630] |
| small ResNet + CBAM, mean pool | 0.520 [0.476, 0.564] | 0.503 [0.445, 0.555] | 0.558 [0.481, 0.636] | 0.719 [0.675, 0.758] | 0.592 [0.542, 0.636] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 86 | 87 | 35 | 42 |
| small ResNet + CBAM, mean pool | 87 | 86 | 34 | 43 |

# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.568 [0.540, 0.596] | 0.598 [0.566, 0.631] | 0.539 [0.500, 0.586] | 0.553 [0.527, 0.580] | 0.575 [0.549, 0.599] |
| small ResNet + ECA, mean pool | 0.560 [0.532, 0.588] | 0.590 [0.549, 0.623] | 0.531 [0.484, 0.578] | 0.545 [0.518, 0.575] | 0.567 [0.537, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73 | 49 | 59 | 69 |
| small ResNet + ECA, mean pool | 72 | 50 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.664 [0.616, 0.708] | 0.455 [0.375, 0.534] | 0.778 [0.722, 0.827] | 0.526 [0.451, 0.603] | 0.488 [0.415, 0.559] |
| small ResNet + ECA, mean pool | 0.596 [0.548, 0.640] | 0.409 [0.318, 0.500] | 0.698 [0.642, 0.753] | 0.424 [0.352, 0.488] | 0.416 [0.337, 0.486] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40 | 48 | 36 | 126 |
| small ResNet + ECA, mean pool | 36 | 52 | 49 | 113 |

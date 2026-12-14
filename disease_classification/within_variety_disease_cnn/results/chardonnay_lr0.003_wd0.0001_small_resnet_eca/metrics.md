# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.532, 0.588] | 0.467 [0.418, 0.508] | 0.648 [0.617, 0.680] | 0.559 [0.527, 0.590] | 0.509 [0.471, 0.545] |
| small ResNet + ECA, mean pool | 0.556 [0.524, 0.588] | 0.574 [0.533, 0.615] | 0.539 [0.484, 0.586] | 0.543 [0.511, 0.575] | 0.558 [0.526, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57 | 65 | 45 | 83 |
| small ResNet + ECA, mean pool | 70 | 52 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.636 [0.596, 0.676] | 0.568 [0.489, 0.636] | 0.673 [0.617, 0.728] | 0.485 [0.436, 0.538] | 0.524 [0.467, 0.577] |
| small ResNet + ECA, mean pool | 0.636 [0.588, 0.680] | 0.443 [0.352, 0.534] | 0.741 [0.685, 0.796] | 0.481 [0.410, 0.553] | 0.462 [0.384, 0.533] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 50 | 38 | 53 | 109 |
| small ResNet + ECA, mean pool | 39 | 49 | 42 | 120 |

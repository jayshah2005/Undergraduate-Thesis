# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.624 [0.588, 0.660] | 0.192 [0.115, 0.269] | 0.674 [0.634, 0.710] | 0.064 [0.038, 0.093] | 0.096 [0.058, 0.140] |
| small ResNet, mean pool | 0.476 [0.432, 0.520] | 0.308 [0.192, 0.462] | 0.496 [0.446, 0.545] | 0.066 [0.040, 0.096] | 0.109 [0.067, 0.158] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 5 | 21 | 73 | 151 |
| small ResNet, mean pool | 8 | 18 | 113 | 111 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 [0.444, 0.540] | 0.445 [0.393, 0.497] | 0.597 [0.506, 0.688] | 0.713 [0.663, 0.769] | 0.548 [0.496, 0.596] |
| small ResNet, mean pool | 0.480 [0.436, 0.524] | 0.439 [0.387, 0.491] | 0.571 [0.481, 0.662] | 0.697 [0.649, 0.750] | 0.539 [0.491, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 77 | 96 | 31 | 46 |
| small ResNet, mean pool | 76 | 97 | 33 | 44 |

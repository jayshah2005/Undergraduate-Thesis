# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.569 [0.536, 0.601] | 0.570 [0.514, 0.626] | 0.567 [0.532, 0.610] | 0.500 [0.468, 0.533] | 0.533 [0.493, 0.571] |
| small ResNet + CBAM, mean pool | 0.548 [0.508, 0.589] | 0.701 [0.645, 0.748] | 0.433 [0.376, 0.489] | 0.484 [0.454, 0.516] | 0.573 [0.537, 0.608] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61 | 46 | 61 | 80 |
| small ResNet + CBAM, mean pool | 75 | 32 | 80 | 61 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 [0.460, 0.544] | 0.341 [0.289, 0.393] | 0.690 [0.628, 0.752] | 0.568 [0.506, 0.635] | 0.426 [0.372, 0.482] |
| small ResNet + CBAM, mean pool | 0.492 [0.452, 0.536] | 0.230 [0.178, 0.289] | 0.805 [0.743, 0.867] | 0.585 [0.491, 0.690] | 0.330 [0.262, 0.404] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 46 | 89 | 35 | 78 |
| small ResNet + CBAM, mean pool | 31 | 104 | 22 | 91 |

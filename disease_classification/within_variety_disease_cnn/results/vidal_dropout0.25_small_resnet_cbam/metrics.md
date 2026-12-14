# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.428 [0.384, 0.468] | 0.385 [0.269, 0.500] | 0.433 [0.388, 0.478] | 0.073 [0.051, 0.096] | 0.123 [0.085, 0.162] |
| small ResNet + CBAM, mean pool | 0.396 [0.352, 0.436] | 0.538 [0.423, 0.654] | 0.379 [0.335, 0.424] | 0.092 [0.072, 0.110] | 0.156 [0.123, 0.188] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 127 | 97 |
| small ResNet + CBAM, mean pool | 14 | 12 | 139 | 85 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 [0.436, 0.516] | 0.445 [0.399, 0.491] | 0.545 [0.468, 0.623] | 0.688 [0.645, 0.729] | 0.540 [0.496, 0.584] |
| small ResNet + CBAM, mean pool | 0.512 [0.472, 0.552] | 0.497 [0.445, 0.543] | 0.545 [0.468, 0.623] | 0.711 [0.672, 0.750] | 0.585 [0.540, 0.626] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77 | 96 | 35 | 42 |
| small ResNet + CBAM, mean pool | 86 | 87 | 35 | 42 |

# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.428 [0.380, 0.476] | 0.462 [0.346, 0.577] | 0.424 [0.375, 0.473] | 0.085 [0.062, 0.107] | 0.144 [0.105, 0.182] |
| small ResNet + CBAM, mean pool | 0.412 [0.372, 0.452] | 0.462 [0.346, 0.577] | 0.406 [0.366, 0.451] | 0.083 [0.066, 0.100] | 0.140 [0.111, 0.170] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12 | 14 | 129 | 95 |
| small ResNet + CBAM, mean pool | 12 | 14 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.492 [0.448, 0.532] | 0.451 [0.399, 0.503] | 0.584 [0.506, 0.662] | 0.709 [0.663, 0.755] | 0.551 [0.500, 0.596] |
| small ResNet + CBAM, mean pool | 0.496 [0.456, 0.536] | 0.474 [0.428, 0.520] | 0.545 [0.468, 0.623] | 0.701 [0.661, 0.741] | 0.566 [0.522, 0.605] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 78 | 95 | 32 | 45 |
| small ResNet + CBAM, mean pool | 82 | 91 | 35 | 42 |

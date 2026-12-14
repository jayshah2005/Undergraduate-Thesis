# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 [0.428, 0.508] | 0.385 [0.269, 0.538] | 0.478 [0.433, 0.522] | 0.079 [0.052, 0.107] | 0.131 [0.087, 0.177] |
| small ResNet + CBAM, mean pool | 0.404 [0.376, 0.432] | 0.500 [0.462, 0.577] | 0.393 [0.362, 0.424] | 0.087 [0.078, 0.101] | 0.149 [0.134, 0.172] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 117 | 107 |
| small ResNet + CBAM, mean pool | 13 | 13 | 136 | 88 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 [0.432, 0.504] | 0.428 [0.382, 0.474] | 0.558 [0.494, 0.623] | 0.685 [0.645, 0.724] | 0.527 [0.486, 0.568] |
| small ResNet + CBAM, mean pool | 0.460 [0.416, 0.504] | 0.405 [0.353, 0.451] | 0.584 [0.494, 0.675] | 0.686 [0.634, 0.737] | 0.509 [0.459, 0.555] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74 | 99 | 34 | 43 |
| small ResNet + CBAM, mean pool | 70 | 103 | 32 | 45 |

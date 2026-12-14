# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.392 [0.352, 0.436] | 0.462 [0.346, 0.577] | 0.384 [0.339, 0.429] | 0.080 [0.060, 0.100] | 0.136 [0.102, 0.171] |
| small ResNet + CBAM, mean pool | 0.408 [0.364, 0.452] | 0.385 [0.269, 0.500] | 0.411 [0.366, 0.460] | 0.070 [0.048, 0.093] | 0.119 [0.081, 0.157] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12 | 14 | 138 | 86 |
| small ResNet + CBAM, mean pool | 10 | 16 | 132 | 92 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.536 [0.492, 0.584] | 0.538 [0.480, 0.595] | 0.532 [0.455, 0.610] | 0.721 [0.680, 0.759] | 0.616 [0.568, 0.662] |
| small ResNet + CBAM, mean pool | 0.492 [0.452, 0.532] | 0.445 [0.399, 0.491] | 0.597 [0.532, 0.662] | 0.713 [0.670, 0.755] | 0.548 [0.504, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 93 | 80 | 36 | 41 |
| small ResNet + CBAM, mean pool | 77 | 96 | 31 | 46 |

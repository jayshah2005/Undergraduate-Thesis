# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.568 [0.520, 0.616] | 0.308 [0.192, 0.423] | 0.598 [0.549, 0.647] | 0.082 [0.050, 0.115] | 0.129 [0.079, 0.182] |
| small ResNet + ECA, mean pool | 0.416 [0.372, 0.460] | 0.500 [0.346, 0.615] | 0.406 [0.357, 0.455] | 0.089 [0.066, 0.110] | 0.151 [0.112, 0.187] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 8 | 18 | 90 | 134 |
| small ResNet + ECA, mean pool | 13 | 13 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.488 [0.448, 0.532] | 0.468 [0.416, 0.520] | 0.532 [0.455, 0.610] | 0.692 [0.652, 0.733] | 0.559 [0.512, 0.601] |
| small ResNet + ECA, mean pool | 0.532 [0.484, 0.580] | 0.486 [0.422, 0.543] | 0.636 [0.558, 0.714] | 0.750 [0.701, 0.798] | 0.589 [0.536, 0.642] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 81 | 92 | 36 | 41 |
| small ResNet + ECA, mean pool | 84 | 89 | 28 | 49 |

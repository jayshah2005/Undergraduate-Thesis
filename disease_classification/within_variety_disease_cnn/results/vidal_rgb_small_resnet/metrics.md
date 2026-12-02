# Disease CNN: small ResNet, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.396 [0.360, 0.432] | 0.423 [0.308, 0.538] | 0.393 [0.357, 0.429] | 0.075 [0.055, 0.093] | 0.127 [0.093, 0.159] |
| small ResNet, mean pool | 0.440 [0.420, 0.464] | 0.462 [0.462, 0.462] | 0.438 [0.415, 0.464] | 0.087 [0.084, 0.091] | 0.146 [0.142, 0.152] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11 | 15 | 136 | 88 |
| small ResNet, mean pool | 12 | 14 | 126 | 98 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 [0.444, 0.524] | 0.468 [0.428, 0.509] | 0.519 [0.442, 0.597] | 0.686 [0.647, 0.726] | 0.557 [0.519, 0.596] |
| small ResNet, mean pool | 0.488 [0.448, 0.528] | 0.468 [0.422, 0.514] | 0.532 [0.455, 0.610] | 0.692 [0.650, 0.735] | 0.559 [0.516, 0.599] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81 | 92 | 37 | 40 |
| small ResNet, mean pool | 81 | 92 | 36 | 41 |

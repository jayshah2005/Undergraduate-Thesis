# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.296 [0.264, 0.328] | 0.615 [0.500, 0.731] | 0.259 [0.228, 0.290] | 0.088 [0.073, 0.104] | 0.154 [0.127, 0.183] |
| small ResNet + CBAM, mean pool | 0.352 [0.312, 0.392] | 0.500 [0.385, 0.615] | 0.335 [0.295, 0.375] | 0.080 [0.061, 0.099] | 0.138 [0.105, 0.172] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 16 | 10 | 166 | 58 |
| small ResNet + CBAM, mean pool | 13 | 13 | 149 | 75 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.492 [0.456, 0.528] | 0.462 [0.416, 0.503] | 0.558 [0.494, 0.610] | 0.702 [0.667, 0.735] | 0.557 [0.518, 0.596] |
| small ResNet + CBAM, mean pool | 0.512 [0.468, 0.552] | 0.486 [0.434, 0.538] | 0.571 [0.494, 0.649] | 0.718 [0.675, 0.761] | 0.579 [0.534, 0.622] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 80 | 93 | 34 | 43 |
| small ResNet + CBAM, mean pool | 84 | 89 | 33 | 44 |

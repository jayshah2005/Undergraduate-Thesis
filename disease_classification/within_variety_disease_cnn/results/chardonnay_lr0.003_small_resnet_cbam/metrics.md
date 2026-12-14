# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 [0.540, 0.588] | 0.648 [0.623, 0.672] | 0.484 [0.445, 0.523] | 0.545 [0.524, 0.567] | 0.592 [0.575, 0.610] |
| small ResNet + CBAM, mean pool | 0.532 [0.504, 0.560] | 0.623 [0.598, 0.648] | 0.445 [0.398, 0.492] | 0.517 [0.493, 0.542] | 0.565 [0.544, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 79 | 43 | 66 | 62 |
| small ResNet + CBAM, mean pool | 76 | 46 | 71 | 57 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.572 [0.528, 0.616] | 0.500 [0.420, 0.580] | 0.611 [0.562, 0.660] | 0.411 [0.360, 0.462] | 0.451 [0.388, 0.510] |
| small ResNet + CBAM, mean pool | 0.656 [0.608, 0.704] | 0.466 [0.375, 0.557] | 0.759 [0.704, 0.815] | 0.512 [0.440, 0.589] | 0.488 [0.410, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44 | 44 | 63 | 99 |
| small ResNet + CBAM, mean pool | 41 | 47 | 39 | 123 |

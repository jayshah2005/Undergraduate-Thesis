# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.524, 0.563] | 0.667 [0.635, 0.694] | 0.481 [0.454, 0.505] | 0.399 [0.383, 0.414] | 0.499 [0.480, 0.518] |
| small ResNet + ECA, mean pool | 0.591 [0.571, 0.610] | 0.647 [0.616, 0.678] | 0.562 [0.538, 0.586] | 0.433 [0.415, 0.451] | 0.519 [0.498, 0.539] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 170 | 85 | 256 | 237 |
| small ResNet + ECA, mean pool | 165 | 90 | 216 | 277 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.663 [0.645, 0.681] | 0.650 [0.626, 0.672] | 0.687 [0.659, 0.717] | 0.786 [0.770, 0.803] | 0.711 [0.694, 0.728] |
| small ResNet + ECA, mean pool | 0.672 [0.654, 0.689] | 0.625 [0.601, 0.645] | 0.756 [0.729, 0.784] | 0.819 [0.800, 0.837] | 0.709 [0.691, 0.726] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 414 | 223 | 113 | 248 |
| small ResNet + ECA, mean pool | 398 | 239 | 88 | 273 |

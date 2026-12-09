# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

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

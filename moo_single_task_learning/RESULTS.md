# MOO (six-head models): results

## What was tried

### Settings

AdamW:

| setting | learning rate | weight decay | dropout |
|---|---|---|---|
| 6 | 0.0003 | 0.1 | 0.25 |
| 11 | 0.001 | 0.1 | 0.25 |
| 17 | 0.003 | 0.1 | 0.25 |

SGD (momentum 0.9):

| setting | learning rate | weight decay | dropout |
|---|---|---|---|
| S5 | 0.001 | 0.005 | 0.25 |
| S11 | 0.003 | 0.005 | 0.25 |
| S17 | 0.01 | 0.005 | 0.25 |
| S23 | 0.03 | 0.005 | 0.25 |
| S29 | 0.1 | 0.005 | 0.25 |

- **One network, six outputs:** four variety heads, red blotch and leafroll, on a shared backbone; every head trains and is scored on all 998 leaves (leafroll keeps Cab Franc, which has 1 leafroll leaf in 250).
- **Networks:** the small CNN and the small ResNet, attention pooling.
- **Methods (how the six gradients are combined):** LS (plain sum), MGDA, MGDA-GN, MGDA-LN, MGDA-LGN, SVD-PGA, OSNMF-PGA, UPGrad.
- **Bands:** all 204 bands and RGB.
- **AdamW:** weight decay 0.1 and dropout 0.25 fixed; learning rate 0.0003 / 0.001 / 0.003 (settings 6, 11, 17).
- **SGD** (momentum 0.9): weight decay 0.005 and dropout 0.25 fixed; learning rate 0.001 / 0.003 / 0.01 / 0.03 / 0.1 (settings S5, S11, S17, S23, S29).
- **Why these are fixed:** across the full grid (AdamW settings 1–18, SGD S1–S30, seed 0), dropout 0.25 had the lowest validation loss most often with both optimisers, and weight decay 0.005 with SGD; AdamW's weight decay was a near-tie (0.1 had the smallest median excess loss). The other settings' runs stay on disk.
- **Seeds:** 5 per setting.
- **Checkpoint:** one for every task: the epoch with the lowest summed validation loss of all six heads, so each model is one network for all tasks. (Training also saves each task's own best epoch; not used here.)
- **The same for every model:** whole leaf on a 212 × 212 canvas; batch 8; rotations and flips; up to 80 epochs, early stopping with patience 15; class-weighted cross-entropy per head.

| network | optimiser | bands | settings trained | methods | models |
|---|---|---|---|---|---|

## Summary

| task | chance | variety-only rule | logistic regression (204 bands) | set 1, top (204 bands) | set 1, top (RGB) | set 2, BA median (range) |
|---|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | 0.250 · 0.250 |  | 0.885 · 0.963 | – | – | 0 of 64 ready |
| Leafroll, pooled, all 998 leaves | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | – | – | 0 of 64 ready |
| Red blotch, pooled, all 998 leaves | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | – | – | 0 of 64 ready |

## Set 1: one setting per method, the same on every fold

### Variety (4 classes), all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.250 | 0.250 |
|  | *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
|  | *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |

### Leafroll, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.257 |
|  | *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
|  | *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
|  | *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |

### Red blotch, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.638 |
|  | *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
|  | *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
|  | *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |

## Set 2: each method tuned per fold

### Variety (4 classes), all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

### Leafroll, pooled, all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

### Red blotch, pooled, all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | 204 bands | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | 204 bands | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | 204 bands | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | 204 bands | pending (0 of 5 settings) |  |  |
| six-head CNN, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, LS | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-GN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, MGDA-LGN | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, SVD-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, OSNMF-PGA | RGB | pending (0 of 3 settings) |  |  |
| six-head small ResNet, AdamW, UPGrad | RGB | pending (0 of 3 settings) |  |  |
| six-head CNN, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head CNN, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, LS | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-GN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, MGDA-LGN | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, SVD-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, OSNMF-PGA | RGB | pending (0 of 5 settings) |  |  |
| six-head small ResNet, SGD, UPGrad | RGB | pending (0 of 5 settings) |  |  |

## All results

### Variety (4 classes), all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.250 | 0.250 |
| *logistic regression* | 204 bands |  |  |  | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] |
| *logistic regression* | RGB |  |  |  | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] |

### Leafroll, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |

### Red blotch, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
| *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
| *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |

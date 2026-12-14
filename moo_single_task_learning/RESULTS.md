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
| six-head CNN | AdamW | 204 bands | 6, 11 | 8 | 15 models; 15 with 5 seeds on every fold |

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

*Not shown yet: 8 more methods, waiting for their settings to finish (15 of 24 settings done). Methods with no finished setting are not counted.*

### Leafroll, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.257 |
|  | *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
|  | *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
|  | *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |

*Not shown yet: 8 more methods, waiting for their settings to finish (15 of 24 settings done). Methods with no finished setting are not counted.*

### Red blotch, pooled, all 998 leaves

| # | method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|---|
|  | *chance* |  |  |  |  | 0.500 | 0.638 |
|  | *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
|  | *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
|  | *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |

*Not shown yet: 8 more methods, waiting for their settings to finish (15 of 24 settings done). Methods with no finished setting are not counted.*

## Set 2: each method tuned per fold

### Variety (4 classes), all 998 leaves

| method | bands | setting chosen per fold (F = fold) | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (1 of 3 settings) |  |  |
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
| six-head CNN, AdamW, LS | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (1 of 3 settings) |  |  |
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
| six-head CNN, AdamW, LS | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-GN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, MGDA-LGN | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, SVD-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, OSNMF-PGA | 204 bands | pending (2 of 3 settings) |  |  |
| six-head CNN, AdamW, UPGrad | 204 bands | pending (1 of 3 settings) |  |  |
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
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.893 [0.882, 0.903] | 0.969 [0.965, 0.973] |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.889 [0.875, 0.902] | 0.964 [0.957, 0.970] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.888 [0.875, 0.901] | 0.963 [0.958, 0.969] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.885 [0.871, 0.899] | 0.948 [0.940, 0.956] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.896 [0.884, 0.908] | 0.957 [0.951, 0.963] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.885 [0.872, 0.899] | 0.953 [0.948, 0.959] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.923 [0.910, 0.935] | 0.973 [0.965, 0.980] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.892 [0.880, 0.904] | 0.963 [0.958, 0.968] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.881 [0.866, 0.895] | 0.942 [0.933, 0.952] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.881 [0.867, 0.894] | 0.951 [0.944, 0.957] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.907 [0.896, 0.918] | 0.971 [0.966, 0.976] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.856 [0.840, 0.871] | 0.944 [0.935, 0.952] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.891 [0.879, 0.903] | 0.960 [0.954, 0.966] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.852 [0.837, 0.866] | 0.943 [0.935, 0.950] |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.915 [0.905, 0.924] | 0.974 [0.970, 0.977] |

### Leafroll, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.257 |
| *logistic regression* | 204 bands |  |  |  | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] |
| *logistic regression* | RGB |  |  |  | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] |
| *variety-only rule* |  |  |  |  | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.767 [0.765, 0.771] | 0.429 [0.410, 0.458] |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.736 [0.721, 0.751] | 0.424 [0.403, 0.453] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.753 [0.739, 0.767] | 0.422 [0.404, 0.447] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.752 [0.739, 0.763] | 0.420 [0.403, 0.443] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.748 [0.734, 0.760] | 0.386 [0.375, 0.404] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.724 [0.709, 0.741] | 0.436 [0.416, 0.461] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.754 [0.741, 0.766] | 0.404 [0.391, 0.426] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.747 [0.733, 0.760] | 0.401 [0.388, 0.423] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.738 [0.723, 0.753] | 0.431 [0.409, 0.464] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.743 [0.729, 0.756] | 0.389 [0.376, 0.407] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.755 [0.745, 0.764] | 0.431 [0.411, 0.461] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.716 [0.702, 0.731] | 0.389 [0.375, 0.410] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.752 [0.738, 0.766] | 0.405 [0.389, 0.431] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.721 [0.708, 0.734] | 0.394 [0.385, 0.407] |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.763 [0.758, 0.768] | 0.421 [0.401, 0.452] |

### Red blotch, pooled, all 998 leaves

| method | bands | setting | seeds | mean val. loss | bal. acc. [95% CI] | AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| *chance* |  |  |  |  | 0.500 | 0.638 |
| *logistic regression* | 204 bands |  |  |  | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] |
| *logistic regression* | RGB |  |  |  | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] |
| *variety-only rule* |  |  |  |  | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.0638 (six-head only) | 0.698 [0.687, 0.709] | 0.855 [0.849, 0.861] |
| [six-head CNN, AdamW, LS](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.2484 (six-head only) | 0.700 [0.689, 0.711] | 0.859 [0.852, 0.865] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3778 (six-head only) | 0.689 [0.679, 0.700] | 0.844 [0.838, 0.851] |
| [six-head CNN, AdamW, MGDA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7379 (six-head only) | 0.690 [0.681, 0.700] | 0.845 [0.838, 0.852] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6866 (six-head only) | 0.698 [0.687, 0.709] | 0.848 [0.842, 0.856] |
| [six-head CNN, AdamW, MGDA-GN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.5658 (six-head only) | 0.696 [0.685, 0.708] | 0.852 [0.846, 0.859] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.3993 (six-head only) | 0.687 [0.674, 0.699] | 0.852 [0.844, 0.861] |
| [six-head CNN, AdamW, MGDA-LGN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.9260 (six-head only) | 0.696 [0.684, 0.708] | 0.844 [0.838, 0.851] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.5898 (six-head only) | 0.695 [0.682, 0.708] | 0.846 [0.838, 0.854] |
| [six-head CNN, AdamW, MGDA-LN](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.0014 (six-head only) | 0.695 [0.683, 0.707] | 0.843 [0.836, 0.851] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.6122 (six-head only) | 0.698 [0.685, 0.710] | 0.850 [0.843, 0.858] |
| [six-head CNN, AdamW, OSNMF-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 3.7006 (six-head only) | 0.715 [0.703, 0.727] | 0.861 [0.854, 0.867] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.7023 (six-head only) | 0.691 [0.678, 0.703] | 0.850 [0.842, 0.857] |
| [six-head CNN, AdamW, SVD-PGA](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.001, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 4.1651 (six-head only) | 0.681 [0.669, 0.692] | 0.849 [0.842, 0.857] |
| [six-head CNN, AdamW, UPGrad](../moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1_all998/final_report.md) | 204 bands | AdamW lr 0.0003, weight decay 0.1, dropout 0.25 | 5 seeds × 5 folds | 2.1005 (six-head only) | 0.696 [0.687, 0.705] | 0.850 [0.842, 0.859] |

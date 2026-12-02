# Tuning grid: results

Built by `tuning_grid/score_grid.py` from the saved predictions. The grid and the rule for choosing a setting are in [README.md](README.md), fixed before the runs. This is an extra analysis, not one of the plan's comparisons ([ANALYSIS_PLAN.md](../ANALYSIS_PLAN.md), "Extra").

**How to read it.** Each test row (fold) uses the setting with the lowest validation loss on its own validation row: the mean over 5 seeds of each seed's lowest loss. The test rows choose nothing. A tuned model's prediction for a leaf comes from the setting that leaf's row chose. Scores, intervals and resamples are those of [COMPARISONS.md](../COMPARISONS.md), and "plan" is the plan's model (lr 1e-3, weight decay 1e-2, dropout 0.5), the same row as there. A comparison gets ✓ (A better) or ✗ (A worse) only when its paired 95% interval excludes 0 and A beats (or loses to) B in at least 4 of the 5 seeds.

## Summary

Disease, 204 bands, mean pooling; Δ balanced accuracy [95% CI] and the mark (54 comparisons):

| setting | network | plan: bal. acc. | tuned: bal. acc. | tuned − plan | tuned − logistic regression | tuned − variety-only rule | folds that kept the plan's setting |
|---|---|---|---|---|---|---|---|
| Leafroll, Baco | CNN | 0.497 [0.468, 0.528] | 0.587 [0.558, 0.617] | +0.090 [+0.061, +0.122] | +0.150 [+0.083, +0.217] ✓ |  | 0 of 5 |
| Leafroll, Baco | small ResNet | 0.550 [0.526, 0.575] | 0.563 [0.531, 0.597] | +0.013 [-0.015, +0.042] | +0.126 [+0.060, +0.190] ✓ |  | 0 of 5 |
| Leafroll, Chardonnay | CNN | 0.569 [0.537, 0.601] | 0.531 [0.503, 0.558] | -0.038 [-0.074, -0.006] | -0.002 [-0.063, +0.058] |  | 0 of 5 |
| Leafroll, Chardonnay | small ResNet | 0.564 [0.536, 0.592] | 0.534 [0.506, 0.561] | -0.031 [-0.062, +0.002] | +0.001 [-0.064, +0.068] |  | 0 of 5 |
| Leafroll, Vidal | CNN | 0.454 [0.394, 0.522] | 0.422 [0.356, 0.497] | -0.032 [-0.111, +0.050] | -0.035 [-0.139, +0.068] |  | 0 of 5 |
| Leafroll, Vidal | small ResNet | 0.492 [0.419, 0.569] | 0.496 [0.423, 0.569] | +0.004 [-0.079, +0.080] | +0.039 [-0.085, +0.159] |  | 0 of 5 |
| Leafroll, pooled, Baco + Chardonnay + Vidal | CNN | 0.598 [0.579, 0.617] | 0.610 [0.590, 0.630] | +0.012 [-0.008, +0.031] | +0.023 [-0.010, +0.056] | -0.067 [-0.087, -0.047] ✗ | 0 of 5 |
| Leafroll, pooled, Baco + Chardonnay + Vidal | small ResNet | 0.584 [0.563, 0.604] | 0.619 [0.599, 0.640] | +0.034 [+0.015, +0.054] | +0.032 [-0.000, +0.065] | -0.057 [-0.077, -0.037] ✗ | 0 of 5 |
| Red blotch, Baco | CNN | 0.500 [0.459, 0.543] | 0.517 [0.465, 0.572] | +0.017 [-0.034, +0.069] | -0.031 [-0.096, +0.037] |  | 1 of 5 |
| Red blotch, Baco | small ResNet | 0.508 [0.471, 0.545] | 0.498 [0.451, 0.545] | -0.009 [-0.052, +0.031] | -0.050 [-0.119, +0.016] |  | 0 of 5 |
| Red blotch, Chardonnay | CNN | 0.523 [0.474, 0.571] | 0.554 [0.499, 0.612] | +0.031 [-0.014, +0.077] | -0.042 [-0.092, +0.005] |  | 0 of 5 |
| Red blotch, Chardonnay | small ResNet | 0.589 [0.537, 0.642] | 0.563 [0.511, 0.616] | -0.026 [-0.062, +0.010] | -0.034 [-0.086, +0.015] |  | 1 of 5 |
| Red blotch, Vidal | CNN | 0.518 [0.467, 0.570] | 0.512 [0.464, 0.557] | -0.006 [-0.045, +0.030] | -0.026 [-0.093, +0.037] |  | 1 of 5 |
| Red blotch, Vidal | small ResNet | 0.546 [0.490, 0.600] | 0.502 [0.458, 0.545] | -0.044 [-0.091, +0.004] | -0.036 [-0.100, +0.022] |  | 0 of 5 |
| Red blotch, pooled, all 998 leaves | CNN | 0.693 [0.674, 0.710] | 0.682 [0.663, 0.700] | -0.011 [-0.027, +0.006] | +0.018 [-0.004, +0.040] | -0.024 [-0.043, -0.005] ✗ | 0 of 5 |
| Red blotch, pooled, all 998 leaves | CNN + CBAM | 0.702 [0.684, 0.720] | 0.702 [0.684, 0.719] | -0.000 [-0.017, +0.017] | +0.039 [+0.017, +0.060] ✓ | -0.004 [-0.022, +0.014] | 0 of 5 |
| Red blotch, pooled, all 998 leaves | small ResNet | 0.691 [0.673, 0.709] | 0.690 [0.671, 0.708] | -0.001 [-0.016, +0.014] | +0.027 [+0.007, +0.047] ✓ | -0.016 [-0.035, +0.003] | 0 of 5 |
| Red blotch, pooled, trained without Cab Franc | CNN | 0.604 [0.582, 0.626] | 0.604 [0.582, 0.626] | -0.001 [-0.019, +0.019] | +0.024 [-0.003, +0.050] | -0.015 [-0.037, +0.007] | 0 of 5 |
| Red blotch, pooled, trained without Cab Franc | small ResNet | 0.604 [0.580, 0.626] | 0.598 [0.574, 0.623] | -0.005 [-0.025, +0.014] | +0.019 [-0.009, +0.045] | -0.021 [-0.045, +0.004] | 0 of 5 |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc | CNN | 0.607 [0.585, 0.629] | 0.597 [0.575, 0.621] | -0.009 [-0.029, +0.011] | +0.007 [-0.019, +0.031] | -0.012 [-0.034, +0.012] | 0 of 5 |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc | CNN + CBAM | 0.616 [0.594, 0.638] | 0.611 [0.590, 0.631] | -0.005 [-0.025, +0.016] | +0.021 [-0.004, +0.047] | +0.002 [-0.019, +0.022] | 0 of 5 |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc | small ResNet | 0.601 [0.578, 0.624] | 0.601 [0.579, 0.625] | +0.001 [-0.018, +0.019] | +0.011 [-0.012, +0.034] | -0.008 [-0.030, +0.016] | 0 of 5 |

CNN + CBAM is tuned on red blotch, all 998 leaves, only. It was added after the grid because it was the one disease model at 0.70, so it was chosen by its test score and its tuned result is likely optimistic.

MOO and variety: scored here when their grids finish.

## Disease

### Leafroll, Baco

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.438 [0.385, 0.493] | 0.468 [0.402, 0.538] | 0.424 [0.383, 0.491] |
| CNN, mean pool (plan) | 0.497 [0.468, 0.528] | 0.521 [0.500, 0.544] | 0.466 [0.443, 0.509] |
| CNN, mean pool, tuned | 0.587 [0.558, 0.617] | 0.566 [0.542, 0.590] | 0.491 [0.462, 0.545] |
| small ResNet, mean pool (plan) | 0.550 [0.526, 0.575] | 0.561 [0.543, 0.580] | 0.478 [0.459, 0.521] |
| small ResNet, mean pool, tuned | 0.563 [0.531, 0.597] | 0.566 [0.541, 0.591] | 0.506 [0.474, 0.550] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.431; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.587 vs 0.497 | +0.090 [+0.061, +0.122] | 3 / 2 |  | 0.566 vs 0.521 | +0.044 [+0.025, +0.064] | 3 / 2 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.563 vs 0.550 | +0.013 [-0.015, +0.042] | 3 / 2 |  | 0.566 vs 0.561 | +0.005 [-0.013, +0.023] | 2 / 3 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.587 vs 0.438 | +0.150 [+0.083, +0.217] | 5 / 0 | ✓ | 0.566 vs 0.468 | +0.098 [+0.034, +0.159] | 5 / 0 | ✓ |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.563 vs 0.438 | +0.126 [+0.060, +0.190] | 5 / 0 | ✓ | 0.566 vs 0.468 | +0.098 [+0.036, +0.158] | 5 / 0 | ✓ |

Marked, of 4 comparisons: balanced accuracy 2 ✓ and 0 ✗; AUC 2 ✓ and 0 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.0001 / 0.5 (0.915 vs 0.955) | 0.003 / 0.1 / 0.5 (0.783 vs 0.842) | 0.003 / 0.01 / 0.25 (0.472 vs 0.490) | 0.0003 / 0.0001 / 0.5 (0.673 vs 0.694) | 0.001 / 0.0001 / 0.5 (0.829 vs 0.848) |
| small ResNet, mean pool, tuned | 0.003 / 0.1 / 0.5 (0.928 vs 0.987) | 0.001 / 0.0001 / 0.25 (0.798 vs 0.830) | 0.0003 / 0.0001 / 0.5 (0.463 vs 0.516) | 0.003 / 0.0001 / 0.5 (0.671 vs 0.676) | 0.0003 / 0.01 / 0.5 (0.827 vs 0.867) |

### Leafroll, Chardonnay

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.533 [0.473, 0.593] | 0.528 [0.458, 0.599] | 0.482 [0.443, 0.546] |
| CNN, mean pool (plan) | 0.569 [0.537, 0.601] | 0.563 [0.532, 0.594] | 0.574 [0.535, 0.620] |
| CNN, mean pool, tuned | 0.531 [0.503, 0.558] | 0.555 [0.525, 0.586] | 0.573 [0.534, 0.620] |
| small ResNet, mean pool (plan) | 0.564 [0.536, 0.592] | 0.568 [0.538, 0.597] | 0.605 [0.571, 0.646] |
| small ResNet, mean pool, tuned | 0.534 [0.506, 0.561] | 0.546 [0.518, 0.576] | 0.563 [0.523, 0.622] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.488; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.531 vs 0.569 | -0.038 [-0.074, -0.006] | 2 / 3 |  | 0.555 vs 0.563 | -0.008 [-0.030, +0.013] | 2 / 3 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.534 vs 0.564 | -0.031 [-0.062, +0.002] | 1 / 4 |  | 0.546 vs 0.568 | -0.021 [-0.044, +0.002] | 1 / 4 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.531 vs 0.533 | -0.002 [-0.063, +0.058] | 4 / 1 |  | 0.555 vs 0.528 | +0.027 [-0.037, +0.089] | 2 / 3 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.534 vs 0.533 | +0.001 [-0.064, +0.068] | 1 / 4 |  | 0.546 vs 0.528 | +0.018 [-0.052, +0.089] | 3 / 2 |  |

Marked, of 4 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 0 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.0001 / 0.5 (0.738 vs 0.764) | 0.003 / 0.0001 / 0.25 (0.792 vs 0.833) | 0.003 / 0.0001 / 0.25 (0.495 vs 0.500) | 0.001 / 0.1 / 0.5 (0.528 vs 0.538) | 0.003 / 0.01 / 0.5 (0.663 vs 0.670) |
| small ResNet, mean pool, tuned | 0.003 / 0.01 / 0.25 (0.756 vs 0.774) | 0.003 / 0.01 / 0.5 (0.823 vs 0.872) | 0.0003 / 0.0001 / 0.25 (0.473 vs 0.497) | 0.0003 / 0.01 / 0.5 (0.532 vs 0.538) | 0.003 / 0.01 / 0.5 (0.649 vs 0.670) |

### Leafroll, Vidal

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.457 [0.370, 0.543] | 0.432 [0.335, 0.543] | 0.115 [0.079, 0.223] |
| CNN, mean pool (plan) | 0.454 [0.394, 0.522] | 0.424 [0.374, 0.473] | 0.091 [0.086, 0.113] |
| CNN, mean pool, tuned | 0.422 [0.356, 0.497] | 0.424 [0.353, 0.497] | 0.090 [0.082, 0.117] |
| small ResNet, mean pool (plan) | 0.492 [0.419, 0.569] | 0.469 [0.399, 0.547] | 0.106 [0.092, 0.164] |
| small ResNet, mean pool, tuned | 0.496 [0.423, 0.569] | 0.469 [0.387, 0.554] | 0.102 [0.088, 0.137] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.104; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.422 vs 0.454 | -0.032 [-0.111, +0.050] | 2 / 3 |  | 0.424 vs 0.424 | -0.000 [-0.044, +0.047] | 2 / 3 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.496 vs 0.492 | +0.004 [-0.079, +0.080] | 3 / 2 |  | 0.469 vs 0.469 | -0.000 [-0.063, +0.068] | 3 / 2 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.422 vs 0.457 | -0.035 [-0.139, +0.068] | 2 / 3 |  | 0.424 vs 0.432 | -0.008 [-0.123, +0.101] | 2 / 3 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.496 vs 0.457 | +0.039 [-0.085, +0.159] | 4 / 1 |  | 0.469 vs 0.432 | +0.037 [-0.094, +0.160] | 4 / 1 |  |

Marked, of 4 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 0 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.001 / 0.0001 / 0.25 (1.343 vs 1.405) | 0.003 / 0.01 / 0.5 (0.811 vs 0.847) | 0.0003 / 0.0001 / 0.5 (1.456 vs 1.500) | 0.003 / 0.01 / 0.25 (0.543 vs 0.643) | 0.003 / 0.01 / 0.5 (1.312 vs 1.323) |
| small ResNet, mean pool, tuned | 0.001 / 0.01 / 0.25 (1.364 vs 1.455) | 0.001 / 0.0001 / 0.5 (0.786 vs 0.827) | 0.0003 / 0.0001 / 0.25 (1.491 vs 1.537) | 0.0003 / 0.1 / 0.5 (0.542 vs 0.632) | 0.003 / 0.0001 / 0.25 (1.305 vs 1.337) |

### Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc)

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.587 [0.557, 0.616] | 0.619 [0.594, 0.644] | 0.397 [0.374, 0.431] |
| variety-only rule | 0.676 [0.676, 0.676] | 0.652 [0.652, 0.652] | 0.418 [0.418, 0.418] |
| CNN, mean pool (plan) | 0.598 [0.579, 0.617] | 0.635 [0.617, 0.654] | 0.454 [0.433, 0.483] |
| CNN, mean pool, tuned | 0.610 [0.590, 0.630] | 0.644 [0.625, 0.663] | 0.479 [0.448, 0.516] |
| small ResNet, mean pool (plan) | 0.584 [0.563, 0.604] | 0.632 [0.612, 0.652] | 0.445 [0.422, 0.481] |
| small ResNet, mean pool, tuned | 0.619 [0.599, 0.640] | 0.654 [0.635, 0.674] | 0.479 [0.449, 0.519] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.341; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression; **G3** tuned against the variety-only rule (pooled sets).

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.610 vs 0.598 | +0.012 [-0.008, +0.031] | 2 / 3 |  | 0.644 vs 0.635 | +0.009 [-0.006, +0.023] | 4 / 1 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.619 vs 0.584 | +0.034 [+0.015, +0.054] | 3 / 2 |  | 0.654 vs 0.632 | +0.022 [+0.011, +0.034] | 4 / 1 | ✓ |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.610 vs 0.587 | +0.023 [-0.010, +0.056] | 2 / 3 |  | 0.644 vs 0.619 | +0.025 [+0.002, +0.049] | 4 / 1 | ✓ |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.619 vs 0.587 | +0.032 [-0.000, +0.065] | 3 / 2 |  | 0.654 vs 0.619 | +0.035 [+0.012, +0.060] | 4 / 1 | ✓ |
| G3 | CNN, mean pool, tuned − variety-only rule | 204 bands | 0.610 vs 0.676 | -0.067 [-0.087, -0.047] | 0 / 5 | ✗ | 0.644 vs 0.652 | -0.008 [-0.027, +0.011] | 1 / 4 |  |
| G3 | small ResNet, mean pool, tuned − variety-only rule | 204 bands | 0.619 vs 0.676 | -0.057 [-0.077, -0.037] | 0 / 5 | ✗ | 0.654 vs 0.652 | +0.002 [-0.017, +0.022] | 2 / 3 |  |

Marked, of 6 comparisons: balanced accuracy 0 ✓ and 2 ✗; AUC 3 ✓ and 0 ✗. Chance alone would put about 0.3 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.01 / 0.5 (0.947 vs 0.966) | 0.003 / 0.01 / 0.25 (0.903 vs 0.913) | 0.0003 / 0.1 / 0.25 (0.677 vs 0.697) | 0.0003 / 0.1 / 0.25 (0.638 vs 0.639) | 0.001 / 0.0001 / 0.25 (0.900 vs 0.904) |
| small ResNet, mean pool, tuned | 0.001 / 0.1 / 0.5 (0.941 vs 0.960) | 0.0003 / 0.0001 / 0.25 (0.900 vs 0.928) | 0.001 / 0.1 / 0.25 (0.662 vs 0.683) | 0.001 / 0.1 / 0.5 (0.644 vs 0.662) | 0.0003 / 0.01 / 0.25 (0.888 vs 0.898) |

### Red blotch, Baco

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.548 [0.489, 0.601] | 0.526 [0.453, 0.595] | 0.547 [0.501, 0.613] |
| CNN, mean pool (plan) | 0.500 [0.459, 0.543] | 0.497 [0.450, 0.544] | 0.536 [0.508, 0.581] |
| CNN, mean pool, tuned | 0.517 [0.465, 0.572] | 0.505 [0.443, 0.568] | 0.543 [0.502, 0.602] |
| small ResNet, mean pool (plan) | 0.508 [0.471, 0.545] | 0.483 [0.431, 0.539] | 0.529 [0.497, 0.582] |
| small ResNet, mean pool, tuned | 0.498 [0.451, 0.545] | 0.491 [0.442, 0.541] | 0.529 [0.495, 0.584] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.544; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.517 vs 0.500 | +0.017 [-0.034, +0.069] | 4 / 1 |  | 0.505 vs 0.497 | +0.009 [-0.037, +0.057] | 3 / 2 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.498 vs 0.508 | -0.009 [-0.052, +0.031] | 4 / 1 |  | 0.491 vs 0.483 | +0.008 [-0.021, +0.036] | 3 / 2 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.517 vs 0.548 | -0.031 [-0.096, +0.037] | 0 / 5 |  | 0.505 vs 0.526 | -0.021 [-0.094, +0.058] | 0 / 5 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.498 vs 0.548 | -0.050 [-0.119, +0.016] | 0 / 5 |  | 0.491 vs 0.526 | -0.035 [-0.116, +0.047] | 1 / 4 |  |

Marked, of 4 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 0 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.01 / 0.25 (0.672 vs 0.681) | 0.003 / 0.1 / 0.5 (0.636 vs 0.639) | 0.001 / 0.1 / 0.5 (0.578 vs 0.586) | 0.001 / 0.01 / 0.5 (0.588 vs 0.588) | 0.0003 / 0.01 / 0.5 (0.571 vs 0.585) |
| small ResNet, mean pool, tuned | 0.003 / 0.01 / 0.5 (0.666 vs 0.667) | 0.003 / 0.1 / 0.5 (0.634 vs 0.639) | 0.0003 / 0.0001 / 0.5 (0.578 vs 0.584) | 0.0003 / 0.1 / 0.5 (0.585 vs 0.586) | 0.001 / 0.0001 / 0.5 (0.588 vs 0.590) |

### Red blotch, Chardonnay

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.597 [0.537, 0.656] | 0.566 [0.491, 0.637] | 0.467 [0.396, 0.550] |
| CNN, mean pool (plan) | 0.523 [0.474, 0.571] | 0.540 [0.482, 0.595] | 0.469 [0.400, 0.548] |
| CNN, mean pool, tuned | 0.554 [0.499, 0.612] | 0.545 [0.481, 0.605] | 0.484 [0.413, 0.564] |
| small ResNet, mean pool (plan) | 0.589 [0.537, 0.642] | 0.571 [0.515, 0.626] | 0.495 [0.425, 0.580] |
| small ResNet, mean pool, tuned | 0.563 [0.511, 0.616] | 0.574 [0.517, 0.630] | 0.508 [0.438, 0.587] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.352; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.554 vs 0.523 | +0.031 [-0.014, +0.077] | 1 / 4 |  | 0.545 vs 0.540 | +0.005 [-0.020, +0.030] | 2 / 3 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.563 vs 0.589 | -0.026 [-0.062, +0.010] | 4 / 1 |  | 0.574 vs 0.571 | +0.003 [-0.015, +0.023] | 3 / 2 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.554 vs 0.597 | -0.042 [-0.092, +0.005] | 0 / 5 |  | 0.545 vs 0.566 | -0.021 [-0.063, +0.017] | 0 / 5 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.563 vs 0.597 | -0.034 [-0.086, +0.015] | 1 / 4 |  | 0.574 vs 0.566 | +0.008 [-0.038, +0.055] | 3 / 2 |  |

Marked, of 4 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 0 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.0003 / 0.0001 / 0.25 (1.065 vs 1.078) | 0.001 / 0.1 / 0.25 (0.562 vs 0.578) | 0.003 / 0.1 / 0.5 (0.865 vs 0.877) | 0.001 / 0.1 / 0.25 (0.643 vs 0.650) | 0.003 / 0.0001 / 0.25 (0.923 vs 0.942) |
| small ResNet, mean pool, tuned | 0.0003 / 0.1 / 0.25 (1.064 vs 1.073) | 0.001 / 0.01 / 0.5 (0.547 vs 0.547) | 0.003 / 0.0001 / 0.5 (0.866 vs 0.892) | 0.0003 / 0.1 / 0.5 (0.640 vs 0.655) | 0.001 / 0.1 / 0.5 (0.912 vs 0.912) |

### Red blotch, Vidal

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.538 [0.476, 0.601] | 0.566 [0.492, 0.636] | 0.745 [0.702, 0.790] |
| CNN, mean pool (plan) | 0.518 [0.467, 0.570] | 0.542 [0.483, 0.599] | 0.724 [0.685, 0.774] |
| CNN, mean pool, tuned | 0.512 [0.464, 0.557] | 0.523 [0.473, 0.568] | 0.713 [0.683, 0.756] |
| small ResNet, mean pool (plan) | 0.546 [0.490, 0.600] | 0.577 [0.517, 0.635] | 0.752 [0.708, 0.802] |
| small ResNet, mean pool, tuned | 0.502 [0.458, 0.545] | 0.533 [0.486, 0.578] | 0.716 [0.687, 0.757] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.692; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.512 vs 0.518 | -0.006 [-0.045, +0.030] | 0 / 5 |  | 0.523 vs 0.542 | -0.019 [-0.044, +0.007] | 2 / 3 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.502 vs 0.546 | -0.044 [-0.091, +0.004] | 1 / 4 |  | 0.533 vs 0.577 | -0.044 [-0.073, -0.015] | 1 / 4 | ✗ |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.512 vs 0.538 | -0.026 [-0.093, +0.037] | 0 / 5 |  | 0.523 vs 0.566 | -0.043 [-0.105, +0.019] | 0 / 5 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.502 vs 0.538 | -0.036 [-0.100, +0.022] | 0 / 5 |  | 0.533 vs 0.566 | -0.033 [-0.093, +0.030] | 0 / 5 |  |

Marked, of 4 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 1 ✗. Chance alone would put about 0.2 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.1 / 0.25 (0.429 vs 0.441) | 0.0003 / 0.01 / 0.25 (0.351 vs 0.359) | 0.0003 / 0.01 / 0.5 (0.455 vs 0.457) | 0.001 / 0.01 / 0.5 (0.361 vs 0.361) | 0.003 / 0.0001 / 0.5 (0.385 vs 0.397) |
| small ResNet, mean pool, tuned | 0.001 / 0.0001 / 0.5 (0.413 vs 0.416) | 0.003 / 0.01 / 0.5 (0.358 vs 0.381) | 0.0003 / 0.1 / 0.5 (0.456 vs 0.458) | 0.003 / 0.1 / 0.25 (0.356 vs 0.359) | 0.003 / 0.01 / 0.25 (0.379 vs 0.386) |

### Red blotch, pooled, all 998 leaves

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.663 [0.643, 0.684] | 0.724 [0.705, 0.742] | 0.808 [0.792, 0.825] |
| variety-only rule | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] |
| CNN, mean pool (plan) | 0.693 [0.674, 0.710] | 0.748 [0.732, 0.764] | 0.836 [0.825, 0.848] |
| CNN, mean pool, tuned | 0.682 [0.663, 0.700] | 0.745 [0.728, 0.761] | 0.833 [0.823, 0.844] |
| small ResNet, mean pool (plan) | 0.691 [0.673, 0.709] | 0.755 [0.739, 0.771] | 0.836 [0.825, 0.848] |
| small ResNet, mean pool, tuned | 0.690 [0.671, 0.708] | 0.754 [0.737, 0.771] | 0.840 [0.829, 0.851] |
| CNN + CBAM, mean pool (plan) | 0.702 [0.684, 0.720] | 0.763 [0.748, 0.778] | 0.845 [0.835, 0.858] |
| CNN + CBAM, mean pool, tuned | 0.702 [0.684, 0.719] | 0.760 [0.745, 0.776] | 0.846 [0.837, 0.857] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.638; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression; **G3** tuned against the variety-only rule (pooled sets).

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.682 vs 0.693 | -0.011 [-0.027, +0.006] | 1 / 4 |  | 0.745 vs 0.748 | -0.004 [-0.012, +0.006] | 1 / 4 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.690 vs 0.691 | -0.001 [-0.016, +0.014] | 2 / 3 |  | 0.754 vs 0.755 | -0.001 [-0.008, +0.006] | 2 / 3 |  |
| G1 | CNN + CBAM, mean pool, tuned − CNN + CBAM, mean pool (plan) | 204 bands | 0.702 vs 0.702 | -0.000 [-0.017, +0.017] | 1 / 4 |  | 0.760 vs 0.763 | -0.003 [-0.011, +0.006] | 1 / 4 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.682 vs 0.663 | +0.018 [-0.004, +0.040] | 3 / 2 |  | 0.745 vs 0.724 | +0.021 [+0.009, +0.034] | 3 / 2 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.690 vs 0.663 | +0.027 [+0.007, +0.047] | 4 / 1 | ✓ | 0.754 vs 0.724 | +0.030 [+0.018, +0.043] | 4 / 1 | ✓ |
| G2 | CNN + CBAM, mean pool, tuned − logistic regression | 204 bands | 0.702 vs 0.663 | +0.039 [+0.017, +0.060] | 5 / 0 | ✓ | 0.760 vs 0.724 | +0.037 [+0.021, +0.053] | 5 / 0 | ✓ |
| G3 | CNN, mean pool, tuned − variety-only rule | 204 bands | 0.682 vs 0.706 | -0.024 [-0.043, -0.005] | 0 / 5 | ✗ | 0.745 vs 0.764 | -0.020 [-0.036, -0.003] | 0 / 5 | ✗ |
| G3 | small ResNet, mean pool, tuned − variety-only rule | 204 bands | 0.690 vs 0.706 | -0.016 [-0.035, +0.003] | 0 / 5 |  | 0.754 vs 0.764 | -0.010 [-0.027, +0.007] | 0 / 5 |  |
| G3 | CNN + CBAM, mean pool, tuned − variety-only rule | 204 bands | 0.702 vs 0.706 | -0.004 [-0.022, +0.014] | 0 / 5 |  | 0.760 vs 0.764 | -0.004 [-0.019, +0.011] | 0 / 5 |  |

Marked, of 9 comparisons: balanced accuracy 2 ✓ and 1 ✗; AUC 2 ✓ and 1 ✗. Chance alone would put about 0.5 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.0001 / 0.5 (0.486 vs 0.490) | 0.0003 / 0.01 / 0.25 (0.356 vs 0.358) | 0.003 / 0.1 / 0.5 (0.459 vs 0.474) | 0.003 / 0.1 / 0.5 (0.384 vs 0.397) | 0.0003 / 0.0001 / 0.5 (0.419 vs 0.425) |
| CNN + CBAM, mean pool, tuned | 0.003 / 0.01 / 0.25 (0.479 vs 0.482) | 0.003 / 0.0001 / 0.5 (0.366 vs 0.376) | 0.001 / 0.1 / 0.5 (0.439 vs 0.452) | 0.0003 / 0.0001 / 0.25 (0.373 vs 0.386) | 0.0003 / 0.01 / 0.25 (0.411 vs 0.414) |
| small ResNet, mean pool, tuned | 0.003 / 0.1 / 0.5 (0.477 vs 0.488) | 0.0003 / 0.01 / 0.25 (0.359 vs 0.364) | 0.001 / 0.0001 / 0.25 (0.444 vs 0.455) | 0.0003 / 0.1 / 0.25 (0.382 vs 0.384) | 0.001 / 0.0001 / 0.5 (0.414 vs 0.418) |

### Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.580 [0.557, 0.605] | 0.638 [0.614, 0.662] | 0.646 [0.618, 0.679] |
| variety-only rule | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] |
| CNN, mean pool (plan) | 0.604 [0.582, 0.626] | 0.642 [0.620, 0.663] | 0.654 [0.628, 0.682] |
| CNN, mean pool, tuned | 0.604 [0.582, 0.626] | 0.629 [0.608, 0.651] | 0.637 [0.611, 0.666] |
| small ResNet, mean pool (plan) | 0.604 [0.580, 0.626] | 0.651 [0.628, 0.673] | 0.657 [0.629, 0.688] |
| small ResNet, mean pool, tuned | 0.598 [0.574, 0.623] | 0.645 [0.624, 0.666] | 0.639 [0.615, 0.669] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.529; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression; **G3** tuned against the variety-only rule (pooled sets).

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.604 vs 0.604 | -0.001 [-0.019, +0.019] | 3 / 2 |  | 0.629 vs 0.642 | -0.013 [-0.021, -0.005] | 1 / 4 | ✗ |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.598 vs 0.604 | -0.005 [-0.025, +0.014] | 3 / 2 |  | 0.645 vs 0.651 | -0.005 [-0.016, +0.007] | 3 / 2 |  |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.604 vs 0.580 | +0.024 [-0.003, +0.050] | 3 / 2 |  | 0.629 vs 0.638 | -0.009 [-0.027, +0.008] | 1 / 4 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.598 vs 0.580 | +0.019 [-0.009, +0.045] | 4 / 1 |  | 0.645 vs 0.638 | +0.007 [-0.010, +0.026] | 2 / 3 |  |
| G3 | CNN, mean pool, tuned − variety-only rule | 204 bands | 0.604 vs 0.619 | -0.015 [-0.037, +0.007] | 0 / 5 |  | 0.629 vs 0.650 | -0.021 [-0.042, +0.001] | 0 / 5 |  |
| G3 | small ResNet, mean pool, tuned − variety-only rule | 204 bands | 0.598 vs 0.619 | -0.021 [-0.045, +0.004] | 0 / 5 |  | 0.645 vs 0.650 | -0.004 [-0.026, +0.017] | 1 / 4 |  |

Marked, of 6 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 1 ✗. Chance alone would put about 0.3 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.0003 / 0.01 / 0.25 (0.671 vs 0.677) | 0.001 / 0.1 / 0.25 (0.525 vs 0.542) | 0.001 / 0.1 / 0.5 (0.633 vs 0.634) | 0.003 / 0.1 / 0.5 (0.541 vs 0.542) | 0.001 / 0.1 / 0.5 (0.611 vs 0.617) |
| small ResNet, mean pool, tuned | 0.001 / 0.0001 / 0.5 (0.667 vs 0.671) | 0.003 / 0.1 / 0.5 (0.541 vs 0.552) | 0.003 / 0.1 / 0.5 (0.636 vs 0.642) | 0.003 / 0.01 / 0.25 (0.545 vs 0.551) | 0.003 / 0.01 / 0.25 (0.611 vs 0.616) |

### Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

| model | bal. acc. [95% CI] | AUC [95% CI] | AUPRC [95% CI] |
|---|---|---|---|
| logistic regression | 0.590 [0.566, 0.615] | 0.634 [0.611, 0.658] | 0.640 [0.616, 0.670] |
| variety-only rule | 0.609 [0.609, 0.609] | 0.645 [0.645, 0.645] | 0.647 [0.647, 0.647] |
| CNN, mean pool (plan) | 0.607 [0.585, 0.629] | 0.649 [0.627, 0.672] | 0.646 [0.620, 0.676] |
| CNN, mean pool, tuned | 0.597 [0.575, 0.621] | 0.642 [0.619, 0.667] | 0.636 [0.614, 0.667] |
| small ResNet, mean pool (plan) | 0.601 [0.578, 0.624] | 0.660 [0.638, 0.683] | 0.657 [0.635, 0.686] |
| small ResNet, mean pool, tuned | 0.601 [0.579, 0.625] | 0.651 [0.626, 0.675] | 0.648 [0.622, 0.681] |
| CNN + CBAM, mean pool (plan) | 0.616 [0.594, 0.638] | 0.664 [0.643, 0.687] | 0.662 [0.638, 0.692] |
| CNN + CBAM, mean pool, tuned | 0.611 [0.590, 0.631] | 0.650 [0.629, 0.672] | 0.648 [0.623, 0.677] |

AUPRC (average precision, added 2026-12-01; descriptive, never marked): chance is the share of diseased leaves, 0.529; AUC's chance is 0.5.

Comparisons (# column): **G1** tuned against the plan's setting, same network; **G2** tuned against logistic regression; **G3** tuned against the variety-only rule (pooled sets).

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| G1 | CNN, mean pool, tuned − CNN, mean pool (plan) | 204 bands | 0.597 vs 0.607 | -0.009 [-0.029, +0.011] | 2 / 3 |  | 0.642 vs 0.649 | -0.006 [-0.020, +0.008] | 1 / 4 |  |
| G1 | small ResNet, mean pool, tuned − small ResNet, mean pool (plan) | 204 bands | 0.601 vs 0.601 | +0.001 [-0.018, +0.019] | 2 / 3 |  | 0.651 vs 0.660 | -0.009 [-0.020, +0.001] | 2 / 3 |  |
| G1 | CNN + CBAM, mean pool, tuned − CNN + CBAM, mean pool (plan) | 204 bands | 0.611 vs 0.616 | -0.005 [-0.025, +0.016] | 1 / 4 |  | 0.650 vs 0.664 | -0.014 [-0.027, -0.002] | 0 / 5 | ✗ |
| G2 | CNN, mean pool, tuned − logistic regression | 204 bands | 0.597 vs 0.590 | +0.007 [-0.019, +0.031] | 2 / 3 |  | 0.642 vs 0.634 | +0.008 [-0.009, +0.024] | 2 / 3 |  |
| G2 | small ResNet, mean pool, tuned − logistic regression | 204 bands | 0.601 vs 0.590 | +0.011 [-0.012, +0.034] | 3 / 2 |  | 0.651 vs 0.634 | +0.017 [-0.001, +0.033] | 3 / 2 |  |
| G2 | CNN + CBAM, mean pool, tuned − logistic regression | 204 bands | 0.611 vs 0.590 | +0.021 [-0.004, +0.047] | 2 / 3 |  | 0.650 vs 0.634 | +0.016 [-0.006, +0.037] | 3 / 2 |  |
| G3 | CNN, mean pool, tuned − variety-only rule | 204 bands | 0.597 vs 0.609 | -0.012 [-0.034, +0.012] | 0 / 5 |  | 0.642 vs 0.645 | -0.003 [-0.026, +0.021] | 1 / 4 |  |
| G3 | small ResNet, mean pool, tuned − variety-only rule | 204 bands | 0.601 vs 0.609 | -0.008 [-0.030, +0.016] | 0 / 5 |  | 0.651 vs 0.645 | +0.005 [-0.019, +0.030] | 2 / 3 |  |
| G3 | CNN + CBAM, mean pool, tuned − variety-only rule | 204 bands | 0.611 vs 0.609 | +0.002 [-0.019, +0.022] | 0 / 5 |  | 0.650 vs 0.645 | +0.004 [-0.017, +0.026] | 1 / 4 |  |

Marked, of 9 comparisons: balanced accuracy 0 ✓ and 0 ✗; AUC 0 ✓ and 1 ✗. Chance alone would put about 0.5 intervals per score off 0 (fewer once the seeds must agree).

Setting chosen per test fold, lr / weight decay / dropout (its validation loss vs the plan setting's, mean of 5 seeds):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| CNN, mean pool, tuned | 0.003 / 0.0001 / 0.5 (0.486 vs 0.490) | 0.0003 / 0.01 / 0.25 (0.356 vs 0.358) | 0.003 / 0.1 / 0.5 (0.459 vs 0.474) | 0.003 / 0.1 / 0.5 (0.384 vs 0.397) | 0.0003 / 0.0001 / 0.5 (0.419 vs 0.425) |
| CNN + CBAM, mean pool, tuned | 0.003 / 0.01 / 0.25 (0.479 vs 0.482) | 0.003 / 0.0001 / 0.5 (0.366 vs 0.376) | 0.001 / 0.1 / 0.5 (0.439 vs 0.452) | 0.0003 / 0.0001 / 0.25 (0.373 vs 0.386) | 0.0003 / 0.01 / 0.25 (0.411 vs 0.414) |
| small ResNet, mean pool, tuned | 0.003 / 0.1 / 0.5 (0.477 vs 0.488) | 0.0003 / 0.01 / 0.25 (0.359 vs 0.364) | 0.001 / 0.0001 / 0.25 (0.444 vs 0.455) | 0.0003 / 0.1 / 0.25 (0.382 vs 0.384) | 0.001 / 0.0001 / 0.5 (0.414 vs 0.418) |

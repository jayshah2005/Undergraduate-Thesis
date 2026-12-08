# Planned comparisons

**Not finished yet (60 models; left out of every table and count):** CNN + CBAM, attention pool (RGB); CNN + CBAM, mean pool (RGB); CNN + ECA, attention pool (RGB); CNN + ECA, mean pool (RGB); CNN, attention pool (RGB); CNN, mean pool (RGB); six-head CNN, AdamW, LS (RGB); six-head CNN, AdamW, MGDA (RGB); six-head CNN, AdamW, MGDA-GN (RGB); six-head CNN, AdamW, MGDA-LGN (RGB); six-head CNN, AdamW, MGDA-LN (RGB); six-head CNN, AdamW, OSNMF-PGA (RGB); six-head CNN, AdamW, SVD-PGA (RGB); six-head CNN, AdamW, UPGrad (RGB); six-head CNN, SGD, LS (204 bands); six-head CNN, SGD, LS (RGB); six-head CNN, SGD, MGDA (204 bands); six-head CNN, SGD, MGDA (RGB); six-head CNN, SGD, MGDA-GN (204 bands); six-head CNN, SGD, MGDA-GN (RGB); six-head CNN, SGD, MGDA-LGN (204 bands); six-head CNN, SGD, MGDA-LGN (RGB); six-head CNN, SGD, MGDA-LN (204 bands); six-head CNN, SGD, MGDA-LN (RGB); six-head CNN, SGD, OSNMF-PGA (204 bands); six-head CNN, SGD, OSNMF-PGA (RGB); six-head CNN, SGD, SVD-PGA (204 bands); six-head CNN, SGD, SVD-PGA (RGB); six-head CNN, SGD, UPGrad (204 bands); six-head CNN, SGD, UPGrad (RGB); six-head small ResNet, AdamW, LS (RGB); six-head small ResNet, AdamW, MGDA (RGB); six-head small ResNet, AdamW, MGDA-GN (RGB); six-head small ResNet, AdamW, MGDA-LGN (RGB); six-head small ResNet, AdamW, MGDA-LN (RGB); six-head small ResNet, AdamW, OSNMF-PGA (RGB); six-head small ResNet, AdamW, SVD-PGA (RGB); six-head small ResNet, AdamW, UPGrad (RGB); six-head small ResNet, SGD, LS (204 bands); six-head small ResNet, SGD, LS (RGB); six-head small ResNet, SGD, MGDA (204 bands); six-head small ResNet, SGD, MGDA (RGB); six-head small ResNet, SGD, MGDA-GN (204 bands); six-head small ResNet, SGD, MGDA-GN (RGB); six-head small ResNet, SGD, MGDA-LGN (204 bands); six-head small ResNet, SGD, MGDA-LGN (RGB); six-head small ResNet, SGD, MGDA-LN (204 bands); six-head small ResNet, SGD, MGDA-LN (RGB); six-head small ResNet, SGD, OSNMF-PGA (204 bands); six-head small ResNet, SGD, OSNMF-PGA (RGB); six-head small ResNet, SGD, SVD-PGA (204 bands); six-head small ResNet, SGD, SVD-PGA (RGB); six-head small ResNet, SGD, UPGrad (204 bands); six-head small ResNet, SGD, UPGrad (RGB); small ResNet + CBAM, attention pool (RGB); small ResNet + CBAM, mean pool (RGB); small ResNet + ECA, attention pool (RGB); small ResNet + ECA, mean pool (RGB); small ResNet, attention pool (RGB); small ResNet, mean pool (RGB).

## Contents

1. [Summary of the marks](#summary-of-the-marks)
2. [Variety](#variety)
3. [Disease](#disease): [Leafroll](#leafroll-overview), [Red blotch](#red-blotch-overview)
4. [MOO (six heads)](#moo-six-heads)

## Summary of the marks

### Variety

| # | comparison | rows | chance (1 in 20) | bal. acc. ✓ | bal. acc. ✗ | AUC ✓ | AUC ✗ |
|---|---|---|---|---|---|---|---|
| 1 | against logistic regression, same data | 24 | 1.2 | 14 | 0 | 12 | 1 |
| 2a | ECA / CBAM against the same network and pooling without them | 16 | 0.8 | 3 | 1 | 8 | 2 |
| 2b | attention against mean pooling, same network | 12 | 0.6 | 0 | 2 | 4 | 3 |
| 3 | small ResNet against CNN, same module and pooling | 12 | 0.6 | 2 | 3 | 2 | 3 |
| 4 | 204 bands against RGB, same model | 13 | 0.7 | 1 | 2 | 1 | 4 |

### Disease (every setting)

| # | comparison | rows | chance (1 in 20) | bal. acc. ✓ | bal. acc. ✗ | AUC ✓ | AUC ✗ |
|---|---|---|---|---|---|---|---|
| 1 | against logistic regression, same data | 228 | 11.4 | 54 | 6 | 66 | 18 |
| 1b | against the variety-only rule (pooled sets) | 92 | 4.6 | 0 | 52 | 0 | 32 |
| 2a | ECA / CBAM against the same network and pooling without them | 152 | 7.6 | 13 | 7 | 27 | 19 |
| 2b | attention against mean pooling, same network | 114 | 5.7 | 3 | 7 | 8 | 13 |
| 3 | small ResNet against CNN, same module and pooling | 114 | 5.7 | 7 | 4 | 17 | 11 |
| 4 | 204 bands against RGB, same model | 118 | 5.9 | 12 | 6 | 14 | 11 |

### MOO

| # | comparison | rows | chance (1 in 20) | bal. acc. ✓ | bal. acc. ✗ | AUC ✓ | AUC ✗ |
|---|---|---|---|---|---|---|---|
| 1b | against the variety-only rule (pooled sets) | 48 | 2.4 | 0 | 29 | 3 | 8 |
| 5a | each aggregator against LS, same network, optimizer and bands | 56 | 2.8 | 3 | 15 | 7 | 21 |
| 6 | six-head LS (AdamW) against the single-task model, same network, attention pooling | 8 | 0.4 | 2 | 0 | 1 | 0 |

### Every marked comparison

Variety:

| setting | # | A − B | bands | Δ bal. acc. [95% CI] | Δ AUC [95% CI] |
|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | +0.040 [+0.025, +0.055] ✓ | +0.004 [+0.001, +0.008]  |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | +0.024 [+0.009, +0.040] ✓ | +0.006 [+0.003, +0.010]  |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | +0.027 [+0.013, +0.042]  | -0.006 [-0.010, -0.002] ✗ |
| Variety (4 classes), all 998 leaves | 1 | CNN, mean pool − logistic regression | RGB | +0.243 [+0.216, +0.270] ✓ | +0.125 [+0.110, +0.139] ✓ |
| Variety (4 classes), all 998 leaves | 1 | CNN, attention pool − logistic regression | RGB | +0.228 [+0.202, +0.254] ✓ | +0.122 [+0.108, +0.137] ✓ |
| Variety (4 classes), all 998 leaves | 1 | CNN + ECA, mean pool − logistic regression | RGB | +0.241 [+0.214, +0.268] ✓ | +0.124 [+0.109, +0.139] ✓ |
| Variety (4 classes), all 998 leaves | 1 | CNN + ECA, attention pool − logistic regression | RGB | +0.241 [+0.214, +0.268] ✓ | +0.125 [+0.111, +0.140] ✓ |
| Variety (4 classes), all 998 leaves | 1 | CNN + CBAM, mean pool − logistic regression | RGB | +0.256 [+0.227, +0.284] ✓ | +0.128 [+0.113, +0.143] ✓ |
| Variety (4 classes), all 998 leaves | 1 | CNN + CBAM, attention pool − logistic regression | RGB | +0.262 [+0.235, +0.289] ✓ | +0.129 [+0.114, +0.144] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet, mean pool − logistic regression | RGB | +0.237 [+0.209, +0.264] ✓ | +0.126 [+0.111, +0.140] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet, attention pool − logistic regression | RGB | +0.229 [+0.201, +0.257] ✓ | +0.124 [+0.109, +0.138] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.244 [+0.217, +0.271] ✓ | +0.127 [+0.112, +0.142] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | +0.236 [+0.209, +0.263] ✓ | +0.121 [+0.107, +0.135] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.236 [+0.207, +0.264] ✓ | +0.124 [+0.109, +0.139] ✓ |
| Variety (4 classes), all 998 leaves | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.236 [+0.208, +0.264] ✓ | +0.126 [+0.111, +0.140] ✓ |
| Variety (4 classes), all 998 leaves | 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | -0.017 [-0.028, -0.007] ✗ | -0.005 [-0.006, -0.003] ✗ |
| Variety (4 classes), all 998 leaves | 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | +0.020 [+0.008, +0.033]  | +0.003 [+0.002, +0.005] ✓ |
| Variety (4 classes), all 998 leaves | 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | +0.012 [+0.003, +0.022] ✓ | +0.002 [+0.000, +0.003]  |
| Variety (4 classes), all 998 leaves | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | +0.033 [+0.022, +0.045]  | +0.003 [+0.000, +0.005] ✓ |
| Variety (4 classes), all 998 leaves | 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | -0.002 [-0.011, +0.008]  | +0.007 [+0.004, +0.009] ✓ |
| Variety (4 classes), all 998 leaves | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | +0.014 [+0.005, +0.023] ✓ | +0.006 [+0.004, +0.008] ✓ |
| Variety (4 classes), all 998 leaves | 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | +0.013 [-0.000, +0.027]  | +0.003 [+0.001, +0.005] ✓ |
| Variety (4 classes), all 998 leaves | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | +0.013 [-0.002, +0.027]  | +0.003 [+0.001, +0.006] ✓ |
| Variety (4 classes), all 998 leaves | 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | +0.034 [+0.018, +0.050] ✓ | +0.007 [+0.004, +0.009] ✓ |
| Variety (4 classes), all 998 leaves | 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | +0.007 [-0.005, +0.019]  | +0.001 [+0.000, +0.002] ✓ |
| Variety (4 classes), all 998 leaves | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | +0.007 [-0.005, +0.019]  | -0.003 [-0.005, -0.000] ✗ |
| Variety (4 classes), all 998 leaves | 2b | CNN, attention pool − CNN, mean pool | 204 bands | -0.028 [-0.040, -0.016] ✗ | -0.001 [-0.003, +0.000]  |
| Variety (4 classes), all 998 leaves | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | +0.009 [-0.004, +0.022]  | +0.007 [+0.005, +0.008] ✓ |
| Variety (4 classes), all 998 leaves | 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | -0.014 [-0.024, -0.004]  | +0.003 [+0.000, +0.006] ✓ |
| Variety (4 classes), all 998 leaves | 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | +0.002 [-0.009, +0.012]  | +0.003 [+0.001, +0.004] ✓ |
| Variety (4 classes), all 998 leaves | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | -0.013 [-0.024, -0.002]  | +0.006 [+0.003, +0.008] ✓ |
| Variety (4 classes), all 998 leaves | 2b | CNN, attention pool − CNN, mean pool | RGB | -0.015 [-0.027, -0.004] ✗ | -0.002 [-0.004, -0.000] ✗ |
| Variety (4 classes), all 998 leaves | 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | -0.008 [-0.020, +0.005]  | -0.002 [-0.003, -0.000] ✗ |
| Variety (4 classes), all 998 leaves | 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | -0.008 [-0.020, +0.003]  | -0.005 [-0.008, -0.003] ✗ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | -0.004 [-0.013, +0.004]  | -0.006 [-0.008, -0.004] ✗ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | +0.010 [+0.000, +0.020] ✓ | -0.001 [-0.003, +0.001]  |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | +0.011 [+0.000, +0.022] ✓ | +0.005 [+0.004, +0.007] ✓ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | -0.013 [-0.023, -0.003]  | -0.010 [-0.013, -0.008] ✗ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | -0.019 [-0.030, -0.009] ✗ | -0.004 [-0.006, -0.002]  |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | +0.003 [-0.009, +0.015]  | +0.002 [+0.001, +0.004] ✓ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | -0.020 [-0.035, -0.005] ✗ | -0.004 [-0.006, -0.001] ✗ |
| Variety (4 classes), all 998 leaves | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | -0.026 [-0.040, -0.012] ✗ | -0.003 [-0.005, -0.001]  |
| Variety (4 classes), all 998 leaves | 4 | logistic regression − logistic regression | 204 bands − RGB | +0.210 [+0.183, +0.237] ✓ | +0.121 [+0.107, +0.135] ✓ |
| Variety (4 classes), all 998 leaves | 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | -0.020 [-0.036, -0.004] ✗ | -0.006 [-0.009, -0.002] ✗ |
| Variety (4 classes), all 998 leaves | 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | -0.019 [-0.033, -0.004] ✗ | -0.005 [-0.008, -0.002]  |
| Variety (4 classes), all 998 leaves | 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | -0.003 [-0.019, +0.014]  | -0.008 [-0.013, -0.004] ✗ |
| Variety (4 classes), all 998 leaves | 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | +0.001 [-0.017, +0.019]  | -0.009 [-0.013, -0.005] ✗ |
| Variety (4 classes), all 998 leaves | 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | -0.012 [-0.030, +0.005]  | -0.005 [-0.009, -0.002] ✗ |

Disease:

| setting | # | A − B | bands | Δ bal. acc. [95% CI] | Δ AUC [95% CI] |
|---|---|---|---|---|---|
| Leafroll, Baco | 1 | CNN + ECA, mean pool − logistic regression | 204 bands | +0.153 [+0.096, +0.209] ✓ | +0.085 [+0.016, +0.149] ✓ |
| Leafroll, Baco | 1 | CNN + ECA, attention pool − logistic regression | 204 bands | +0.135 [+0.069, +0.200] ✓ | +0.091 [+0.023, +0.155] ✓ |
| Leafroll, Baco | 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | +0.157 [+0.087, +0.226] ✓ | +0.106 [+0.039, +0.170] ✓ |
| Leafroll, Baco | 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | +0.117 [+0.044, +0.188] ✓ | +0.131 [+0.061, +0.200] ✓ |
| Leafroll, Baco | 1 | small ResNet, mean pool − logistic regression | 204 bands | +0.113 [+0.049, +0.174] ✓ | +0.093 [+0.028, +0.154] ✓ |
| Leafroll, Baco | 1 | small ResNet, attention pool − logistic regression | 204 bands | +0.148 [+0.086, +0.208] ✓ | +0.100 [+0.038, +0.159] ✓ |
| Leafroll, Baco | 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | +0.122 [+0.049, +0.193] ✓ | +0.082 [+0.011, +0.149] ✓ |
| Leafroll, Baco | 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | +0.127 [+0.068, +0.182] ✓ | +0.096 [+0.031, +0.156] ✓ |
| Leafroll, Baco | 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | +0.115 [+0.060, +0.168] ✓ | +0.106 [+0.045, +0.165] ✓ |
| Leafroll, Baco | 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | +0.107 [+0.044, +0.173] ✓ | +0.076 [+0.011, +0.138] ✓ |
| Leafroll, Baco | 1 | CNN, mean pool − logistic regression | RGB | +0.037 [-0.027, +0.097]  | +0.048 [+0.004, +0.092] ✓ |
| Leafroll, Baco | 1 | CNN + CBAM, attention pool − logistic regression | RGB | +0.054 [-0.005, +0.110]  | +0.065 [+0.015, +0.113] ✓ |
| Leafroll, Baco | 1 | small ResNet, mean pool − logistic regression | RGB | +0.131 [+0.082, +0.183] ✓ | +0.135 [+0.093, +0.175] ✓ |
| Leafroll, Baco | 1 | small ResNet, attention pool − logistic regression | RGB | +0.135 [+0.082, +0.185] ✓ | +0.163 [+0.126, +0.198] ✓ |
| Leafroll, Baco | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.092 [+0.034, +0.148] ✓ | +0.129 [+0.085, +0.173] ✓ |
| Leafroll, Baco | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | +0.114 [+0.054, +0.173] ✓ | +0.104 [+0.058, +0.148] ✓ |
| Leafroll, Baco | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.052 [-0.004, +0.108]  | +0.061 [+0.014, +0.108] ✓ |
| Leafroll, Baco | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.028 [-0.028, +0.079]  | +0.088 [+0.036, +0.140] ✓ |
| Leafroll, Baco | 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | +0.093 [+0.060, +0.126]  | +0.031 [+0.008, +0.054] ✓ |
| Leafroll, Baco | 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | +0.097 [+0.064, +0.133] ✓ | +0.030 [+0.009, +0.050] ✓ |
| Leafroll, Baco | 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | +0.097 [+0.059, +0.133] ✓ | +0.052 [+0.026, +0.079] ✓ |
| Leafroll, Baco | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | +0.079 [+0.030, +0.130]  | +0.070 [+0.039, +0.101] ✓ |
| Leafroll, Baco | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | -0.061 [-0.117, -0.006] ✗ | -0.004 [-0.062, +0.055]  |
| Leafroll, Baco | 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | +0.053 [+0.002, +0.107]  | +0.051 [+0.007, +0.096] ✓ |
| Leafroll, Baco | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | -0.020 [-0.065, +0.025]  | -0.058 [-0.097, -0.020] ✗ |
| Leafroll, Baco | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | -0.080 [-0.123, -0.036] ✗ | -0.074 [-0.114, -0.035] ✗ |
| Leafroll, Baco | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | -0.107 [-0.156, -0.056] ✗ | -0.075 [-0.120, -0.028]  |
| Leafroll, Baco | 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | -0.039 [-0.077, -0.000] ✗ | +0.025 [-0.001, +0.052]  |
| Leafroll, Baco | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | -0.008 [-0.048, +0.030]  | -0.031 [-0.057, -0.002] ✗ |
| Leafroll, Baco | 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | +0.053 [+0.015, +0.089] ✓ | +0.039 [+0.019, +0.061] ✓ |
| Leafroll, Baco | 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | +0.110 [+0.068, +0.151]  | +0.038 [+0.018, +0.058] ✓ |
| Leafroll, Baco | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | -0.041 [-0.066, -0.016] ✗ | +0.001 [-0.024, +0.024]  |
| Leafroll, Baco | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | -0.010 [-0.058, +0.034]  | -0.055 [-0.086, -0.024] ✗ |
| Leafroll, Baco | 3 | small ResNet, mean pool − CNN, mean pool | RGB | +0.094 [+0.046, +0.141]  | +0.087 [+0.044, +0.128] ✓ |
| Leafroll, Baco | 3 | small ResNet, attention pool − CNN, attention pool | RGB | +0.134 [+0.087, +0.182] ✓ | +0.149 [+0.111, +0.187] ✓ |
| Leafroll, Baco | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | +0.102 [+0.055, +0.145] ✓ | +0.111 [+0.066, +0.156] ✓ |
| Leafroll, Baco | 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | +0.033 [-0.022, +0.086]  | +0.063 [+0.012, +0.112] ✓ |
| Leafroll, Baco | 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | +0.048 [+0.005, +0.095] ✓ | +0.105 [+0.067, +0.144] ✓ |
| Leafroll, Baco | 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | +0.173 [+0.131, +0.212] ✓ | +0.124 [+0.073, +0.172] ✓ |
| Leafroll, Baco | 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | +0.056 [+0.003, +0.107] ✓ | +0.047 [+0.003, +0.091]  |
| Leafroll, Baco | 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | +0.191 [+0.140, +0.239] ✓ | +0.118 [+0.071, +0.170] ✓ |
| Leafroll, Baco | 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | +0.074 [+0.020, +0.132] ✓ | +0.124 [+0.070, +0.178] ✓ |
| Leafroll, Baco | 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | +0.074 [+0.030, +0.116] ✓ | +0.103 [+0.065, +0.142] ✓ |
| Leafroll, Baco | 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | +0.090 [+0.038, +0.139] ✓ | +0.045 [-0.006, +0.094]  |
| Leafroll, Chardonnay | 1 | CNN, mean pool − logistic regression | RGB | +0.060 [-0.011, +0.134]  | +0.108 [+0.029, +0.185] ✓ |
| Leafroll, Chardonnay | 1 | CNN, attention pool − logistic regression | RGB | +0.082 [+0.009, +0.156] ✓ | +0.098 [+0.018, +0.176] ✓ |
| Leafroll, Chardonnay | 1 | CNN + ECA, mean pool − logistic regression | RGB | +0.057 [-0.010, +0.122]  | +0.107 [+0.029, +0.185] ✓ |
| Leafroll, Chardonnay | 1 | CNN + ECA, attention pool − logistic regression | RGB | +0.079 [+0.014, +0.144] ✓ | +0.117 [+0.040, +0.196] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet, mean pool − logistic regression | RGB | +0.075 [-0.000, +0.151]  | +0.084 [+0.004, +0.161] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet, attention pool − logistic regression | RGB | +0.075 [+0.007, +0.140] ✓ | +0.110 [+0.036, +0.184] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.079 [+0.004, +0.154] ✓ | +0.141 [+0.054, +0.223] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | +0.076 [+0.007, +0.147] ✓ | +0.134 [+0.056, +0.211] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.075 [+0.003, +0.145] ✓ | +0.109 [+0.026, +0.190] ✓ |
| Leafroll, Chardonnay | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.066 [+0.001, +0.133] ✓ | +0.097 [+0.016, +0.176] ✓ |
| Leafroll, Chardonnay | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | +0.000 [-0.043, +0.044]  | -0.041 [-0.074, -0.009] ✗ |
| Leafroll, Chardonnay | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | +0.026 [-0.002, +0.058]  | -0.023 [-0.045, -0.000] ✗ |
| Leafroll, Chardonnay | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | +0.022 [-0.018, +0.066]  | +0.033 [+0.004, +0.065] ✓ |
| Leafroll, Chardonnay | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | +0.015 [-0.029, +0.062]  | +0.042 [+0.012, +0.075] ✓ |
| Leafroll, Vidal | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | -0.074 [-0.135, -0.027] ✗ | -0.012 [-0.073, +0.036]  |
| Leafroll, Vidal | 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | +0.107 [+0.087, +0.127] ✓ | +0.022 [-0.008, +0.051]  |
| Leafroll, Vidal | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | +0.048 [+0.013, +0.092] ✓ | -0.002 [-0.076, +0.081]  |
| Leafroll, Vidal | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | +0.106 [+0.005, +0.211]  | +0.091 [+0.009, +0.186] ✓ |
| Leafroll, Vidal | 3 | small ResNet, mean pool − CNN, mean pool | RGB | +0.065 [+0.050, +0.083] ✓ | +0.013 [-0.026, +0.053]  |
| Leafroll, Vidal | 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | +0.074 [+0.005, +0.150] ✓ | +0.075 [+0.006, +0.143] ✓ |
| Leafroll, pooled | 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | +0.039 [+0.008, +0.070] ✓ | +0.048 [+0.024, +0.070] ✓ |
| Leafroll, pooled | 1 | small ResNet, attention pool − logistic regression | 204 bands | +0.024 [-0.007, +0.057]  | +0.042 [+0.019, +0.064] ✓ |
| Leafroll, pooled | 1 | CNN, mean pool − logistic regression | RGB | +0.034 [+0.004, +0.064] ✓ | -0.003 [-0.023, +0.019]  |
| Leafroll, pooled | 1 | CNN, attention pool − logistic regression | RGB | +0.041 [+0.012, +0.071] ✓ | -0.008 [-0.028, +0.014]  |
| Leafroll, pooled | 1 | CNN + ECA, mean pool − logistic regression | RGB | +0.034 [+0.006, +0.062] ✓ | +0.002 [-0.016, +0.021]  |
| Leafroll, pooled | 1 | CNN + ECA, attention pool − logistic regression | RGB | +0.042 [+0.013, +0.070] ✓ | -0.008 [-0.029, +0.013]  |
| Leafroll, pooled | 1 | small ResNet, attention pool − logistic regression | RGB | +0.056 [+0.026, +0.085] ✓ | +0.011 [-0.007, +0.030]  |
| Leafroll, pooled | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.035 [+0.004, +0.066] ✓ | -0.010 [-0.032, +0.013]  |
| Leafroll, pooled | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.038 [+0.008, +0.067] ✓ | -0.010 [-0.032, +0.012]  |
| Leafroll, pooled | 1b | logistic regression − variety-only rule | 204 bands | -0.089 [-0.120, -0.061] ✗ | -0.033 [-0.058, -0.008] ✗ |
| Leafroll, pooled | 1b | CNN, mean pool − variety-only rule | 204 bands | -0.079 [-0.098, -0.060] ✗ | -0.016 [-0.035, +0.002]  |
| Leafroll, pooled | 1b | CNN, attention pool − variety-only rule | 204 bands | -0.081 [-0.100, -0.060] ✗ | -0.028 [-0.049, -0.008] ✗ |
| Leafroll, pooled | 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | -0.071 [-0.090, -0.050] ✗ | -0.016 [-0.036, +0.004]  |
| Leafroll, pooled | 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | -0.069 [-0.087, -0.051] ✗ | -0.019 [-0.037, -0.001] ✗ |
| Leafroll, pooled | 1b | CNN + CBAM, mean pool − variety-only rule | 204 bands | -0.065 [-0.085, -0.045] ✗ | -0.001 [-0.022, +0.019]  |
| Leafroll, pooled | 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | -0.051 [-0.072, -0.029] ✗ | +0.014 [-0.004, +0.032]  |
| Leafroll, pooled | 1b | small ResNet, mean pool − variety-only rule | 204 bands | -0.092 [-0.114, -0.072] ✗ | -0.020 [-0.040, +0.000]  |
| Leafroll, pooled | 1b | small ResNet, attention pool − variety-only rule | 204 bands | -0.065 [-0.087, -0.041] ✗ | +0.009 [-0.012, +0.030]  |
| Leafroll, pooled | 1b | small ResNet + ECA, mean pool − variety-only rule | 204 bands | -0.072 [-0.092, -0.053] ✗ | +0.003 [-0.016, +0.022]  |
| Leafroll, pooled | 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | -0.103 [-0.122, -0.084] ✗ | -0.030 [-0.049, -0.011] ✗ |
| Leafroll, pooled | 1b | small ResNet + CBAM, mean pool − variety-only rule | 204 bands | -0.064 [-0.082, -0.047] ✗ | -0.015 [-0.031, +0.002]  |
| Leafroll, pooled | 1b | small ResNet + CBAM, attention pool − variety-only rule | 204 bands | -0.092 [-0.110, -0.074] ✗ | -0.026 [-0.044, -0.007] ✗ |
| Leafroll, pooled | 1b | logistic regression − variety-only rule | RGB | -0.103 [-0.130, -0.077] ✗ | -0.030 [-0.057, -0.005] ✗ |
| Leafroll, pooled | 1b | CNN, mean pool − variety-only rule | RGB | -0.069 [-0.095, -0.045] ✗ | -0.033 [-0.058, -0.009] ✗ |
| Leafroll, pooled | 1b | CNN, attention pool − variety-only rule | RGB | -0.061 [-0.086, -0.039] ✗ | -0.038 [-0.063, -0.013] ✗ |
| Leafroll, pooled | 1b | CNN + ECA, mean pool − variety-only rule | RGB | -0.069 [-0.095, -0.044] ✗ | -0.028 [-0.052, -0.006] ✗ |
| Leafroll, pooled | 1b | CNN + ECA, attention pool − variety-only rule | RGB | -0.061 [-0.085, -0.039] ✗ | -0.038 [-0.063, -0.015] ✗ |
| Leafroll, pooled | 1b | CNN + CBAM, mean pool − variety-only rule | RGB | -0.076 [-0.102, -0.052] ✗ | -0.037 [-0.060, -0.016] ✗ |
| Leafroll, pooled | 1b | CNN + CBAM, attention pool − variety-only rule | RGB | -0.085 [-0.112, -0.060] ✗ | -0.047 [-0.071, -0.024] ✗ |
| Leafroll, pooled | 1b | small ResNet, mean pool − variety-only rule | RGB | -0.080 [-0.105, -0.055] ✗ | -0.032 [-0.056, -0.009] ✗ |
| Leafroll, pooled | 1b | small ResNet, attention pool − variety-only rule | RGB | -0.047 [-0.070, -0.024] ✗ | -0.019 [-0.043, +0.004]  |
| Leafroll, pooled | 1b | small ResNet + ECA, mean pool − variety-only rule | RGB | -0.068 [-0.091, -0.045] ✗ | -0.040 [-0.064, -0.017] ✗ |
| Leafroll, pooled | 1b | small ResNet + ECA, attention pool − variety-only rule | RGB | -0.071 [-0.095, -0.048] ✗ | -0.042 [-0.068, -0.016] ✗ |
| Leafroll, pooled | 1b | small ResNet + CBAM, mean pool − variety-only rule | RGB | -0.085 [-0.112, -0.060] ✗ | -0.050 [-0.073, -0.026] ✗ |
| Leafroll, pooled | 1b | small ResNet + CBAM, attention pool − variety-only rule | RGB | -0.065 [-0.090, -0.041] ✗ | -0.040 [-0.064, -0.017] ✗ |
| Leafroll, pooled | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | +0.030 [+0.007, +0.053] ✓ | +0.043 [+0.026, +0.060] ✓ |
| Leafroll, pooled | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | -0.038 [-0.059, -0.018] ✗ | -0.039 [-0.051, -0.026] ✗ |
| Leafroll, pooled | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | -0.027 [-0.051, -0.005] ✗ | -0.035 [-0.049, -0.020] ✗ |
| Leafroll, pooled | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | -0.024 [-0.040, -0.009] ✗ | -0.023 [-0.033, -0.013] ✗ |
| Leafroll, pooled | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | -0.005 [-0.025, +0.015]  | -0.017 [-0.029, -0.006] ✗ |
| Leafroll, pooled | 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | +0.027 [+0.002, +0.054]  | +0.029 [+0.010, +0.049] ✓ |
| Leafroll, pooled | 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | -0.031 [-0.053, -0.011]  | -0.032 [-0.051, -0.014] ✗ |
| Leafroll, pooled | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | -0.028 [-0.049, -0.007] ✗ | -0.011 [-0.025, +0.003]  |
| Leafroll, pooled | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | +0.007 [-0.005, +0.021]  | -0.010 [-0.017, -0.004] ✗ |
| Leafroll, pooled | 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | +0.033 [+0.013, +0.053] ✓ | +0.014 [+0.003, +0.024] ✓ |
| Leafroll, pooled | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | +0.020 [+0.001, +0.039] ✓ | +0.009 [-0.001, +0.020]  |
| Leafroll, pooled | 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | +0.016 [-0.005, +0.038]  | +0.037 [+0.020, +0.054] ✓ |
| Leafroll, pooled | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | -0.001 [-0.022, +0.019]  | +0.019 [+0.004, +0.033] ✓ |
| Leafroll, pooled | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | -0.041 [-0.066, -0.018] ✗ | -0.040 [-0.056, -0.025] ✗ |
| Leafroll, pooled | 3 | small ResNet, attention pool − CNN, attention pool | RGB | +0.015 [-0.001, +0.031]  | +0.019 [+0.008, +0.030] ✓ |
| Leafroll, pooled | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | +0.020 [+0.002, +0.040] ✓ | +0.007 [-0.005, +0.018]  |
| Leafroll, pooled | 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | +0.035 [+0.004, +0.067] ✓ | +0.062 [+0.036, +0.089] ✓ |
| Leafroll, pooled | 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | -0.018 [-0.047, +0.013]  | +0.028 [+0.002, +0.054] ✓ |
| Leafroll, pooled | 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | -0.004 [-0.032, +0.024]  | +0.043 [+0.015, +0.070] ✓ |
| Leafroll, pooled | 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | +0.021 [-0.007, +0.049]  | +0.035 [+0.012, +0.058] ✓ |
| Leafroll, pooled | 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | -0.027 [-0.053, -0.000] ✗ | +0.015 [-0.009, +0.039]  |
| Red blotch, Baco | 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | -0.077 [-0.141, -0.008] ✗ | -0.055 [-0.118, +0.014]  |
| Red blotch, Baco | 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | -0.023 [-0.059, +0.012]  | -0.030 [-0.054, -0.007] ✗ |
| Red blotch, Baco | 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | -0.039 [-0.090, +0.010]  | -0.054 [-0.092, -0.016] ✗ |
| Red blotch, Baco | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | -0.031 [-0.073, +0.011]  | -0.033 [-0.066, -0.001] ✗ |
| Red blotch, Baco | 2b | CNN, attention pool − CNN, mean pool | RGB | +0.010 [-0.026, +0.047]  | +0.032 [+0.003, +0.060] ✓ |
| Red blotch, Baco | 3 | small ResNet, mean pool − CNN, mean pool | RGB | +0.024 [-0.013, +0.062]  | +0.040 [+0.012, +0.068] ✓ |
| Red blotch, Baco | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | +0.017 [-0.015, +0.050]  | +0.029 [+0.004, +0.055] ✓ |
| Red blotch, Baco | 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | -0.050 [-0.115, +0.015]  | -0.069 [-0.139, -0.000] ✗ |
| Red blotch, Baco | 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | -0.042 [-0.104, +0.016]  | -0.086 [-0.158, -0.015] ✗ |
| Red blotch, Baco | 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | -0.041 [-0.109, +0.018]  | -0.074 [-0.146, -0.004] ✗ |
| Red blotch, Chardonnay | 1 | CNN, mean pool − logistic regression | 204 bands | -0.074 [-0.125, -0.022] ✗ | -0.026 [-0.065, +0.012]  |
| Red blotch, Chardonnay | 1 | CNN, attention pool − logistic regression | 204 bands | -0.084 [-0.133, -0.033] ✗ | -0.030 [-0.068, +0.008]  |
| Red blotch, Chardonnay | 1 | CNN + ECA, mean pool − logistic regression | 204 bands | -0.051 [-0.097, -0.001] ✗ | +0.020 [-0.021, +0.060]  |
| Red blotch, Chardonnay | 1 | small ResNet, attention pool − logistic regression | 204 bands | -0.055 [-0.100, -0.006] ✗ | -0.023 [-0.067, +0.022]  |
| Red blotch, Chardonnay | 1 | CNN, attention pool − logistic regression | RGB | -0.047 [-0.093, -0.003] ✗ | -0.044 [-0.086, -0.003] ✗ |
| Red blotch, Chardonnay | 1 | CNN + CBAM, mean pool − logistic regression | RGB | -0.023 [-0.074, +0.027]  | -0.057 [-0.105, -0.011] ✗ |
| Red blotch, Chardonnay | 1 | small ResNet, mean pool − logistic regression | RGB | -0.023 [-0.067, +0.021]  | -0.060 [-0.104, -0.014] ✗ |
| Red blotch, Chardonnay | 1 | small ResNet, attention pool − logistic regression | RGB | -0.008 [-0.058, +0.040]  | -0.048 [-0.087, -0.009] ✗ |
| Red blotch, Chardonnay | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | -0.038 [-0.086, +0.008]  | -0.050 [-0.095, -0.008] ✗ |
| Red blotch, Chardonnay | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | -0.040 [-0.086, +0.008]  | -0.064 [-0.112, -0.016] ✗ |
| Red blotch, Chardonnay | 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | +0.023 [-0.015, +0.061]  | +0.046 [+0.025, +0.066] ✓ |
| Red blotch, Chardonnay | 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | +0.060 [+0.017, +0.102] ✓ | +0.003 [-0.021, +0.025]  |
| Red blotch, Chardonnay | 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | +0.037 [-0.009, +0.083]  | +0.037 [+0.002, +0.070] ✓ |
| Red blotch, Chardonnay | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | +0.079 [+0.031, +0.127] ✓ | +0.048 [+0.014, +0.080] ✓ |
| Red blotch, Chardonnay | 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | -0.009 [-0.025, +0.003]  | -0.014 [-0.026, -0.002] ✗ |
| Red blotch, Chardonnay | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | +0.002 [-0.040, +0.040]  | -0.034 [-0.066, -0.004] ✗ |
| Red blotch, Chardonnay | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | +0.026 [-0.021, +0.070]  | -0.047 [-0.067, -0.028] ✗ |
| Red blotch, Chardonnay | 2b | CNN, attention pool − CNN, mean pool | RGB | -0.023 [-0.050, +0.004]  | -0.022 [-0.036, -0.008] ✗ |
| Red blotch, Chardonnay | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | -0.015 [-0.047, +0.014]  | -0.029 [-0.056, -0.003] ✗ |
| Red blotch, Chardonnay | 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | +0.066 [+0.025, +0.110]  | +0.030 [+0.008, +0.054] ✓ |
| Red blotch, Chardonnay | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | +0.044 [-0.000, +0.085]  | -0.027 [-0.049, -0.006] ✗ |
| Red blotch, Chardonnay | 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | +0.023 [-0.014, +0.060]  | +0.024 [+0.004, +0.045] ✓ |
| Red blotch, Chardonnay | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | -0.037 [-0.080, +0.008]  | -0.043 [-0.073, -0.013] ✗ |
| Red blotch, Chardonnay | 3 | small ResNet, mean pool − CNN, mean pool | RGB | +0.001 [-0.031, +0.034]  | -0.037 [-0.070, -0.004] ✗ |
| Red blotch, Chardonnay | 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | -0.008 [-0.041, +0.025]  | -0.027 [-0.052, -0.004] ✗ |
| Red blotch, Chardonnay | 4 | logistic regression − logistic regression | 204 bands − RGB | -0.037 [-0.091, +0.016]  | -0.090 [-0.149, -0.030] ✗ |
| Red blotch, Chardonnay | 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | -0.087 [-0.138, -0.034] ✗ | -0.093 [-0.142, -0.044] ✗ |
| Red blotch, Chardonnay | 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | -0.075 [-0.126, -0.020] ✗ | -0.076 [-0.124, -0.028] ✗ |
| Red blotch, Chardonnay | 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | -0.054 [-0.105, -0.003] ✗ | -0.033 [-0.077, +0.012]  |
| Red blotch, Chardonnay | 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | -0.031 [-0.083, +0.019]  | -0.094 [-0.143, -0.045] ✗ |
| Red blotch, Chardonnay | 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | -0.083 [-0.133, -0.037] ✗ | -0.066 [-0.103, -0.027] ✗ |
| Red blotch, Chardonnay | 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | -0.039 [-0.086, +0.011]  | -0.058 [-0.096, -0.017] ✗ |
| Red blotch, Chardonnay | 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | -0.038 [-0.091, +0.016]  | -0.062 [-0.111, -0.013] ✗ |
| Red blotch, Chardonnay | 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | -0.040 [-0.085, +0.006]  | -0.052 [-0.096, -0.010] ✗ |
| Red blotch, Vidal | 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | -0.028 [-0.092, +0.034]  | -0.077 [-0.135, -0.021] ✗ |
| Red blotch, Vidal | 1 | CNN, mean pool − logistic regression | RGB | -0.013 [-0.064, +0.039]  | -0.095 [-0.137, -0.050] ✗ |
| Red blotch, Vidal | 1 | CNN, attention pool − logistic regression | RGB | -0.002 [-0.052, +0.054]  | -0.096 [-0.138, -0.054] ✗ |
| Red blotch, Vidal | 1 | CNN + ECA, mean pool − logistic regression | RGB | -0.022 [-0.072, +0.030]  | -0.075 [-0.116, -0.034] ✗ |
| Red blotch, Vidal | 1 | CNN + ECA, attention pool − logistic regression | RGB | -0.024 [-0.075, +0.029]  | -0.063 [-0.102, -0.024] ✗ |
| Red blotch, Vidal | 1 | CNN + CBAM, attention pool − logistic regression | RGB | +0.006 [-0.048, +0.058]  | -0.046 [-0.091, -0.001] ✗ |
| Red blotch, Vidal | 1 | small ResNet, mean pool − logistic regression | RGB | -0.027 [-0.084, +0.030]  | -0.082 [-0.124, -0.041] ✗ |
| Red blotch, Vidal | 1 | small ResNet, attention pool − logistic regression | RGB | -0.034 [-0.093, +0.027]  | -0.078 [-0.121, -0.032] ✗ |
| Red blotch, Vidal | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | -0.007 [-0.060, +0.045]  | -0.099 [-0.142, -0.055] ✗ |
| Red blotch, Vidal | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | -0.024 [-0.077, +0.031]  | -0.103 [-0.147, -0.058] ✗ |
| Red blotch, Vidal | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.011 [-0.042, +0.066]  | -0.070 [-0.112, -0.029] ✗ |
| Red blotch, Vidal | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | -0.015 [-0.064, +0.040]  | -0.102 [-0.145, -0.056] ✗ |
| Red blotch, Vidal | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | +0.015 [-0.028, +0.058]  | -0.040 [-0.076, -0.004] ✗ |
| Red blotch, Vidal | 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | -0.009 [-0.034, +0.015]  | +0.020 [+0.003, +0.038] ✓ |
| Red blotch, Vidal | 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | +0.059 [+0.012, +0.107] ✓ | +0.053 [+0.017, +0.091] ✓ |
| Red blotch, Vidal | 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | +0.007 [-0.024, +0.040]  | +0.051 [+0.022, +0.082] ✓ |
| Red blotch, Vidal | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | +0.010 [-0.021, +0.043]  | -0.025 [-0.042, -0.008] ✗ |
| Red blotch, Vidal | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | +0.038 [+0.004, +0.076] ✓ | +0.012 [-0.006, +0.030]  |
| Red blotch, Vidal | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | +0.019 [-0.013, +0.056]  | -0.024 [-0.048, -0.002] ✗ |
| Red blotch, Vidal | 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | -0.069 [-0.117, -0.022] ✗ | -0.055 [-0.084, -0.026] ✗ |
| Red blotch, Vidal | 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | -0.051 [-0.095, -0.003]  | -0.048 [-0.079, -0.018] ✗ |
| Red blotch, Vidal | 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | -0.061 [-0.100, -0.024] ✗ | -0.063 [-0.094, -0.035] ✗ |
| Red blotch, Vidal | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | -0.018 [-0.059, +0.025]  | -0.055 [-0.084, -0.024] ✗ |
| Red blotch, Vidal | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | -0.025 [-0.053, -0.001]  | -0.032 [-0.051, -0.013] ✗ |
| Red blotch, Vidal | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | +0.075 [+0.032, +0.122] ✓ | +0.029 [-0.002, +0.058]  |
| Red blotch, Vidal | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | -0.021 [-0.066, +0.022]  | -0.030 [-0.060, -0.002] ✗ |
| Red blotch, Vidal | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | +0.015 [-0.012, +0.040]  | -0.024 [-0.044, -0.003] ✗ |
| Red blotch, Vidal | 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | +0.000 [-0.034, +0.034]  | -0.040 [-0.061, -0.018] ✗ |
| Red blotch, Vidal | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | -0.020 [-0.053, +0.010]  | -0.056 [-0.088, -0.026] ✗ |
| Red blotch, Vidal | 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | +0.040 [-0.018, +0.098]  | +0.079 [+0.023, +0.135] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN, mean pool − logistic regression | 204 bands | +0.030 [+0.007, +0.052] ✓ | +0.025 [+0.011, +0.039] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN, attention pool − logistic regression | 204 bands | +0.014 [-0.009, +0.036]  | +0.024 [+0.009, +0.039] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | +0.039 [+0.016, +0.062] ✓ | +0.040 [+0.024, +0.056] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | +0.036 [+0.013, +0.057] ✓ | +0.039 [+0.025, +0.055] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet, mean pool − logistic regression | 204 bands | +0.028 [+0.005, +0.051] ✓ | +0.031 [+0.018, +0.045] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | +0.027 [+0.003, +0.051] ✓ | +0.031 [+0.017, +0.046] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | +0.005 [-0.017, +0.027]  | +0.024 [+0.009, +0.037] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | +0.026 [+0.003, +0.048] ✓ | +0.031 [+0.016, +0.046] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | +0.026 [+0.001, +0.049] ✓ | +0.037 [+0.022, +0.051] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN, mean pool − logistic regression | RGB | +0.030 [+0.006, +0.053] ✓ | +0.060 [+0.041, +0.077] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN, attention pool − logistic regression | RGB | +0.028 [+0.004, +0.052] ✓ | +0.064 [+0.045, +0.081] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + ECA, mean pool − logistic regression | RGB | +0.031 [+0.006, +0.054] ✓ | +0.070 [+0.051, +0.087] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + ECA, attention pool − logistic regression | RGB | +0.033 [+0.007, +0.058] ✓ | +0.065 [+0.046, +0.084] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + CBAM, mean pool − logistic regression | RGB | +0.035 [+0.010, +0.061] ✓ | +0.070 [+0.051, +0.089] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | CNN + CBAM, attention pool − logistic regression | RGB | +0.035 [+0.010, +0.061] ✓ | +0.072 [+0.053, +0.091] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet, mean pool − logistic regression | RGB | +0.030 [+0.005, +0.053] ✓ | +0.055 [+0.036, +0.073] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet, attention pool − logistic regression | RGB | +0.030 [+0.006, +0.053] ✓ | +0.062 [+0.042, +0.078] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.037 [+0.013, +0.060] ✓ | +0.062 [+0.043, +0.080] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | +0.035 [+0.011, +0.058] ✓ | +0.064 [+0.045, +0.082] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.026 [+0.002, +0.049] ✓ | +0.064 [+0.044, +0.083] ✓ |
| Red blotch, pooled, all 998 leaves | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.040 [+0.016, +0.064] ✓ | +0.072 [+0.054, +0.090] ✓ |
| Red blotch, pooled, all 998 leaves | 1b | logistic regression − variety-only rule | 204 bands | -0.043 [-0.063, -0.022] ✗ | -0.041 [-0.059, -0.022] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN, attention pool − variety-only rule | 204 bands | -0.028 [-0.046, -0.012] ✗ | -0.016 [-0.032, -0.001] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | -0.021 [-0.036, -0.005] ✗ | -0.012 [-0.027, +0.002]  |
| Red blotch, pooled, all 998 leaves | 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | -0.023 [-0.041, -0.005] ✗ | -0.023 [-0.038, -0.008] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet, attention pool − variety-only rule | 204 bands | -0.020 [-0.039, -0.002] ✗ | -0.012 [-0.027, +0.002]  |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | -0.037 [-0.055, -0.019] ✗ | -0.017 [-0.033, -0.002] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | logistic regression − variety-only rule | RGB | -0.065 [-0.087, -0.042] ✗ | -0.081 [-0.104, -0.058] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN, mean pool − variety-only rule | RGB | -0.035 [-0.054, -0.017] ✗ | -0.022 [-0.036, -0.007] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN, attention pool − variety-only rule | RGB | -0.037 [-0.055, -0.018] ✗ | -0.018 [-0.032, -0.002] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN + ECA, mean pool − variety-only rule | RGB | -0.034 [-0.053, -0.015] ✗ | -0.012 [-0.026, +0.003]  |
| Red blotch, pooled, all 998 leaves | 1b | CNN + ECA, attention pool − variety-only rule | RGB | -0.031 [-0.051, -0.012] ✗ | -0.016 [-0.030, -0.001] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | CNN + CBAM, mean pool − variety-only rule | RGB | -0.030 [-0.051, -0.010] ✗ | -0.012 [-0.026, +0.003]  |
| Red blotch, pooled, all 998 leaves | 1b | CNN + CBAM, attention pool − variety-only rule | RGB | -0.029 [-0.049, -0.010] ✗ | -0.009 [-0.023, +0.005]  |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet, mean pool − variety-only rule | RGB | -0.035 [-0.054, -0.016] ✗ | -0.026 [-0.041, -0.012] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet, attention pool − variety-only rule | RGB | -0.035 [-0.053, -0.016] ✗ | -0.020 [-0.034, -0.006] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet + ECA, mean pool − variety-only rule | RGB | -0.028 [-0.046, -0.010] ✗ | -0.019 [-0.033, -0.004] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet + ECA, attention pool − variety-only rule | RGB | -0.030 [-0.049, -0.012] ✗ | -0.017 [-0.031, -0.003] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet + CBAM, mean pool − variety-only rule | RGB | -0.039 [-0.058, -0.022] ✗ | -0.017 [-0.032, -0.003] ✗ |
| Red blotch, pooled, all 998 leaves | 1b | small ResNet + CBAM, attention pool − variety-only rule | RGB | -0.024 [-0.041, -0.007] ✗ | -0.009 [-0.023, +0.005]  |
| Red blotch, pooled, all 998 leaves | 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | +0.009 [-0.008, +0.027]  | +0.015 [+0.005, +0.025] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | +0.021 [+0.004, +0.040] ✓ | +0.015 [+0.005, +0.026] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | +0.003 [-0.015, +0.021]  | +0.008 [+0.001, +0.016] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | +0.001 [-0.011, +0.014]  | +0.010 [+0.005, +0.015] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | +0.007 [-0.005, +0.019]  | +0.007 [+0.002, +0.013] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | -0.004 [-0.021, +0.012]  | +0.009 [+0.001, +0.017] ✓ |
| Red blotch, pooled, all 998 leaves | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | +0.010 [-0.004, +0.026]  | +0.011 [+0.003, +0.018] ✓ |
| Red blotch, pooled, all 998 leaves | 2b | CNN, attention pool − CNN, mean pool | 204 bands | -0.015 [-0.029, -0.002] ✗ | -0.000 [-0.008, +0.007]  |
| Red blotch, pooled, all 998 leaves | 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | -0.022 [-0.039, -0.006] ✗ | -0.007 [-0.015, +0.001]  |
| Red blotch, pooled, all 998 leaves | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | +0.015 [+0.000, +0.030]  | +0.008 [+0.002, +0.015] ✓ |
| Red blotch, pooled, all 998 leaves | 4 | logistic regression − logistic regression | 204 bands − RGB | +0.022 [-0.004, +0.049]  | +0.041 [+0.019, +0.064] ✓ |
| Red blotch, pooled, all 998 leaves | 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | +0.022 [+0.002, +0.043] ✓ | +0.006 [-0.008, +0.020]  |
| Red blotch, pooled, all 998 leaves | 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | +0.026 [+0.005, +0.046] ✓ | +0.011 [-0.004, +0.025]  |
| Red blotch, pooled, all 998 leaves | 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | +0.020 [-0.001, +0.042]  | +0.017 [+0.003, +0.032] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | CNN, attention pool − logistic regression | 204 bands | +0.029 [+0.004, +0.051] ✓ | +0.011 [-0.005, +0.027]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | CNN + ECA, attention pool − logistic regression | 204 bands | +0.045 [+0.020, +0.068] ✓ | +0.009 [-0.008, +0.026]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | +0.036 [+0.008, +0.063] ✓ | +0.014 [-0.005, +0.033]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | +0.035 [+0.007, +0.062] ✓ | +0.014 [-0.005, +0.032]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | +0.029 [+0.003, +0.055] ✓ | +0.010 [-0.008, +0.029]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | +0.037 [+0.009, +0.064] ✓ | +0.013 [-0.006, +0.030]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1b | logistic regression − variety-only rule | 204 bands | -0.039 [-0.062, -0.014] ✗ | -0.012 [-0.035, +0.013]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | -0.023 [-0.045, +0.001]  | -0.027 [-0.048, -0.007] ✗ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | -0.029 [-0.052, -0.007] ✗ | -0.017 [-0.039, +0.005]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 1b | small ResNet, attention pool − variety-only rule | 204 bands | -0.032 [-0.055, -0.010] ✗ | -0.009 [-0.029, +0.012]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | -0.008 [-0.027, +0.012]  | -0.019 [-0.028, -0.011] ✗ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | -0.019 [-0.037, +0.001]  | -0.016 [-0.026, -0.007] ✗ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | +0.028 [+0.010, +0.048] ✓ | +0.010 [+0.002, +0.019] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | +0.030 [+0.012, +0.050] ✓ | +0.010 [+0.002, +0.017]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | +0.028 [+0.008, +0.048] ✓ | +0.025 [+0.017, +0.034] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | -0.021 [-0.042, -0.001] ✗ | -0.008 [-0.019, +0.002]  |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | +0.020 [-0.002, +0.041]  | +0.030 [+0.017, +0.042] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | +0.001 [-0.019, +0.022]  | +0.013 [+0.004, +0.023] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | +0.027 [+0.005, +0.049] ✓ | +0.018 [+0.009, +0.028] ✓ |
| Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) | 4 | logistic regression − logistic regression | 204 bands − RGB | -0.030 [-0.058, -0.001] ✗ | -0.013 [-0.037, +0.012]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | +0.025 [-0.002, +0.053]  | +0.030 [+0.009, +0.051] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet, mean pool − logistic regression | 204 bands | +0.010 [-0.016, +0.036]  | +0.026 [+0.008, +0.044] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | +0.022 [-0.006, +0.050]  | +0.029 [+0.009, +0.049] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN, mean pool − logistic regression | RGB | -0.003 [-0.030, +0.025]  | +0.028 [+0.006, +0.049] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN, attention pool − logistic regression | RGB | +0.007 [-0.020, +0.035]  | +0.041 [+0.019, +0.063] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN + ECA, mean pool − logistic regression | RGB | +0.005 [-0.024, +0.032]  | +0.048 [+0.028, +0.069] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN + ECA, attention pool − logistic regression | RGB | +0.007 [-0.022, +0.035]  | +0.039 [+0.016, +0.061] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN + CBAM, mean pool − logistic regression | RGB | +0.003 [-0.027, +0.030]  | +0.038 [+0.015, +0.060] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | CNN + CBAM, attention pool − logistic regression | RGB | -0.012 [-0.041, +0.017]  | +0.040 [+0.019, +0.062] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet, mean pool − logistic regression | RGB | +0.005 [-0.023, +0.035]  | +0.029 [+0.007, +0.051] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet, attention pool − logistic regression | RGB | +0.008 [-0.021, +0.037]  | +0.037 [+0.015, +0.059] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet + ECA, mean pool − logistic regression | RGB | +0.009 [-0.019, +0.036]  | +0.039 [+0.016, +0.060] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet + ECA, attention pool − logistic regression | RGB | +0.008 [-0.019, +0.036]  | +0.040 [+0.018, +0.063] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | +0.009 [-0.020, +0.036]  | +0.041 [+0.018, +0.063] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | +0.011 [-0.015, +0.039]  | +0.049 [+0.028, +0.071] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1b | CNN, attention pool − variety-only rule | 204 bands | -0.023 [-0.042, -0.003] ✗ | +0.007 [-0.013, +0.028]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | -0.028 [-0.050, -0.005] ✗ | -0.000 [-0.021, +0.021]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1b | logistic regression − variety-only rule | RGB | -0.024 [-0.050, +0.002]  | -0.031 [-0.058, -0.004] ✗ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1b | CNN, mean pool − variety-only rule | RGB | -0.026 [-0.048, -0.004] ✗ | -0.003 [-0.023, +0.017]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 1b | CNN + CBAM, attention pool − variety-only rule | RGB | -0.036 [-0.059, -0.013] ✗ | +0.009 [-0.011, +0.029]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | +0.012 [-0.007, +0.030]  | -0.013 [-0.024, -0.003] ✗ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | +0.009 [-0.010, +0.030]  | +0.015 [+0.002, +0.028] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | -0.008 [-0.026, +0.009]  | -0.011 [-0.022, -0.001] ✗ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | +0.021 [+0.001, +0.042] ✓ | +0.012 [+0.001, +0.022] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | +0.007 [-0.007, +0.022]  | +0.020 [+0.014, +0.027] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | +0.003 [-0.011, +0.019]  | +0.009 [+0.002, +0.016] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | +0.003 [-0.017, +0.024]  | +0.011 [+0.000, +0.021] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | +0.003 [-0.014, +0.022]  | +0.012 [+0.003, +0.023] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2b | CNN, attention pool − CNN, mean pool | 204 bands | -0.020 [-0.036, -0.004] ✗ | +0.003 [-0.007, +0.014]  |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | +0.020 [-0.001, +0.041]  | +0.014 [+0.005, +0.024] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2b | CNN, attention pool − CNN, mean pool | RGB | +0.010 [-0.004, +0.026]  | +0.013 [+0.006, +0.020] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | +0.002 [-0.011, +0.015]  | -0.010 [-0.017, -0.003] ✗ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | +0.002 [-0.014, +0.021]  | +0.009 [+0.001, +0.017] ✓ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | -0.023 [-0.047, -0.002] ✗ | -0.015 [-0.029, -0.002] ✗ |
| Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) | 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | +0.028 [+0.003, +0.054] ✓ | +0.012 [-0.008, +0.033]  |

MOO:

| setting | # | A − B | bands | Δ bal. acc. [95% CI] | Δ AUC [95% CI] |
|---|---|---|---|---|---|
| Variety (4 classes), all 998 leaves | 5a | six-head CNN, AdamW, MGDA-GN − six-head CNN, AdamW, LS | 204 bands | -0.048 [-0.065, -0.033] ✗ | -0.015 [-0.019, -0.012] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head CNN, AdamW, MGDA-LN − six-head CNN, AdamW, LS | 204 bands | -0.035 [-0.048, -0.023] ✗ | -0.007 [-0.010, -0.004] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | -0.017 [-0.030, -0.003] ✗ | -0.010 [-0.013, -0.007] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head CNN, AdamW, SVD-PGA − six-head CNN, AdamW, LS | 204 bands | -0.021 [-0.037, -0.006] ✗ | -0.018 [-0.025, -0.012] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | -0.016 [-0.030, -0.001] ✗ | -0.013 [-0.017, -0.009] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | -0.030 [-0.044, -0.015] ✗ | -0.021 [-0.024, -0.018] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | -0.042 [-0.057, -0.029] ✗ | -0.031 [-0.035, -0.027] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | -0.040 [-0.053, -0.027] ✗ | -0.010 [-0.013, -0.006] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA-LGN − six-head small ResNet, AdamW, LS | 204 bands | -0.027 [-0.040, -0.013] ✗ | -0.017 [-0.021, -0.013] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | -0.090 [-0.104, -0.076] ✗ | -0.025 [-0.030, -0.020] ✗ |
| Variety (4 classes), all 998 leaves | 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | -0.022 [-0.035, -0.009] ✗ | -0.023 [-0.028, -0.019] ✗ |
| Variety (4 classes), all 998 leaves | 6 | six-head small ResNet, AdamW, LS − small ResNet, attention pool | 204 bands | +0.011 [+0.002, +0.020] ✓ | +0.001 [-0.002, +0.003]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | -0.027 [-0.048, -0.007]  | -0.021 [-0.031, -0.010] ✗ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | +0.024 [+0.006, +0.041]  | +0.023 [+0.013, +0.034] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | +0.020 [+0.002, +0.038] ✓ | +0.040 [+0.031, +0.050] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | +0.019 [+0.002, +0.035] ✓ | +0.040 [+0.031, +0.050] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | +0.031 [+0.014, +0.047] ✓ | +0.040 [+0.031, +0.049] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | +0.010 [-0.006, +0.026]  | +0.035 [+0.026, +0.043] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 6 | six-head CNN, AdamW, LS − CNN, attention pool | 204 bands | +0.027 [+0.004, +0.047] ✓ | +0.052 [+0.032, +0.071] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | -0.054 [-0.071, -0.038] ✗ | +0.023 [+0.011, +0.036] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, MGDA − variety-only rule | 204 bands | -0.072 [-0.086, -0.058] ✗ | +0.012 [-0.000, +0.023]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, MGDA-GN − variety-only rule | 204 bands | -0.055 [-0.068, -0.042] ✗ | +0.030 [+0.018, +0.042]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, MGDA-LN − variety-only rule | 204 bands | -0.048 [-0.064, -0.032] ✗ | +0.017 [+0.004, +0.029]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, MGDA-LGN − variety-only rule | 204 bands | -0.082 [-0.096, -0.067] ✗ | +0.003 [-0.010, +0.015]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, SVD-PGA − variety-only rule | 204 bands | -0.047 [-0.063, -0.029] ✗ | +0.021 [+0.006, +0.035]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, OSNMF-PGA − variety-only rule | 204 bands | -0.065 [-0.079, -0.050] ✗ | +0.019 [+0.007, +0.030]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head CNN, AdamW, UPGrad − variety-only rule | 204 bands | -0.058 [-0.071, -0.044] ✗ | +0.019 [+0.007, +0.031]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, LS − variety-only rule | 204 bands | -0.066 [-0.074, -0.057] ✗ | -0.009 [-0.021, +0.003]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, MGDA − variety-only rule | 204 bands | -0.041 [-0.056, -0.026] ✗ | +0.014 [+0.002, +0.026]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | -0.046 [-0.061, -0.030] ✗ | +0.032 [+0.020, +0.043] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | -0.046 [-0.062, -0.031] ✗ | +0.031 [+0.018, +0.044]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, MGDA-LGN − variety-only rule | 204 bands | -0.059 [-0.078, -0.039] ✗ | +0.013 [-0.003, +0.029]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, SVD-PGA − variety-only rule | 204 bands | -0.035 [-0.051, -0.020] ✗ | +0.031 [+0.018, +0.043] ✓ |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | -0.058 [-0.065, -0.052] ✗ | +0.016 [+0.006, +0.026]  |
| Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | 1b | six-head small ResNet, AdamW, UPGrad − variety-only rule | 204 bands | -0.056 [-0.071, -0.041] ✗ | +0.026 [+0.013, +0.038]  |
| Red blotch, all 998 leaves | 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | +0.010 [-0.005, +0.025]  | +0.013 [+0.006, +0.021] ✓ |
| Red blotch, all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | -0.006 [-0.021, +0.008]  | -0.008 [-0.015, -0.001] ✗ |
| Red blotch, all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | -0.011 [-0.026, +0.003]  | -0.009 [-0.016, -0.003] ✗ |
| Red blotch, all 998 leaves | 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | -0.019 [-0.034, -0.005] ✗ | -0.013 [-0.020, -0.006] ✗ |
| Red blotch, all 998 leaves | 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | -0.027 [-0.044, -0.011] ✗ | -0.010 [-0.017, -0.004] ✗ |
| Red blotch, all 998 leaves | 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | -0.020 [-0.033, -0.006] ✗ | -0.010 [-0.020, -0.001] ✗ |
| Red blotch, all 998 leaves | 1b | six-head CNN, AdamW, MGDA − variety-only rule | 204 bands | -0.022 [-0.034, -0.008] ✗ | -0.014 [-0.023, -0.004] ✗ |
| Red blotch, all 998 leaves | 1b | six-head CNN, AdamW, MGDA-LN − variety-only rule | 204 bands | -0.013 [-0.024, -0.001] ✗ | +0.001 [-0.008, +0.010]  |
| Red blotch, all 998 leaves | 1b | six-head small ResNet, AdamW, MGDA − variety-only rule | 204 bands | -0.017 [-0.030, -0.004] ✗ | -0.012 [-0.023, -0.002] ✗ |
| Red blotch, all 998 leaves | 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | -0.022 [-0.033, -0.012] ✗ | -0.013 [-0.021, -0.005] ✗ |
| Red blotch, all 998 leaves | 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | -0.030 [-0.042, -0.019] ✗ | -0.017 [-0.026, -0.008] ✗ |
| Red blotch, all 998 leaves | 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | -0.038 [-0.053, -0.023] ✗ | -0.014 [-0.025, -0.005] ✗ |
| Red blotch, all 998 leaves | 1b | six-head small ResNet, AdamW, UPGrad − variety-only rule | 204 bands | -0.011 [-0.025, +0.004]  | -0.009 [-0.017, -0.001] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | +0.005 [-0.015, +0.024]  | +0.019 [+0.008, +0.030] ✓ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | +0.008 [-0.010, +0.026]  | -0.010 [-0.020, -0.000] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | -0.037 [-0.054, -0.019] ✗ | -0.013 [-0.023, -0.003] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | -0.033 [-0.050, -0.015] ✗ | -0.022 [-0.033, -0.012] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | -0.034 [-0.054, -0.014]  | -0.014 [-0.024, -0.005] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | -0.002 [-0.020, +0.015]  | -0.010 [-0.019, -0.002] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | -0.029 [-0.047, -0.013] ✗ | -0.005 [-0.018, +0.008]  |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head CNN, AdamW, MGDA-GN − variety-only rule | 204 bands | -0.022 [-0.043, -0.002] ✗ | -0.007 [-0.025, +0.009]  |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head CNN, AdamW, OSNMF-PGA − variety-only rule | 204 bands | -0.024 [-0.040, -0.008] ✗ | +0.014 [+0.000, +0.028]  |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | -0.046 [-0.059, -0.033] ✗ | -0.012 [-0.024, +0.001]  |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | -0.042 [-0.056, -0.028] ✗ | -0.020 [-0.035, -0.007] ✗ |
| Red blotch, all 998 leaves, scored without Cab Franc | 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | -0.043 [-0.060, -0.026] ✗ | -0.013 [-0.027, +0.001]  |

## Variety

### Variety (4 classes), all 998 leaves

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.885 [0.870, 0.900] | 0.985 [0.981, 0.988] | 0.963 [0.954, 0.971] | 0.675 [0.649, 0.702] | 0.864 [0.848, 0.880] | 0.693 [0.667, 0.724] |
| CNN, mean pool | 0.913 [0.903, 0.922] | 0.987 [0.985, 0.989] | 0.970 [0.965, 0.975] | 0.918 [0.903, 0.932] | 0.988 [0.985, 0.991] | 0.972 [0.964, 0.978] |
| CNN, attention pool | 0.885 [0.873, 0.897] | 0.986 [0.983, 0.988] | 0.965 [0.960, 0.970] | 0.903 [0.886, 0.919] | 0.986 [0.983, 0.990] | 0.966 [0.958, 0.974] |
| CNN + ECA, mean pool | 0.896 [0.884, 0.908] | 0.982 [0.980, 0.985] | 0.962 [0.956, 0.967] | 0.916 [0.903, 0.930] | 0.988 [0.985, 0.991] | 0.970 [0.963, 0.977] |
| CNN + ECA, attention pool | 0.905 [0.893, 0.917] | 0.989 [0.987, 0.991] | 0.974 [0.969, 0.978] | 0.916 [0.900, 0.931] | 0.989 [0.986, 0.992] | 0.972 [0.964, 0.980] |
| CNN + CBAM, mean pool | 0.925 [0.915, 0.934] | 0.989 [0.987, 0.991] | 0.974 [0.970, 0.978] | 0.931 [0.916, 0.945] | 0.992 [0.989, 0.994] | 0.978 [0.971, 0.985] |
| CNN + CBAM, attention pool | 0.918 [0.907, 0.928] | 0.988 [0.986, 0.990] | 0.974 [0.969, 0.978] | 0.937 [0.922, 0.951] | 0.993 [0.990, 0.995] | 0.981 [0.974, 0.987] |
| small ResNet, mean pool | 0.909 [0.898, 0.919] | 0.981 [0.977, 0.984] | 0.957 [0.950, 0.963] | 0.912 [0.895, 0.927] | 0.989 [0.986, 0.992] | 0.974 [0.966, 0.980] |
| small ResNet, attention pool | 0.895 [0.885, 0.905] | 0.984 [0.981, 0.987] | 0.963 [0.957, 0.970] | 0.904 [0.887, 0.920] | 0.988 [0.984, 0.991] | 0.968 [0.959, 0.976] |
| small ResNet + ECA, mean pool | 0.907 [0.895, 0.918] | 0.988 [0.985, 0.990] | 0.970 [0.965, 0.975] | 0.919 [0.905, 0.934] | 0.991 [0.987, 0.993] | 0.977 [0.970, 0.983] |
| small ResNet + ECA, attention pool | 0.909 [0.899, 0.918] | 0.990 [0.989, 0.992] | 0.977 [0.973, 0.981] | 0.911 [0.895, 0.926] | 0.985 [0.981, 0.989] | 0.963 [0.954, 0.972] |
| small ResNet + CBAM, mean pool | 0.912 [0.902, 0.922] | 0.979 [0.975, 0.982] | 0.961 [0.956, 0.966] | 0.911 [0.894, 0.928] | 0.988 [0.984, 0.991] | 0.969 [0.961, 0.977] |
| small ResNet + CBAM, attention pool | 0.899 [0.889, 0.909] | 0.984 [0.982, 0.987] | 0.964 [0.959, 0.969] | 0.911 [0.895, 0.927] | 0.990 [0.986, 0.993] | 0.973 [0.964, 0.980] |

AUPRC chance: 0.250 (mean class share).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.913 vs 0.885 | +0.028 [+0.014, +0.042] | 3 / 2 |  | 0.987 vs 0.985 | +0.002 [-0.001, +0.006] | 1 / 4 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.885 vs 0.885 | +0.000 [-0.015, +0.015] | 1 / 4 |  | 0.986 vs 0.985 | +0.001 [-0.002, +0.005] | 0 / 5 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.896 vs 0.885 | +0.011 [-0.002, +0.025] | 1 / 4 |  | 0.982 vs 0.985 | -0.002 [-0.005, +0.001] | 0 / 5 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.905 vs 0.885 | +0.020 [+0.004, +0.036] | 0 / 5 |  | 0.989 vs 0.985 | +0.004 [+0.001, +0.008] | 1 / 4 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.925 vs 0.885 | +0.040 [+0.025, +0.055] | 4 / 1 | ✓ | 0.989 vs 0.985 | +0.004 [+0.001, +0.008] | 2 / 3 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.918 vs 0.885 | +0.033 [+0.018, +0.049] | 3 / 2 |  | 0.988 vs 0.985 | +0.003 [-0.000, +0.008] | 0 / 5 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.909 vs 0.885 | +0.024 [+0.010, +0.039] | 2 / 3 |  | 0.981 vs 0.985 | -0.004 [-0.008, +0.000] | 0 / 5 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.895 vs 0.885 | +0.010 [-0.005, +0.025] | 1 / 4 |  | 0.984 vs 0.985 | -0.000 [-0.004, +0.003] | 0 / 5 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.907 vs 0.885 | +0.022 [+0.007, +0.037] | 2 / 3 |  | 0.988 vs 0.985 | +0.003 [-0.000, +0.007] | 0 / 5 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.909 vs 0.885 | +0.024 [+0.009, +0.040] | 5 / 0 | ✓ | 0.990 vs 0.985 | +0.006 [+0.003, +0.010] | 2 / 3 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.912 vs 0.885 | +0.027 [+0.013, +0.042] | 3 / 2 |  | 0.979 vs 0.985 | -0.006 [-0.010, -0.002] | 0 / 5 | ✗ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.899 vs 0.885 | +0.014 [-0.001, +0.029] | 3 / 2 |  | 0.984 vs 0.985 | -0.000 [-0.004, +0.004] | 1 / 4 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.918 vs 0.675 | +0.243 [+0.216, +0.270] | 5 / 0 | ✓ | 0.988 vs 0.864 | +0.125 [+0.110, +0.139] | 5 / 0 | ✓ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.903 vs 0.675 | +0.228 [+0.202, +0.254] | 5 / 0 | ✓ | 0.986 vs 0.864 | +0.122 [+0.108, +0.137] | 5 / 0 | ✓ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.916 vs 0.675 | +0.241 [+0.214, +0.268] | 5 / 0 | ✓ | 0.988 vs 0.864 | +0.124 [+0.109, +0.139] | 5 / 0 | ✓ |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.916 vs 0.675 | +0.241 [+0.214, +0.268] | 5 / 0 | ✓ | 0.989 vs 0.864 | +0.125 [+0.111, +0.140] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.931 vs 0.675 | +0.256 [+0.227, +0.284] | 5 / 0 | ✓ | 0.992 vs 0.864 | +0.128 [+0.113, +0.143] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.937 vs 0.675 | +0.262 [+0.235, +0.289] | 5 / 0 | ✓ | 0.993 vs 0.864 | +0.129 [+0.114, +0.144] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.912 vs 0.675 | +0.237 [+0.209, +0.264] | 5 / 0 | ✓ | 0.989 vs 0.864 | +0.126 [+0.111, +0.140] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.904 vs 0.675 | +0.229 [+0.201, +0.257] | 5 / 0 | ✓ | 0.988 vs 0.864 | +0.124 [+0.109, +0.138] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.919 vs 0.675 | +0.244 [+0.217, +0.271] | 5 / 0 | ✓ | 0.991 vs 0.864 | +0.127 [+0.112, +0.142] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.911 vs 0.675 | +0.236 [+0.209, +0.263] | 5 / 0 | ✓ | 0.985 vs 0.864 | +0.121 [+0.107, +0.135] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.911 vs 0.675 | +0.236 [+0.207, +0.264] | 5 / 0 | ✓ | 0.988 vs 0.864 | +0.124 [+0.109, +0.139] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.911 vs 0.675 | +0.236 [+0.208, +0.264] | 5 / 0 | ✓ | 0.990 vs 0.864 | +0.126 [+0.111, +0.140] | 5 / 0 | ✓ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.896 vs 0.913 | -0.017 [-0.028, -0.007] | 1 / 4 | ✗ | 0.982 vs 0.987 | -0.005 [-0.006, -0.003] | 1 / 4 | ✗ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.905 vs 0.885 | +0.020 [+0.008, +0.033] | 1 / 4 |  | 0.989 vs 0.986 | +0.003 [+0.002, +0.005] | 5 / 0 | ✓ |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.925 vs 0.913 | +0.012 [+0.003, +0.022] | 4 / 1 | ✓ | 0.989 vs 0.987 | +0.002 [+0.000, +0.003] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.918 vs 0.885 | +0.033 [+0.022, +0.045] | 3 / 2 |  | 0.988 vs 0.986 | +0.003 [+0.000, +0.005] | 5 / 0 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.907 vs 0.909 | -0.002 [-0.011, +0.008] | 2 / 3 |  | 0.988 vs 0.981 | +0.007 [+0.004, +0.009] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.909 vs 0.895 | +0.014 [+0.005, +0.023] | 4 / 1 | ✓ | 0.990 vs 0.984 | +0.006 [+0.004, +0.008] | 5 / 0 | ✓ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.912 vs 0.909 | +0.003 [-0.008, +0.013] | 2 / 3 |  | 0.979 vs 0.981 | -0.002 [-0.004, -0.000] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.899 vs 0.895 | +0.004 [-0.004, +0.012] | 3 / 2 |  | 0.984 vs 0.984 | +0.000 [-0.002, +0.002] | 4 / 1 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.916 vs 0.918 | -0.002 [-0.014, +0.010] | 3 / 2 |  | 0.988 vs 0.988 | -0.000 [-0.002, +0.001] | 3 / 2 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.916 vs 0.903 | +0.013 [-0.000, +0.027] | 2 / 3 |  | 0.989 vs 0.986 | +0.003 [+0.001, +0.005] | 5 / 0 | ✓ |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.931 vs 0.918 | +0.013 [-0.002, +0.027] | 4 / 1 |  | 0.992 vs 0.988 | +0.003 [+0.001, +0.006] | 4 / 1 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.937 vs 0.903 | +0.034 [+0.018, +0.050] | 5 / 0 | ✓ | 0.993 vs 0.986 | +0.007 [+0.004, +0.009] | 5 / 0 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.919 vs 0.912 | +0.007 [-0.005, +0.019] | 4 / 1 |  | 0.991 vs 0.989 | +0.001 [+0.000, +0.002] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.911 vs 0.904 | +0.007 [-0.005, +0.019] | 2 / 3 |  | 0.985 vs 0.988 | -0.003 [-0.005, -0.000] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.911 vs 0.912 | -0.001 [-0.017, +0.015] | 2 / 3 |  | 0.988 vs 0.989 | -0.001 [-0.004, +0.001] | 1 / 4 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.911 vs 0.904 | +0.007 [-0.009, +0.021] | 3 / 2 |  | 0.990 vs 0.988 | +0.002 [-0.000, +0.004] | 3 / 2 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.885 vs 0.913 | -0.028 [-0.040, -0.016] | 1 / 4 | ✗ | 0.986 vs 0.987 | -0.001 [-0.003, +0.000] | 1 / 4 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.905 vs 0.896 | +0.009 [-0.004, +0.022] | 3 / 2 |  | 0.989 vs 0.982 | +0.007 [+0.005, +0.008] | 5 / 0 | ✓ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.918 vs 0.925 | -0.007 [-0.016, +0.002] | 2 / 3 |  | 0.988 vs 0.989 | -0.001 [-0.003, +0.001] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.895 vs 0.909 | -0.014 [-0.024, -0.004] | 3 / 2 |  | 0.984 vs 0.981 | +0.003 [+0.000, +0.006] | 4 / 1 | ✓ |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.909 vs 0.907 | +0.002 [-0.009, +0.012] | 5 / 0 |  | 0.990 vs 0.988 | +0.003 [+0.001, +0.004] | 4 / 1 | ✓ |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.899 vs 0.912 | -0.013 [-0.024, -0.002] | 2 / 3 |  | 0.984 vs 0.979 | +0.006 [+0.003, +0.008] | 4 / 1 | ✓ |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.903 vs 0.918 | -0.015 [-0.027, -0.004] | 1 / 4 | ✗ | 0.986 vs 0.988 | -0.002 [-0.004, -0.000] | 0 / 5 | ✗ |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.916 vs 0.916 | -0.000 [-0.014, +0.014] | 0 / 5 |  | 0.989 vs 0.988 | +0.001 [-0.001, +0.003] | 0 / 5 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.937 vs 0.931 | +0.006 [-0.006, +0.018] | 3 / 2 |  | 0.993 vs 0.992 | +0.001 [-0.000, +0.002] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.904 vs 0.912 | -0.008 [-0.020, +0.005] | 2 / 3 |  | 0.988 vs 0.989 | -0.002 [-0.003, -0.000] | 1 / 4 | ✗ |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.911 vs 0.919 | -0.008 [-0.020, +0.003] | 0 / 5 |  | 0.985 vs 0.991 | -0.005 [-0.008, -0.003] | 0 / 5 | ✗ |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.911 vs 0.911 | +0.000 [-0.013, +0.012] | 3 / 2 |  | 0.990 vs 0.988 | +0.002 [-0.000, +0.004] | 3 / 2 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.909 vs 0.913 | -0.004 [-0.013, +0.004] | 2 / 3 |  | 0.981 vs 0.987 | -0.006 [-0.008, -0.004] | 0 / 5 | ✗ |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.895 vs 0.885 | +0.010 [+0.000, +0.020] | 4 / 1 | ✓ | 0.984 vs 0.986 | -0.001 [-0.003, +0.001] | 4 / 1 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.907 vs 0.896 | +0.011 [+0.000, +0.022] | 5 / 0 | ✓ | 0.988 vs 0.982 | +0.005 [+0.004, +0.007] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.909 vs 0.905 | +0.004 [-0.008, +0.015] | 5 / 0 |  | 0.990 vs 0.989 | +0.001 [-0.000, +0.003] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.912 vs 0.925 | -0.013 [-0.023, -0.003] | 2 / 3 |  | 0.979 vs 0.989 | -0.010 [-0.013, -0.008] | 0 / 5 | ✗ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.899 vs 0.918 | -0.019 [-0.030, -0.009] | 1 / 4 | ✗ | 0.984 vs 0.988 | -0.004 [-0.006, -0.002] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.912 vs 0.918 | -0.006 [-0.020, +0.007] | 2 / 3 |  | 0.989 vs 0.988 | +0.001 [-0.001, +0.002] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.904 vs 0.903 | +0.001 [-0.012, +0.014] | 3 / 2 |  | 0.988 vs 0.986 | +0.001 [-0.000, +0.003] | 4 / 1 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.919 vs 0.916 | +0.003 [-0.009, +0.015] | 3 / 2 |  | 0.991 vs 0.988 | +0.002 [+0.001, +0.004] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.911 vs 0.916 | -0.005 [-0.019, +0.008] | 2 / 3 |  | 0.985 vs 0.989 | -0.004 [-0.007, -0.002] | 2 / 3 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.911 vs 0.931 | -0.020 [-0.035, -0.005] | 1 / 4 | ✗ | 0.988 vs 0.992 | -0.004 [-0.006, -0.001] | 1 / 4 | ✗ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.911 vs 0.937 | -0.026 [-0.040, -0.012] | 1 / 4 | ✗ | 0.990 vs 0.993 | -0.003 [-0.005, -0.001] | 2 / 3 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.885 vs 0.675 | +0.210 [+0.183, +0.237] | single fits | ✓ | 0.985 vs 0.864 | +0.121 [+0.107, +0.135] | single fits | ✓ |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.913 vs 0.918 | -0.005 [-0.019, +0.010] | 0 / 5 |  | 0.987 vs 0.988 | -0.001 [-0.004, +0.002] | 1 / 4 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.885 vs 0.903 | -0.018 [-0.036, -0.001] | 2 / 3 |  | 0.986 vs 0.986 | -0.001 [-0.004, +0.003] | 1 / 4 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.896 vs 0.916 | -0.020 [-0.036, -0.004] | 0 / 5 | ✗ | 0.982 vs 0.988 | -0.006 [-0.009, -0.002] | 0 / 5 | ✗ |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.905 vs 0.916 | -0.011 [-0.029, +0.007] | 3 / 2 |  | 0.989 vs 0.989 | -0.000 [-0.004, +0.003] | 2 / 3 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.925 vs 0.931 | -0.006 [-0.020, +0.010] | 2 / 3 |  | 0.989 vs 0.992 | -0.003 [-0.005, +0.000] | 2 / 3 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.918 vs 0.937 | -0.019 [-0.033, -0.004] | 1 / 4 | ✗ | 0.988 vs 0.993 | -0.005 [-0.008, -0.002] | 2 / 3 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.909 vs 0.912 | -0.003 [-0.019, +0.014] | 2 / 3 |  | 0.981 vs 0.989 | -0.008 [-0.013, -0.004] | 0 / 5 | ✗ |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.895 vs 0.904 | -0.009 [-0.026, +0.009] | 3 / 2 |  | 0.984 vs 0.988 | -0.003 [-0.007, +0.001] | 1 / 4 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.907 vs 0.919 | -0.012 [-0.028, +0.003] | 0 / 5 |  | 0.988 vs 0.991 | -0.003 [-0.006, +0.000] | 1 / 4 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.909 vs 0.911 | -0.002 [-0.018, +0.014] | 5 / 0 |  | 0.990 vs 0.985 | +0.005 [+0.001, +0.010] | 3 / 2 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.912 vs 0.911 | +0.001 [-0.017, +0.019] | 3 / 2 |  | 0.979 vs 0.988 | -0.009 [-0.013, -0.005] | 1 / 4 | ✗ |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.899 vs 0.911 | -0.012 [-0.030, +0.005] | 3 / 2 |  | 0.984 vs 0.990 | -0.005 [-0.009, -0.002] | 1 / 4 | ✗ |

Marked, of 77 comparisons: balanced accuracy 20 ✓ and 8 ✗; AUC 27 ✓ and 13 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

## Disease

### Leafroll overview

BA · AUC

204 bands:

| model | Baco | Chardonnay | Vidal | pooled |
|---|---|---|---|---|
| logistic regression | 0.438 · 0.468 | 0.533 · 0.528 | 0.457 · 0.432 | 0.587 · 0.619 |
| CNN, mean pool | 0.497 · 0.521 | 0.569 · 0.563 | 0.454 · 0.424 | 0.598 · 0.635 |
| CNN, attention pool | 0.476 · 0.529 | 0.553 · 0.545 | 0.461 · 0.435 | 0.595 · 0.624 |
| CNN + ECA, mean pool | 0.590 · 0.553 | 0.554 · 0.581 | 0.400 · 0.414 | 0.606 · 0.636 |
| CNN + ECA, attention pool | 0.572 · 0.559 | 0.580 · 0.558 | 0.457 · 0.417 | 0.607 · 0.633 |
| CNN + CBAM, mean pool | 0.594 · 0.574 | 0.535 · 0.555 | 0.478 · 0.430 | 0.612 · 0.651 |
| CNN + CBAM, attention pool | 0.555 · 0.599 | 0.561 · 0.571 | 0.411 · 0.406 | 0.626 · 0.666 |
| small ResNet, mean pool | 0.550 · 0.561 | 0.564 · 0.568 | 0.492 · 0.469 | 0.584 · 0.632 |
| small ResNet, attention pool | 0.585 · 0.568 | 0.561 · 0.552 | 0.482 · 0.461 | 0.611 · 0.661 |
| small ResNet + ECA, mean pool | 0.559 · 0.550 | 0.573 · 0.562 | 0.453 · 0.428 | 0.604 · 0.654 |
| small ResNet + ECA, attention pool | 0.565 · 0.564 | 0.545 · 0.572 | 0.453 · 0.448 | 0.574 · 0.622 |
| small ResNet + CBAM, mean pool | 0.553 · 0.574 | 0.567 · 0.570 | 0.417 · 0.457 | 0.612 · 0.637 |
| small ResNet + CBAM, attention pool | 0.545 · 0.544 | 0.560 · 0.547 | 0.437 · 0.447 | 0.585 · 0.626 |
| variety-only rule |  |  |  | 0.676 · 0.652 |

RGB:

| model | Baco | Chardonnay | Vidal | pooled |
|---|---|---|---|---|
| logistic regression | 0.427 · 0.410 | 0.491 · 0.470 | 0.422 · 0.411 | 0.573 · 0.622 |
| CNN, mean pool | 0.464 · 0.459 | 0.551 · 0.578 | 0.384 · 0.392 | 0.607 · 0.619 |
| CNN, attention pool | 0.428 · 0.424 | 0.573 · 0.569 | 0.480 · 0.411 | 0.615 · 0.614 |
| CNN + ECA, mean pool | 0.417 · 0.428 | 0.548 · 0.578 | 0.491 · 0.414 | 0.608 · 0.624 |
| CNN + ECA, attention pool | 0.517 · 0.512 | 0.570 · 0.587 | 0.481 · 0.435 | 0.615 · 0.614 |
| CNN + CBAM, mean pool | 0.403 · 0.455 | 0.551 · 0.537 | 0.432 · 0.389 | 0.600 · 0.615 |
| CNN + CBAM, attention pool | 0.481 · 0.476 | 0.540 · 0.530 | 0.503 · 0.478 | 0.591 · 0.605 |
| small ResNet, mean pool | 0.559 · 0.546 | 0.566 · 0.555 | 0.450 · 0.405 | 0.596 · 0.620 |
| small ResNet, attention pool | 0.562 · 0.573 | 0.566 · 0.581 | 0.408 · 0.385 | 0.630 · 0.633 |
| small ResNet + ECA, mean pool | 0.519 · 0.539 | 0.570 · 0.611 | 0.435 · 0.394 | 0.608 · 0.612 |
| small ResNet + ECA, attention pool | 0.542 · 0.515 | 0.566 · 0.605 | 0.419 · 0.416 | 0.605 · 0.610 |
| small ResNet + CBAM, mean pool | 0.479 · 0.471 | 0.565 · 0.579 | 0.458 · 0.458 | 0.591 · 0.602 |
| small ResNet + CBAM, attention pool | 0.455 · 0.499 | 0.556 · 0.567 | 0.514 · 0.476 | 0.611 · 0.612 |
| variety-only rule |  |  |  | 0.676 · 0.652 |

### Red blotch overview

BA · AUC

204 bands:

| model | Baco | Chardonnay | Vidal | pooled, all 998 leaves | pooled, trained without Cab Franc | pooled, all 998 leaves, scored without Cab Franc |
|---|---|---|---|---|---|---|
| logistic regression | 0.548 · 0.526 | 0.597 · 0.566 | 0.538 · 0.566 | 0.663 · 0.724 | 0.580 · 0.638 | 0.590 · 0.634 |
| CNN, mean pool | 0.500 · 0.497 | 0.523 · 0.540 | 0.518 · 0.542 | 0.693 · 0.748 | 0.604 · 0.642 | 0.607 · 0.649 |
| CNN, attention pool | 0.485 · 0.493 | 0.512 · 0.536 | 0.493 · 0.538 | 0.677 · 0.748 | 0.608 · 0.649 | 0.586 · 0.652 |
| CNN + ECA, mean pool | 0.483 · 0.519 | 0.546 · 0.586 | 0.486 · 0.559 | 0.685 · 0.752 | 0.596 · 0.622 | 0.596 · 0.647 |
| CNN + ECA, attention pool | 0.521 · 0.524 | 0.572 · 0.539 | 0.510 · 0.535 | 0.683 · 0.741 | 0.625 · 0.647 | 0.598 · 0.639 |
| CNN + CBAM, mean pool | 0.471 · 0.471 | 0.560 · 0.577 | 0.549 · 0.574 | 0.702 · 0.763 | 0.607 · 0.635 | 0.616 · 0.664 |
| CNN + CBAM, attention pool | 0.518 · 0.480 | 0.591 · 0.584 | 0.480 · 0.519 | 0.699 · 0.763 | 0.590 · 0.633 | 0.601 · 0.657 |
| small ResNet, mean pool | 0.508 · 0.483 | 0.589 · 0.571 | 0.546 · 0.577 | 0.691 · 0.755 | 0.604 · 0.651 | 0.601 · 0.660 |
| small ResNet, attention pool | 0.496 · 0.485 | 0.542 · 0.543 | 0.495 · 0.529 | 0.686 · 0.752 | 0.587 · 0.641 | 0.591 · 0.651 |
| small ResNet + ECA, mean pool | 0.509 · 0.522 | 0.590 · 0.559 | 0.561 · 0.587 | 0.691 · 0.755 | 0.616 · 0.652 | 0.597 · 0.653 |
| small ResNet + ECA, attention pool | 0.489 · 0.498 | 0.595 · 0.564 | 0.500 · 0.524 | 0.668 · 0.747 | 0.615 · 0.652 | 0.581 · 0.645 |
| small ResNet + CBAM, mean pool | 0.484 · 0.495 | 0.572 · 0.559 | 0.528 · 0.543 | 0.690 · 0.754 | 0.609 · 0.648 | 0.592 · 0.649 |
| small ResNet + CBAM, attention pool | 0.504 · 0.492 | 0.554 · 0.541 | 0.510 · 0.489 | 0.689 · 0.760 | 0.617 · 0.651 | 0.612 · 0.663 |
| variety-only rule |  |  |  | 0.706 · 0.764 | 0.619 · 0.650 | 0.609 · 0.645 |

RGB:

| model | Baco | Chardonnay | Vidal | pooled, all 998 leaves | pooled, trained without Cab Franc | pooled, all 998 leaves, scored without Cab Franc |
|---|---|---|---|---|---|---|
| logistic regression | 0.559 · 0.522 | 0.634 · 0.656 | 0.528 · 0.607 | 0.641 · 0.683 | 0.610 · 0.651 | 0.585 · 0.615 |
| CNN, mean pool | 0.526 · 0.529 | 0.610 · 0.634 | 0.515 · 0.512 | 0.671 · 0.742 | pending | 0.583 · 0.643 |
| CNN, attention pool | 0.536 · 0.561 | 0.587 · 0.612 | 0.526 · 0.511 | 0.669 · 0.747 | pending | 0.593 · 0.655 |
| CNN + ECA, mean pool | 0.512 · 0.537 | 0.600 · 0.620 | 0.505 · 0.532 | 0.672 · 0.752 | pending | 0.590 · 0.663 |
| CNN + ECA, attention pool | 0.513 · 0.531 | 0.603 · 0.633 | 0.504 · 0.544 | 0.674 · 0.748 | pending | 0.592 · 0.653 |
| CNN + CBAM, mean pool | 0.521 · 0.513 | 0.611 · 0.599 | 0.573 · 0.565 | 0.676 · 0.753 | pending | 0.588 · 0.652 |
| CNN + CBAM, attention pool | 0.496 · 0.507 | 0.597 · 0.614 | 0.533 · 0.561 | 0.676 · 0.755 | pending | 0.573 · 0.654 |
| small ResNet, mean pool | 0.550 · 0.569 | 0.611 · 0.597 | 0.500 · 0.524 | 0.671 · 0.738 | pending | 0.591 · 0.644 |
| small ResNet, attention pool | 0.537 · 0.559 | 0.626 · 0.609 | 0.494 · 0.529 | 0.671 · 0.744 | pending | 0.593 · 0.651 |
| small ResNet + ECA, mean pool | 0.529 · 0.566 | 0.628 · 0.617 | 0.521 · 0.508 | 0.678 · 0.745 | pending | 0.594 · 0.653 |
| small ResNet + ECA, attention pool | 0.526 · 0.542 | 0.596 · 0.606 | 0.504 · 0.504 | 0.676 · 0.747 | pending | 0.593 · 0.654 |
| small ResNet + CBAM, mean pool | 0.518 · 0.535 | 0.609 · 0.621 | 0.539 · 0.537 | 0.667 · 0.747 | pending | 0.594 · 0.655 |
| small ResNet + CBAM, attention pool | 0.506 · 0.538 | 0.594 · 0.592 | 0.513 · 0.505 | 0.681 · 0.755 | pending | 0.596 · 0.664 |
| variety-only rule |  |  |  | 0.706 · 0.764 | 0.619 · 0.650 | 0.609 · 0.645 |

### Leafroll, Baco

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.438 [0.385, 0.493] | 0.468 [0.402, 0.538] | 0.424 [0.383, 0.491] | 0.427 [0.380, 0.474] | 0.410 [0.373, 0.451] | 0.406 [0.383, 0.452] |
| CNN, mean pool | 0.497 [0.468, 0.528] | 0.521 [0.500, 0.544] | 0.466 [0.443, 0.509] | 0.464 [0.417, 0.511] | 0.459 [0.413, 0.508] | 0.430 [0.402, 0.481] |
| CNN, attention pool | 0.476 [0.446, 0.505] | 0.529 [0.508, 0.552] | 0.501 [0.462, 0.556] | 0.428 [0.388, 0.466] | 0.424 [0.387, 0.462] | 0.378 [0.359, 0.417] |
| CNN + ECA, mean pool | 0.590 [0.573, 0.607] | 0.553 [0.533, 0.573] | 0.452 [0.435, 0.492] | 0.417 [0.383, 0.453] | 0.428 [0.381, 0.479] | 0.420 [0.377, 0.479] |
| CNN + ECA, attention pool | 0.572 [0.546, 0.600] | 0.559 [0.539, 0.579] | 0.475 [0.450, 0.521] | 0.517 [0.466, 0.568] | 0.512 [0.460, 0.566] | 0.471 [0.424, 0.537] |
| CNN + CBAM, mean pool | 0.594 [0.570, 0.619] | 0.574 [0.552, 0.597] | 0.489 [0.459, 0.540] | 0.403 [0.366, 0.442] | 0.455 [0.411, 0.497] | 0.404 [0.376, 0.455] |
| CNN + CBAM, attention pool | 0.555 [0.516, 0.596] | 0.599 [0.567, 0.632] | 0.525 [0.488, 0.574] | 0.481 [0.439, 0.524] | 0.476 [0.430, 0.521] | 0.405 [0.381, 0.444] |
| small ResNet, mean pool | 0.550 [0.526, 0.575] | 0.561 [0.543, 0.580] | 0.478 [0.459, 0.521] | 0.559 [0.543, 0.575] | 0.546 [0.522, 0.570] | 0.468 [0.448, 0.512] |
| small ResNet, attention pool | 0.585 [0.552, 0.615] | 0.568 [0.548, 0.589] | 0.476 [0.454, 0.516] | 0.562 [0.534, 0.591] | 0.573 [0.549, 0.597] | 0.491 [0.475, 0.527] |
| small ResNet + ECA, mean pool | 0.559 [0.517, 0.601] | 0.550 [0.520, 0.581] | 0.493 [0.463, 0.536] | 0.519 [0.474, 0.563] | 0.539 [0.501, 0.579] | 0.453 [0.420, 0.512] |
| small ResNet + ECA, attention pool | 0.565 [0.543, 0.586] | 0.564 [0.547, 0.580] | 0.486 [0.462, 0.530] | 0.542 [0.503, 0.577] | 0.515 [0.479, 0.552] | 0.477 [0.439, 0.531] |
| small ResNet + CBAM, mean pool | 0.553 [0.546, 0.556] | 0.574 [0.556, 0.594] | 0.504 [0.474, 0.558] | 0.479 [0.438, 0.521] | 0.471 [0.433, 0.509] | 0.418 [0.392, 0.464] |
| small ResNet + CBAM, attention pool | 0.545 [0.505, 0.584] | 0.544 [0.516, 0.573] | 0.486 [0.454, 0.543] | 0.455 [0.414, 0.495] | 0.499 [0.453, 0.546] | 0.443 [0.406, 0.501] |

AUPRC chance: 0.431 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.497 vs 0.438 | +0.060 [-0.002, +0.119] | 5 / 0 |  | 0.521 vs 0.468 | +0.054 [-0.011, +0.116] | 4 / 1 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.476 vs 0.438 | +0.038 [-0.020, +0.093] | 5 / 0 |  | 0.529 vs 0.468 | +0.061 [-0.002, +0.123] | 5 / 0 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.590 vs 0.438 | +0.153 [+0.096, +0.209] | 5 / 0 | ✓ | 0.553 vs 0.468 | +0.085 [+0.016, +0.149] | 5 / 0 | ✓ |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.572 vs 0.438 | +0.135 [+0.069, +0.200] | 5 / 0 | ✓ | 0.559 vs 0.468 | +0.091 [+0.023, +0.155] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.594 vs 0.438 | +0.157 [+0.087, +0.226] | 5 / 0 | ✓ | 0.574 vs 0.468 | +0.106 [+0.039, +0.170] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.555 vs 0.438 | +0.117 [+0.044, +0.188] | 5 / 0 | ✓ | 0.599 vs 0.468 | +0.131 [+0.061, +0.200] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.550 vs 0.438 | +0.113 [+0.049, +0.174] | 5 / 0 | ✓ | 0.561 vs 0.468 | +0.093 [+0.028, +0.154] | 4 / 1 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.585 vs 0.438 | +0.148 [+0.086, +0.208] | 5 / 0 | ✓ | 0.568 vs 0.468 | +0.100 [+0.038, +0.159] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.559 vs 0.438 | +0.122 [+0.049, +0.193] | 5 / 0 | ✓ | 0.550 vs 0.468 | +0.082 [+0.011, +0.149] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.565 vs 0.438 | +0.127 [+0.068, +0.182] | 4 / 1 | ✓ | 0.564 vs 0.468 | +0.096 [+0.031, +0.156] | 4 / 1 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.553 vs 0.438 | +0.115 [+0.060, +0.168] | 5 / 0 | ✓ | 0.574 vs 0.468 | +0.106 [+0.045, +0.165] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.545 vs 0.438 | +0.107 [+0.044, +0.173] | 5 / 0 | ✓ | 0.544 vs 0.468 | +0.076 [+0.011, +0.138] | 5 / 0 | ✓ |
| 1 | CNN, mean pool − logistic regression | RGB | 0.464 vs 0.427 | +0.037 [-0.027, +0.097] | 5 / 0 |  | 0.459 vs 0.410 | +0.048 [+0.004, +0.092] | 4 / 1 | ✓ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.428 vs 0.427 | +0.001 [-0.059, +0.055] | 5 / 0 |  | 0.424 vs 0.410 | +0.014 [-0.030, +0.057] | 4 / 1 |  |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.417 vs 0.427 | -0.010 [-0.070, +0.049] | 4 / 1 |  | 0.428 vs 0.410 | +0.018 [-0.042, +0.075] | 3 / 2 |  |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.517 vs 0.427 | +0.089 [+0.014, +0.158] | 3 / 2 |  | 0.512 vs 0.410 | +0.102 [+0.037, +0.165] | 3 / 2 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.403 vs 0.427 | -0.024 [-0.086, +0.036] | 3 / 2 |  | 0.455 vs 0.410 | +0.045 [-0.015, +0.102] | 4 / 1 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.481 vs 0.427 | +0.054 [-0.005, +0.110] | 4 / 1 |  | 0.476 vs 0.410 | +0.065 [+0.015, +0.113] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.559 vs 0.427 | +0.131 [+0.082, +0.183] | 5 / 0 | ✓ | 0.546 vs 0.410 | +0.135 [+0.093, +0.175] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.562 vs 0.427 | +0.135 [+0.082, +0.185] | 5 / 0 | ✓ | 0.573 vs 0.410 | +0.163 [+0.126, +0.198] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.519 vs 0.427 | +0.092 [+0.034, +0.148] | 5 / 0 | ✓ | 0.539 vs 0.410 | +0.129 [+0.085, +0.173] | 4 / 1 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.542 vs 0.427 | +0.114 [+0.054, +0.173] | 5 / 0 | ✓ | 0.515 vs 0.410 | +0.104 [+0.058, +0.148] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.479 vs 0.427 | +0.052 [-0.004, +0.108] | 5 / 0 |  | 0.471 vs 0.410 | +0.061 [+0.014, +0.108] | 4 / 1 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.455 vs 0.427 | +0.028 [-0.028, +0.079] | 4 / 1 |  | 0.499 vs 0.410 | +0.088 [+0.036, +0.140] | 4 / 1 | ✓ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.590 vs 0.497 | +0.093 [+0.060, +0.126] | 3 / 2 |  | 0.553 vs 0.521 | +0.031 [+0.008, +0.054] | 4 / 1 | ✓ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.572 vs 0.476 | +0.097 [+0.064, +0.133] | 4 / 1 | ✓ | 0.559 vs 0.529 | +0.030 [+0.009, +0.050] | 4 / 1 | ✓ |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.594 vs 0.497 | +0.097 [+0.059, +0.133] | 4 / 1 | ✓ | 0.574 vs 0.521 | +0.052 [+0.026, +0.079] | 4 / 1 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.555 vs 0.476 | +0.079 [+0.030, +0.130] | 3 / 2 |  | 0.599 vs 0.529 | +0.070 [+0.039, +0.101] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.559 vs 0.550 | +0.009 [-0.035, +0.051] | 3 / 2 |  | 0.550 vs 0.561 | -0.011 [-0.037, +0.015] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.565 vs 0.585 | -0.021 [-0.052, +0.012] | 2 / 3 |  | 0.564 vs 0.568 | -0.004 [-0.023, +0.015] | 2 / 3 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.553 vs 0.550 | +0.002 [-0.021, +0.026] | 3 / 2 |  | 0.574 vs 0.561 | +0.013 [-0.004, +0.031] | 5 / 0 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.545 vs 0.585 | -0.040 [-0.086, +0.003] | 3 / 2 |  | 0.544 vs 0.568 | -0.024 [-0.049, +0.002] | 2 / 3 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.417 vs 0.464 | -0.047 [-0.093, -0.000] | 2 / 3 |  | 0.428 vs 0.459 | -0.030 [-0.080, +0.016] | 3 / 2 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.517 vs 0.428 | +0.089 [+0.036, +0.144] | 3 / 2 |  | 0.512 vs 0.424 | +0.088 [+0.035, +0.142] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.403 vs 0.464 | -0.061 [-0.117, -0.006] | 1 / 4 | ✗ | 0.455 vs 0.459 | -0.004 [-0.062, +0.055] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.481 vs 0.428 | +0.053 [+0.002, +0.107] | 3 / 2 |  | 0.476 vs 0.424 | +0.051 [+0.007, +0.096] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.519 vs 0.559 | -0.040 [-0.084, +0.006] | 4 / 1 |  | 0.539 vs 0.546 | -0.007 [-0.043, +0.028] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.542 vs 0.562 | -0.020 [-0.065, +0.025] | 2 / 3 |  | 0.515 vs 0.573 | -0.058 [-0.097, -0.020] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.479 vs 0.559 | -0.080 [-0.123, -0.036] | 1 / 4 | ✗ | 0.471 vs 0.546 | -0.074 [-0.114, -0.035] | 0 / 5 | ✗ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.455 vs 0.562 | -0.107 [-0.156, -0.056] | 1 / 4 | ✗ | 0.499 vs 0.573 | -0.075 [-0.120, -0.028] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.476 vs 0.497 | -0.022 [-0.063, +0.022] | 4 / 1 |  | 0.529 vs 0.521 | +0.008 [-0.015, +0.030] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.572 vs 0.590 | -0.018 [-0.049, +0.015] | 2 / 3 |  | 0.559 vs 0.553 | +0.006 [-0.014, +0.027] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.555 vs 0.594 | -0.039 [-0.077, -0.000] | 1 / 4 | ✗ | 0.599 vs 0.574 | +0.025 [-0.001, +0.052] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.585 vs 0.550 | +0.035 [-0.003, +0.071] | 4 / 1 |  | 0.568 vs 0.561 | +0.007 [-0.014, +0.028] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.565 vs 0.559 | +0.005 [-0.039, +0.049] | 3 / 2 |  | 0.564 vs 0.550 | +0.014 [-0.018, +0.044] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.545 vs 0.553 | -0.008 [-0.048, +0.030] | 3 / 2 |  | 0.544 vs 0.574 | -0.031 [-0.057, -0.002] | 1 / 4 | ✗ |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.428 vs 0.464 | -0.037 [-0.085, +0.012] | 3 / 2 |  | 0.424 vs 0.459 | -0.035 [-0.078, +0.008] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.517 vs 0.417 | +0.100 [+0.041, +0.158] | 2 / 3 |  | 0.512 vs 0.428 | +0.084 [+0.027, +0.144] | 3 / 2 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.481 vs 0.403 | +0.078 [+0.025, +0.131] | 2 / 3 |  | 0.476 vs 0.455 | +0.020 [-0.034, +0.074] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.562 vs 0.559 | +0.003 [-0.024, +0.030] | 4 / 1 |  | 0.573 vs 0.546 | +0.028 [-0.002, +0.056] | 4 / 1 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.542 vs 0.519 | +0.023 [-0.030, +0.074] | 2 / 3 |  | 0.515 vs 0.539 | -0.024 [-0.065, +0.016] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.455 vs 0.479 | -0.024 [-0.067, +0.021] | 2 / 3 |  | 0.499 vs 0.471 | +0.027 [-0.008, +0.061] | 3 / 2 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.550 vs 0.497 | +0.053 [+0.015, +0.089] | 4 / 1 | ✓ | 0.561 vs 0.521 | +0.039 [+0.019, +0.061] | 4 / 1 | ✓ |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.585 vs 0.476 | +0.110 [+0.068, +0.151] | 3 / 2 |  | 0.568 vs 0.529 | +0.038 [+0.018, +0.058] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.559 vs 0.590 | -0.031 [-0.075, +0.010] | 2 / 3 |  | 0.550 vs 0.553 | -0.003 [-0.034, +0.029] | 1 / 4 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.565 vs 0.572 | -0.008 [-0.042, +0.023] | 3 / 2 |  | 0.564 vs 0.559 | +0.005 [-0.019, +0.030] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.553 vs 0.594 | -0.041 [-0.066, -0.016] | 1 / 4 | ✗ | 0.574 vs 0.574 | +0.001 [-0.024, +0.024] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.545 vs 0.555 | -0.010 [-0.058, +0.034] | 3 / 2 |  | 0.544 vs 0.599 | -0.055 [-0.086, -0.024] | 1 / 4 | ✗ |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.559 vs 0.464 | +0.094 [+0.046, +0.141] | 3 / 2 |  | 0.546 vs 0.459 | +0.087 [+0.044, +0.128] | 4 / 1 | ✓ |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.562 vs 0.428 | +0.134 [+0.087, +0.182] | 4 / 1 | ✓ | 0.573 vs 0.424 | +0.149 [+0.111, +0.187] | 5 / 0 | ✓ |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.519 vs 0.417 | +0.102 [+0.055, +0.145] | 5 / 0 | ✓ | 0.539 vs 0.428 | +0.111 [+0.066, +0.156] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.542 vs 0.517 | +0.025 [-0.034, +0.078] | 3 / 2 |  | 0.515 vs 0.512 | +0.002 [-0.052, +0.054] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.479 vs 0.403 | +0.076 [+0.022, +0.131] | 3 / 2 |  | 0.471 vs 0.455 | +0.016 [-0.034, +0.066] | 2 / 3 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.455 vs 0.481 | -0.026 [-0.072, +0.020] | 3 / 2 |  | 0.499 vs 0.476 | +0.023 [-0.020, +0.065] | 4 / 1 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.438 vs 0.427 | +0.010 [-0.045, +0.064] | single fits |  | 0.468 vs 0.410 | +0.057 [-0.002, +0.121] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.497 vs 0.464 | +0.033 [-0.022, +0.086] | 4 / 1 |  | 0.521 vs 0.459 | +0.063 [+0.012, +0.112] | 4 / 1 | ✓ |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.476 vs 0.428 | +0.048 [+0.005, +0.095] | 5 / 0 | ✓ | 0.529 vs 0.424 | +0.105 [+0.067, +0.144] | 5 / 0 | ✓ |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.590 vs 0.417 | +0.173 [+0.131, +0.212] | 5 / 0 | ✓ | 0.553 vs 0.428 | +0.124 [+0.073, +0.172] | 5 / 0 | ✓ |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.572 vs 0.517 | +0.056 [+0.003, +0.107] | 4 / 1 | ✓ | 0.559 vs 0.512 | +0.047 [+0.003, +0.091] | 3 / 2 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.594 vs 0.403 | +0.191 [+0.140, +0.239] | 4 / 1 | ✓ | 0.574 vs 0.455 | +0.118 [+0.071, +0.170] | 4 / 1 | ✓ |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.555 vs 0.481 | +0.074 [+0.020, +0.132] | 5 / 0 | ✓ | 0.599 vs 0.476 | +0.124 [+0.070, +0.178] | 4 / 1 | ✓ |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.550 vs 0.559 | -0.008 [-0.033, +0.019] | 3 / 2 |  | 0.561 vs 0.546 | +0.015 [-0.014, +0.044] | 2 / 3 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.585 vs 0.562 | +0.023 [-0.022, +0.069] | 2 / 3 |  | 0.568 vs 0.573 | -0.006 [-0.037, +0.024] | 2 / 3 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.559 vs 0.519 | +0.040 [-0.026, +0.108] | 3 / 2 |  | 0.550 vs 0.539 | +0.010 [-0.041, +0.063] | 4 / 1 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.565 vs 0.542 | +0.023 [-0.019, +0.064] | 2 / 3 |  | 0.564 vs 0.515 | +0.049 [+0.009, +0.088] | 3 / 2 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.553 vs 0.479 | +0.074 [+0.030, +0.116] | 4 / 1 | ✓ | 0.574 vs 0.471 | +0.103 [+0.065, +0.142] | 5 / 0 | ✓ |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.545 vs 0.455 | +0.090 [+0.038, +0.139] | 4 / 1 | ✓ | 0.544 vs 0.499 | +0.045 [-0.006, +0.094] | 3 / 2 |  |

Marked, of 77 comparisons: balanced accuracy 26 ✓ and 5 ✗; AUC 34 ✓ and 4 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Leafroll, Chardonnay

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.533 [0.473, 0.593] | 0.528 [0.458, 0.599] | 0.482 [0.443, 0.546] | 0.491 [0.431, 0.551] | 0.470 [0.400, 0.541] | 0.498 [0.445, 0.562] |
| CNN, mean pool | 0.569 [0.537, 0.601] | 0.563 [0.532, 0.594] | 0.574 [0.535, 0.620] | 0.551 [0.510, 0.594] | 0.578 [0.530, 0.627] | 0.563 [0.517, 0.624] |
| CNN, attention pool | 0.553 [0.521, 0.585] | 0.545 [0.521, 0.570] | 0.582 [0.546, 0.626] | 0.573 [0.528, 0.617] | 0.569 [0.524, 0.612] | 0.540 [0.499, 0.603] |
| CNN + ECA, mean pool | 0.554 [0.526, 0.582] | 0.581 [0.551, 0.609] | 0.571 [0.539, 0.611] | 0.548 [0.507, 0.588] | 0.578 [0.533, 0.624] | 0.533 [0.499, 0.589] |
| CNN + ECA, attention pool | 0.580 [0.548, 0.609] | 0.558 [0.527, 0.587] | 0.575 [0.541, 0.615] | 0.570 [0.525, 0.613] | 0.587 [0.536, 0.635] | 0.537 [0.497, 0.595] |
| CNN + CBAM, mean pool | 0.535 [0.499, 0.568] | 0.555 [0.522, 0.585] | 0.566 [0.528, 0.612] | 0.551 [0.499, 0.598] | 0.537 [0.487, 0.586] | 0.510 [0.472, 0.568] |
| CNN + CBAM, attention pool | 0.561 [0.533, 0.593] | 0.571 [0.539, 0.601] | 0.561 [0.527, 0.608] | 0.540 [0.492, 0.589] | 0.530 [0.474, 0.587] | 0.504 [0.467, 0.562] |
| small ResNet, mean pool | 0.564 [0.536, 0.592] | 0.568 [0.538, 0.597] | 0.605 [0.571, 0.646] | 0.566 [0.527, 0.602] | 0.555 [0.519, 0.590] | 0.557 [0.516, 0.624] |
| small ResNet, attention pool | 0.561 [0.533, 0.589] | 0.552 [0.531, 0.573] | 0.587 [0.556, 0.625] | 0.566 [0.526, 0.602] | 0.581 [0.545, 0.615] | 0.567 [0.523, 0.620] |
| small ResNet + ECA, mean pool | 0.573 [0.542, 0.601] | 0.562 [0.538, 0.588] | 0.578 [0.546, 0.617] | 0.570 [0.530, 0.606] | 0.611 [0.568, 0.655] | 0.586 [0.539, 0.648] |
| small ResNet + ECA, attention pool | 0.545 [0.516, 0.576] | 0.572 [0.541, 0.601] | 0.588 [0.550, 0.630] | 0.566 [0.533, 0.602] | 0.605 [0.567, 0.642] | 0.567 [0.529, 0.625] |
| small ResNet + CBAM, mean pool | 0.567 [0.538, 0.595] | 0.570 [0.541, 0.600] | 0.600 [0.567, 0.639] | 0.565 [0.518, 0.613] | 0.579 [0.530, 0.629] | 0.587 [0.535, 0.650] |
| small ResNet + CBAM, attention pool | 0.560 [0.528, 0.591] | 0.547 [0.521, 0.572] | 0.565 [0.535, 0.603] | 0.556 [0.524, 0.592] | 0.567 [0.523, 0.613] | 0.552 [0.512, 0.616] |

AUPRC chance: 0.488 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.569 vs 0.533 | +0.036 [-0.028, +0.100] | 4 / 1 |  | 0.563 vs 0.528 | +0.035 [-0.029, +0.099] | 3 / 2 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.553 vs 0.533 | +0.020 [-0.051, +0.088] | 2 / 3 |  | 0.545 vs 0.528 | +0.017 [-0.053, +0.088] | 4 / 1 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.554 vs 0.533 | +0.021 [-0.043, +0.081] | 3 / 2 |  | 0.581 vs 0.528 | +0.053 [-0.009, +0.116] | 5 / 0 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.580 vs 0.533 | +0.047 [-0.012, +0.103] | 5 / 0 |  | 0.558 vs 0.528 | +0.030 [-0.034, +0.093] | 4 / 1 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.535 vs 0.533 | +0.002 [-0.064, +0.070] | 4 / 1 |  | 0.555 vs 0.528 | +0.027 [-0.039, +0.090] | 3 / 2 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.561 vs 0.533 | +0.028 [-0.036, +0.092] | 5 / 0 |  | 0.571 vs 0.528 | +0.043 [-0.024, +0.109] | 5 / 0 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.564 vs 0.533 | +0.031 [-0.033, +0.092] | 4 / 1 |  | 0.568 vs 0.528 | +0.040 [-0.025, +0.104] | 5 / 0 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.561 vs 0.533 | +0.028 [-0.036, +0.092] | 4 / 1 |  | 0.552 vs 0.528 | +0.024 [-0.047, +0.094] | 5 / 0 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.573 vs 0.533 | +0.040 [-0.021, +0.100] | 3 / 2 |  | 0.562 vs 0.528 | +0.034 [-0.032, +0.102] | 4 / 1 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.545 vs 0.533 | +0.012 [-0.054, +0.080] | 3 / 2 |  | 0.572 vs 0.528 | +0.043 [-0.024, +0.112] | 4 / 1 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.567 vs 0.533 | +0.034 [-0.030, +0.094] | 5 / 0 |  | 0.570 vs 0.528 | +0.042 [-0.025, +0.108] | 4 / 1 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.560 vs 0.533 | +0.027 [-0.033, +0.086] | 5 / 0 |  | 0.547 vs 0.528 | +0.019 [-0.048, +0.085] | 4 / 1 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.551 vs 0.491 | +0.060 [-0.011, +0.134] | 5 / 0 |  | 0.578 vs 0.470 | +0.108 [+0.029, +0.185] | 5 / 0 | ✓ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.573 vs 0.491 | +0.082 [+0.009, +0.156] | 5 / 0 | ✓ | 0.569 vs 0.470 | +0.098 [+0.018, +0.176] | 5 / 0 | ✓ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.548 vs 0.491 | +0.057 [-0.010, +0.122] | 5 / 0 |  | 0.578 vs 0.470 | +0.107 [+0.029, +0.185] | 5 / 0 | ✓ |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.570 vs 0.491 | +0.079 [+0.014, +0.144] | 5 / 0 | ✓ | 0.587 vs 0.470 | +0.117 [+0.040, +0.196] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.551 vs 0.491 | +0.060 [-0.004, +0.128] | 5 / 0 |  | 0.537 vs 0.470 | +0.067 [-0.005, +0.137] | 5 / 0 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.540 vs 0.491 | +0.050 [-0.015, +0.121] | 4 / 1 |  | 0.530 vs 0.470 | +0.060 [-0.023, +0.139] | 4 / 1 |  |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.566 vs 0.491 | +0.075 [-0.000, +0.151] | 5 / 0 |  | 0.555 vs 0.470 | +0.084 [+0.004, +0.161] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.566 vs 0.491 | +0.075 [+0.007, +0.140] | 5 / 0 | ✓ | 0.581 vs 0.470 | +0.110 [+0.036, +0.184] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.570 vs 0.491 | +0.079 [+0.004, +0.154] | 5 / 0 | ✓ | 0.611 vs 0.470 | +0.141 [+0.054, +0.223] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.566 vs 0.491 | +0.076 [+0.007, +0.147] | 5 / 0 | ✓ | 0.605 vs 0.470 | +0.134 [+0.056, +0.211] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.565 vs 0.491 | +0.075 [+0.003, +0.145] | 5 / 0 | ✓ | 0.579 vs 0.470 | +0.109 [+0.026, +0.190] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.556 vs 0.491 | +0.066 [+0.001, +0.133] | 5 / 0 | ✓ | 0.567 vs 0.470 | +0.097 [+0.016, +0.176] | 5 / 0 | ✓ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.554 vs 0.569 | -0.015 [-0.050, +0.021] | 2 / 3 |  | 0.581 vs 0.563 | +0.018 [-0.009, +0.043] | 4 / 1 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.580 vs 0.553 | +0.027 [-0.021, +0.075] | 4 / 1 |  | 0.558 vs 0.545 | +0.013 [-0.012, +0.037] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.535 vs 0.569 | -0.034 [-0.078, +0.010] | 3 / 2 |  | 0.555 vs 0.563 | -0.008 [-0.037, +0.022] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.561 vs 0.553 | +0.008 [-0.028, +0.048] | 3 / 2 |  | 0.571 vs 0.545 | +0.026 [-0.004, +0.055] | 4 / 1 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.573 vs 0.564 | +0.009 [-0.020, +0.037] | 2 / 3 |  | 0.562 vs 0.568 | -0.005 [-0.026, +0.017] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.545 vs 0.561 | -0.016 [-0.047, +0.012] | 1 / 4 |  | 0.572 vs 0.552 | +0.019 [-0.005, +0.043] | 4 / 1 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.567 vs 0.564 | +0.002 [-0.030, +0.034] | 2 / 3 |  | 0.570 vs 0.568 | +0.003 [-0.020, +0.025] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.560 vs 0.561 | -0.001 [-0.042, +0.038] | 3 / 2 |  | 0.547 vs 0.552 | -0.005 [-0.028, +0.017] | 4 / 1 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.548 vs 0.551 | -0.003 [-0.047, +0.038] | 2 / 3 |  | 0.578 vs 0.578 | -0.001 [-0.027, +0.026] | 2 / 3 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.570 vs 0.573 | -0.003 [-0.051, +0.041] | 1 / 4 |  | 0.587 vs 0.569 | +0.019 [-0.021, +0.058] | 4 / 1 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.551 vs 0.551 | +0.000 [-0.043, +0.044] | 1 / 4 |  | 0.537 vs 0.578 | -0.041 [-0.074, -0.009] | 1 / 4 | ✗ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.540 vs 0.573 | -0.032 [-0.073, +0.007] | 0 / 5 |  | 0.530 vs 0.569 | -0.039 [-0.082, +0.003] | 1 / 4 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.570 vs 0.566 | +0.004 [-0.020, +0.028] | 2 / 3 |  | 0.611 vs 0.555 | +0.057 [+0.027, +0.085] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.566 vs 0.566 | +0.000 [-0.040, +0.040] | 4 / 1 |  | 0.605 vs 0.581 | +0.024 [-0.013, +0.059] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.565 vs 0.566 | -0.001 [-0.040, +0.039] | 2 / 3 |  | 0.579 vs 0.555 | +0.024 [-0.014, +0.065] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.556 vs 0.566 | -0.010 [-0.046, +0.026] | 3 / 2 |  | 0.567 vs 0.581 | -0.013 [-0.045, +0.017] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.553 vs 0.569 | -0.016 [-0.056, +0.025] | 1 / 4 |  | 0.545 vs 0.563 | -0.018 [-0.040, +0.005] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.580 vs 0.554 | +0.026 [-0.002, +0.058] | 4 / 1 |  | 0.558 vs 0.581 | -0.023 [-0.045, -0.000] | 1 / 4 | ✗ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.561 vs 0.535 | +0.026 [-0.014, +0.066] | 2 / 3 |  | 0.571 vs 0.555 | +0.016 [-0.007, +0.038] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.561 vs 0.564 | -0.003 [-0.027, +0.020] | 3 / 2 |  | 0.552 vs 0.568 | -0.015 [-0.035, +0.005] | 0 / 5 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.545 vs 0.573 | -0.028 [-0.064, +0.008] | 3 / 2 |  | 0.572 vs 0.562 | +0.009 [-0.013, +0.030] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.560 vs 0.567 | -0.007 [-0.031, +0.017] | 0 / 5 |  | 0.547 vs 0.570 | -0.023 [-0.043, -0.004] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.573 vs 0.551 | +0.022 [-0.013, +0.058] | 4 / 1 |  | 0.569 vs 0.578 | -0.010 [-0.031, +0.014] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.570 vs 0.548 | +0.022 [-0.022, +0.070] | 3 / 2 |  | 0.587 vs 0.578 | +0.010 [-0.020, +0.040] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.540 vs 0.551 | -0.010 [-0.050, +0.033] | 2 / 3 |  | 0.530 vs 0.537 | -0.007 [-0.040, +0.025] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.566 vs 0.566 | -0.000 [-0.039, +0.039] | 2 / 3 |  | 0.581 vs 0.555 | +0.026 [-0.005, +0.057] | 3 / 2 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.566 vs 0.570 | -0.004 [-0.039, +0.032] | 4 / 1 |  | 0.605 vs 0.611 | -0.007 [-0.031, +0.017] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.556 vs 0.565 | -0.009 [-0.049, +0.030] | 1 / 4 |  | 0.567 vs 0.579 | -0.012 [-0.046, +0.020] | 1 / 4 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.564 vs 0.569 | -0.004 [-0.036, +0.024] | 2 / 3 |  | 0.568 vs 0.563 | +0.005 [-0.016, +0.025] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.561 vs 0.553 | +0.008 [-0.023, +0.039] | 2 / 3 |  | 0.552 vs 0.545 | +0.007 [-0.010, +0.025] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.573 vs 0.554 | +0.019 [-0.013, +0.054] | 3 / 2 |  | 0.562 vs 0.581 | -0.019 [-0.043, +0.007] | 2 / 3 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.545 vs 0.580 | -0.036 [-0.080, +0.012] | 2 / 3 |  | 0.572 vs 0.558 | +0.013 [-0.011, +0.038] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.567 vs 0.535 | +0.032 [-0.005, +0.072] | 4 / 1 |  | 0.570 vs 0.555 | +0.015 [-0.015, +0.045] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.560 vs 0.561 | -0.002 [-0.038, +0.034] | 2 / 3 |  | 0.547 vs 0.571 | -0.024 [-0.049, +0.000] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.566 vs 0.551 | +0.015 [-0.020, +0.047] | 4 / 1 |  | 0.555 vs 0.578 | -0.024 [-0.060, +0.012] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.566 vs 0.573 | -0.007 [-0.051, +0.036] | 2 / 2 |  | 0.581 vs 0.569 | +0.012 [-0.017, +0.042] | 3 / 2 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.570 vs 0.548 | +0.022 [-0.018, +0.066] | 4 / 1 |  | 0.611 vs 0.578 | +0.033 [+0.004, +0.065] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.566 vs 0.570 | -0.003 [-0.051, +0.045] | 5 / 0 |  | 0.605 vs 0.587 | +0.017 [-0.014, +0.050] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.565 vs 0.551 | +0.015 [-0.029, +0.062] | 4 / 1 |  | 0.579 vs 0.537 | +0.042 [+0.012, +0.075] | 4 / 1 | ✓ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.556 vs 0.540 | +0.016 [-0.032, +0.060] | 4 / 1 |  | 0.567 vs 0.530 | +0.037 [-0.003, +0.078] | 4 / 1 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.533 vs 0.491 | +0.042 [-0.021, +0.107] | single fits |  | 0.528 vs 0.470 | +0.058 [-0.017, +0.131] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.569 vs 0.551 | +0.018 [-0.034, +0.069] | 4 / 1 |  | 0.563 vs 0.578 | -0.015 [-0.063, +0.032] | 1 / 4 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.553 vs 0.573 | -0.020 [-0.069, +0.028] | 2 / 3 |  | 0.545 vs 0.569 | -0.024 [-0.067, +0.019] | 2 / 3 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.554 vs 0.548 | +0.007 [-0.042, +0.058] | 3 / 2 |  | 0.581 vs 0.578 | +0.003 [-0.049, +0.055] | 4 / 1 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.580 vs 0.570 | +0.011 [-0.045, +0.064] | 4 / 1 |  | 0.558 vs 0.587 | -0.029 [-0.082, +0.021] | 2 / 3 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.535 vs 0.551 | -0.016 [-0.068, +0.037] | 3 / 2 |  | 0.555 vs 0.537 | +0.018 [-0.031, +0.070] | 3 / 2 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.561 vs 0.540 | +0.021 [-0.035, +0.074] | 3 / 2 |  | 0.571 vs 0.530 | +0.041 [-0.014, +0.096] | 5 / 0 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.564 vs 0.566 | -0.002 [-0.049, +0.046] | 1 / 4 |  | 0.568 vs 0.555 | +0.013 [-0.031, +0.055] | 3 / 2 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.561 vs 0.566 | -0.005 [-0.045, +0.035] | 3 / 2 |  | 0.552 vs 0.581 | -0.028 [-0.063, +0.006] | 2 / 3 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.573 vs 0.570 | +0.003 [-0.041, +0.050] | 2 / 3 |  | 0.562 vs 0.611 | -0.049 [-0.093, -0.004] | 2 / 3 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.545 vs 0.566 | -0.022 [-0.057, +0.014] | 1 / 4 |  | 0.572 vs 0.605 | -0.033 [-0.071, +0.006] | 2 / 3 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.567 vs 0.565 | +0.001 [-0.052, +0.056] | 4 / 1 |  | 0.570 vs 0.579 | -0.009 [-0.059, +0.040] | 2 / 3 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.560 vs 0.556 | +0.003 [-0.040, +0.047] | 1 / 4 |  | 0.547 vs 0.567 | -0.020 [-0.067, +0.026] | 3 / 2 |  |

Marked, of 77 comparisons: balanced accuracy 7 ✓ and 0 ✗; AUC 12 ✓ and 2 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Leafroll, Vidal

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.457 [0.370, 0.543] | 0.432 [0.335, 0.543] | 0.115 [0.079, 0.223] | 0.422 [0.336, 0.510] | 0.411 [0.300, 0.529] | 0.100 [0.077, 0.176] |
| CNN, mean pool | 0.454 [0.394, 0.522] | 0.424 [0.374, 0.473] | 0.091 [0.086, 0.113] | 0.384 [0.371, 0.397] | 0.392 [0.355, 0.428] | 0.086 [0.084, 0.098] |
| CNN, attention pool | 0.461 [0.385, 0.542] | 0.435 [0.374, 0.500] | 0.095 [0.084, 0.138] | 0.480 [0.420, 0.541] | 0.411 [0.368, 0.458] | 0.085 [0.082, 0.099] |
| CNN + ECA, mean pool | 0.400 [0.355, 0.452] | 0.414 [0.363, 0.474] | 0.099 [0.088, 0.139] | 0.491 [0.478, 0.505] | 0.414 [0.381, 0.447] | 0.089 [0.087, 0.105] |
| CNN + ECA, attention pool | 0.457 [0.386, 0.536] | 0.417 [0.356, 0.482] | 0.089 [0.082, 0.114] | 0.481 [0.414, 0.549] | 0.435 [0.375, 0.492] | 0.090 [0.084, 0.107] |
| CNN + CBAM, mean pool | 0.478 [0.420, 0.543] | 0.430 [0.365, 0.496] | 0.106 [0.089, 0.171] | 0.432 [0.399, 0.475] | 0.389 [0.314, 0.476] | 0.088 [0.076, 0.143] |
| CNN + CBAM, attention pool | 0.411 [0.342, 0.485] | 0.406 [0.343, 0.474] | 0.089 [0.080, 0.115] | 0.503 [0.439, 0.572] | 0.478 [0.394, 0.583] | 0.126 [0.094, 0.218] |
| small ResNet, mean pool | 0.492 [0.419, 0.569] | 0.469 [0.399, 0.547] | 0.106 [0.092, 0.164] | 0.450 [0.438, 0.463] | 0.405 [0.367, 0.442] | 0.086 [0.084, 0.100] |
| small ResNet, attention pool | 0.482 [0.412, 0.552] | 0.461 [0.394, 0.526] | 0.099 [0.091, 0.126] | 0.408 [0.346, 0.466] | 0.385 [0.342, 0.425] | 0.084 [0.080, 0.101] |
| small ResNet + ECA, mean pool | 0.453 [0.381, 0.518] | 0.428 [0.357, 0.500] | 0.092 [0.082, 0.122] | 0.435 [0.377, 0.498] | 0.394 [0.337, 0.454] | 0.084 [0.079, 0.100] |
| small ResNet + ECA, attention pool | 0.453 [0.384, 0.522] | 0.448 [0.377, 0.524] | 0.102 [0.089, 0.143] | 0.419 [0.382, 0.464] | 0.416 [0.371, 0.462] | 0.097 [0.087, 0.143] |
| small ResNet + CBAM, mean pool | 0.417 [0.349, 0.484] | 0.457 [0.382, 0.533] | 0.108 [0.088, 0.178] | 0.458 [0.415, 0.505] | 0.458 [0.397, 0.512] | 0.095 [0.088, 0.115] |
| small ResNet + CBAM, attention pool | 0.437 [0.379, 0.502] | 0.447 [0.366, 0.531] | 0.100 [0.085, 0.140] | 0.514 [0.441, 0.595] | 0.476 [0.394, 0.569] | 0.105 [0.089, 0.169] |

AUPRC chance: 0.104 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.454 vs 0.457 | -0.003 [-0.094, +0.095] | 1 / 4 |  | 0.424 vs 0.432 | -0.008 [-0.116, +0.090] | 4 / 1 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.461 vs 0.457 | +0.004 [-0.103, +0.111] | 2 / 3 |  | 0.435 vs 0.432 | +0.003 [-0.116, +0.116] | 3 / 2 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.400 vs 0.457 | -0.057 [-0.170, +0.058] | 2 / 3 |  | 0.414 vs 0.432 | -0.017 [-0.142, +0.105] | 2 / 2 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.457 vs 0.457 | +0.000 [-0.121, +0.122] | 3 / 2 |  | 0.417 vs 0.432 | -0.015 [-0.131, +0.097] | 3 / 2 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.478 vs 0.457 | +0.020 [-0.104, +0.154] | 2 / 3 |  | 0.430 vs 0.432 | -0.002 [-0.128, +0.129] | 4 / 1 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.411 vs 0.457 | -0.047 [-0.164, +0.067] | 4 / 1 |  | 0.406 vs 0.432 | -0.025 [-0.139, +0.083] | 4 / 1 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.492 vs 0.457 | +0.035 [-0.056, +0.119] | 3 / 2 |  | 0.469 vs 0.432 | +0.038 [-0.075, +0.144] | 3 / 2 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.482 vs 0.457 | +0.025 [-0.068, +0.118] | 3 / 2 |  | 0.461 vs 0.432 | +0.029 [-0.080, +0.125] | 4 / 1 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.453 vs 0.457 | -0.004 [-0.120, +0.104] | 3 / 2 |  | 0.428 vs 0.432 | -0.004 [-0.133, +0.114] | 4 / 1 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.453 vs 0.457 | -0.004 [-0.119, +0.104] | 3 / 2 |  | 0.448 vs 0.432 | +0.016 [-0.111, +0.135] | 4 / 1 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.417 vs 0.457 | -0.040 [-0.132, +0.050] | 3 / 2 |  | 0.457 vs 0.432 | +0.025 [-0.087, +0.130] | 4 / 1 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.437 vs 0.457 | -0.020 [-0.110, +0.061] | 1 / 4 |  | 0.447 vs 0.432 | +0.015 [-0.107, +0.126] | 5 / 0 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.384 vs 0.422 | -0.038 [-0.127, +0.046] | 2 / 3 |  | 0.392 vs 0.411 | -0.019 [-0.126, +0.078] | 2 / 3 |  |
| 1 | CNN, attention pool − logistic regression | RGB | 0.480 vs 0.422 | +0.058 [-0.055, +0.166] | 4 / 1 |  | 0.411 vs 0.411 | +0.001 [-0.122, +0.116] | 4 / 1 |  |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.491 vs 0.422 | +0.069 [-0.017, +0.154] | 4 / 1 |  | 0.414 vs 0.411 | +0.003 [-0.104, +0.102] | 5 / 0 |  |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.481 vs 0.422 | +0.059 [-0.045, +0.164] | 5 / 0 |  | 0.435 vs 0.411 | +0.024 [-0.101, +0.144] | 3 / 2 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.432 vs 0.422 | +0.010 [-0.086, +0.104] | 3 / 1 |  | 0.389 vs 0.411 | -0.021 [-0.154, +0.111] | 3 / 2 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.503 vs 0.422 | +0.081 [-0.035, +0.194] | 4 / 1 |  | 0.478 vs 0.411 | +0.067 [-0.094, +0.228] | 4 / 1 |  |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.450 vs 0.422 | +0.027 [-0.061, +0.113] | 4 / 1 |  | 0.405 vs 0.411 | -0.006 [-0.114, +0.094] | 2 / 3 |  |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.408 vs 0.422 | -0.014 [-0.100, +0.068] | 3 / 2 |  | 0.385 vs 0.411 | -0.025 [-0.137, +0.075] | 3 / 2 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.435 vs 0.422 | +0.013 [-0.086, +0.106] | 3 / 2 |  | 0.394 vs 0.411 | -0.017 [-0.143, +0.101] | 3 / 2 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.419 vs 0.422 | -0.003 [-0.091, +0.078] | 4 / 1 |  | 0.416 vs 0.411 | +0.005 [-0.118, +0.118] | 3 / 2 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.458 vs 0.422 | +0.036 [-0.061, +0.134] | 5 / 0 |  | 0.458 vs 0.411 | +0.047 [-0.088, +0.175] | 4 / 1 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.514 vs 0.422 | +0.092 [-0.046, +0.227] | 5 / 0 |  | 0.476 vs 0.411 | +0.066 [-0.084, +0.211] | 5 / 0 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.400 vs 0.454 | -0.054 [-0.144, +0.043] | 3 / 2 |  | 0.414 vs 0.424 | -0.009 [-0.072, +0.061] | 2 / 3 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.457 vs 0.461 | -0.004 [-0.075, +0.071] | 3 / 2 |  | 0.417 vs 0.435 | -0.019 [-0.059, +0.027] | 1 / 4 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.478 vs 0.454 | +0.023 [-0.075, +0.126] | 3 / 2 |  | 0.430 vs 0.424 | +0.006 [-0.069, +0.086] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.411 vs 0.461 | -0.050 [-0.132, +0.038] | 5 / 0 |  | 0.406 vs 0.435 | -0.029 [-0.094, +0.042] | 2 / 3 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.453 vs 0.492 | -0.038 [-0.124, +0.051] | 2 / 3 |  | 0.428 vs 0.469 | -0.041 [-0.113, +0.024] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.453 vs 0.482 | -0.029 [-0.108, +0.053] | 3 / 2 |  | 0.448 vs 0.461 | -0.013 [-0.060, +0.040] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.417 vs 0.492 | -0.074 [-0.135, -0.027] | 1 / 4 | ✗ | 0.457 vs 0.469 | -0.012 [-0.073, +0.036] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.437 vs 0.482 | -0.045 [-0.103, +0.024] | 2 / 3 |  | 0.447 vs 0.461 | -0.014 [-0.070, +0.038] | 4 / 1 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.491 vs 0.384 | +0.107 [+0.087, +0.127] | 4 / 1 | ✓ | 0.414 vs 0.392 | +0.022 [-0.008, +0.051] | 4 / 1 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.481 vs 0.480 | +0.001 [-0.070, +0.081] | 5 / 0 |  | 0.435 vs 0.411 | +0.024 [-0.016, +0.067] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.432 vs 0.384 | +0.048 [+0.013, +0.092] | 4 / 1 | ✓ | 0.389 vs 0.392 | -0.002 [-0.076, +0.081] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.503 vs 0.480 | +0.023 [-0.040, +0.094] | 3 / 2 |  | 0.478 vs 0.411 | +0.067 [-0.004, +0.155] | 2 / 3 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.435 vs 0.450 | -0.014 [-0.073, +0.051] | 1 / 4 |  | 0.394 vs 0.405 | -0.011 [-0.067, +0.045] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.419 vs 0.408 | +0.011 [-0.056, +0.075] | 3 / 2 |  | 0.416 vs 0.385 | +0.030 [-0.012, +0.072] | 4 / 1 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.458 vs 0.450 | +0.008 [-0.039, +0.060] | 3 / 2 |  | 0.458 vs 0.405 | +0.053 [-0.008, +0.107] | 4 / 1 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.514 vs 0.408 | +0.106 [+0.005, +0.211] | 3 / 2 |  | 0.476 vs 0.385 | +0.091 [+0.009, +0.186] | 4 / 1 | ✓ |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.461 vs 0.454 | +0.007 [-0.081, +0.100] | 2 / 3 |  | 0.435 vs 0.424 | +0.011 [-0.040, +0.062] | 3 / 2 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.457 vs 0.400 | +0.057 [-0.003, +0.119] | 2 / 3 |  | 0.417 vs 0.414 | +0.002 [-0.049, +0.055] | 4 / 1 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.411 vs 0.478 | -0.067 [-0.140, +0.010] | 5 / 0 |  | 0.406 vs 0.430 | -0.023 [-0.092, +0.046] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.482 vs 0.492 | -0.009 [-0.074, +0.043] | 2 / 3 |  | 0.461 vs 0.469 | -0.009 [-0.060, +0.037] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.453 vs 0.453 | -0.000 [-0.061, +0.056] | 3 / 2 |  | 0.448 vs 0.428 | +0.020 [-0.028, +0.073] | 2 / 3 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.437 vs 0.417 | +0.020 [-0.033, +0.086] | 1 / 4 |  | 0.447 vs 0.457 | -0.010 [-0.061, +0.046] | 4 / 1 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.480 vs 0.384 | +0.096 [+0.038, +0.156] | 3 / 2 |  | 0.411 vs 0.392 | +0.020 [-0.016, +0.054] | 4 / 1 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.481 vs 0.491 | -0.010 [-0.079, +0.061] | 1 / 4 |  | 0.435 vs 0.414 | +0.021 [-0.033, +0.074] | 1 / 4 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.503 vs 0.432 | +0.071 [-0.006, +0.150] | 4 / 1 |  | 0.478 vs 0.389 | +0.088 [-0.006, +0.186] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.408 vs 0.450 | -0.042 [-0.104, +0.017] | 2 / 3 |  | 0.385 vs 0.405 | -0.019 [-0.072, +0.031] | 3 / 2 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.419 vs 0.435 | -0.016 [-0.079, +0.034] | 3 / 1 |  | 0.416 vs 0.394 | +0.022 [-0.036, +0.078] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.514 vs 0.458 | +0.056 [-0.007, +0.123] | 2 / 2 |  | 0.476 vs 0.458 | +0.019 [-0.053, +0.102] | 4 / 1 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.492 vs 0.454 | +0.037 [-0.037, +0.122] | 3 / 2 |  | 0.469 vs 0.424 | +0.046 [-0.007, +0.106] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.482 vs 0.461 | +0.021 [-0.045, +0.088] | 3 / 2 |  | 0.461 vs 0.435 | +0.025 [-0.033, +0.087] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.453 vs 0.400 | +0.053 [-0.012, +0.120] | 3 / 2 |  | 0.428 vs 0.414 | +0.013 [-0.045, +0.073] | 4 / 1 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.453 vs 0.457 | -0.004 [-0.054, +0.050] | 3 / 2 |  | 0.448 vs 0.417 | +0.031 [-0.009, +0.073] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.417 vs 0.478 | -0.060 [-0.166, +0.039] | 2 / 3 |  | 0.457 vs 0.430 | +0.027 [-0.075, +0.122] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.437 vs 0.411 | +0.027 [-0.074, +0.129] | 0 / 5 |  | 0.447 vs 0.406 | +0.040 [-0.051, +0.130] | 4 / 1 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.450 vs 0.384 | +0.065 [+0.050, +0.083] | 4 / 1 | ✓ | 0.405 vs 0.392 | +0.013 [-0.026, +0.053] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.408 vs 0.480 | -0.072 [-0.149, +0.005] | 2 / 3 |  | 0.385 vs 0.411 | -0.026 [-0.075, +0.020] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.435 vs 0.491 | -0.056 [-0.116, +0.010] | 1 / 4 |  | 0.394 vs 0.414 | -0.020 [-0.063, +0.024] | 1 / 4 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.419 vs 0.481 | -0.062 [-0.150, +0.030] | 2 / 3 |  | 0.416 vs 0.435 | -0.019 [-0.073, +0.035] | 2 / 3 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.458 vs 0.432 | +0.026 [-0.034, +0.088] | 3 / 2 |  | 0.458 vs 0.389 | +0.068 [-0.027, +0.156] | 4 / 1 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.514 vs 0.503 | +0.011 [-0.041, +0.057] | 2 / 3 |  | 0.476 vs 0.478 | -0.001 [-0.043, +0.042] | 4 / 1 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.457 vs 0.422 | +0.035 [-0.060, +0.126] | single fits |  | 0.432 vs 0.411 | +0.021 [-0.114, +0.152] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.454 vs 0.384 | +0.070 [+0.007, +0.140] | 2 / 3 |  | 0.424 vs 0.392 | +0.032 [-0.023, +0.090] | 4 / 1 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.461 vs 0.480 | -0.019 [-0.113, +0.074] | 3 / 2 |  | 0.435 vs 0.411 | +0.024 [-0.047, +0.100] | 3 / 2 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.400 vs 0.491 | -0.091 [-0.141, -0.037] | 2 / 3 |  | 0.414 vs 0.414 | +0.001 [-0.061, +0.068] | 1 / 4 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.457 vs 0.481 | -0.024 [-0.130, +0.092] | 2 / 3 |  | 0.417 vs 0.435 | -0.018 [-0.108, +0.077] | 2 / 2 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.478 vs 0.432 | +0.046 [-0.028, +0.120] | 3 / 2 |  | 0.430 vs 0.389 | +0.040 [-0.053, +0.131] | 3 / 2 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.411 vs 0.503 | -0.093 [-0.189, +0.005] | 3 / 2 |  | 0.406 vs 0.478 | -0.071 [-0.173, +0.015] | 3 / 2 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.492 vs 0.450 | +0.042 [-0.031, +0.120] | 4 / 1 |  | 0.469 vs 0.405 | +0.065 [-0.014, +0.152] | 3 / 2 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.482 vs 0.408 | +0.074 [+0.005, +0.150] | 4 / 1 | ✓ | 0.461 vs 0.385 | +0.075 [+0.006, +0.143] | 4 / 1 | ✓ |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.453 vs 0.435 | +0.018 [-0.088, +0.115] | 3 / 2 |  | 0.428 vs 0.394 | +0.034 [-0.061, +0.120] | 3 / 2 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.453 vs 0.419 | +0.034 [-0.054, +0.121] | 2 / 3 |  | 0.448 vs 0.416 | +0.032 [-0.059, +0.131] | 2 / 3 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.417 vs 0.458 | -0.040 [-0.123, +0.040] | 2 / 3 |  | 0.457 vs 0.458 | -0.001 [-0.097, +0.103] | 3 / 2 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.437 vs 0.514 | -0.077 [-0.177, +0.023] | 0 / 5 |  | 0.447 vs 0.476 | -0.030 [-0.143, +0.082] | 1 / 4 |  |

Marked, of 77 comparisons: balanced accuracy 4 ✓ and 1 ✗; AUC 2 ✓ and 0 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Leafroll, pooled

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.587 [0.557, 0.616] | 0.619 [0.594, 0.644] | 0.397 [0.374, 0.431] | 0.573 [0.546, 0.599] | 0.622 [0.595, 0.647] | 0.427 [0.401, 0.464] |
| variety-only rule | 0.676 [0.676, 0.676] | 0.652 [0.652, 0.652] | 0.418 [0.418, 0.418] | 0.676 [0.676, 0.676] | 0.652 [0.652, 0.652] | 0.418 [0.418, 0.418] |
| CNN, mean pool | 0.598 [0.579, 0.617] | 0.635 [0.617, 0.654] | 0.454 [0.433, 0.483] | 0.607 [0.581, 0.631] | 0.619 [0.594, 0.643] | 0.411 [0.387, 0.445] |
| CNN, attention pool | 0.595 [0.576, 0.616] | 0.624 [0.603, 0.644] | 0.436 [0.408, 0.470] | 0.615 [0.590, 0.638] | 0.614 [0.589, 0.639] | 0.408 [0.385, 0.441] |
| CNN + ECA, mean pool | 0.606 [0.586, 0.627] | 0.636 [0.616, 0.656] | 0.446 [0.423, 0.476] | 0.608 [0.582, 0.632] | 0.624 [0.600, 0.646] | 0.412 [0.390, 0.445] |
| CNN + ECA, attention pool | 0.607 [0.589, 0.625] | 0.633 [0.615, 0.651] | 0.465 [0.439, 0.499] | 0.615 [0.591, 0.638] | 0.614 [0.589, 0.637] | 0.408 [0.383, 0.442] |
| CNN + CBAM, mean pool | 0.612 [0.591, 0.631] | 0.651 [0.630, 0.671] | 0.461 [0.434, 0.502] | 0.600 [0.574, 0.624] | 0.615 [0.592, 0.636] | 0.403 [0.381, 0.436] |
| CNN + CBAM, attention pool | 0.626 [0.604, 0.647] | 0.666 [0.648, 0.684] | 0.473 [0.446, 0.510] | 0.591 [0.564, 0.616] | 0.605 [0.581, 0.627] | 0.395 [0.375, 0.426] |
| small ResNet, mean pool | 0.584 [0.563, 0.604] | 0.632 [0.612, 0.652] | 0.445 [0.422, 0.481] | 0.596 [0.572, 0.621] | 0.620 [0.596, 0.643] | 0.429 [0.403, 0.466] |
| small ResNet, attention pool | 0.611 [0.590, 0.635] | 0.661 [0.640, 0.682] | 0.473 [0.444, 0.511] | 0.630 [0.606, 0.652] | 0.633 [0.609, 0.656] | 0.423 [0.400, 0.457] |
| small ResNet + ECA, mean pool | 0.604 [0.584, 0.624] | 0.654 [0.636, 0.674] | 0.464 [0.438, 0.499] | 0.608 [0.586, 0.631] | 0.612 [0.588, 0.635] | 0.396 [0.376, 0.427] |
| small ResNet + ECA, attention pool | 0.574 [0.554, 0.593] | 0.622 [0.603, 0.641] | 0.450 [0.423, 0.491] | 0.605 [0.581, 0.628] | 0.610 [0.584, 0.635] | 0.410 [0.384, 0.447] |
| small ResNet + CBAM, mean pool | 0.612 [0.595, 0.629] | 0.637 [0.621, 0.654] | 0.453 [0.432, 0.482] | 0.591 [0.564, 0.616] | 0.602 [0.579, 0.626] | 0.392 [0.372, 0.422] |
| small ResNet + CBAM, attention pool | 0.585 [0.567, 0.602] | 0.626 [0.608, 0.645] | 0.467 [0.440, 0.503] | 0.611 [0.587, 0.635] | 0.612 [0.588, 0.635] | 0.393 [0.374, 0.424] |

AUPRC chance: 0.341 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **1b** against the variety-only rule (pooled sets); **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.598 vs 0.587 | +0.011 [-0.020, +0.042] | 2 / 3 |  | 0.635 vs 0.619 | +0.017 [-0.006, +0.039] | 3 / 2 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.595 vs 0.587 | +0.008 [-0.022, +0.040] | 1 / 4 |  | 0.624 vs 0.619 | +0.005 [-0.017, +0.026] | 0 / 5 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.606 vs 0.587 | +0.019 [-0.011, +0.050] | 1 / 4 |  | 0.636 vs 0.619 | +0.017 [-0.005, +0.041] | 2 / 3 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.607 vs 0.587 | +0.020 [-0.011, +0.052] | 1 / 4 |  | 0.633 vs 0.619 | +0.014 [-0.007, +0.036] | 2 / 3 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.612 vs 0.587 | +0.025 [-0.006, +0.056] | 3 / 2 |  | 0.651 vs 0.619 | +0.032 [+0.008, +0.055] | 2 / 3 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.626 vs 0.587 | +0.039 [+0.008, +0.070] | 4 / 1 | ✓ | 0.666 vs 0.619 | +0.048 [+0.024, +0.070] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.584 vs 0.587 | -0.003 [-0.035, +0.031] | 2 / 3 |  | 0.632 vs 0.619 | +0.013 [-0.011, +0.037] | 1 / 4 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.611 vs 0.587 | +0.024 [-0.007, +0.057] | 4 / 1 |  | 0.661 vs 0.619 | +0.042 [+0.019, +0.064] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.604 vs 0.587 | +0.017 [-0.014, +0.050] | 3 / 2 |  | 0.654 vs 0.619 | +0.036 [+0.012, +0.061] | 3 / 2 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.574 vs 0.587 | -0.013 [-0.044, +0.019] | 0 / 5 |  | 0.622 vs 0.619 | +0.004 [-0.020, +0.026] | 2 / 3 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.612 vs 0.587 | +0.025 [-0.004, +0.057] | 3 / 2 |  | 0.637 vs 0.619 | +0.018 [-0.004, +0.040] | 3 / 2 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.585 vs 0.587 | -0.003 [-0.034, +0.029] | 0 / 5 |  | 0.626 vs 0.619 | +0.007 [-0.016, +0.030] | 3 / 2 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.607 vs 0.573 | +0.034 [+0.004, +0.064] | 5 / 0 | ✓ | 0.619 vs 0.622 | -0.003 [-0.023, +0.019] | 0 / 5 |  |
| 1 | CNN, attention pool − logistic regression | RGB | 0.615 vs 0.573 | +0.041 [+0.012, +0.071] | 5 / 0 | ✓ | 0.614 vs 0.622 | -0.008 [-0.028, +0.014] | 1 / 4 |  |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.608 vs 0.573 | +0.034 [+0.006, +0.062] | 4 / 1 | ✓ | 0.624 vs 0.622 | +0.002 [-0.016, +0.021] | 1 / 4 |  |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.615 vs 0.573 | +0.042 [+0.013, +0.070] | 4 / 1 | ✓ | 0.614 vs 0.622 | -0.008 [-0.029, +0.013] | 1 / 4 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.600 vs 0.573 | +0.027 [-0.003, +0.055] | 5 / 0 |  | 0.615 vs 0.622 | -0.007 [-0.025, +0.012] | 0 / 5 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.591 vs 0.573 | +0.018 [-0.014, +0.049] | 3 / 2 |  | 0.605 vs 0.622 | -0.017 [-0.038, +0.004] | 0 / 5 |  |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.596 vs 0.573 | +0.023 [-0.009, +0.054] | 5 / 0 |  | 0.620 vs 0.622 | -0.002 [-0.024, +0.020] | 0 / 5 |  |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.630 vs 0.573 | +0.056 [+0.026, +0.085] | 5 / 0 | ✓ | 0.633 vs 0.622 | +0.011 [-0.007, +0.030] | 3 / 2 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.608 vs 0.573 | +0.035 [+0.004, +0.066] | 5 / 0 | ✓ | 0.612 vs 0.622 | -0.010 [-0.032, +0.013] | 0 / 5 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.605 vs 0.573 | +0.032 [+0.002, +0.060] | 3 / 2 |  | 0.610 vs 0.622 | -0.012 [-0.033, +0.011] | 1 / 4 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.591 vs 0.573 | +0.018 [-0.013, +0.048] | 5 / 0 |  | 0.602 vs 0.622 | -0.020 [-0.042, +0.003] | 1 / 4 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.611 vs 0.573 | +0.038 [+0.008, +0.067] | 5 / 0 | ✓ | 0.612 vs 0.622 | -0.010 [-0.032, +0.012] | 1 / 4 |  |
| 1b | logistic regression − variety-only rule | 204 bands | 0.587 vs 0.676 | -0.089 [-0.120, -0.061] | single fits | ✗ | 0.619 vs 0.652 | -0.033 [-0.058, -0.008] | single fits | ✗ |
| 1b | CNN, mean pool − variety-only rule | 204 bands | 0.598 vs 0.676 | -0.079 [-0.098, -0.060] | 0 / 5 | ✗ | 0.635 vs 0.652 | -0.016 [-0.035, +0.002] | 2 / 3 |  |
| 1b | CNN, attention pool − variety-only rule | 204 bands | 0.595 vs 0.676 | -0.081 [-0.100, -0.060] | 0 / 5 | ✗ | 0.624 vs 0.652 | -0.028 [-0.049, -0.008] | 0 / 5 | ✗ |
| 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | 0.606 vs 0.676 | -0.071 [-0.090, -0.050] | 0 / 5 | ✗ | 0.636 vs 0.652 | -0.016 [-0.036, +0.004] | 0 / 5 |  |
| 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | 0.607 vs 0.676 | -0.069 [-0.087, -0.051] | 0 / 5 | ✗ | 0.633 vs 0.652 | -0.019 [-0.037, -0.001] | 0 / 5 | ✗ |
| 1b | CNN + CBAM, mean pool − variety-only rule | 204 bands | 0.612 vs 0.676 | -0.065 [-0.085, -0.045] | 0 / 5 | ✗ | 0.651 vs 0.652 | -0.001 [-0.022, +0.019] | 1 / 4 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | 0.626 vs 0.676 | -0.051 [-0.072, -0.029] | 0 / 5 | ✗ | 0.666 vs 0.652 | +0.014 [-0.004, +0.032] | 1 / 4 |  |
| 1b | small ResNet, mean pool − variety-only rule | 204 bands | 0.584 vs 0.676 | -0.092 [-0.114, -0.072] | 0 / 5 | ✗ | 0.632 vs 0.652 | -0.020 [-0.040, +0.000] | 0 / 5 |  |
| 1b | small ResNet, attention pool − variety-only rule | 204 bands | 0.611 vs 0.676 | -0.065 [-0.087, -0.041] | 0 / 5 | ✗ | 0.661 vs 0.652 | +0.009 [-0.012, +0.030] | 1 / 4 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | 204 bands | 0.604 vs 0.676 | -0.072 [-0.092, -0.053] | 0 / 5 | ✗ | 0.654 vs 0.652 | +0.003 [-0.016, +0.022] | 2 / 3 |  |
| 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | 0.574 vs 0.676 | -0.103 [-0.122, -0.084] | 0 / 5 | ✗ | 0.622 vs 0.652 | -0.030 [-0.049, -0.011] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | 204 bands | 0.612 vs 0.676 | -0.064 [-0.082, -0.047] | 0 / 5 | ✗ | 0.637 vs 0.652 | -0.015 [-0.031, +0.002] | 0 / 5 |  |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | 204 bands | 0.585 vs 0.676 | -0.092 [-0.110, -0.074] | 0 / 5 | ✗ | 0.626 vs 0.652 | -0.026 [-0.044, -0.007] | 0 / 5 | ✗ |
| 1b | logistic regression − variety-only rule | RGB | 0.573 vs 0.676 | -0.103 [-0.130, -0.077] | single fits | ✗ | 0.622 vs 0.652 | -0.030 [-0.057, -0.005] | single fits | ✗ |
| 1b | CNN, mean pool − variety-only rule | RGB | 0.607 vs 0.676 | -0.069 [-0.095, -0.045] | 0 / 5 | ✗ | 0.619 vs 0.652 | -0.033 [-0.058, -0.009] | 0 / 5 | ✗ |
| 1b | CNN, attention pool − variety-only rule | RGB | 0.615 vs 0.676 | -0.061 [-0.086, -0.039] | 0 / 5 | ✗ | 0.614 vs 0.652 | -0.038 [-0.063, -0.013] | 0 / 5 | ✗ |
| 1b | CNN + ECA, mean pool − variety-only rule | RGB | 0.608 vs 0.676 | -0.069 [-0.095, -0.044] | 0 / 5 | ✗ | 0.624 vs 0.652 | -0.028 [-0.052, -0.006] | 0 / 5 | ✗ |
| 1b | CNN + ECA, attention pool − variety-only rule | RGB | 0.615 vs 0.676 | -0.061 [-0.085, -0.039] | 0 / 5 | ✗ | 0.614 vs 0.652 | -0.038 [-0.063, -0.015] | 0 / 5 | ✗ |
| 1b | CNN + CBAM, mean pool − variety-only rule | RGB | 0.600 vs 0.676 | -0.076 [-0.102, -0.052] | 0 / 5 | ✗ | 0.615 vs 0.652 | -0.037 [-0.060, -0.016] | 0 / 5 | ✗ |
| 1b | CNN + CBAM, attention pool − variety-only rule | RGB | 0.591 vs 0.676 | -0.085 [-0.112, -0.060] | 0 / 5 | ✗ | 0.605 vs 0.652 | -0.047 [-0.071, -0.024] | 0 / 5 | ✗ |
| 1b | small ResNet, mean pool − variety-only rule | RGB | 0.596 vs 0.676 | -0.080 [-0.105, -0.055] | 0 / 5 | ✗ | 0.620 vs 0.652 | -0.032 [-0.056, -0.009] | 0 / 5 | ✗ |
| 1b | small ResNet, attention pool − variety-only rule | RGB | 0.630 vs 0.676 | -0.047 [-0.070, -0.024] | 0 / 5 | ✗ | 0.633 vs 0.652 | -0.019 [-0.043, +0.004] | 0 / 5 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | RGB | 0.608 vs 0.676 | -0.068 [-0.091, -0.045] | 0 / 5 | ✗ | 0.612 vs 0.652 | -0.040 [-0.064, -0.017] | 0 / 5 | ✗ |
| 1b | small ResNet + ECA, attention pool − variety-only rule | RGB | 0.605 vs 0.676 | -0.071 [-0.095, -0.048] | 0 / 5 | ✗ | 0.610 vs 0.652 | -0.042 [-0.068, -0.016] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | RGB | 0.591 vs 0.676 | -0.085 [-0.112, -0.060] | 0 / 5 | ✗ | 0.602 vs 0.652 | -0.050 [-0.073, -0.026] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | RGB | 0.611 vs 0.676 | -0.065 [-0.090, -0.041] | 0 / 5 | ✗ | 0.612 vs 0.652 | -0.040 [-0.064, -0.017] | 0 / 5 | ✗ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.606 vs 0.598 | +0.008 [-0.009, +0.027] | 3 / 2 |  | 0.636 vs 0.635 | +0.000 [-0.011, +0.012] | 2 / 3 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.607 vs 0.595 | +0.012 [-0.010, +0.034] | 2 / 3 |  | 0.633 vs 0.624 | +0.010 [-0.004, +0.024] | 4 / 1 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.612 vs 0.598 | +0.014 [-0.007, +0.036] | 3 / 2 |  | 0.651 vs 0.635 | +0.016 [-0.000, +0.032] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.626 vs 0.595 | +0.030 [+0.007, +0.053] | 5 / 0 | ✓ | 0.666 vs 0.624 | +0.043 [+0.026, +0.060] | 5 / 0 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.604 vs 0.584 | +0.020 [+0.002, +0.039] | 3 / 2 |  | 0.654 vs 0.632 | +0.023 [+0.011, +0.034] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.574 vs 0.611 | -0.038 [-0.059, -0.018] | 1 / 4 | ✗ | 0.622 vs 0.661 | -0.039 [-0.051, -0.026] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.612 vs 0.584 | +0.028 [+0.009, +0.047] | 3 / 2 |  | 0.637 vs 0.632 | +0.006 [-0.006, +0.018] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.585 vs 0.611 | -0.027 [-0.051, -0.005] | 0 / 5 | ✗ | 0.626 vs 0.661 | -0.035 [-0.049, -0.020] | 0 / 5 | ✗ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.608 vs 0.607 | +0.001 [-0.016, +0.016] | 3 / 2 |  | 0.624 vs 0.619 | +0.005 [-0.004, +0.013] | 3 / 2 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.615 vs 0.615 | +0.000 [-0.018, +0.018] | 3 / 2 |  | 0.614 vs 0.614 | -0.000 [-0.010, +0.009] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.600 vs 0.607 | -0.007 [-0.026, +0.012] | 3 / 2 |  | 0.615 vs 0.619 | -0.005 [-0.019, +0.010] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.591 vs 0.615 | -0.024 [-0.046, -0.002] | 2 / 3 |  | 0.605 vs 0.614 | -0.009 [-0.024, +0.005] | 3 / 2 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.608 vs 0.596 | +0.012 [-0.006, +0.031] | 2 / 3 |  | 0.612 vs 0.620 | -0.008 [-0.017, +0.001] | 1 / 4 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.605 vs 0.630 | -0.024 [-0.040, -0.009] | 0 / 5 | ✗ | 0.610 vs 0.633 | -0.023 [-0.033, -0.013] | 0 / 5 | ✗ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.591 vs 0.596 | -0.005 [-0.025, +0.015] | 3 / 2 |  | 0.602 vs 0.620 | -0.017 [-0.029, -0.006] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.611 vs 0.630 | -0.018 [-0.037, +0.000] | 2 / 3 |  | 0.612 vs 0.633 | -0.021 [-0.033, -0.009] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.595 vs 0.598 | -0.002 [-0.023, +0.020] | 3 / 2 |  | 0.624 vs 0.635 | -0.012 [-0.027, +0.003] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.607 vs 0.606 | +0.001 [-0.019, +0.021] | 2 / 3 |  | 0.633 vs 0.636 | -0.002 [-0.015, +0.010] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.626 vs 0.612 | +0.014 [-0.008, +0.036] | 4 / 1 |  | 0.666 vs 0.651 | +0.015 [+0.001, +0.030] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.611 vs 0.584 | +0.027 [+0.002, +0.054] | 3 / 2 |  | 0.661 vs 0.632 | +0.029 [+0.010, +0.049] | 4 / 1 | ✓ |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.574 vs 0.604 | -0.031 [-0.053, -0.011] | 2 / 3 |  | 0.622 vs 0.654 | -0.032 [-0.051, -0.014] | 1 / 4 | ✗ |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.585 vs 0.612 | -0.028 [-0.049, -0.007] | 1 / 4 | ✗ | 0.626 vs 0.637 | -0.011 [-0.025, +0.003] | 1 / 4 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.615 vs 0.607 | +0.008 [-0.011, +0.026] | 3 / 2 |  | 0.614 vs 0.619 | -0.005 [-0.015, +0.005] | 1 / 4 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.615 vs 0.608 | +0.007 [-0.005, +0.021] | 3 / 2 |  | 0.614 vs 0.624 | -0.010 [-0.017, -0.004] | 1 / 4 | ✗ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.591 vs 0.600 | -0.009 [-0.027, +0.009] | 1 / 4 |  | 0.605 vs 0.615 | -0.010 [-0.021, +0.001] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.630 vs 0.596 | +0.033 [+0.013, +0.053] | 5 / 0 | ✓ | 0.633 vs 0.620 | +0.014 [+0.003, +0.024] | 4 / 1 | ✓ |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.605 vs 0.608 | -0.003 [-0.023, +0.016] | 1 / 4 |  | 0.610 vs 0.612 | -0.001 [-0.013, +0.010] | 2 / 3 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.611 vs 0.591 | +0.020 [+0.001, +0.039] | 4 / 1 | ✓ | 0.612 vs 0.602 | +0.009 [-0.001, +0.020] | 4 / 1 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.584 vs 0.598 | -0.013 [-0.031, +0.004] | 3 / 2 |  | 0.632 vs 0.635 | -0.004 [-0.015, +0.007] | 2 / 3 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.611 vs 0.595 | +0.016 [-0.005, +0.038] | 4 / 1 |  | 0.661 vs 0.624 | +0.037 [+0.020, +0.054] | 5 / 0 | ✓ |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.604 vs 0.606 | -0.001 [-0.022, +0.019] | 3 / 2 |  | 0.654 vs 0.636 | +0.019 [+0.004, +0.033] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.574 vs 0.607 | -0.033 [-0.054, -0.013] | 3 / 2 |  | 0.622 vs 0.633 | -0.011 [-0.027, +0.005] | 2 / 3 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.612 vs 0.612 | +0.001 [-0.021, +0.022] | 3 / 2 |  | 0.637 vs 0.651 | -0.014 [-0.028, -0.000] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.585 vs 0.626 | -0.041 [-0.066, -0.018] | 1 / 4 | ✗ | 0.626 vs 0.666 | -0.040 [-0.056, -0.025] | 1 / 4 | ✗ |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.596 vs 0.607 | -0.011 [-0.029, +0.008] | 2 / 3 |  | 0.620 vs 0.619 | +0.000 [-0.009, +0.009] | 2 / 3 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.630 vs 0.615 | +0.015 [-0.001, +0.031] | 5 / 0 |  | 0.633 vs 0.614 | +0.019 [+0.008, +0.030] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.608 vs 0.608 | +0.001 [-0.020, +0.022] | 3 / 2 |  | 0.612 vs 0.624 | -0.013 [-0.023, -0.002] | 2 / 3 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.605 vs 0.615 | -0.010 [-0.029, +0.009] | 1 / 4 |  | 0.610 vs 0.614 | -0.003 [-0.014, +0.007] | 2 / 3 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.591 vs 0.600 | -0.009 [-0.031, +0.012] | 2 / 3 |  | 0.602 vs 0.615 | -0.012 [-0.025, +0.001] | 1 / 4 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.611 vs 0.591 | +0.020 [+0.002, +0.040] | 4 / 1 | ✓ | 0.612 vs 0.605 | +0.007 [-0.005, +0.018] | 3 / 2 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.587 vs 0.573 | +0.014 [-0.021, +0.050] | single fits |  | 0.619 vs 0.622 | -0.003 [-0.033, +0.031] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.598 vs 0.607 | -0.009 [-0.037, +0.018] | 2 / 3 |  | 0.635 vs 0.619 | +0.016 [-0.009, +0.042] | 3 / 2 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.595 vs 0.615 | -0.020 [-0.047, +0.010] | 1 / 4 |  | 0.624 vs 0.614 | +0.010 [-0.017, +0.035] | 3 / 2 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.606 vs 0.608 | -0.002 [-0.031, +0.028] | 1 / 4 |  | 0.636 vs 0.624 | +0.011 [-0.013, +0.037] | 3 / 2 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.607 vs 0.615 | -0.008 [-0.036, +0.021] | 1 / 4 |  | 0.633 vs 0.614 | +0.020 [-0.006, +0.047] | 3 / 2 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.612 vs 0.600 | +0.011 [-0.017, +0.040] | 2 / 3 |  | 0.651 vs 0.615 | +0.036 [+0.014, +0.060] | 3 / 2 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.626 vs 0.591 | +0.035 [+0.004, +0.067] | 4 / 1 | ✓ | 0.666 vs 0.605 | +0.062 [+0.036, +0.089] | 5 / 0 | ✓ |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.584 vs 0.596 | -0.012 [-0.042, +0.016] | 1 / 4 |  | 0.632 vs 0.620 | +0.012 [-0.012, +0.037] | 3 / 2 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.611 vs 0.630 | -0.018 [-0.047, +0.013] | 1 / 4 |  | 0.661 vs 0.633 | +0.028 [+0.002, +0.054] | 5 / 0 | ✓ |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.604 vs 0.608 | -0.004 [-0.032, +0.024] | 3 / 2 |  | 0.654 vs 0.612 | +0.043 [+0.015, +0.070] | 4 / 1 | ✓ |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.574 vs 0.605 | -0.031 [-0.059, -0.003] | 2 / 3 |  | 0.622 vs 0.610 | +0.012 [-0.013, +0.037] | 3 / 2 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.612 vs 0.591 | +0.021 [-0.007, +0.049] | 1 / 4 |  | 0.637 vs 0.602 | +0.035 [+0.012, +0.058] | 5 / 0 | ✓ |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.585 vs 0.611 | -0.027 [-0.053, -0.000] | 0 / 5 | ✗ | 0.626 vs 0.612 | +0.015 [-0.009, +0.039] | 4 / 1 |  |

Marked, of 103 comparisons: balanced accuracy 13 ✓ and 32 ✗; AUC 12 ✓ and 24 ✗. Chance alone would put about 5.2 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, Baco

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.548 [0.489, 0.601] | 0.526 [0.453, 0.595] | 0.547 [0.501, 0.613] | 0.559 [0.507, 0.614] | 0.522 [0.458, 0.590] | 0.548 [0.506, 0.611] |
| CNN, mean pool | 0.500 [0.459, 0.543] | 0.497 [0.450, 0.544] | 0.536 [0.508, 0.581] | 0.526 [0.482, 0.574] | 0.529 [0.478, 0.586] | 0.590 [0.544, 0.656] |
| CNN, attention pool | 0.485 [0.441, 0.531] | 0.493 [0.446, 0.542] | 0.545 [0.508, 0.609] | 0.536 [0.486, 0.590] | 0.561 [0.507, 0.620] | 0.609 [0.562, 0.675] |
| CNN + ECA, mean pool | 0.483 [0.437, 0.533] | 0.519 [0.469, 0.569] | 0.599 [0.549, 0.658] | 0.512 [0.466, 0.561] | 0.537 [0.481, 0.595] | 0.592 [0.547, 0.657] |
| CNN + ECA, attention pool | 0.521 [0.486, 0.555] | 0.524 [0.482, 0.567] | 0.563 [0.532, 0.615] | 0.513 [0.468, 0.560] | 0.531 [0.483, 0.583] | 0.596 [0.551, 0.655] |
| CNN + CBAM, mean pool | 0.471 [0.424, 0.516] | 0.471 [0.427, 0.514] | 0.505 [0.482, 0.547] | 0.521 [0.474, 0.567] | 0.513 [0.458, 0.572] | 0.585 [0.537, 0.657] |
| CNN + CBAM, attention pool | 0.518 [0.466, 0.570] | 0.480 [0.420, 0.539] | 0.527 [0.487, 0.578] | 0.496 [0.443, 0.547] | 0.507 [0.455, 0.561] | 0.572 [0.529, 0.636] |
| small ResNet, mean pool | 0.508 [0.471, 0.545] | 0.483 [0.431, 0.539] | 0.529 [0.497, 0.582] | 0.550 [0.497, 0.604] | 0.569 [0.514, 0.630] | 0.624 [0.575, 0.690] |
| small ResNet, attention pool | 0.496 [0.446, 0.543] | 0.485 [0.430, 0.541] | 0.550 [0.510, 0.605] | 0.537 [0.487, 0.589] | 0.559 [0.503, 0.616] | 0.611 [0.563, 0.677] |
| small ResNet + ECA, mean pool | 0.509 [0.457, 0.559] | 0.522 [0.463, 0.584] | 0.562 [0.519, 0.633] | 0.529 [0.481, 0.581] | 0.566 [0.508, 0.627] | 0.618 [0.567, 0.687] |
| small ResNet + ECA, attention pool | 0.489 [0.440, 0.538] | 0.498 [0.444, 0.556] | 0.550 [0.512, 0.611] | 0.526 [0.475, 0.576] | 0.542 [0.484, 0.603] | 0.584 [0.538, 0.651] |
| small ResNet + CBAM, mean pool | 0.484 [0.450, 0.521] | 0.495 [0.453, 0.536] | 0.558 [0.521, 0.607] | 0.518 [0.474, 0.566] | 0.535 [0.482, 0.591] | 0.594 [0.547, 0.661] |
| small ResNet + CBAM, attention pool | 0.504 [0.456, 0.555] | 0.492 [0.438, 0.544] | 0.549 [0.512, 0.610] | 0.506 [0.462, 0.551] | 0.538 [0.485, 0.594] | 0.574 [0.532, 0.638] |

AUPRC chance: 0.544 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.500 vs 0.548 | -0.048 [-0.120, +0.022] | 0 / 5 |  | 0.497 vs 0.526 | -0.029 [-0.099, +0.043] | 0 / 5 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.485 vs 0.548 | -0.062 [-0.128, +0.008] | 0 / 5 |  | 0.493 vs 0.526 | -0.033 [-0.105, +0.046] | 0 / 5 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.483 vs 0.548 | -0.065 [-0.137, +0.011] | 0 / 5 |  | 0.519 vs 0.526 | -0.007 [-0.083, +0.073] | 2 / 3 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.521 vs 0.548 | -0.027 [-0.090, +0.036] | 1 / 4 |  | 0.524 vs 0.526 | -0.002 [-0.077, +0.075] | 2 / 3 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.471 vs 0.548 | -0.077 [-0.141, -0.008] | 0 / 5 | ✗ | 0.471 vs 0.526 | -0.055 [-0.118, +0.014] | 0 / 5 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.518 vs 0.548 | -0.030 [-0.095, +0.037] | 0 / 5 |  | 0.480 vs 0.526 | -0.047 [-0.119, +0.029] | 1 / 4 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.508 vs 0.548 | -0.040 [-0.108, +0.031] | 0 / 5 |  | 0.483 vs 0.526 | -0.043 [-0.126, +0.043] | 0 / 5 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.496 vs 0.548 | -0.052 [-0.115, +0.012] | 0 / 5 |  | 0.485 vs 0.526 | -0.041 [-0.119, +0.041] | 1 / 4 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.509 vs 0.548 | -0.039 [-0.115, +0.036] | 0 / 5 |  | 0.522 vs 0.526 | -0.004 [-0.089, +0.086] | 3 / 2 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.489 vs 0.548 | -0.059 [-0.129, +0.015] | 1 / 4 |  | 0.498 vs 0.526 | -0.028 [-0.113, +0.061] | 2 / 3 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.484 vs 0.548 | -0.064 [-0.125, +0.003] | 0 / 5 |  | 0.495 vs 0.526 | -0.032 [-0.103, +0.045] | 1 / 4 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.504 vs 0.548 | -0.043 [-0.109, +0.029] | 0 / 5 |  | 0.492 vs 0.526 | -0.035 [-0.113, +0.046] | 2 / 3 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.526 vs 0.559 | -0.033 [-0.103, +0.041] | 0 / 5 |  | 0.529 vs 0.522 | +0.007 [-0.081, +0.097] | 2 / 3 |  |
| 1 | CNN, attention pool − logistic regression | RGB | 0.536 vs 0.559 | -0.023 [-0.099, +0.054] | 0 / 5 |  | 0.561 vs 0.522 | +0.039 [-0.044, +0.125] | 4 / 1 |  |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.512 vs 0.559 | -0.047 [-0.119, +0.025] | 0 / 5 |  | 0.537 vs 0.522 | +0.015 [-0.066, +0.100] | 3 / 2 |  |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.513 vs 0.559 | -0.046 [-0.119, +0.029] | 0 / 5 |  | 0.531 vs 0.522 | +0.009 [-0.073, +0.093] | 3 / 2 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.521 vs 0.559 | -0.038 [-0.103, +0.031] | 0 / 5 |  | 0.513 vs 0.522 | -0.009 [-0.091, +0.077] | 1 / 4 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.496 vs 0.559 | -0.063 [-0.129, +0.002] | 0 / 5 |  | 0.507 vs 0.522 | -0.015 [-0.091, +0.061] | 3 / 2 |  |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.550 vs 0.559 | -0.009 [-0.084, +0.065] | 1 / 4 |  | 0.569 vs 0.522 | +0.047 [-0.042, +0.138] | 5 / 0 |  |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.537 vs 0.559 | -0.022 [-0.094, +0.053] | 1 / 4 |  | 0.559 vs 0.522 | +0.037 [-0.050, +0.124] | 3 / 2 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.529 vs 0.559 | -0.030 [-0.106, +0.046] | 1 / 4 |  | 0.566 vs 0.522 | +0.044 [-0.046, +0.135] | 4 / 1 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.526 vs 0.559 | -0.033 [-0.102, +0.038] | 0 / 5 |  | 0.542 vs 0.522 | +0.020 [-0.066, +0.110] | 4 / 1 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.518 vs 0.559 | -0.041 [-0.112, +0.035] | 0 / 5 |  | 0.535 vs 0.522 | +0.014 [-0.075, +0.104] | 4 / 1 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.506 vs 0.559 | -0.053 [-0.121, +0.018] | 0 / 5 |  | 0.538 vs 0.522 | +0.016 [-0.069, +0.101] | 3 / 2 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.483 vs 0.500 | -0.017 [-0.067, +0.034] | 3 / 2 |  | 0.519 vs 0.497 | +0.023 [-0.017, +0.062] | 4 / 1 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.521 vs 0.485 | +0.036 [-0.017, +0.090] | 3 / 2 |  | 0.524 vs 0.493 | +0.031 [-0.005, +0.069] | 4 / 1 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.471 vs 0.500 | -0.029 [-0.086, +0.028] | 4 / 1 |  | 0.471 vs 0.497 | -0.026 [-0.075, +0.024] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.518 vs 0.485 | +0.033 [-0.023, +0.087] | 4 / 1 |  | 0.480 vs 0.493 | -0.013 [-0.060, +0.032] | 3 / 2 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.509 vs 0.508 | +0.001 [-0.052, +0.053] | 3 / 2 |  | 0.522 vs 0.483 | +0.039 [-0.008, +0.086] | 4 / 1 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.489 vs 0.496 | -0.006 [-0.051, +0.041] | 2 / 3 |  | 0.498 vs 0.485 | +0.013 [-0.027, +0.050] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.484 vs 0.508 | -0.024 [-0.063, +0.015] | 3 / 2 |  | 0.495 vs 0.483 | +0.011 [-0.021, +0.048] | 4 / 1 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.504 vs 0.496 | +0.009 [-0.031, +0.051] | 3 / 2 |  | 0.492 vs 0.485 | +0.007 [-0.031, +0.044] | 3 / 2 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.512 vs 0.526 | -0.014 [-0.041, +0.013] | 1 / 4 |  | 0.537 vs 0.529 | +0.007 [-0.019, +0.033] | 3 / 2 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.513 vs 0.536 | -0.023 [-0.059, +0.012] | 0 / 5 |  | 0.531 vs 0.561 | -0.030 [-0.054, -0.007] | 1 / 4 | ✗ |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.521 vs 0.526 | -0.005 [-0.050, +0.039] | 1 / 4 |  | 0.513 vs 0.529 | -0.016 [-0.058, +0.024] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.496 vs 0.536 | -0.039 [-0.090, +0.010] | 0 / 5 |  | 0.507 vs 0.561 | -0.054 [-0.092, -0.016] | 1 / 4 | ✗ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.529 vs 0.550 | -0.021 [-0.053, +0.016] | 3 / 2 |  | 0.566 vs 0.569 | -0.003 [-0.022, +0.017] | 4 / 1 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.526 vs 0.537 | -0.011 [-0.042, +0.019] | 3 / 2 |  | 0.542 vs 0.559 | -0.017 [-0.042, +0.008] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.518 vs 0.550 | -0.031 [-0.073, +0.011] | 1 / 4 |  | 0.535 vs 0.569 | -0.033 [-0.066, -0.001] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.506 vs 0.537 | -0.031 [-0.067, +0.003] | 0 / 5 |  | 0.538 vs 0.559 | -0.022 [-0.052, +0.008] | 1 / 4 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.485 vs 0.500 | -0.015 [-0.062, +0.035] | 4 / 1 |  | 0.493 vs 0.497 | -0.004 [-0.039, +0.032] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.521 vs 0.483 | +0.038 [-0.012, +0.088] | 3 / 2 |  | 0.524 vs 0.519 | +0.005 [-0.030, +0.041] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.518 vs 0.471 | +0.047 [-0.007, +0.101] | 2 / 3 |  | 0.480 vs 0.471 | +0.008 [-0.036, +0.055] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.496 vs 0.508 | -0.012 [-0.058, +0.035] | 4 / 1 |  | 0.485 vs 0.483 | +0.002 [-0.043, +0.047] | 4 / 1 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.489 vs 0.509 | -0.020 [-0.069, +0.028] | 2 / 3 |  | 0.498 vs 0.522 | -0.024 [-0.062, +0.015] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.504 vs 0.484 | +0.021 [-0.030, +0.068] | 3 / 2 |  | 0.492 vs 0.495 | -0.003 [-0.040, +0.032] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.536 vs 0.526 | +0.010 [-0.026, +0.047] | 3 / 2 |  | 0.561 vs 0.529 | +0.032 [+0.003, +0.060] | 4 / 1 | ✓ |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.513 vs 0.512 | +0.001 [-0.028, +0.028] | 3 / 2 |  | 0.531 vs 0.537 | -0.006 [-0.028, +0.017] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.496 vs 0.521 | -0.024 [-0.066, +0.018] | 2 / 3 |  | 0.507 vs 0.513 | -0.006 [-0.041, +0.030] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.537 vs 0.550 | -0.013 [-0.050, +0.026] | 2 / 3 |  | 0.559 vs 0.569 | -0.010 [-0.036, +0.016] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.526 vs 0.529 | -0.003 [-0.039, +0.030] | 3 / 2 |  | 0.542 vs 0.566 | -0.024 [-0.052, +0.005] | 1 / 4 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.506 vs 0.518 | -0.012 [-0.036, +0.008] | 2 / 3 |  | 0.538 vs 0.535 | +0.002 [-0.023, +0.027] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.508 vs 0.500 | +0.008 [-0.037, +0.054] | 3 / 2 |  | 0.483 vs 0.497 | -0.014 [-0.057, +0.029] | 4 / 1 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.496 vs 0.485 | +0.010 [-0.037, +0.056] | 3 / 2 |  | 0.485 vs 0.493 | -0.008 [-0.044, +0.029] | 2 / 3 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.509 vs 0.483 | +0.026 [-0.017, +0.070] | 2 / 3 |  | 0.522 vs 0.519 | +0.002 [-0.035, +0.043] | 3 / 2 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.489 vs 0.521 | -0.032 [-0.083, +0.017] | 3 / 2 |  | 0.498 vs 0.524 | -0.026 [-0.069, +0.016] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.484 vs 0.471 | +0.012 [-0.043, +0.073] | 3 / 2 |  | 0.495 vs 0.471 | +0.024 [-0.021, +0.071] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.504 vs 0.518 | -0.013 [-0.063, +0.038] | 3 / 2 |  | 0.492 vs 0.480 | +0.012 [-0.042, +0.067] | 3 / 2 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.550 vs 0.526 | +0.024 [-0.013, +0.062] | 4 / 1 |  | 0.569 vs 0.529 | +0.040 [+0.012, +0.068] | 5 / 0 | ✓ |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.537 vs 0.536 | +0.001 [-0.033, +0.038] | 3 / 1 |  | 0.559 vs 0.561 | -0.002 [-0.028, +0.023] | 3 / 2 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.529 vs 0.512 | +0.017 [-0.015, +0.050] | 4 / 1 |  | 0.566 vs 0.537 | +0.029 [+0.004, +0.055] | 4 / 1 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.526 vs 0.513 | +0.013 [-0.019, +0.046] | 4 / 1 |  | 0.542 vs 0.531 | +0.011 [-0.019, +0.040] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.518 vs 0.521 | -0.002 [-0.041, +0.036] | 4 / 1 |  | 0.535 vs 0.513 | +0.023 [-0.016, +0.061] | 5 / 0 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.506 vs 0.496 | +0.010 [-0.038, +0.055] | 3 / 2 |  | 0.538 vs 0.507 | +0.030 [-0.006, +0.064] | 3 / 2 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.548 vs 0.559 | -0.011 [-0.073, +0.047] | single fits |  | 0.526 vs 0.522 | +0.004 [-0.066, +0.081] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.500 vs 0.526 | -0.026 [-0.083, +0.027] | 0 / 5 |  | 0.497 vs 0.529 | -0.032 [-0.099, +0.034] | 0 / 5 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.485 vs 0.536 | -0.050 [-0.115, +0.015] | 2 / 3 |  | 0.493 vs 0.561 | -0.069 [-0.139, -0.000] | 0 / 5 | ✗ |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.483 vs 0.512 | -0.029 [-0.095, +0.034] | 2 / 3 |  | 0.519 vs 0.537 | -0.017 [-0.091, +0.049] | 1 / 4 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.521 vs 0.513 | +0.009 [-0.052, +0.064] | 3 / 2 |  | 0.524 vs 0.531 | -0.007 [-0.074, +0.060] | 2 / 3 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.471 vs 0.521 | -0.049 [-0.113, +0.013] | 3 / 2 |  | 0.471 vs 0.513 | -0.042 [-0.112, +0.021] | 2 / 3 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.518 vs 0.496 | +0.022 [-0.047, +0.089] | 2 / 3 |  | 0.480 vs 0.507 | -0.028 [-0.105, +0.048] | 1 / 4 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.508 vs 0.550 | -0.042 [-0.104, +0.016] | 0 / 5 |  | 0.483 vs 0.569 | -0.086 [-0.158, -0.015] | 0 / 5 | ✗ |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.496 vs 0.537 | -0.041 [-0.109, +0.018] | 1 / 4 |  | 0.485 vs 0.559 | -0.074 [-0.146, -0.004] | 1 / 4 | ✗ |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.509 vs 0.529 | -0.020 [-0.089, +0.044] | 1 / 4 |  | 0.522 vs 0.566 | -0.044 [-0.124, +0.035] | 1 / 4 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.489 vs 0.526 | -0.036 [-0.104, +0.028] | 1 / 4 |  | 0.498 vs 0.542 | -0.044 [-0.120, +0.026] | 1 / 4 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.484 vs 0.518 | -0.034 [-0.091, +0.022] | 1 / 4 |  | 0.495 vs 0.535 | -0.041 [-0.106, +0.021] | 1 / 4 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.504 vs 0.506 | -0.001 [-0.066, +0.062] | 3 / 2 |  | 0.492 vs 0.538 | -0.046 [-0.120, +0.022] | 2 / 3 |  |

Marked, of 77 comparisons: balanced accuracy 0 ✓ and 1 ✗; AUC 3 ✓ and 6 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, Chardonnay

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.597 [0.537, 0.656] | 0.566 [0.491, 0.637] | 0.467 [0.396, 0.550] | 0.634 [0.575, 0.694] | 0.656 [0.589, 0.722] | 0.484 [0.419, 0.566] |
| CNN, mean pool | 0.523 [0.474, 0.571] | 0.540 [0.482, 0.595] | 0.469 [0.400, 0.548] | 0.610 [0.551, 0.666] | 0.634 [0.568, 0.696] | 0.516 [0.440, 0.602] |
| CNN, attention pool | 0.512 [0.461, 0.563] | 0.536 [0.481, 0.590] | 0.455 [0.390, 0.532] | 0.587 [0.531, 0.644] | 0.612 [0.544, 0.676] | 0.488 [0.417, 0.574] |
| CNN + ECA, mean pool | 0.546 [0.502, 0.589] | 0.586 [0.533, 0.638] | 0.512 [0.441, 0.590] | 0.600 [0.542, 0.658] | 0.620 [0.551, 0.684] | 0.491 [0.419, 0.577] |
| CNN + ECA, attention pool | 0.572 [0.522, 0.622] | 0.539 [0.480, 0.594] | 0.462 [0.393, 0.539] | 0.603 [0.546, 0.661] | 0.633 [0.568, 0.694] | 0.502 [0.428, 0.588] |
| CNN + CBAM, mean pool | 0.560 [0.505, 0.614] | 0.577 [0.518, 0.636] | 0.498 [0.429, 0.582] | 0.611 [0.555, 0.667] | 0.599 [0.532, 0.661] | 0.479 [0.409, 0.563] |
| CNN + CBAM, attention pool | 0.591 [0.538, 0.642] | 0.584 [0.525, 0.642] | 0.489 [0.422, 0.573] | 0.597 [0.540, 0.651] | 0.614 [0.548, 0.676] | 0.494 [0.422, 0.581] |
| small ResNet, mean pool | 0.589 [0.537, 0.642] | 0.571 [0.515, 0.626] | 0.495 [0.425, 0.580] | 0.611 [0.560, 0.663] | 0.597 [0.543, 0.648] | 0.476 [0.412, 0.554] |
| small ResNet, attention pool | 0.542 [0.495, 0.589] | 0.543 [0.496, 0.589] | 0.443 [0.384, 0.514] | 0.626 [0.578, 0.673] | 0.609 [0.555, 0.658] | 0.490 [0.427, 0.575] |
| small ResNet + ECA, mean pool | 0.590 [0.543, 0.636] | 0.559 [0.504, 0.612] | 0.478 [0.410, 0.553] | 0.628 [0.576, 0.679] | 0.617 [0.555, 0.674] | 0.516 [0.442, 0.597] |
| small ResNet + ECA, attention pool | 0.595 [0.542, 0.644] | 0.564 [0.508, 0.618] | 0.472 [0.406, 0.548] | 0.596 [0.539, 0.652] | 0.606 [0.538, 0.671] | 0.501 [0.427, 0.585] |
| small ResNet + CBAM, mean pool | 0.572 [0.517, 0.624] | 0.559 [0.502, 0.613] | 0.483 [0.414, 0.561] | 0.609 [0.554, 0.667] | 0.621 [0.553, 0.685] | 0.491 [0.422, 0.575] |
| small ResNet + CBAM, attention pool | 0.554 [0.504, 0.605] | 0.541 [0.481, 0.597] | 0.461 [0.397, 0.538] | 0.594 [0.538, 0.648] | 0.592 [0.525, 0.660] | 0.487 [0.414, 0.576] |

AUPRC chance: 0.352 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.523 vs 0.597 | -0.074 [-0.125, -0.022] | 0 / 5 | ✗ | 0.540 vs 0.566 | -0.026 [-0.065, +0.012] | 1 / 4 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.512 vs 0.597 | -0.084 [-0.133, -0.033] | 0 / 5 | ✗ | 0.536 vs 0.566 | -0.030 [-0.068, +0.008] | 0 / 5 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.546 vs 0.597 | -0.051 [-0.097, -0.001] | 0 / 5 | ✗ | 0.586 vs 0.566 | +0.020 [-0.021, +0.060] | 2 / 3 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.572 vs 0.597 | -0.024 [-0.077, +0.028] | 1 / 4 |  | 0.539 vs 0.566 | -0.027 [-0.068, +0.012] | 1 / 4 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.560 vs 0.597 | -0.037 [-0.081, +0.008] | 0 / 5 |  | 0.577 vs 0.566 | +0.011 [-0.034, +0.055] | 1 / 3 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.591 vs 0.597 | -0.005 [-0.058, +0.045] | 0 / 5 |  | 0.584 vs 0.566 | +0.018 [-0.031, +0.064] | 4 / 1 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.589 vs 0.597 | -0.008 [-0.061, +0.043] | 0 / 5 |  | 0.571 vs 0.566 | +0.005 [-0.038, +0.047] | 1 / 4 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.542 vs 0.597 | -0.055 [-0.100, -0.006] | 1 / 4 | ✗ | 0.543 vs 0.566 | -0.023 [-0.067, +0.022] | 1 / 4 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.590 vs 0.597 | -0.007 [-0.063, +0.046] | 0 / 5 |  | 0.559 vs 0.566 | -0.007 [-0.051, +0.038] | 1 / 4 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.595 vs 0.597 | -0.002 [-0.047, +0.043] | 0 / 5 |  | 0.564 vs 0.566 | -0.003 [-0.045, +0.039] | 1 / 4 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.572 vs 0.597 | -0.025 [-0.074, +0.027] | 2 / 3 |  | 0.559 vs 0.566 | -0.007 [-0.050, +0.033] | 2 / 3 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.554 vs 0.597 | -0.043 [-0.093, +0.008] | 0 / 5 |  | 0.541 vs 0.566 | -0.025 [-0.065, +0.011] | 2 / 3 |  |
| 1 | CNN, mean pool − logistic regression | RGB | 0.610 vs 0.634 | -0.024 [-0.066, +0.017] | 0 / 5 |  | 0.634 vs 0.656 | -0.022 [-0.063, +0.017] | 0 / 5 |  |
| 1 | CNN, attention pool − logistic regression | RGB | 0.587 vs 0.634 | -0.047 [-0.093, -0.003] | 0 / 5 | ✗ | 0.612 vs 0.656 | -0.044 [-0.086, -0.003] | 0 / 5 | ✗ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.600 vs 0.634 | -0.034 [-0.076, +0.011] | 0 / 5 |  | 0.620 vs 0.656 | -0.036 [-0.079, +0.004] | 0 / 5 |  |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.603 vs 0.634 | -0.031 [-0.073, +0.011] | 0 / 5 |  | 0.633 vs 0.656 | -0.023 [-0.060, +0.012] | 0 / 5 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.611 vs 0.634 | -0.023 [-0.074, +0.027] | 0 / 5 |  | 0.599 vs 0.656 | -0.057 [-0.105, -0.011] | 0 / 5 | ✗ |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.597 vs 0.634 | -0.037 [-0.090, +0.014] | 0 / 5 |  | 0.614 vs 0.656 | -0.042 [-0.091, +0.004] | 0 / 5 |  |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.611 vs 0.634 | -0.023 [-0.067, +0.021] | 0 / 5 |  | 0.597 vs 0.656 | -0.060 [-0.104, -0.014] | 0 / 5 | ✗ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.626 vs 0.634 | -0.008 [-0.058, +0.040] | 0 / 5 |  | 0.609 vs 0.656 | -0.048 [-0.087, -0.009] | 0 / 5 | ✗ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.628 vs 0.634 | -0.006 [-0.051, +0.038] | 0 / 5 |  | 0.617 vs 0.656 | -0.039 [-0.081, +0.001] | 0 / 5 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.596 vs 0.634 | -0.038 [-0.086, +0.008] | 0 / 5 |  | 0.606 vs 0.656 | -0.050 [-0.095, -0.008] | 0 / 5 | ✗ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.609 vs 0.634 | -0.024 [-0.070, +0.021] | 0 / 5 |  | 0.621 vs 0.656 | -0.035 [-0.077, +0.006] | 0 / 5 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.594 vs 0.634 | -0.040 [-0.086, +0.008] | 0 / 5 |  | 0.592 vs 0.656 | -0.064 [-0.112, -0.016] | 0 / 5 | ✗ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.546 vs 0.523 | +0.023 [-0.015, +0.061] | 1 / 4 |  | 0.586 vs 0.540 | +0.046 [+0.025, +0.066] | 4 / 1 | ✓ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.572 vs 0.512 | +0.060 [+0.017, +0.102] | 4 / 1 | ✓ | 0.539 vs 0.536 | +0.003 [-0.021, +0.025] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.560 vs 0.523 | +0.037 [-0.009, +0.083] | 2 / 3 |  | 0.577 vs 0.540 | +0.037 [+0.002, +0.070] | 4 / 1 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.591 vs 0.512 | +0.079 [+0.031, +0.127] | 4 / 1 | ✓ | 0.584 vs 0.536 | +0.048 [+0.014, +0.080] | 5 / 0 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.590 vs 0.589 | +0.000 [-0.042, +0.041] | 2 / 3 |  | 0.559 vs 0.571 | -0.012 [-0.036, +0.011] | 1 / 4 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.595 vs 0.542 | +0.053 [+0.018, +0.089] | 1 / 4 |  | 0.564 vs 0.543 | +0.020 [-0.001, +0.041] | 4 / 1 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.572 vs 0.589 | -0.017 [-0.050, +0.015] | 3 / 2 |  | 0.559 vs 0.571 | -0.012 [-0.031, +0.007] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.554 vs 0.542 | +0.012 [-0.025, +0.050] | 3 / 2 |  | 0.541 vs 0.543 | -0.002 [-0.029, +0.023] | 3 / 2 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.600 vs 0.610 | -0.009 [-0.025, +0.003] | 0 / 5 |  | 0.620 vs 0.634 | -0.014 [-0.026, -0.002] | 1 / 4 | ✗ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.603 vs 0.587 | +0.017 [-0.010, +0.045] | 2 / 3 |  | 0.633 vs 0.612 | +0.021 [+0.002, +0.041] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.611 vs 0.610 | +0.002 [-0.040, +0.040] | 1 / 4 |  | 0.599 vs 0.634 | -0.034 [-0.066, -0.004] | 0 / 5 | ✗ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.597 vs 0.587 | +0.010 [-0.029, +0.048] | 2 / 3 |  | 0.614 vs 0.612 | +0.002 [-0.025, +0.030] | 3 / 2 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.628 vs 0.611 | +0.017 [-0.010, +0.046] | 4 / 1 |  | 0.617 vs 0.597 | +0.020 [-0.007, +0.047] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.596 vs 0.626 | -0.030 [-0.075, +0.012] | 3 / 2 |  | 0.606 vs 0.609 | -0.002 [-0.032, +0.026] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.609 vs 0.611 | -0.002 [-0.039, +0.036] | 3 / 2 |  | 0.621 vs 0.597 | +0.025 [-0.008, +0.059] | 5 / 0 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.594 vs 0.626 | -0.031 [-0.069, +0.006] | 3 / 2 |  | 0.592 vs 0.609 | -0.016 [-0.049, +0.017] | 2 / 2 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.512 vs 0.523 | -0.011 [-0.048, +0.025] | 1 / 4 |  | 0.536 vs 0.540 | -0.004 [-0.026, +0.016] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.572 vs 0.546 | +0.026 [-0.021, +0.070] | 5 / 0 |  | 0.539 vs 0.586 | -0.047 [-0.067, -0.028] | 0 / 5 | ✗ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.591 vs 0.560 | +0.032 [-0.011, +0.071] | 2 / 3 |  | 0.584 vs 0.577 | +0.007 [-0.024, +0.038] | 4 / 1 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.542 vs 0.589 | -0.047 [-0.089, -0.006] | 2 / 3 |  | 0.543 vs 0.571 | -0.028 [-0.056, +0.001] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.595 vs 0.590 | +0.006 [-0.036, +0.044] | 3 / 2 |  | 0.564 vs 0.559 | +0.004 [-0.013, +0.022] | 4 / 1 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.554 vs 0.572 | -0.018 [-0.056, +0.023] | 2 / 3 |  | 0.541 vs 0.559 | -0.018 [-0.038, +0.003] | 2 / 3 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.587 vs 0.610 | -0.023 [-0.050, +0.004] | 0 / 5 |  | 0.612 vs 0.634 | -0.022 [-0.036, -0.008] | 1 / 4 | ✗ |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.603 vs 0.600 | +0.003 [-0.015, +0.022] | 3 / 2 |  | 0.633 vs 0.620 | +0.013 [-0.010, +0.039] | 3 / 2 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.597 vs 0.611 | -0.015 [-0.048, +0.020] | 4 / 1 |  | 0.614 vs 0.599 | +0.015 [-0.006, +0.035] | 4 / 1 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.626 vs 0.611 | +0.014 [-0.015, +0.044] | 4 / 1 |  | 0.609 vs 0.597 | +0.012 [-0.012, +0.037] | 3 / 2 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.596 vs 0.628 | -0.032 [-0.071, +0.006] | 2 / 3 |  | 0.606 vs 0.617 | -0.011 [-0.031, +0.009] | 2 / 3 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.594 vs 0.609 | -0.015 [-0.047, +0.014] | 4 / 1 |  | 0.592 vs 0.621 | -0.029 [-0.056, -0.003] | 1 / 4 | ✗ |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.589 vs 0.523 | +0.066 [+0.025, +0.110] | 3 / 2 |  | 0.571 vs 0.540 | +0.030 [+0.008, +0.054] | 5 / 0 | ✓ |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.542 vs 0.512 | +0.030 [-0.002, +0.059] | 4 / 1 |  | 0.543 vs 0.536 | +0.007 [-0.013, +0.028] | 3 / 2 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.590 vs 0.546 | +0.044 [-0.000, +0.085] | 3 / 2 |  | 0.559 vs 0.586 | -0.027 [-0.049, -0.006] | 1 / 4 | ✗ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.595 vs 0.572 | +0.023 [-0.014, +0.060] | 3 / 2 |  | 0.564 vs 0.539 | +0.024 [+0.004, +0.045] | 4 / 1 | ✓ |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.572 vs 0.560 | +0.012 [-0.032, +0.056] | 3 / 2 |  | 0.559 vs 0.577 | -0.018 [-0.055, +0.017] | 2 / 3 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.554 vs 0.591 | -0.037 [-0.080, +0.008] | 1 / 4 |  | 0.541 vs 0.584 | -0.043 [-0.073, -0.013] | 1 / 4 | ✗ |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.611 vs 0.610 | +0.001 [-0.031, +0.034] | 0 / 5 |  | 0.597 vs 0.634 | -0.037 [-0.070, -0.004] | 0 / 5 | ✗ |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.626 vs 0.587 | +0.039 [-0.003, +0.078] | 3 / 2 |  | 0.609 vs 0.612 | -0.004 [-0.031, +0.025] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.628 vs 0.600 | +0.028 [-0.007, +0.060] | 4 / 1 |  | 0.617 vs 0.620 | -0.003 [-0.025, +0.019] | 3 / 2 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.596 vs 0.603 | -0.008 [-0.041, +0.025] | 2 / 3 |  | 0.606 vs 0.633 | -0.027 [-0.052, -0.004] | 1 / 4 | ✗ |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.609 vs 0.611 | -0.002 [-0.029, +0.027] | 3 / 2 |  | 0.621 vs 0.599 | +0.022 [-0.004, +0.050] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.594 vs 0.597 | -0.002 [-0.032, +0.027] | 2 / 3 |  | 0.592 vs 0.614 | -0.022 [-0.051, +0.007] | 2 / 3 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.597 vs 0.634 | -0.037 [-0.091, +0.016] | single fits |  | 0.566 vs 0.656 | -0.090 [-0.149, -0.030] | single fits | ✗ |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.523 vs 0.610 | -0.087 [-0.138, -0.034] | 0 / 5 | ✗ | 0.540 vs 0.634 | -0.093 [-0.142, -0.044] | 0 / 5 | ✗ |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.512 vs 0.587 | -0.075 [-0.126, -0.020] | 0 / 5 | ✗ | 0.536 vs 0.612 | -0.076 [-0.124, -0.028] | 0 / 5 | ✗ |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.546 vs 0.600 | -0.054 [-0.105, -0.003] | 1 / 4 | ✗ | 0.586 vs 0.620 | -0.033 [-0.077, +0.012] | 0 / 5 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.572 vs 0.603 | -0.031 [-0.083, +0.019] | 1 / 4 |  | 0.539 vs 0.633 | -0.094 [-0.143, -0.045] | 0 / 5 | ✗ |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.560 vs 0.611 | -0.052 [-0.099, -0.002] | 2 / 3 |  | 0.577 vs 0.599 | -0.022 [-0.069, +0.025] | 1 / 4 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.591 vs 0.597 | -0.005 [-0.052, +0.043] | 1 / 4 |  | 0.584 vs 0.614 | -0.030 [-0.076, +0.016] | 0 / 5 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.589 vs 0.611 | -0.022 [-0.073, +0.032] | 2 / 3 |  | 0.571 vs 0.597 | -0.026 [-0.071, +0.019] | 0 / 5 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.542 vs 0.626 | -0.083 [-0.133, -0.037] | 0 / 5 | ✗ | 0.543 vs 0.609 | -0.066 [-0.103, -0.027] | 0 / 5 | ✗ |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.590 vs 0.628 | -0.039 [-0.086, +0.011] | 0 / 5 |  | 0.559 vs 0.617 | -0.058 [-0.096, -0.017] | 0 / 5 | ✗ |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.595 vs 0.596 | -0.001 [-0.049, +0.047] | 1 / 4 |  | 0.564 vs 0.606 | -0.043 [-0.088, +0.003] | 1 / 4 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.572 vs 0.609 | -0.038 [-0.091, +0.016] | 3 / 2 |  | 0.559 vs 0.621 | -0.062 [-0.111, -0.013] | 0 / 5 | ✗ |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.554 vs 0.594 | -0.040 [-0.085, +0.006] | 0 / 5 |  | 0.541 vs 0.592 | -0.052 [-0.096, -0.010] | 1 / 4 | ✗ |

Marked, of 77 comparisons: balanced accuracy 2 ✓ and 9 ✗; AUC 5 ✓ and 23 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, Vidal

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.538 [0.476, 0.601] | 0.566 [0.492, 0.636] | 0.745 [0.702, 0.790] | 0.528 [0.461, 0.589] | 0.607 [0.533, 0.674] | 0.793 [0.750, 0.833] |
| CNN, mean pool | 0.518 [0.467, 0.570] | 0.542 [0.483, 0.599] | 0.724 [0.685, 0.774] | 0.515 [0.461, 0.569] | 0.512 [0.455, 0.565] | 0.736 [0.697, 0.776] |
| CNN, attention pool | 0.493 [0.441, 0.541] | 0.538 [0.484, 0.589] | 0.720 [0.685, 0.767] | 0.526 [0.474, 0.578] | 0.511 [0.457, 0.562] | 0.729 [0.691, 0.769] |
| CNN + ECA, mean pool | 0.486 [0.443, 0.531] | 0.559 [0.515, 0.602] | 0.731 [0.698, 0.777] | 0.505 [0.450, 0.558] | 0.532 [0.474, 0.590] | 0.747 [0.709, 0.786] |
| CNN + ECA, attention pool | 0.510 [0.466, 0.554] | 0.535 [0.483, 0.583] | 0.719 [0.681, 0.770] | 0.504 [0.453, 0.555] | 0.544 [0.486, 0.599] | 0.746 [0.709, 0.786] |
| CNN + CBAM, mean pool | 0.549 [0.503, 0.594] | 0.574 [0.521, 0.623] | 0.739 [0.702, 0.787] | 0.573 [0.518, 0.628] | 0.565 [0.510, 0.623] | 0.762 [0.722, 0.803] |
| CNN + CBAM, attention pool | 0.480 [0.437, 0.526] | 0.519 [0.475, 0.560] | 0.729 [0.700, 0.760] | 0.533 [0.485, 0.584] | 0.561 [0.506, 0.615] | 0.762 [0.726, 0.800] |
| small ResNet, mean pool | 0.546 [0.490, 0.600] | 0.577 [0.517, 0.635] | 0.752 [0.708, 0.802] | 0.500 [0.454, 0.546] | 0.524 [0.466, 0.576] | 0.742 [0.702, 0.781] |
| small ResNet, attention pool | 0.495 [0.445, 0.544] | 0.529 [0.472, 0.584] | 0.725 [0.686, 0.767] | 0.494 [0.449, 0.536] | 0.529 [0.473, 0.581] | 0.739 [0.698, 0.780] |
| small ResNet + ECA, mean pool | 0.561 [0.509, 0.612] | 0.587 [0.532, 0.644] | 0.768 [0.728, 0.814] | 0.521 [0.470, 0.571] | 0.508 [0.448, 0.563] | 0.740 [0.700, 0.778] |
| small ResNet + ECA, attention pool | 0.500 [0.456, 0.547] | 0.524 [0.477, 0.568] | 0.711 [0.681, 0.752] | 0.504 [0.452, 0.555] | 0.504 [0.447, 0.556] | 0.727 [0.687, 0.767] |
| small ResNet + CBAM, mean pool | 0.528 [0.480, 0.575] | 0.543 [0.494, 0.592] | 0.724 [0.693, 0.771] | 0.539 [0.486, 0.591] | 0.537 [0.477, 0.590] | 0.748 [0.711, 0.787] |
| small ResNet + CBAM, attention pool | 0.510 [0.473, 0.547] | 0.489 [0.444, 0.528] | 0.701 [0.674, 0.738] | 0.513 [0.462, 0.567] | 0.505 [0.449, 0.557] | 0.728 [0.687, 0.771] |

AUPRC chance: 0.692 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.518 vs 0.538 | -0.020 [-0.091, +0.048] | 1 / 4 |  | 0.542 vs 0.566 | -0.024 [-0.091, +0.043] | 2 / 3 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.493 vs 0.538 | -0.045 [-0.109, +0.018] | 1 / 4 |  | 0.538 vs 0.566 | -0.027 [-0.088, +0.032] | 2 / 3 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.486 vs 0.538 | -0.052 [-0.117, +0.010] | 1 / 4 |  | 0.559 vs 0.566 | -0.007 [-0.067, +0.051] | 1 / 4 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.510 vs 0.538 | -0.028 [-0.093, +0.037] | 0 / 5 |  | 0.535 vs 0.566 | -0.031 [-0.090, +0.029] | 0 / 5 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.549 vs 0.538 | +0.011 [-0.046, +0.071] | 1 / 4 |  | 0.574 vs 0.566 | +0.008 [-0.051, +0.069] | 2 / 3 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.480 vs 0.538 | -0.058 [-0.121, +0.001] | 0 / 5 |  | 0.519 vs 0.566 | -0.047 [-0.107, +0.013] | 0 / 5 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.546 vs 0.538 | +0.008 [-0.058, +0.074] | 2 / 3 |  | 0.577 vs 0.566 | +0.011 [-0.052, +0.077] | 3 / 2 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.495 vs 0.538 | -0.043 [-0.110, +0.025] | 0 / 5 |  | 0.529 vs 0.566 | -0.037 [-0.099, +0.028] | 0 / 5 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.561 vs 0.538 | +0.023 [-0.041, +0.087] | 3 / 1 |  | 0.587 vs 0.566 | +0.021 [-0.040, +0.084] | 3 / 2 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.500 vs 0.538 | -0.038 [-0.100, +0.024] | 0 / 5 |  | 0.524 vs 0.566 | -0.042 [-0.100, +0.015] | 1 / 4 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.528 vs 0.538 | -0.009 [-0.075, +0.053] | 1 / 4 |  | 0.543 vs 0.566 | -0.023 [-0.081, +0.035] | 1 / 4 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.510 vs 0.538 | -0.028 [-0.092, +0.034] | 0 / 5 |  | 0.489 vs 0.566 | -0.077 [-0.135, -0.021] | 0 / 5 | ✗ |
| 1 | CNN, mean pool − logistic regression | RGB | 0.515 vs 0.528 | -0.013 [-0.064, +0.039] | 0 / 5 |  | 0.512 vs 0.607 | -0.095 [-0.137, -0.050] | 0 / 5 | ✗ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.526 vs 0.528 | -0.002 [-0.052, +0.054] | 1 / 4 |  | 0.511 vs 0.607 | -0.096 [-0.138, -0.054] | 0 / 5 | ✗ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.505 vs 0.528 | -0.022 [-0.072, +0.030] | 0 / 5 |  | 0.532 vs 0.607 | -0.075 [-0.116, -0.034] | 0 / 5 | ✗ |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.504 vs 0.528 | -0.024 [-0.075, +0.029] | 1 / 4 |  | 0.544 vs 0.607 | -0.063 [-0.102, -0.024] | 0 / 5 | ✗ |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.573 vs 0.528 | +0.045 [-0.008, +0.101] | 3 / 2 |  | 0.565 vs 0.607 | -0.042 [-0.086, +0.004] | 0 / 5 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.533 vs 0.528 | +0.006 [-0.048, +0.058] | 2 / 3 |  | 0.561 vs 0.607 | -0.046 [-0.091, -0.001] | 0 / 5 | ✗ |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.500 vs 0.528 | -0.027 [-0.084, +0.030] | 0 / 5 |  | 0.524 vs 0.607 | -0.082 [-0.124, -0.041] | 0 / 5 | ✗ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.494 vs 0.528 | -0.034 [-0.093, +0.027] | 1 / 4 |  | 0.529 vs 0.607 | -0.078 [-0.121, -0.032] | 0 / 5 | ✗ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.521 vs 0.528 | -0.007 [-0.060, +0.045] | 0 / 5 |  | 0.508 vs 0.607 | -0.099 [-0.142, -0.055] | 0 / 5 | ✗ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.504 vs 0.528 | -0.024 [-0.077, +0.031] | 0 / 5 |  | 0.504 vs 0.607 | -0.103 [-0.147, -0.058] | 0 / 5 | ✗ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.539 vs 0.528 | +0.011 [-0.042, +0.066] | 1 / 4 |  | 0.537 vs 0.607 | -0.070 [-0.112, -0.029] | 0 / 5 | ✗ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.513 vs 0.528 | -0.015 [-0.064, +0.040] | 2 / 3 |  | 0.505 vs 0.607 | -0.102 [-0.145, -0.056] | 0 / 5 | ✗ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.486 vs 0.518 | -0.032 [-0.074, +0.008] | 3 / 2 |  | 0.559 vs 0.542 | +0.016 [-0.009, +0.042] | 3 / 2 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.510 vs 0.493 | +0.017 [-0.021, +0.053] | 3 / 2 |  | 0.535 vs 0.538 | -0.003 [-0.029, +0.023] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.549 vs 0.518 | +0.032 [-0.018, +0.080] | 2 / 3 |  | 0.574 vs 0.542 | +0.031 [-0.008, +0.070] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.480 vs 0.493 | -0.013 [-0.046, +0.019] | 3 / 2 |  | 0.519 vs 0.538 | -0.019 [-0.047, +0.007] | 2 / 3 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.561 vs 0.546 | +0.015 [-0.016, +0.049] | 3 / 2 |  | 0.587 vs 0.577 | +0.010 [-0.014, +0.036] | 4 / 1 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.500 vs 0.495 | +0.005 [-0.026, +0.037] | 1 / 4 |  | 0.524 vs 0.529 | -0.005 [-0.030, +0.019] | 2 / 3 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.528 vs 0.546 | -0.017 [-0.061, +0.025] | 2 / 3 |  | 0.543 vs 0.577 | -0.034 [-0.067, +0.000] | 1 / 4 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.510 vs 0.495 | +0.015 [-0.028, +0.058] | 0 / 5 |  | 0.489 vs 0.529 | -0.040 [-0.076, -0.004] | 1 / 4 | ✗ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.505 vs 0.515 | -0.009 [-0.034, +0.015] | 4 / 1 |  | 0.532 vs 0.512 | +0.020 [+0.003, +0.038] | 4 / 1 | ✓ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.504 vs 0.526 | -0.022 [-0.050, +0.004] | 3 / 2 |  | 0.544 vs 0.511 | +0.033 [+0.012, +0.057] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.573 vs 0.515 | +0.059 [+0.012, +0.107] | 5 / 0 | ✓ | 0.565 vs 0.512 | +0.053 [+0.017, +0.091] | 5 / 0 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.533 vs 0.526 | +0.007 [-0.024, +0.040] | 3 / 2 |  | 0.561 vs 0.511 | +0.051 [+0.022, +0.082] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.521 vs 0.500 | +0.020 [-0.009, +0.052] | 3 / 2 |  | 0.508 vs 0.524 | -0.016 [-0.037, +0.004] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.504 vs 0.494 | +0.010 [-0.021, +0.043] | 0 / 5 |  | 0.504 vs 0.529 | -0.025 [-0.042, -0.008] | 1 / 4 | ✗ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.539 vs 0.500 | +0.038 [+0.004, +0.076] | 5 / 0 | ✓ | 0.537 vs 0.524 | +0.012 [-0.006, +0.030] | 3 / 2 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.513 vs 0.494 | +0.019 [-0.013, +0.056] | 3 / 2 |  | 0.505 vs 0.529 | -0.024 [-0.048, -0.002] | 0 / 5 | ✗ |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.493 vs 0.518 | -0.025 [-0.069, +0.017] | 3 / 2 |  | 0.538 vs 0.542 | -0.004 [-0.030, +0.023] | 3 / 2 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.510 vs 0.486 | +0.024 [-0.006, +0.056] | 1 / 4 |  | 0.535 vs 0.559 | -0.023 [-0.051, +0.002] | 1 / 4 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.480 vs 0.549 | -0.069 [-0.117, -0.022] | 0 / 5 | ✗ | 0.519 vs 0.574 | -0.055 [-0.084, -0.026] | 0 / 5 | ✗ |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.495 vs 0.546 | -0.051 [-0.095, -0.003] | 2 / 3 |  | 0.529 vs 0.577 | -0.048 [-0.079, -0.018] | 0 / 5 | ✗ |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.500 vs 0.561 | -0.061 [-0.100, -0.024] | 1 / 4 | ✗ | 0.524 vs 0.587 | -0.063 [-0.094, -0.035] | 0 / 5 | ✗ |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.510 vs 0.528 | -0.018 [-0.059, +0.025] | 2 / 3 |  | 0.489 vs 0.543 | -0.055 [-0.084, -0.024] | 0 / 5 | ✗ |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.526 vs 0.515 | +0.012 [-0.011, +0.035] | 4 / 1 |  | 0.511 vs 0.512 | -0.001 [-0.023, +0.019] | 3 / 2 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.504 vs 0.505 | -0.001 [-0.035, +0.032] | 3 / 2 |  | 0.544 vs 0.532 | +0.012 [-0.004, +0.029] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.533 vs 0.573 | -0.040 [-0.074, -0.007] | 2 / 3 |  | 0.561 vs 0.565 | -0.004 [-0.033, +0.025] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.494 vs 0.500 | -0.006 [-0.034, +0.022] | 4 / 1 |  | 0.529 vs 0.524 | +0.005 [-0.017, +0.028] | 4 / 1 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.504 vs 0.521 | -0.017 [-0.044, +0.013] | 3 / 2 |  | 0.504 vs 0.508 | -0.004 [-0.018, +0.010] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.513 vs 0.539 | -0.025 [-0.053, -0.001] | 3 / 2 |  | 0.505 vs 0.537 | -0.032 [-0.051, -0.013] | 1 / 4 | ✗ |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.546 vs 0.518 | +0.028 [-0.016, +0.072] | 3 / 2 |  | 0.577 vs 0.542 | +0.035 [+0.003, +0.067] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.495 vs 0.493 | +0.002 [-0.038, +0.043] | 3 / 2 |  | 0.529 vs 0.538 | -0.010 [-0.037, +0.017] | 2 / 3 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.561 vs 0.486 | +0.075 [+0.032, +0.122] | 4 / 1 | ✓ | 0.587 vs 0.559 | +0.029 [-0.002, +0.058] | 4 / 1 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.500 vs 0.510 | -0.009 [-0.046, +0.027] | 2 / 3 |  | 0.524 vs 0.535 | -0.011 [-0.036, +0.011] | 1 / 4 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.528 vs 0.549 | -0.021 [-0.066, +0.022] | 2 / 3 |  | 0.543 vs 0.574 | -0.030 [-0.060, -0.002] | 1 / 4 | ✗ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.510 vs 0.480 | +0.030 [-0.010, +0.071] | 3 / 2 |  | 0.489 vs 0.519 | -0.030 [-0.057, -0.002] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.500 vs 0.515 | -0.014 [-0.053, +0.026] | 3 / 2 |  | 0.524 vs 0.512 | +0.012 [-0.012, +0.036] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.494 vs 0.526 | -0.032 [-0.071, +0.003] | 2 / 3 |  | 0.529 vs 0.511 | +0.019 [-0.004, +0.042] | 4 / 1 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.521 vs 0.505 | +0.015 [-0.012, +0.040] | 1 / 4 |  | 0.508 vs 0.532 | -0.024 [-0.044, -0.003] | 1 / 4 | ✗ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.504 vs 0.504 | +0.000 [-0.034, +0.034] | 2 / 3 |  | 0.504 vs 0.544 | -0.040 [-0.061, -0.018] | 1 / 4 | ✗ |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.539 vs 0.573 | -0.035 [-0.081, +0.010] | 2 / 3 |  | 0.537 vs 0.565 | -0.029 [-0.066, +0.006] | 1 / 4 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.513 vs 0.533 | -0.020 [-0.053, +0.010] | 2 / 3 |  | 0.505 vs 0.561 | -0.056 [-0.088, -0.026] | 0 / 5 | ✗ |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.538 vs 0.528 | +0.010 [-0.050, +0.074] | single fits |  | 0.566 vs 0.607 | -0.041 [-0.110, +0.034] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.518 vs 0.515 | +0.003 [-0.057, +0.063] | 4 / 1 |  | 0.542 vs 0.512 | +0.030 [-0.027, +0.088] | 3 / 2 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.493 vs 0.526 | -0.033 [-0.089, +0.022] | 2 / 3 |  | 0.538 vs 0.511 | +0.028 [-0.024, +0.081] | 4 / 1 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.486 vs 0.505 | -0.019 [-0.071, +0.033] | 3 / 2 |  | 0.559 vs 0.532 | +0.026 [-0.014, +0.073] | 5 / 0 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.510 vs 0.504 | +0.006 [-0.049, +0.061] | 3 / 2 |  | 0.535 vs 0.544 | -0.009 [-0.060, +0.042] | 2 / 3 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.549 vs 0.573 | -0.024 [-0.078, +0.030] | 2 / 3 |  | 0.574 vs 0.565 | +0.008 [-0.043, +0.057] | 2 / 3 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.480 vs 0.533 | -0.053 [-0.108, +0.002] | 1 / 4 |  | 0.519 vs 0.561 | -0.042 [-0.093, +0.007] | 1 / 4 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.546 vs 0.500 | +0.045 [-0.015, +0.106] | 4 / 1 |  | 0.577 vs 0.524 | +0.053 [-0.011, +0.113] | 5 / 0 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.495 vs 0.494 | +0.001 [-0.049, +0.052] | 2 / 3 |  | 0.529 vs 0.529 | -0.000 [-0.055, +0.053] | 2 / 3 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.561 vs 0.521 | +0.040 [-0.018, +0.098] | 4 / 1 |  | 0.587 vs 0.508 | +0.079 [+0.023, +0.135] | 5 / 0 | ✓ |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.500 vs 0.504 | -0.004 [-0.049, +0.044] | 2 / 3 |  | 0.524 vs 0.504 | +0.020 [-0.030, +0.068] | 3 / 2 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.528 vs 0.539 | -0.010 [-0.056, +0.035] | 3 / 2 |  | 0.543 vs 0.537 | +0.007 [-0.045, +0.058] | 3 / 2 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.510 vs 0.513 | -0.003 [-0.056, +0.047] | 1 / 4 |  | 0.489 vs 0.505 | -0.016 [-0.063, +0.030] | 2 / 3 |  |

Marked, of 77 comparisons: balanced accuracy 3 ✓ and 2 ✗; AUC 4 ✓ and 24 ✗. Chance alone would put about 3.9 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, pooled, all 998 leaves

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.663 [0.643, 0.684] | 0.724 [0.705, 0.742] | 0.808 [0.792, 0.825] | 0.641 [0.619, 0.664] | 0.683 [0.660, 0.706] | 0.792 [0.775, 0.811] |
| variety-only rule | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] |
| CNN, mean pool | 0.693 [0.674, 0.710] | 0.748 [0.732, 0.764] | 0.836 [0.825, 0.848] | 0.671 [0.652, 0.689] | 0.742 [0.728, 0.757] | 0.832 [0.823, 0.842] |
| CNN, attention pool | 0.677 [0.660, 0.694] | 0.748 [0.732, 0.763] | 0.834 [0.823, 0.845] | 0.669 [0.650, 0.688] | 0.747 [0.732, 0.762] | 0.838 [0.827, 0.849] |
| CNN + ECA, mean pool | 0.685 [0.670, 0.701] | 0.752 [0.737, 0.766] | 0.836 [0.827, 0.846] | 0.672 [0.652, 0.691] | 0.752 [0.738, 0.767] | 0.837 [0.827, 0.848] |
| CNN + ECA, attention pool | 0.683 [0.665, 0.701] | 0.741 [0.726, 0.756] | 0.826 [0.816, 0.838] | 0.674 [0.654, 0.693] | 0.748 [0.734, 0.763] | 0.835 [0.825, 0.847] |
| CNN + CBAM, mean pool | 0.702 [0.684, 0.720] | 0.763 [0.748, 0.778] | 0.845 [0.835, 0.858] | 0.676 [0.655, 0.696] | 0.753 [0.738, 0.768] | 0.838 [0.826, 0.853] |
| CNN + CBAM, attention pool | 0.699 [0.679, 0.719] | 0.763 [0.748, 0.778] | 0.845 [0.836, 0.856] | 0.676 [0.657, 0.695] | 0.755 [0.741, 0.769] | 0.844 [0.833, 0.856] |
| small ResNet, mean pool | 0.691 [0.673, 0.709] | 0.755 [0.739, 0.771] | 0.836 [0.825, 0.848] | 0.671 [0.651, 0.690] | 0.738 [0.723, 0.753] | 0.832 [0.821, 0.844] |
| small ResNet, attention pool | 0.686 [0.667, 0.704] | 0.752 [0.737, 0.767] | 0.839 [0.828, 0.849] | 0.671 [0.653, 0.690] | 0.744 [0.730, 0.759] | 0.837 [0.826, 0.847] |
| small ResNet + ECA, mean pool | 0.691 [0.672, 0.708] | 0.755 [0.738, 0.771] | 0.842 [0.832, 0.852] | 0.678 [0.660, 0.696] | 0.745 [0.731, 0.760] | 0.834 [0.824, 0.845] |
| small ResNet + ECA, attention pool | 0.668 [0.651, 0.687] | 0.747 [0.731, 0.762] | 0.835 [0.824, 0.847] | 0.676 [0.657, 0.694] | 0.747 [0.733, 0.761] | 0.837 [0.827, 0.848] |
| small ResNet + CBAM, mean pool | 0.690 [0.671, 0.708] | 0.754 [0.738, 0.769] | 0.844 [0.834, 0.854] | 0.667 [0.648, 0.684] | 0.747 [0.733, 0.762] | 0.837 [0.826, 0.849] |
| small ResNet + CBAM, attention pool | 0.689 [0.670, 0.708] | 0.760 [0.746, 0.774] | 0.842 [0.833, 0.853] | 0.681 [0.664, 0.699] | 0.755 [0.741, 0.770] | 0.841 [0.831, 0.852] |

AUPRC chance: 0.638 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **1b** against the variety-only rule (pooled sets); **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.693 vs 0.663 | +0.030 [+0.007, +0.052] | 5 / 0 | ✓ | 0.748 vs 0.724 | +0.025 [+0.011, +0.039] | 5 / 0 | ✓ |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.677 vs 0.663 | +0.014 [-0.009, +0.036] | 3 / 2 |  | 0.748 vs 0.724 | +0.024 [+0.009, +0.039] | 5 / 0 | ✓ |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.685 vs 0.663 | +0.022 [-0.000, +0.042] | 2 / 3 |  | 0.752 vs 0.724 | +0.028 [+0.014, +0.043] | 3 / 2 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.683 vs 0.663 | +0.020 [-0.003, +0.042] | 2 / 3 |  | 0.741 vs 0.724 | +0.017 [+0.004, +0.031] | 3 / 2 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.702 vs 0.663 | +0.039 [+0.016, +0.062] | 5 / 0 | ✓ | 0.763 vs 0.724 | +0.040 [+0.024, +0.056] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.699 vs 0.663 | +0.036 [+0.013, +0.057] | 5 / 0 | ✓ | 0.763 vs 0.724 | +0.039 [+0.025, +0.055] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.691 vs 0.663 | +0.028 [+0.005, +0.051] | 5 / 0 | ✓ | 0.755 vs 0.724 | +0.031 [+0.018, +0.045] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.686 vs 0.663 | +0.023 [-0.000, +0.045] | 2 / 3 |  | 0.752 vs 0.724 | +0.028 [+0.013, +0.043] | 3 / 2 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.691 vs 0.663 | +0.027 [+0.003, +0.051] | 4 / 1 | ✓ | 0.755 vs 0.724 | +0.031 [+0.017, +0.046] | 4 / 1 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.668 vs 0.663 | +0.005 [-0.017, +0.027] | 3 / 2 |  | 0.747 vs 0.724 | +0.024 [+0.009, +0.037] | 4 / 1 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.690 vs 0.663 | +0.026 [+0.003, +0.048] | 4 / 1 | ✓ | 0.754 vs 0.724 | +0.031 [+0.016, +0.046] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.689 vs 0.663 | +0.026 [+0.001, +0.049] | 4 / 1 | ✓ | 0.760 vs 0.724 | +0.037 [+0.022, +0.051] | 5 / 0 | ✓ |
| 1 | CNN, mean pool − logistic regression | RGB | 0.671 vs 0.641 | +0.030 [+0.006, +0.053] | 5 / 0 | ✓ | 0.742 vs 0.683 | +0.060 [+0.041, +0.077] | 5 / 0 | ✓ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.669 vs 0.641 | +0.028 [+0.004, +0.052] | 5 / 0 | ✓ | 0.747 vs 0.683 | +0.064 [+0.045, +0.081] | 5 / 0 | ✓ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.672 vs 0.641 | +0.031 [+0.006, +0.054] | 5 / 0 | ✓ | 0.752 vs 0.683 | +0.070 [+0.051, +0.087] | 5 / 0 | ✓ |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.674 vs 0.641 | +0.033 [+0.007, +0.058] | 5 / 0 | ✓ | 0.748 vs 0.683 | +0.065 [+0.046, +0.084] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.676 vs 0.641 | +0.035 [+0.010, +0.061] | 5 / 0 | ✓ | 0.753 vs 0.683 | +0.070 [+0.051, +0.089] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.676 vs 0.641 | +0.035 [+0.010, +0.061] | 4 / 1 | ✓ | 0.755 vs 0.683 | +0.072 [+0.053, +0.091] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.671 vs 0.641 | +0.030 [+0.005, +0.053] | 5 / 0 | ✓ | 0.738 vs 0.683 | +0.055 [+0.036, +0.073] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.671 vs 0.641 | +0.030 [+0.006, +0.053] | 5 / 0 | ✓ | 0.744 vs 0.683 | +0.062 [+0.042, +0.078] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.678 vs 0.641 | +0.037 [+0.013, +0.060] | 5 / 0 | ✓ | 0.745 vs 0.683 | +0.062 [+0.043, +0.080] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.676 vs 0.641 | +0.035 [+0.011, +0.058] | 5 / 0 | ✓ | 0.747 vs 0.683 | +0.064 [+0.045, +0.082] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.667 vs 0.641 | +0.026 [+0.002, +0.049] | 5 / 0 | ✓ | 0.747 vs 0.683 | +0.064 [+0.044, +0.083] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.681 vs 0.641 | +0.040 [+0.016, +0.064] | 5 / 0 | ✓ | 0.755 vs 0.683 | +0.072 [+0.054, +0.090] | 5 / 0 | ✓ |
| 1b | logistic regression − variety-only rule | 204 bands | 0.663 vs 0.706 | -0.043 [-0.063, -0.022] | single fits | ✗ | 0.724 vs 0.764 | -0.041 [-0.059, -0.022] | single fits | ✗ |
| 1b | CNN, mean pool − variety-only rule | 204 bands | 0.693 vs 0.706 | -0.013 [-0.032, +0.004] | 0 / 5 |  | 0.748 vs 0.764 | -0.016 [-0.033, +0.000] | 0 / 5 |  |
| 1b | CNN, attention pool − variety-only rule | 204 bands | 0.677 vs 0.706 | -0.028 [-0.046, -0.012] | 0 / 5 | ✗ | 0.748 vs 0.764 | -0.016 [-0.032, -0.001] | 0 / 5 | ✗ |
| 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | 0.685 vs 0.706 | -0.021 [-0.036, -0.005] | 0 / 5 | ✗ | 0.752 vs 0.764 | -0.012 [-0.027, +0.002] | 0 / 5 |  |
| 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | 0.683 vs 0.706 | -0.023 [-0.041, -0.005] | 0 / 5 | ✗ | 0.741 vs 0.764 | -0.023 [-0.038, -0.008] | 0 / 5 | ✗ |
| 1b | CNN + CBAM, mean pool − variety-only rule | 204 bands | 0.702 vs 0.706 | -0.004 [-0.022, +0.014] | 0 / 5 |  | 0.763 vs 0.764 | -0.001 [-0.016, +0.014] | 0 / 5 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | 0.699 vs 0.706 | -0.007 [-0.027, +0.013] | 0 / 5 |  | 0.763 vs 0.764 | -0.001 [-0.016, +0.013] | 0 / 5 |  |
| 1b | small ResNet, mean pool − variety-only rule | 204 bands | 0.691 vs 0.706 | -0.015 [-0.033, +0.003] | 0 / 5 |  | 0.755 vs 0.764 | -0.009 [-0.026, +0.007] | 0 / 5 |  |
| 1b | small ResNet, attention pool − variety-only rule | 204 bands | 0.686 vs 0.706 | -0.020 [-0.039, -0.002] | 0 / 5 | ✗ | 0.752 vs 0.764 | -0.012 [-0.027, +0.002] | 0 / 5 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | 204 bands | 0.691 vs 0.706 | -0.015 [-0.034, +0.002] | 0 / 5 |  | 0.755 vs 0.764 | -0.009 [-0.026, +0.007] | 0 / 5 |  |
| 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | 0.668 vs 0.706 | -0.037 [-0.055, -0.019] | 0 / 5 | ✗ | 0.747 vs 0.764 | -0.017 [-0.033, -0.002] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | 204 bands | 0.690 vs 0.706 | -0.016 [-0.035, +0.002] | 0 / 5 |  | 0.754 vs 0.764 | -0.010 [-0.026, +0.005] | 0 / 5 |  |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | 204 bands | 0.689 vs 0.706 | -0.017 [-0.036, +0.002] | 0 / 5 |  | 0.760 vs 0.764 | -0.004 [-0.018, +0.010] | 0 / 5 |  |
| 1b | logistic regression − variety-only rule | RGB | 0.641 vs 0.706 | -0.065 [-0.087, -0.042] | single fits | ✗ | 0.683 vs 0.764 | -0.081 [-0.104, -0.058] | single fits | ✗ |
| 1b | CNN, mean pool − variety-only rule | RGB | 0.671 vs 0.706 | -0.035 [-0.054, -0.017] | 0 / 5 | ✗ | 0.742 vs 0.764 | -0.022 [-0.036, -0.007] | 0 / 5 | ✗ |
| 1b | CNN, attention pool − variety-only rule | RGB | 0.669 vs 0.706 | -0.037 [-0.055, -0.018] | 0 / 5 | ✗ | 0.747 vs 0.764 | -0.018 [-0.032, -0.002] | 0 / 5 | ✗ |
| 1b | CNN + ECA, mean pool − variety-only rule | RGB | 0.672 vs 0.706 | -0.034 [-0.053, -0.015] | 0 / 5 | ✗ | 0.752 vs 0.764 | -0.012 [-0.026, +0.003] | 0 / 5 |  |
| 1b | CNN + ECA, attention pool − variety-only rule | RGB | 0.674 vs 0.706 | -0.031 [-0.051, -0.012] | 0 / 5 | ✗ | 0.748 vs 0.764 | -0.016 [-0.030, -0.001] | 0 / 5 | ✗ |
| 1b | CNN + CBAM, mean pool − variety-only rule | RGB | 0.676 vs 0.706 | -0.030 [-0.051, -0.010] | 0 / 5 | ✗ | 0.753 vs 0.764 | -0.012 [-0.026, +0.003] | 0 / 5 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | RGB | 0.676 vs 0.706 | -0.029 [-0.049, -0.010] | 0 / 5 | ✗ | 0.755 vs 0.764 | -0.009 [-0.023, +0.005] | 0 / 5 |  |
| 1b | small ResNet, mean pool − variety-only rule | RGB | 0.671 vs 0.706 | -0.035 [-0.054, -0.016] | 0 / 5 | ✗ | 0.738 vs 0.764 | -0.026 [-0.041, -0.012] | 0 / 5 | ✗ |
| 1b | small ResNet, attention pool − variety-only rule | RGB | 0.671 vs 0.706 | -0.035 [-0.053, -0.016] | 0 / 5 | ✗ | 0.744 vs 0.764 | -0.020 [-0.034, -0.006] | 0 / 5 | ✗ |
| 1b | small ResNet + ECA, mean pool − variety-only rule | RGB | 0.678 vs 0.706 | -0.028 [-0.046, -0.010] | 0 / 5 | ✗ | 0.745 vs 0.764 | -0.019 [-0.033, -0.004] | 0 / 5 | ✗ |
| 1b | small ResNet + ECA, attention pool − variety-only rule | RGB | 0.676 vs 0.706 | -0.030 [-0.049, -0.012] | 0 / 5 | ✗ | 0.747 vs 0.764 | -0.017 [-0.031, -0.003] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | RGB | 0.667 vs 0.706 | -0.039 [-0.058, -0.022] | 0 / 5 | ✗ | 0.747 vs 0.764 | -0.017 [-0.032, -0.003] | 0 / 5 | ✗ |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | RGB | 0.681 vs 0.706 | -0.024 [-0.041, -0.007] | 0 / 5 | ✗ | 0.755 vs 0.764 | -0.009 [-0.023, +0.005] | 0 / 5 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.685 vs 0.693 | -0.008 [-0.020, +0.005] | 1 / 4 |  | 0.752 vs 0.748 | +0.004 [-0.003, +0.011] | 2 / 3 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.683 vs 0.677 | +0.006 [-0.010, +0.022] | 2 / 3 |  | 0.741 vs 0.748 | -0.007 [-0.015, +0.001] | 2 / 3 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.702 vs 0.693 | +0.009 [-0.008, +0.027] | 3 / 2 |  | 0.763 vs 0.748 | +0.015 [+0.005, +0.025] | 4 / 1 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.699 vs 0.677 | +0.021 [+0.004, +0.040] | 4 / 1 | ✓ | 0.763 vs 0.748 | +0.015 [+0.005, +0.026] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.691 vs 0.691 | -0.001 [-0.016, +0.014] | 3 / 2 |  | 0.755 vs 0.755 | -0.000 [-0.007, +0.006] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.668 vs 0.686 | -0.018 [-0.034, -0.001] | 3 / 2 |  | 0.747 vs 0.752 | -0.005 [-0.012, +0.003] | 2 / 3 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.690 vs 0.691 | -0.002 [-0.016, +0.013] | 0 / 5 |  | 0.754 vs 0.755 | -0.001 [-0.008, +0.007] | 2 / 3 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.689 vs 0.686 | +0.003 [-0.015, +0.021] | 4 / 1 |  | 0.760 vs 0.752 | +0.008 [+0.001, +0.016] | 4 / 1 | ✓ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.672 vs 0.671 | +0.001 [-0.011, +0.014] | 2 / 3 |  | 0.752 vs 0.742 | +0.010 [+0.005, +0.015] | 4 / 1 | ✓ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.674 vs 0.669 | +0.005 [-0.009, +0.018] | 2 / 3 |  | 0.748 vs 0.747 | +0.001 [-0.004, +0.007] | 2 / 3 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.676 vs 0.671 | +0.006 [-0.012, +0.023] | 4 / 1 |  | 0.753 vs 0.742 | +0.010 [+0.002, +0.019] | 3 / 2 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.676 vs 0.669 | +0.007 [-0.011, +0.026] | 3 / 2 |  | 0.755 vs 0.747 | +0.008 [-0.001, +0.018] | 3 / 2 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.678 vs 0.671 | +0.007 [-0.005, +0.019] | 5 / 0 |  | 0.745 vs 0.738 | +0.007 [+0.002, +0.013] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.676 vs 0.671 | +0.005 [-0.008, +0.017] | 4 / 1 |  | 0.747 vs 0.744 | +0.003 [-0.003, +0.008] | 4 / 1 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.667 vs 0.671 | -0.004 [-0.021, +0.012] | 4 / 1 |  | 0.747 vs 0.738 | +0.009 [+0.001, +0.017] | 4 / 1 | ✓ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.681 vs 0.671 | +0.010 [-0.004, +0.026] | 3 / 2 |  | 0.755 vs 0.744 | +0.011 [+0.003, +0.018] | 5 / 0 | ✓ |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.677 vs 0.693 | -0.015 [-0.029, -0.002] | 0 / 5 | ✗ | 0.748 vs 0.748 | -0.000 [-0.008, +0.007] | 2 / 3 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.683 vs 0.685 | -0.002 [-0.016, +0.012] | 2 / 3 |  | 0.741 vs 0.752 | -0.011 [-0.017, -0.004] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.699 vs 0.702 | -0.003 [-0.020, +0.014] | 2 / 3 |  | 0.763 vs 0.763 | -0.000 [-0.010, +0.008] | 3 / 2 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.686 vs 0.691 | -0.005 [-0.021, +0.011] | 2 / 3 |  | 0.752 vs 0.755 | -0.003 [-0.011, +0.005] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.668 vs 0.691 | -0.022 [-0.039, -0.006] | 0 / 5 | ✗ | 0.747 vs 0.755 | -0.007 [-0.015, +0.001] | 2 / 3 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.689 vs 0.690 | -0.000 [-0.017, +0.017] | 3 / 2 |  | 0.760 vs 0.754 | +0.006 [-0.001, +0.013] | 3 / 2 |  |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.669 vs 0.671 | -0.001 [-0.014, +0.011] | 3 / 2 |  | 0.747 vs 0.742 | +0.004 [-0.001, +0.009] | 4 / 1 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.674 vs 0.672 | +0.003 [-0.008, +0.014] | 3 / 2 |  | 0.748 vs 0.752 | -0.004 [-0.009, +0.001] | 1 / 4 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.676 vs 0.676 | +0.000 [-0.016, +0.016] | 4 / 1 |  | 0.755 vs 0.753 | +0.002 [-0.004, +0.009] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.671 vs 0.671 | +0.000 [-0.016, +0.016] | 4 / 1 |  | 0.744 vs 0.738 | +0.006 [-0.001, +0.013] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.676 vs 0.678 | -0.002 [-0.016, +0.012] | 3 / 2 |  | 0.747 vs 0.745 | +0.002 [-0.003, +0.007] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.681 vs 0.667 | +0.015 [+0.000, +0.030] | 2 / 3 |  | 0.755 vs 0.747 | +0.008 [+0.002, +0.015] | 5 / 0 | ✓ |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.691 vs 0.693 | -0.002 [-0.015, +0.012] | 4 / 1 |  | 0.755 vs 0.748 | +0.007 [+0.001, +0.012] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.686 vs 0.677 | +0.009 [-0.006, +0.024] | 2 / 3 |  | 0.752 vs 0.748 | +0.004 [-0.004, +0.012] | 2 / 3 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.691 vs 0.685 | +0.005 [-0.009, +0.020] | 5 / 0 |  | 0.755 vs 0.752 | +0.003 [-0.005, +0.010] | 5 / 0 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.668 vs 0.683 | -0.015 [-0.032, +0.002] | 3 / 2 |  | 0.747 vs 0.741 | +0.006 [-0.002, +0.015] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.690 vs 0.702 | -0.013 [-0.030, +0.006] | 2 / 3 |  | 0.754 vs 0.763 | -0.009 [-0.019, +0.001] | 1 / 4 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.689 vs 0.699 | -0.010 [-0.028, +0.008] | 1 / 4 |  | 0.760 vs 0.763 | -0.003 [-0.012, +0.006] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.671 vs 0.671 | +0.000 [-0.015, +0.015] | 1 / 4 |  | 0.738 vs 0.742 | -0.004 [-0.010, +0.001] | 2 / 3 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.671 vs 0.669 | +0.002 [-0.013, +0.016] | 3 / 2 |  | 0.744 vs 0.747 | -0.002 [-0.009, +0.004] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.678 vs 0.672 | +0.006 [-0.008, +0.019] | 4 / 1 |  | 0.745 vs 0.752 | -0.007 [-0.013, -0.001] | 2 / 3 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.676 vs 0.674 | +0.002 [-0.012, +0.016] | 4 / 1 |  | 0.747 vs 0.748 | -0.001 [-0.007, +0.005] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.667 vs 0.676 | -0.010 [-0.028, +0.008] | 3 / 2 |  | 0.747 vs 0.753 | -0.006 [-0.014, +0.003] | 2 / 3 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.681 vs 0.676 | +0.005 [-0.013, +0.024] | 3 / 2 |  | 0.755 vs 0.755 | -0.000 [-0.009, +0.009] | 3 / 2 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.663 vs 0.641 | +0.022 [-0.004, +0.049] | single fits |  | 0.724 vs 0.683 | +0.041 [+0.019, +0.064] | single fits | ✓ |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.693 vs 0.671 | +0.022 [+0.002, +0.043] | 5 / 0 | ✓ | 0.748 vs 0.742 | +0.006 [-0.008, +0.020] | 3 / 2 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.677 vs 0.669 | +0.008 [-0.012, +0.028] | 2 / 3 |  | 0.748 vs 0.747 | +0.001 [-0.013, +0.016] | 2 / 3 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.685 vs 0.672 | +0.013 [-0.007, +0.035] | 3 / 2 |  | 0.752 vs 0.752 | -0.000 [-0.014, +0.014] | 2 / 3 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.683 vs 0.674 | +0.009 [-0.011, +0.030] | 1 / 4 |  | 0.741 vs 0.748 | -0.007 [-0.021, +0.007] | 1 / 4 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.702 vs 0.676 | +0.026 [+0.005, +0.046] | 5 / 0 | ✓ | 0.763 vs 0.753 | +0.011 [-0.004, +0.025] | 2 / 3 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.699 vs 0.676 | +0.022 [+0.001, +0.044] | 3 / 2 |  | 0.763 vs 0.755 | +0.008 [-0.006, +0.021] | 4 / 1 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.691 vs 0.671 | +0.020 [-0.001, +0.042] | 4 / 1 |  | 0.755 vs 0.738 | +0.017 [+0.003, +0.032] | 4 / 1 | ✓ |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.686 vs 0.671 | +0.015 [-0.006, +0.036] | 2 / 3 |  | 0.752 vs 0.744 | +0.008 [-0.005, +0.021] | 2 / 3 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.691 vs 0.678 | +0.013 [-0.010, +0.034] | 5 / 0 |  | 0.755 vs 0.745 | +0.010 [-0.005, +0.025] | 3 / 2 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.668 vs 0.676 | -0.007 [-0.030, +0.016] | 1 / 4 |  | 0.747 vs 0.747 | +0.001 [-0.013, +0.015] | 3 / 2 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.690 vs 0.667 | +0.023 [+0.003, +0.042] | 2 / 3 |  | 0.754 vs 0.747 | +0.007 [-0.007, +0.022] | 3 / 2 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.689 vs 0.681 | +0.008 [-0.014, +0.030] | 1 / 4 |  | 0.760 vs 0.755 | +0.005 [-0.008, +0.019] | 2 / 3 |  |

Marked, of 103 comparisons: balanced accuracy 22 ✓ and 21 ✗; AUC 31 ✓ and 13 ✗. Chance alone would put about 5.2 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.580 [0.557, 0.605] | 0.638 [0.614, 0.662] | 0.646 [0.618, 0.679] | 0.610 [0.588, 0.633] | 0.651 [0.628, 0.672] | 0.663 [0.635, 0.692] |
| variety-only rule | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] |
| CNN, mean pool | 0.604 [0.582, 0.626] | 0.642 [0.620, 0.663] | 0.654 [0.628, 0.682] | pending | pending | pending |
| CNN, attention pool | 0.608 [0.585, 0.631] | 0.649 [0.628, 0.670] | 0.652 [0.627, 0.680] | pending | pending | pending |
| CNN + ECA, mean pool | 0.596 [0.574, 0.620] | 0.622 [0.602, 0.642] | 0.630 [0.610, 0.655] | pending | pending | pending |
| CNN + ECA, attention pool | 0.625 [0.605, 0.643] | 0.647 [0.627, 0.668] | 0.639 [0.615, 0.666] | pending | pending | pending |
| CNN + CBAM, mean pool | 0.607 [0.586, 0.628] | 0.635 [0.613, 0.657] | 0.625 [0.602, 0.654] | pending | pending | pending |
| CNN + CBAM, attention pool | 0.590 [0.567, 0.612] | 0.633 [0.611, 0.655] | 0.636 [0.612, 0.665] | pending | pending | pending |
| small ResNet, mean pool | 0.604 [0.580, 0.626] | 0.651 [0.628, 0.673] | 0.657 [0.629, 0.688] | pending | pending | pending |
| small ResNet, attention pool | 0.587 [0.564, 0.609] | 0.641 [0.621, 0.662] | 0.636 [0.612, 0.662] | pending | pending | pending |
| small ResNet + ECA, mean pool | 0.616 [0.593, 0.638] | 0.652 [0.629, 0.675] | 0.658 [0.632, 0.688] | pending | pending | pending |
| small ResNet + ECA, attention pool | 0.615 [0.592, 0.637] | 0.652 [0.630, 0.674] | 0.648 [0.623, 0.678] | pending | pending | pending |
| small ResNet + CBAM, mean pool | 0.609 [0.587, 0.630] | 0.648 [0.626, 0.671] | 0.659 [0.632, 0.688] | pending | pending | pending |
| small ResNet + CBAM, attention pool | 0.617 [0.592, 0.643] | 0.651 [0.629, 0.672] | 0.654 [0.629, 0.680] | pending | pending | pending |

AUPRC chance: 0.529 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **1b** against the variety-only rule (pooled sets); **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.604 vs 0.580 | +0.025 [-0.000, +0.049] | 4 / 1 |  | 0.642 vs 0.638 | +0.004 [-0.013, +0.020] | 2 / 3 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.608 vs 0.580 | +0.029 [+0.004, +0.051] | 5 / 0 | ✓ | 0.649 vs 0.638 | +0.011 [-0.005, +0.027] | 2 / 3 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.596 vs 0.580 | +0.017 [-0.006, +0.039] | 5 / 0 |  | 0.622 vs 0.638 | -0.016 [-0.032, +0.001] | 0 / 5 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.625 vs 0.580 | +0.045 [+0.020, +0.068] | 4 / 1 | ✓ | 0.647 vs 0.638 | +0.009 [-0.008, +0.026] | 2 / 3 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.607 vs 0.580 | +0.028 [-0.000, +0.054] | 4 / 1 |  | 0.635 vs 0.638 | -0.003 [-0.022, +0.016] | 2 / 3 |  |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.590 vs 0.580 | +0.010 [-0.013, +0.032] | 3 / 2 |  | 0.633 vs 0.638 | -0.005 [-0.022, +0.012] | 1 / 4 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.604 vs 0.580 | +0.024 [-0.002, +0.050] | 3 / 2 |  | 0.651 vs 0.638 | +0.012 [-0.005, +0.029] | 3 / 2 |  |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.587 vs 0.580 | +0.007 [-0.019, +0.032] | 4 / 1 |  | 0.641 vs 0.638 | +0.003 [-0.013, +0.021] | 2 / 3 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.616 vs 0.580 | +0.036 [+0.008, +0.063] | 5 / 0 | ✓ | 0.652 vs 0.638 | +0.014 [-0.005, +0.033] | 4 / 1 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.615 vs 0.580 | +0.035 [+0.007, +0.062] | 5 / 0 | ✓ | 0.652 vs 0.638 | +0.014 [-0.005, +0.032] | 2 / 3 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.609 vs 0.580 | +0.029 [+0.003, +0.055] | 5 / 0 | ✓ | 0.648 vs 0.638 | +0.010 [-0.008, +0.029] | 3 / 2 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.617 vs 0.580 | +0.037 [+0.009, +0.064] | 5 / 0 | ✓ | 0.651 vs 0.638 | +0.013 [-0.006, +0.030] | 4 / 1 |  |
| 1b | logistic regression − variety-only rule | 204 bands | 0.580 vs 0.619 | -0.039 [-0.062, -0.014] | single fits | ✗ | 0.638 vs 0.650 | -0.012 [-0.035, +0.013] | single fits |  |
| 1b | CNN, mean pool − variety-only rule | 204 bands | 0.604 vs 0.619 | -0.015 [-0.037, +0.007] | 0 / 5 |  | 0.642 vs 0.650 | -0.008 [-0.030, +0.013] | 0 / 5 |  |
| 1b | CNN, attention pool − variety-only rule | 204 bands | 0.608 vs 0.619 | -0.011 [-0.034, +0.012] | 0 / 5 |  | 0.649 vs 0.650 | -0.000 [-0.021, +0.021] | 1 / 4 |  |
| 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | 0.596 vs 0.619 | -0.023 [-0.045, +0.001] | 0 / 5 |  | 0.622 vs 0.650 | -0.027 [-0.048, -0.007] | 0 / 5 | ✗ |
| 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | 0.625 vs 0.619 | +0.006 [-0.014, +0.024] | 0 / 5 |  | 0.647 vs 0.650 | -0.002 [-0.023, +0.018] | 0 / 5 |  |
| 1b | CNN + CBAM, mean pool − variety-only rule | 204 bands | 0.607 vs 0.619 | -0.012 [-0.033, +0.009] | 0 / 5 |  | 0.635 vs 0.650 | -0.015 [-0.037, +0.007] | 2 / 3 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | 0.590 vs 0.619 | -0.029 [-0.052, -0.007] | 1 / 4 | ✗ | 0.633 vs 0.650 | -0.017 [-0.039, +0.005] | 1 / 4 |  |
| 1b | small ResNet, mean pool − variety-only rule | 204 bands | 0.604 vs 0.619 | -0.015 [-0.039, +0.007] | 1 / 4 |  | 0.651 vs 0.650 | +0.001 [-0.021, +0.024] | 2 / 3 |  |
| 1b | small ResNet, attention pool − variety-only rule | 204 bands | 0.587 vs 0.619 | -0.032 [-0.055, -0.010] | 0 / 5 | ✗ | 0.641 vs 0.650 | -0.009 [-0.029, +0.012] | 1 / 4 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | 204 bands | 0.616 vs 0.619 | -0.003 [-0.026, +0.019] | 0 / 5 |  | 0.652 vs 0.650 | +0.002 [-0.021, +0.025] | 1 / 4 |  |
| 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | 0.615 vs 0.619 | -0.004 [-0.027, +0.018] | 2 / 3 |  | 0.652 vs 0.650 | +0.002 [-0.020, +0.024] | 2 / 3 |  |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | 204 bands | 0.609 vs 0.619 | -0.010 [-0.032, +0.011] | 1 / 4 |  | 0.648 vs 0.650 | -0.001 [-0.023, +0.021] | 2 / 3 |  |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | 204 bands | 0.617 vs 0.619 | -0.002 [-0.027, +0.024] | 1 / 4 |  | 0.651 vs 0.650 | +0.001 [-0.021, +0.023] | 1 / 4 |  |
| 1b | logistic regression − variety-only rule | RGB | 0.610 vs 0.619 | -0.009 [-0.031, +0.014] | single fits |  | 0.651 vs 0.650 | +0.001 [-0.022, +0.022] | single fits |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.596 vs 0.604 | -0.008 [-0.027, +0.012] | 2 / 3 |  | 0.622 vs 0.642 | -0.019 [-0.028, -0.011] | 0 / 5 | ✗ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.625 vs 0.608 | +0.016 [-0.004, +0.037] | 3 / 2 |  | 0.647 vs 0.649 | -0.002 [-0.012, +0.008] | 3 / 2 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.607 vs 0.604 | +0.003 [-0.018, +0.024] | 2 / 3 |  | 0.635 vs 0.642 | -0.007 [-0.018, +0.004] | 2 / 3 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.590 vs 0.608 | -0.019 [-0.037, +0.001] | 1 / 4 |  | 0.633 vs 0.649 | -0.016 [-0.026, -0.007] | 1 / 4 | ✗ |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.616 vs 0.604 | +0.013 [-0.005, +0.030] | 2 / 3 |  | 0.652 vs 0.651 | +0.001 [-0.007, +0.010] | 3 / 2 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.615 vs 0.587 | +0.028 [+0.010, +0.048] | 4 / 1 | ✓ | 0.652 vs 0.641 | +0.010 [+0.002, +0.019] | 4 / 1 | ✓ |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.609 vs 0.604 | +0.005 [-0.012, +0.022] | 2 / 3 |  | 0.648 vs 0.651 | -0.002 [-0.010, +0.005] | 2 / 3 |  |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.617 vs 0.587 | +0.030 [+0.012, +0.050] | 4 / 1 | ✓ | 0.651 vs 0.641 | +0.010 [+0.002, +0.017] | 3 / 2 |  |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.608 vs 0.604 | +0.004 [-0.011, +0.018] | 2 / 3 |  | 0.649 vs 0.642 | +0.008 [-0.001, +0.017] | 3 / 2 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.625 vs 0.596 | +0.028 [+0.008, +0.048] | 4 / 1 | ✓ | 0.647 vs 0.622 | +0.025 [+0.017, +0.034] | 5 / 0 | ✓ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.590 vs 0.607 | -0.018 [-0.040, +0.003] | 3 / 2 |  | 0.633 vs 0.635 | -0.002 [-0.012, +0.008] | 4 / 1 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.587 vs 0.604 | -0.017 [-0.036, +0.001] | 3 / 2 |  | 0.641 vs 0.651 | -0.009 [-0.018, -0.000] | 3 / 2 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.615 vs 0.616 | -0.001 [-0.018, +0.015] | 3 / 2 |  | 0.652 vs 0.652 | -0.000 [-0.010, +0.010] | 2 / 3 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.617 vs 0.609 | +0.008 [-0.010, +0.027] | 2 / 3 |  | 0.651 vs 0.648 | +0.002 [-0.004, +0.010] | 2 / 3 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.604 vs 0.604 | -0.001 [-0.019, +0.017] | 3 / 2 |  | 0.651 vs 0.642 | +0.009 [-0.000, +0.017] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.587 vs 0.608 | -0.021 [-0.042, -0.001] | 1 / 4 | ✗ | 0.641 vs 0.649 | -0.008 [-0.019, +0.002] | 3 / 2 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.616 vs 0.596 | +0.020 [-0.002, +0.041] | 4 / 1 |  | 0.652 vs 0.622 | +0.030 [+0.017, +0.042] | 5 / 0 | ✓ |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.615 vs 0.625 | -0.010 [-0.027, +0.008] | 4 / 1 |  | 0.652 vs 0.647 | +0.004 [-0.005, +0.014] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.609 vs 0.607 | +0.001 [-0.019, +0.022] | 4 / 1 |  | 0.648 vs 0.635 | +0.013 [+0.004, +0.023] | 4 / 1 | ✓ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.617 vs 0.590 | +0.027 [+0.005, +0.049] | 4 / 1 | ✓ | 0.651 vs 0.633 | +0.018 [+0.009, +0.028] | 4 / 1 | ✓ |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.580 vs 0.610 | -0.030 [-0.058, -0.001] | single fits | ✗ | 0.638 vs 0.651 | -0.013 [-0.037, +0.012] | single fits |  |

Marked, of 47 comparisons: balanced accuracy 10 ✓ and 5 ✗; AUC 5 ✓ and 3 ✗. Chance alone would put about 2.4 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.590 [0.566, 0.615] | 0.634 [0.611, 0.658] | 0.640 [0.616, 0.670] | 0.585 [0.559, 0.611] | 0.615 [0.587, 0.642] | 0.637 [0.607, 0.670] |
| variety-only rule | 0.609 [0.609, 0.609] | 0.645 [0.645, 0.645] | 0.647 [0.647, 0.647] | 0.609 [0.609, 0.609] | 0.645 [0.645, 0.645] | 0.647 [0.647, 0.647] |
| CNN, mean pool | 0.607 [0.585, 0.629] | 0.649 [0.627, 0.672] | 0.646 [0.620, 0.676] | 0.583 [0.561, 0.605] | 0.643 [0.622, 0.663] | 0.648 [0.628, 0.672] |
| CNN, attention pool | 0.586 [0.567, 0.606] | 0.652 [0.632, 0.673] | 0.648 [0.623, 0.677] | 0.593 [0.571, 0.615] | 0.655 [0.635, 0.675] | 0.667 [0.644, 0.693] |
| CNN + ECA, mean pool | 0.596 [0.577, 0.617] | 0.647 [0.627, 0.668] | 0.639 [0.619, 0.665] | 0.590 [0.568, 0.612] | 0.663 [0.642, 0.683] | 0.670 [0.648, 0.698] |
| CNN + ECA, attention pool | 0.598 [0.577, 0.618] | 0.639 [0.620, 0.660] | 0.631 [0.609, 0.659] | 0.592 [0.569, 0.616] | 0.653 [0.632, 0.674] | 0.655 [0.630, 0.683] |
| CNN + CBAM, mean pool | 0.616 [0.594, 0.638] | 0.664 [0.643, 0.687] | 0.662 [0.638, 0.692] | 0.588 [0.564, 0.613] | 0.652 [0.631, 0.673] | 0.646 [0.619, 0.677] |
| CNN + CBAM, attention pool | 0.601 [0.579, 0.624] | 0.657 [0.636, 0.679] | 0.651 [0.627, 0.682] | 0.573 [0.550, 0.596] | 0.654 [0.634, 0.674] | 0.645 [0.623, 0.673] |
| small ResNet, mean pool | 0.601 [0.578, 0.624] | 0.660 [0.638, 0.683] | 0.657 [0.635, 0.686] | 0.591 [0.567, 0.613] | 0.644 [0.623, 0.664] | 0.661 [0.638, 0.686] |
| small ResNet, attention pool | 0.591 [0.569, 0.612] | 0.651 [0.631, 0.671] | 0.639 [0.615, 0.669] | 0.593 [0.573, 0.615] | 0.651 [0.633, 0.671] | 0.663 [0.641, 0.691] |
| small ResNet + ECA, mean pool | 0.597 [0.575, 0.619] | 0.653 [0.631, 0.676] | 0.660 [0.636, 0.688] | 0.594 [0.573, 0.616] | 0.653 [0.633, 0.672] | 0.670 [0.647, 0.695] |
| small ResNet + ECA, attention pool | 0.581 [0.559, 0.604] | 0.645 [0.624, 0.666] | 0.641 [0.616, 0.671] | 0.593 [0.574, 0.614] | 0.654 [0.635, 0.673] | 0.670 [0.647, 0.698] |
| small ResNet + CBAM, mean pool | 0.592 [0.571, 0.614] | 0.649 [0.626, 0.671] | 0.657 [0.631, 0.685] | 0.594 [0.573, 0.615] | 0.655 [0.635, 0.675] | 0.660 [0.636, 0.688] |
| small ResNet + CBAM, attention pool | 0.612 [0.589, 0.635] | 0.663 [0.643, 0.683] | 0.661 [0.637, 0.689] | 0.596 [0.578, 0.616] | 0.664 [0.644, 0.683] | 0.673 [0.649, 0.700] |

AUPRC chance: 0.529 (share of diseased leaves).

Comparisons (# column): **1** against logistic regression, same data; **1b** against the variety-only rule (pooled sets); **2a** ECA / CBAM against the same network and pooling without them; **2b** attention against mean pooling, same network; **3** small ResNet against CNN, same module and pooling; **4** 204 bands against RGB, same model.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CNN, mean pool − logistic regression | 204 bands | 0.607 vs 0.590 | +0.017 [-0.010, +0.042] | 3 / 2 |  | 0.649 vs 0.634 | +0.015 [-0.003, +0.033] | 5 / 0 |  |
| 1 | CNN, attention pool − logistic regression | 204 bands | 0.586 vs 0.590 | -0.004 [-0.031, +0.021] | 1 / 4 |  | 0.652 vs 0.634 | +0.018 [-0.002, +0.037] | 3 / 2 |  |
| 1 | CNN + ECA, mean pool − logistic regression | 204 bands | 0.596 vs 0.590 | +0.006 [-0.019, +0.030] | 1 / 4 |  | 0.647 vs 0.634 | +0.013 [-0.006, +0.032] | 3 / 2 |  |
| 1 | CNN + ECA, attention pool − logistic regression | 204 bands | 0.598 vs 0.590 | +0.008 [-0.018, +0.031] | 1 / 4 |  | 0.639 vs 0.634 | +0.005 [-0.012, +0.022] | 1 / 4 |  |
| 1 | CNN + CBAM, mean pool − logistic regression | 204 bands | 0.616 vs 0.590 | +0.025 [-0.002, +0.053] | 3 / 1 |  | 0.664 vs 0.634 | +0.030 [+0.009, +0.051] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | 204 bands | 0.601 vs 0.590 | +0.011 [-0.015, +0.037] | 1 / 4 |  | 0.657 vs 0.634 | +0.023 [+0.003, +0.043] | 3 / 2 |  |
| 1 | small ResNet, mean pool − logistic regression | 204 bands | 0.601 vs 0.590 | +0.010 [-0.016, +0.036] | 3 / 2 |  | 0.660 vs 0.634 | +0.026 [+0.008, +0.044] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | 204 bands | 0.591 vs 0.590 | +0.001 [-0.027, +0.025] | 1 / 4 |  | 0.651 vs 0.634 | +0.017 [-0.002, +0.037] | 3 / 2 |  |
| 1 | small ResNet + ECA, mean pool − logistic regression | 204 bands | 0.597 vs 0.590 | +0.007 [-0.019, +0.032] | 3 / 2 |  | 0.653 vs 0.634 | +0.019 [-0.000, +0.038] | 3 / 2 |  |
| 1 | small ResNet + ECA, attention pool − logistic regression | 204 bands | 0.581 vs 0.590 | -0.009 [-0.037, +0.017] | 3 / 2 |  | 0.645 vs 0.634 | +0.011 [-0.008, +0.030] | 3 / 2 |  |
| 1 | small ResNet + CBAM, mean pool − logistic regression | 204 bands | 0.592 vs 0.590 | +0.002 [-0.024, +0.028] | 1 / 4 |  | 0.649 vs 0.634 | +0.015 [-0.005, +0.034] | 3 / 2 |  |
| 1 | small ResNet + CBAM, attention pool − logistic regression | 204 bands | 0.612 vs 0.590 | +0.022 [-0.006, +0.050] | 3 / 2 |  | 0.663 vs 0.634 | +0.029 [+0.009, +0.049] | 4 / 1 | ✓ |
| 1 | CNN, mean pool − logistic regression | RGB | 0.583 vs 0.585 | -0.003 [-0.030, +0.025] | 1 / 4 |  | 0.643 vs 0.615 | +0.028 [+0.006, +0.049] | 5 / 0 | ✓ |
| 1 | CNN, attention pool − logistic regression | RGB | 0.593 vs 0.585 | +0.007 [-0.020, +0.035] | 4 / 1 |  | 0.655 vs 0.615 | +0.041 [+0.019, +0.063] | 5 / 0 | ✓ |
| 1 | CNN + ECA, mean pool − logistic regression | RGB | 0.590 vs 0.585 | +0.005 [-0.024, +0.032] | 2 / 3 |  | 0.663 vs 0.615 | +0.048 [+0.028, +0.069] | 5 / 0 | ✓ |
| 1 | CNN + ECA, attention pool − logistic regression | RGB | 0.592 vs 0.585 | +0.007 [-0.022, +0.035] | 3 / 2 |  | 0.653 vs 0.615 | +0.039 [+0.016, +0.061] | 4 / 1 | ✓ |
| 1 | CNN + CBAM, mean pool − logistic regression | RGB | 0.588 vs 0.585 | +0.003 [-0.027, +0.030] | 2 / 3 |  | 0.652 vs 0.615 | +0.038 [+0.015, +0.060] | 5 / 0 | ✓ |
| 1 | CNN + CBAM, attention pool − logistic regression | RGB | 0.573 vs 0.585 | -0.012 [-0.041, +0.017] | 2 / 3 |  | 0.654 vs 0.615 | +0.040 [+0.019, +0.062] | 5 / 0 | ✓ |
| 1 | small ResNet, mean pool − logistic regression | RGB | 0.591 vs 0.585 | +0.005 [-0.023, +0.035] | 1 / 4 |  | 0.644 vs 0.615 | +0.029 [+0.007, +0.051] | 5 / 0 | ✓ |
| 1 | small ResNet, attention pool − logistic regression | RGB | 0.593 vs 0.585 | +0.008 [-0.021, +0.037] | 3 / 2 |  | 0.651 vs 0.615 | +0.037 [+0.015, +0.059] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, mean pool − logistic regression | RGB | 0.594 vs 0.585 | +0.009 [-0.019, +0.036] | 4 / 1 |  | 0.653 vs 0.615 | +0.039 [+0.016, +0.060] | 5 / 0 | ✓ |
| 1 | small ResNet + ECA, attention pool − logistic regression | RGB | 0.593 vs 0.585 | +0.008 [-0.019, +0.036] | 3 / 2 |  | 0.654 vs 0.615 | +0.040 [+0.018, +0.063] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, mean pool − logistic regression | RGB | 0.594 vs 0.585 | +0.009 [-0.020, +0.036] | 5 / 0 |  | 0.655 vs 0.615 | +0.041 [+0.018, +0.063] | 5 / 0 | ✓ |
| 1 | small ResNet + CBAM, attention pool − logistic regression | RGB | 0.596 vs 0.585 | +0.011 [-0.015, +0.039] | 3 / 2 |  | 0.664 vs 0.615 | +0.049 [+0.028, +0.071] | 5 / 0 | ✓ |
| 1b | logistic regression − variety-only rule | 204 bands | 0.590 vs 0.609 | -0.019 [-0.043, +0.006] | single fits |  | 0.634 vs 0.645 | -0.012 [-0.034, +0.012] | single fits |  |
| 1b | CNN, mean pool − variety-only rule | 204 bands | 0.607 vs 0.609 | -0.002 [-0.024, +0.020] | 0 / 5 |  | 0.649 vs 0.645 | +0.003 [-0.019, +0.027] | 0 / 5 |  |
| 1b | CNN, attention pool − variety-only rule | 204 bands | 0.586 vs 0.609 | -0.023 [-0.042, -0.003] | 0 / 5 | ✗ | 0.652 vs 0.645 | +0.007 [-0.013, +0.028] | 1 / 4 |  |
| 1b | CNN + ECA, mean pool − variety-only rule | 204 bands | 0.596 vs 0.609 | -0.013 [-0.032, +0.008] | 0 / 5 |  | 0.647 vs 0.645 | +0.001 [-0.019, +0.023] | 1 / 4 |  |
| 1b | CNN + ECA, attention pool − variety-only rule | 204 bands | 0.598 vs 0.609 | -0.011 [-0.032, +0.009] | 0 / 5 |  | 0.639 vs 0.645 | -0.006 [-0.026, +0.015] | 0 / 5 |  |
| 1b | CNN + CBAM, mean pool − variety-only rule | 204 bands | 0.616 vs 0.609 | +0.006 [-0.015, +0.029] | 0 / 5 |  | 0.664 vs 0.645 | +0.019 [-0.003, +0.041] | 4 / 1 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | 204 bands | 0.601 vs 0.609 | -0.008 [-0.030, +0.015] | 0 / 5 |  | 0.657 vs 0.645 | +0.011 [-0.010, +0.034] | 2 / 3 |  |
| 1b | small ResNet, mean pool − variety-only rule | 204 bands | 0.601 vs 0.609 | -0.009 [-0.031, +0.015] | 1 / 4 |  | 0.660 vs 0.645 | +0.015 [-0.007, +0.037] | 2 / 3 |  |
| 1b | small ResNet, attention pool − variety-only rule | 204 bands | 0.591 vs 0.609 | -0.018 [-0.040, +0.003] | 0 / 5 |  | 0.651 vs 0.645 | +0.006 [-0.014, +0.026] | 1 / 4 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | 204 bands | 0.597 vs 0.609 | -0.012 [-0.034, +0.010] | 0 / 5 |  | 0.653 vs 0.645 | +0.008 [-0.015, +0.031] | 2 / 3 |  |
| 1b | small ResNet + ECA, attention pool − variety-only rule | 204 bands | 0.581 vs 0.609 | -0.028 [-0.050, -0.005] | 0 / 5 | ✗ | 0.645 vs 0.645 | -0.000 [-0.021, +0.021] | 1 / 4 |  |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | 204 bands | 0.592 vs 0.609 | -0.017 [-0.038, +0.005] | 0 / 5 |  | 0.649 vs 0.645 | +0.004 [-0.019, +0.025] | 0 / 5 |  |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | 204 bands | 0.612 vs 0.609 | +0.003 [-0.020, +0.026] | 2 / 3 |  | 0.663 vs 0.645 | +0.018 [-0.002, +0.038] | 3 / 2 |  |
| 1b | logistic regression − variety-only rule | RGB | 0.585 vs 0.609 | -0.024 [-0.050, +0.002] | single fits |  | 0.615 vs 0.645 | -0.031 [-0.058, -0.004] | single fits | ✗ |
| 1b | CNN, mean pool − variety-only rule | RGB | 0.583 vs 0.609 | -0.026 [-0.048, -0.004] | 0 / 5 | ✗ | 0.643 vs 0.645 | -0.003 [-0.023, +0.017] | 0 / 5 |  |
| 1b | CNN, attention pool − variety-only rule | RGB | 0.593 vs 0.609 | -0.016 [-0.038, +0.006] | 0 / 5 |  | 0.655 vs 0.645 | +0.010 [-0.010, +0.029] | 3 / 2 |  |
| 1b | CNN + ECA, mean pool − variety-only rule | RGB | 0.590 vs 0.609 | -0.019 [-0.041, +0.003] | 1 / 4 |  | 0.663 vs 0.645 | +0.018 [-0.003, +0.037] | 4 / 1 |  |
| 1b | CNN + ECA, attention pool − variety-only rule | RGB | 0.592 vs 0.609 | -0.017 [-0.040, +0.007] | 0 / 5 |  | 0.653 vs 0.645 | +0.008 [-0.013, +0.029] | 2 / 3 |  |
| 1b | CNN + CBAM, mean pool − variety-only rule | RGB | 0.588 vs 0.609 | -0.021 [-0.045, +0.003] | 0 / 5 |  | 0.652 vs 0.645 | +0.007 [-0.014, +0.027] | 3 / 2 |  |
| 1b | CNN + CBAM, attention pool − variety-only rule | RGB | 0.573 vs 0.609 | -0.036 [-0.059, -0.013] | 0 / 5 | ✗ | 0.654 vs 0.645 | +0.009 [-0.011, +0.029] | 2 / 3 |  |
| 1b | small ResNet, mean pool − variety-only rule | RGB | 0.591 vs 0.609 | -0.018 [-0.042, +0.004] | 0 / 5 |  | 0.644 vs 0.645 | -0.002 [-0.022, +0.019] | 1 / 4 |  |
| 1b | small ResNet, attention pool − variety-only rule | RGB | 0.593 vs 0.609 | -0.016 [-0.036, +0.006] | 1 / 4 |  | 0.651 vs 0.645 | +0.006 [-0.013, +0.025] | 1 / 4 |  |
| 1b | small ResNet + ECA, mean pool − variety-only rule | RGB | 0.594 vs 0.609 | -0.015 [-0.036, +0.006] | 0 / 5 |  | 0.653 vs 0.645 | +0.008 [-0.012, +0.027] | 2 / 3 |  |
| 1b | small ResNet + ECA, attention pool − variety-only rule | RGB | 0.593 vs 0.609 | -0.016 [-0.036, +0.005] | 0 / 5 |  | 0.654 vs 0.645 | +0.009 [-0.010, +0.028] | 2 / 3 |  |
| 1b | small ResNet + CBAM, mean pool − variety-only rule | RGB | 0.594 vs 0.609 | -0.015 [-0.036, +0.006] | 0 / 5 |  | 0.655 vs 0.645 | +0.010 [-0.010, +0.029] | 2 / 3 |  |
| 1b | small ResNet + CBAM, attention pool − variety-only rule | RGB | 0.596 vs 0.609 | -0.013 [-0.031, +0.007] | 0 / 5 |  | 0.664 vs 0.645 | +0.018 [-0.001, +0.038] | 5 / 0 |  |
| 2a | CNN + ECA, mean pool − CNN, mean pool | 204 bands | 0.596 vs 0.607 | -0.010 [-0.026, +0.006] | 1 / 4 |  | 0.647 vs 0.649 | -0.002 [-0.012, +0.008] | 2 / 3 |  |
| 2a | CNN + ECA, attention pool − CNN, attention pool | 204 bands | 0.598 vs 0.586 | +0.012 [-0.007, +0.030] | 1 / 4 |  | 0.639 vs 0.652 | -0.013 [-0.024, -0.003] | 1 / 4 | ✗ |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | 204 bands | 0.616 vs 0.607 | +0.009 [-0.010, +0.030] | 2 / 3 |  | 0.664 vs 0.649 | +0.015 [+0.002, +0.028] | 5 / 0 | ✓ |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | 204 bands | 0.601 vs 0.586 | +0.015 [-0.004, +0.035] | 3 / 2 |  | 0.657 vs 0.652 | +0.005 [-0.010, +0.019] | 3 / 2 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | 204 bands | 0.597 vs 0.601 | -0.003 [-0.021, +0.014] | 2 / 3 |  | 0.653 vs 0.660 | -0.007 [-0.017, +0.003] | 2 / 3 |  |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | 204 bands | 0.581 vs 0.591 | -0.010 [-0.031, +0.010] | 4 / 1 |  | 0.645 vs 0.651 | -0.006 [-0.017, +0.005] | 3 / 2 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | 204 bands | 0.592 vs 0.601 | -0.008 [-0.026, +0.009] | 0 / 5 |  | 0.649 vs 0.660 | -0.011 [-0.022, -0.001] | 0 / 5 | ✗ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | 204 bands | 0.612 vs 0.591 | +0.021 [+0.001, +0.042] | 5 / 0 | ✓ | 0.663 vs 0.651 | +0.012 [+0.001, +0.022] | 4 / 1 | ✓ |
| 2a | CNN + ECA, mean pool − CNN, mean pool | RGB | 0.590 vs 0.583 | +0.007 [-0.007, +0.022] | 2 / 3 |  | 0.663 vs 0.643 | +0.020 [+0.014, +0.027] | 4 / 1 | ✓ |
| 2a | CNN + ECA, attention pool − CNN, attention pool | RGB | 0.592 vs 0.593 | -0.000 [-0.016, +0.015] | 3 / 2 |  | 0.653 vs 0.655 | -0.002 [-0.009, +0.005] | 2 / 3 |  |
| 2a | CNN + CBAM, mean pool − CNN, mean pool | RGB | 0.588 vs 0.583 | +0.005 [-0.016, +0.025] | 3 / 2 |  | 0.652 vs 0.643 | +0.010 [-0.002, +0.020] | 5 / 0 |  |
| 2a | CNN + CBAM, attention pool − CNN, attention pool | RGB | 0.573 vs 0.593 | -0.019 [-0.042, +0.003] | 1 / 4 |  | 0.654 vs 0.655 | -0.001 [-0.013, +0.010] | 2 / 3 |  |
| 2a | small ResNet + ECA, mean pool − small ResNet, mean pool | RGB | 0.594 vs 0.591 | +0.003 [-0.011, +0.019] | 5 / 0 |  | 0.653 vs 0.644 | +0.009 [+0.002, +0.016] | 4 / 1 | ✓ |
| 2a | small ResNet + ECA, attention pool − small ResNet, attention pool | RGB | 0.593 vs 0.593 | +0.000 [-0.015, +0.016] | 2 / 2 |  | 0.654 vs 0.651 | +0.003 [-0.004, +0.010] | 4 / 1 |  |
| 2a | small ResNet + CBAM, mean pool − small ResNet, mean pool | RGB | 0.594 vs 0.591 | +0.003 [-0.017, +0.024] | 5 / 0 |  | 0.655 vs 0.644 | +0.011 [+0.000, +0.021] | 5 / 0 | ✓ |
| 2a | small ResNet + CBAM, attention pool − small ResNet, attention pool | RGB | 0.596 vs 0.593 | +0.003 [-0.014, +0.022] | 3 / 2 |  | 0.664 vs 0.651 | +0.012 [+0.003, +0.023] | 5 / 0 | ✓ |
| 2b | CNN, attention pool − CNN, mean pool | 204 bands | 0.586 vs 0.607 | -0.020 [-0.036, -0.004] | 1 / 4 | ✗ | 0.652 vs 0.649 | +0.003 [-0.007, +0.014] | 3 / 2 |  |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | 204 bands | 0.598 vs 0.596 | +0.002 [-0.015, +0.018] | 1 / 4 |  | 0.639 vs 0.647 | -0.008 [-0.018, +0.002] | 2 / 3 |  |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | 204 bands | 0.601 vs 0.616 | -0.014 [-0.035, +0.006] | 2 / 3 |  | 0.657 vs 0.664 | -0.008 [-0.020, +0.005] | 1 / 4 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | 204 bands | 0.591 vs 0.601 | -0.010 [-0.028, +0.011] | 1 / 4 |  | 0.651 vs 0.660 | -0.009 [-0.021, +0.003] | 1 / 4 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | 204 bands | 0.581 vs 0.597 | -0.017 [-0.037, +0.004] | 1 / 4 |  | 0.645 vs 0.653 | -0.008 [-0.019, +0.004] | 3 / 2 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | 204 bands | 0.612 vs 0.592 | +0.020 [-0.001, +0.041] | 4 / 1 |  | 0.663 vs 0.649 | +0.014 [+0.005, +0.024] | 4 / 1 | ✓ |
| 2b | CNN, attention pool − CNN, mean pool | RGB | 0.593 vs 0.583 | +0.010 [-0.004, +0.026] | 4 / 1 |  | 0.655 vs 0.643 | +0.013 [+0.006, +0.020] | 4 / 1 | ✓ |
| 2b | CNN + ECA, attention pool − CNN + ECA, mean pool | RGB | 0.592 vs 0.590 | +0.002 [-0.011, +0.015] | 4 / 1 |  | 0.653 vs 0.663 | -0.010 [-0.017, -0.003] | 1 / 4 | ✗ |
| 2b | CNN + CBAM, attention pool − CNN + CBAM, mean pool | RGB | 0.573 vs 0.588 | -0.015 [-0.033, +0.005] | 1 / 4 |  | 0.654 vs 0.652 | +0.002 [-0.007, +0.011] | 2 / 3 |  |
| 2b | small ResNet, attention pool − small ResNet, mean pool | RGB | 0.593 vs 0.591 | +0.003 [-0.016, +0.023] | 4 / 1 |  | 0.651 vs 0.644 | +0.008 [-0.002, +0.017] | 2 / 3 |  |
| 2b | small ResNet + ECA, attention pool − small ResNet + ECA, mean pool | RGB | 0.593 vs 0.594 | -0.001 [-0.018, +0.017] | 2 / 3 |  | 0.654 vs 0.653 | +0.001 [-0.005, +0.008] | 4 / 1 |  |
| 2b | small ResNet + CBAM, attention pool − small ResNet + CBAM, mean pool | RGB | 0.596 vs 0.594 | +0.002 [-0.014, +0.021] | 1 / 4 |  | 0.664 vs 0.655 | +0.009 [+0.001, +0.017] | 4 / 1 | ✓ |
| 3 | small ResNet, mean pool − CNN, mean pool | 204 bands | 0.601 vs 0.607 | -0.006 [-0.022, +0.010] | 4 / 1 |  | 0.660 vs 0.649 | +0.011 [+0.003, +0.019] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | 204 bands | 0.591 vs 0.586 | +0.004 [-0.013, +0.021] | 2 / 3 |  | 0.651 vs 0.652 | -0.001 [-0.012, +0.009] | 2 / 3 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | 204 bands | 0.597 vs 0.596 | +0.001 [-0.016, +0.019] | 5 / 0 |  | 0.653 vs 0.647 | +0.006 [-0.005, +0.017] | 5 / 0 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | 204 bands | 0.581 vs 0.598 | -0.017 [-0.038, +0.004] | 3 / 2 |  | 0.645 vs 0.639 | +0.006 [-0.005, +0.017] | 4 / 1 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands | 0.592 vs 0.616 | -0.023 [-0.047, -0.002] | 0 / 5 | ✗ | 0.649 vs 0.664 | -0.015 [-0.029, -0.002] | 0 / 5 | ✗ |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands | 0.612 vs 0.601 | +0.011 [-0.012, +0.033] | 3 / 2 |  | 0.663 vs 0.657 | +0.006 [-0.006, +0.020] | 3 / 2 |  |
| 3 | small ResNet, mean pool − CNN, mean pool | RGB | 0.591 vs 0.583 | +0.008 [-0.011, +0.026] | 2 / 3 |  | 0.644 vs 0.643 | +0.001 [-0.006, +0.009] | 3 / 2 |  |
| 3 | small ResNet, attention pool − CNN, attention pool | RGB | 0.593 vs 0.593 | +0.000 [-0.019, +0.019] | 3 / 2 |  | 0.651 vs 0.655 | -0.004 [-0.013, +0.005] | 1 / 4 |  |
| 3 | small ResNet + ECA, mean pool − CNN + ECA, mean pool | RGB | 0.594 vs 0.590 | +0.004 [-0.013, +0.022] | 3 / 2 |  | 0.653 vs 0.663 | -0.010 [-0.018, -0.003] | 2 / 3 |  |
| 3 | small ResNet + ECA, attention pool − CNN + ECA, attention pool | RGB | 0.593 vs 0.592 | +0.001 [-0.014, +0.017] | 4 / 1 |  | 0.654 vs 0.653 | +0.001 [-0.007, +0.009] | 3 / 2 |  |
| 3 | small ResNet + CBAM, mean pool − CNN + CBAM, mean pool | RGB | 0.594 vs 0.588 | +0.006 [-0.016, +0.028] | 3 / 2 |  | 0.655 vs 0.652 | +0.003 [-0.008, +0.014] | 3 / 2 |  |
| 3 | small ResNet + CBAM, attention pool − CNN + CBAM, attention pool | RGB | 0.596 vs 0.573 | +0.023 [+0.001, +0.046] | 3 / 2 |  | 0.664 vs 0.654 | +0.010 [-0.001, +0.021] | 4 / 1 |  |
| 4 | logistic regression − logistic regression | 204 bands − RGB | 0.590 vs 0.585 | +0.005 [-0.025, +0.036] | single fits |  | 0.634 vs 0.615 | +0.019 [-0.008, +0.048] | single fits |  |
| 4 | CNN, mean pool − CNN, mean pool | 204 bands − RGB | 0.607 vs 0.583 | +0.024 [-0.002, +0.049] | 4 / 1 |  | 0.649 vs 0.643 | +0.006 [-0.015, +0.027] | 4 / 1 |  |
| 4 | CNN, attention pool − CNN, attention pool | 204 bands − RGB | 0.586 vs 0.593 | -0.006 [-0.030, +0.017] | 2 / 3 |  | 0.652 vs 0.655 | -0.003 [-0.024, +0.018] | 0 / 5 |  |
| 4 | CNN + ECA, mean pool − CNN + ECA, mean pool | 204 bands − RGB | 0.596 vs 0.590 | +0.006 [-0.019, +0.032] | 1 / 4 |  | 0.647 vs 0.663 | -0.016 [-0.036, +0.004] | 0 / 5 |  |
| 4 | CNN + ECA, attention pool − CNN + ECA, attention pool | 204 bands − RGB | 0.598 vs 0.592 | +0.006 [-0.020, +0.031] | 1 / 4 |  | 0.639 vs 0.653 | -0.014 [-0.034, +0.006] | 1 / 4 |  |
| 4 | CNN + CBAM, mean pool − CNN + CBAM, mean pool | 204 bands − RGB | 0.616 vs 0.588 | +0.028 [+0.003, +0.054] | 4 / 1 | ✓ | 0.664 vs 0.652 | +0.012 [-0.008, +0.033] | 4 / 1 |  |
| 4 | CNN + CBAM, attention pool − CNN + CBAM, attention pool | 204 bands − RGB | 0.601 vs 0.573 | +0.028 [+0.002, +0.054] | 3 / 2 |  | 0.657 vs 0.654 | +0.002 [-0.018, +0.022] | 3 / 2 |  |
| 4 | small ResNet, mean pool − small ResNet, mean pool | 204 bands − RGB | 0.601 vs 0.591 | +0.010 [-0.016, +0.036] | 5 / 0 |  | 0.660 vs 0.644 | +0.016 [-0.006, +0.037] | 5 / 0 |  |
| 4 | small ResNet, attention pool − small ResNet, attention pool | 204 bands − RGB | 0.591 vs 0.593 | -0.002 [-0.027, +0.025] | 1 / 4 |  | 0.651 vs 0.651 | -0.000 [-0.019, +0.019] | 2 / 3 |  |
| 4 | small ResNet + ECA, mean pool − small ResNet + ECA, mean pool | 204 bands − RGB | 0.597 vs 0.594 | +0.003 [-0.022, +0.030] | 3 / 2 |  | 0.653 vs 0.653 | -0.000 [-0.023, +0.023] | 1 / 4 |  |
| 4 | small ResNet + ECA, attention pool − small ResNet + ECA, attention pool | 204 bands − RGB | 0.581 vs 0.593 | -0.013 [-0.039, +0.014] | 3 / 2 |  | 0.645 vs 0.654 | -0.009 [-0.030, +0.012] | 2 / 3 |  |
| 4 | small ResNet + CBAM, mean pool − small ResNet + CBAM, mean pool | 204 bands − RGB | 0.592 vs 0.594 | -0.002 [-0.025, +0.022] | 0 / 5 |  | 0.649 vs 0.655 | -0.006 [-0.028, +0.014] | 0 / 5 |  |
| 4 | small ResNet + CBAM, attention pool − small ResNet + CBAM, attention pool | 204 bands − RGB | 0.612 vs 0.596 | +0.016 [-0.011, +0.041] | 3 / 2 |  | 0.663 vs 0.664 | -0.001 [-0.021, +0.019] | 1 / 4 |  |

Marked, of 103 comparisons: balanced accuracy 2 ✓ and 6 ✗; AUC 24 ✓ and 5 ✗. Chance alone would put about 5.2 intervals per score off 0 (fewer once the seeds must agree).

## MOO (six heads)

**SGD learning rate per method**

| method | six-head CNN | six-head small ResNet |
|---|---|---|
| LS | 0.003 | pending |
| MGDA | pending | pending |
| MGDA-GN | pending | pending |
| MGDA-LN | pending | pending |
| MGDA-LGN | pending | pending |
| SVD-PGA | pending | pending |
| OSNMF-PGA | pending | pending |
| UPGrad | pending | pending |

### Variety (4 classes), all 998 leaves

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.885 [0.870, 0.900] | 0.985 [0.981, 0.988] | 0.963 [0.954, 0.971] | 0.675 [0.649, 0.702] | 0.864 [0.848, 0.880] | 0.693 [0.667, 0.724] |
| CNN, attention pool | 0.885 [0.873, 0.897] | 0.986 [0.983, 0.988] | 0.965 [0.960, 0.970] | 0.903 [0.886, 0.919] | 0.986 [0.983, 0.990] | 0.966 [0.958, 0.974] |
| small ResNet, attention pool | 0.895 [0.885, 0.905] | 0.984 [0.981, 0.987] | 0.963 [0.957, 0.970] | 0.904 [0.887, 0.920] | 0.988 [0.984, 0.991] | 0.968 [0.959, 0.976] |
| six-head CNN, AdamW, LS | 0.880 [0.868, 0.891] | 0.982 [0.980, 0.985] | 0.960 [0.956, 0.965] | pending | pending | pending |
| six-head CNN, AdamW, MGDA | 0.888 [0.873, 0.902] | 0.982 [0.978, 0.986] | 0.956 [0.947, 0.964] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-GN | 0.832 [0.816, 0.848] | 0.967 [0.963, 0.971] | 0.927 [0.919, 0.936] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LN | 0.845 [0.831, 0.859] | 0.976 [0.972, 0.979] | 0.945 [0.938, 0.952] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LGN | 0.863 [0.847, 0.877] | 0.972 [0.968, 0.976] | 0.940 [0.931, 0.948] | pending | pending | pending |
| six-head CNN, AdamW, SVD-PGA | 0.859 [0.845, 0.873] | 0.964 [0.957, 0.971] | 0.936 [0.927, 0.945] | pending | pending | pending |
| six-head CNN, AdamW, OSNMF-PGA | 0.864 [0.851, 0.878] | 0.969 [0.965, 0.974] | 0.932 [0.923, 0.940] | pending | pending | pending |
| six-head CNN, AdamW, UPGrad | 0.897 [0.885, 0.908] | 0.983 [0.981, 0.986] | 0.964 [0.959, 0.969] | pending | pending | pending |
| six-head CNN, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | 0.906 [0.895, 0.917] | 0.985 [0.982, 0.987] | 0.968 [0.963, 0.972] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA | 0.876 [0.862, 0.890] | 0.964 [0.959, 0.968] | 0.934 [0.924, 0.942] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-GN | 0.864 [0.850, 0.878] | 0.954 [0.949, 0.959] | 0.929 [0.921, 0.936] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LN | 0.866 [0.853, 0.879] | 0.975 [0.971, 0.979] | 0.946 [0.938, 0.954] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LGN | 0.879 [0.864, 0.893] | 0.968 [0.963, 0.973] | 0.941 [0.931, 0.950] | pending | pending | pending |
| six-head small ResNet, AdamW, SVD-PGA | 0.816 [0.801, 0.831] | 0.960 [0.954, 0.965] | 0.922 [0.913, 0.931] | pending | pending | pending |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.884 [0.872, 0.897] | 0.962 [0.956, 0.967] | 0.938 [0.929, 0.947] | pending | pending | pending |
| six-head small ResNet, AdamW, UPGrad | 0.907 [0.896, 0.918] | 0.982 [0.979, 0.985] | 0.962 [0.956, 0.968] | pending | pending | pending |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending | pending | pending |

AUPRC chance: 0.250 (mean class share).

Comparisons (# column): **5a** each aggregator against LS, same network, optimizer and bands; **6** six-head LS (AdamW) against the single-task model, same network, attention pooling.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 5a | six-head CNN, AdamW, MGDA − six-head CNN, AdamW, LS | 204 bands | 0.888 vs 0.880 | +0.008 [-0.007, +0.022] | 1 / 4 |  | 0.982 vs 0.982 | -0.000 [-0.003, +0.003] | 0 / 5 |  |
| 5a | six-head CNN, AdamW, MGDA-GN − six-head CNN, AdamW, LS | 204 bands | 0.832 vs 0.880 | -0.048 [-0.065, -0.033] | 0 / 5 | ✗ | 0.967 vs 0.982 | -0.015 [-0.019, -0.012] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, MGDA-LN − six-head CNN, AdamW, LS | 204 bands | 0.845 vs 0.880 | -0.035 [-0.048, -0.023] | 0 / 5 | ✗ | 0.976 vs 0.982 | -0.007 [-0.010, -0.004] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | 0.863 vs 0.880 | -0.017 [-0.030, -0.003] | 0 / 5 | ✗ | 0.972 vs 0.982 | -0.010 [-0.013, -0.007] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, SVD-PGA − six-head CNN, AdamW, LS | 204 bands | 0.859 vs 0.880 | -0.021 [-0.037, -0.006] | 0 / 5 | ✗ | 0.964 vs 0.982 | -0.018 [-0.025, -0.012] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | 0.864 vs 0.880 | -0.016 [-0.030, -0.001] | 0 / 5 | ✗ | 0.969 vs 0.982 | -0.013 [-0.017, -0.009] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, UPGrad − six-head CNN, AdamW, LS | 204 bands | 0.897 vs 0.880 | +0.017 [+0.007, +0.027] | 2 / 3 |  | 0.983 vs 0.982 | +0.001 [-0.001, +0.003] | 4 / 1 |  |
| 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | 0.876 vs 0.906 | -0.030 [-0.044, -0.015] | 0 / 5 | ✗ | 0.964 vs 0.985 | -0.021 [-0.024, -0.018] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | 0.864 vs 0.906 | -0.042 [-0.057, -0.029] | 0 / 5 | ✗ | 0.954 vs 0.985 | -0.031 [-0.035, -0.027] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | 0.866 vs 0.906 | -0.040 [-0.053, -0.027] | 0 / 5 | ✗ | 0.975 vs 0.985 | -0.010 [-0.013, -0.006] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LGN − six-head small ResNet, AdamW, LS | 204 bands | 0.879 vs 0.906 | -0.027 [-0.040, -0.013] | 0 / 5 | ✗ | 0.968 vs 0.985 | -0.017 [-0.021, -0.013] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.816 vs 0.906 | -0.090 [-0.104, -0.076] | 0 / 5 | ✗ | 0.960 vs 0.985 | -0.025 [-0.030, -0.020] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.884 vs 0.906 | -0.022 [-0.035, -0.009] | 0 / 5 | ✗ | 0.962 vs 0.985 | -0.023 [-0.028, -0.019] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | 0.907 vs 0.906 | +0.001 [-0.009, +0.010] | 2 / 3 |  | 0.982 vs 0.985 | -0.003 [-0.005, -0.001] | 2 / 3 |  |
| 6 | six-head CNN, AdamW, LS − CNN, attention pool | 204 bands | 0.880 vs 0.885 | -0.005 [-0.013, +0.003] | 3 / 2 |  | 0.982 vs 0.986 | -0.003 [-0.005, -0.002] | 3 / 2 |  |
| 6 | six-head small ResNet, AdamW, LS − small ResNet, attention pool | 204 bands | 0.906 vs 0.895 | +0.011 [+0.002, +0.020] | 4 / 1 | ✓ | 0.985 vs 0.984 | +0.001 [-0.002, +0.003] | 3 / 2 |  |

Marked, of 16 comparisons: balanced accuracy 1 ✓ and 11 ✗; AUC 0 ✓ and 11 ✗. Chance alone would put about 0.8 intervals per score off 0 (fewer once the seeds must agree).

### Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked)

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.587 [0.557, 0.616] | 0.619 [0.594, 0.644] | 0.397 [0.374, 0.431] | 0.573 [0.546, 0.599] | 0.622 [0.595, 0.647] | 0.427 [0.401, 0.464] |
| variety-only rule | 0.676 [0.676, 0.676] | 0.652 [0.652, 0.652] | 0.418 [0.418, 0.418] | 0.676 [0.676, 0.676] | 0.652 [0.652, 0.652] | 0.418 [0.418, 0.418] |
| CNN, attention pool | 0.595 [0.576, 0.616] | 0.624 [0.603, 0.644] | 0.436 [0.408, 0.470] | 0.615 [0.590, 0.638] | 0.614 [0.589, 0.639] | 0.408 [0.385, 0.441] |
| small ResNet, attention pool | 0.611 [0.590, 0.635] | 0.661 [0.640, 0.682] | 0.473 [0.444, 0.511] | 0.630 [0.606, 0.652] | 0.633 [0.609, 0.656] | 0.423 [0.400, 0.457] |
| six-head CNN, AdamW, LS | 0.622 [0.606, 0.639] | 0.675 [0.663, 0.688] | 0.495 [0.473, 0.520] | pending | pending | pending |
| six-head CNN, AdamW, MGDA | 0.604 [0.590, 0.618] | 0.664 [0.652, 0.675] | 0.451 [0.433, 0.477] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-GN | 0.621 [0.609, 0.634] | 0.682 [0.670, 0.694] | 0.497 [0.476, 0.521] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LN | 0.628 [0.613, 0.644] | 0.669 [0.656, 0.681] | 0.471 [0.457, 0.494] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LGN | 0.595 [0.581, 0.610] | 0.655 [0.642, 0.667] | 0.454 [0.435, 0.480] | pending | pending | pending |
| six-head CNN, AdamW, SVD-PGA | 0.630 [0.613, 0.647] | 0.673 [0.658, 0.687] | 0.494 [0.470, 0.521] | pending | pending | pending |
| six-head CNN, AdamW, OSNMF-PGA | 0.611 [0.597, 0.626] | 0.671 [0.659, 0.682] | 0.482 [0.459, 0.510] | pending | pending | pending |
| six-head CNN, AdamW, UPGrad | 0.618 [0.605, 0.632] | 0.671 [0.659, 0.683] | 0.485 [0.465, 0.510] | pending | pending | pending |
| six-head CNN, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | 0.611 [0.603, 0.619] | 0.643 [0.631, 0.655] | 0.474 [0.453, 0.503] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA | 0.635 [0.620, 0.650] | 0.666 [0.654, 0.678] | 0.487 [0.466, 0.515] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-GN | 0.630 [0.615, 0.646] | 0.683 [0.672, 0.695] | 0.484 [0.467, 0.509] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LN | 0.630 [0.614, 0.645] | 0.683 [0.670, 0.696] | 0.501 [0.478, 0.529] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LGN | 0.617 [0.598, 0.637] | 0.665 [0.649, 0.681] | 0.479 [0.453, 0.511] | pending | pending | pending |
| six-head small ResNet, AdamW, SVD-PGA | 0.641 [0.625, 0.656] | 0.683 [0.670, 0.695] | 0.488 [0.471, 0.510] | pending | pending | pending |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.618 [0.611, 0.624] | 0.668 [0.658, 0.678] | 0.468 [0.447, 0.497] | pending | pending | pending |
| six-head small ResNet, AdamW, UPGrad | 0.620 [0.605, 0.635] | 0.678 [0.665, 0.690] | 0.490 [0.464, 0.523] | pending | pending | pending |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending | pending | pending |

AUPRC chance: 0.341 (share of diseased leaves).

Comparisons (# column): **1b** against the variety-only rule (pooled sets); **5a** each aggregator against LS, same network, optimizer and bands; **6** six-head LS (AdamW) against the single-task model, same network, attention pooling.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 5a | six-head CNN, AdamW, MGDA − six-head CNN, AdamW, LS | 204 bands | 0.604 vs 0.622 | -0.017 [-0.034, -0.001] | 2 / 3 |  | 0.664 vs 0.675 | -0.012 [-0.021, -0.002] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, MGDA-GN − six-head CNN, AdamW, LS | 204 bands | 0.621 vs 0.622 | -0.000 [-0.017, +0.017] | 3 / 2 |  | 0.682 vs 0.675 | +0.007 [-0.004, +0.017] | 3 / 2 |  |
| 5a | six-head CNN, AdamW, MGDA-LN − six-head CNN, AdamW, LS | 204 bands | 0.628 vs 0.622 | +0.007 [-0.013, +0.027] | 3 / 2 |  | 0.669 vs 0.675 | -0.006 [-0.018, +0.005] | 1 / 4 |  |
| 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | 0.595 vs 0.622 | -0.027 [-0.048, -0.007] | 2 / 3 |  | 0.655 vs 0.675 | -0.021 [-0.031, -0.010] | 0 / 5 | ✗ |
| 5a | six-head CNN, AdamW, SVD-PGA − six-head CNN, AdamW, LS | 204 bands | 0.630 vs 0.622 | +0.008 [-0.009, +0.026] | 2 / 3 |  | 0.673 vs 0.675 | -0.003 [-0.013, +0.008] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | 0.611 vs 0.622 | -0.011 [-0.028, +0.005] | 3 / 2 |  | 0.671 vs 0.675 | -0.005 [-0.014, +0.004] | 1 / 4 |  |
| 5a | six-head CNN, AdamW, UPGrad − six-head CNN, AdamW, LS | 204 bands | 0.618 vs 0.622 | -0.003 [-0.017, +0.010] | 3 / 2 |  | 0.671 vs 0.675 | -0.005 [-0.012, +0.003] | 1 / 4 |  |
| 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | 0.635 vs 0.611 | +0.024 [+0.006, +0.041] | 3 / 2 |  | 0.666 vs 0.643 | +0.023 [+0.013, +0.034] | 4 / 1 | ✓ |
| 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | 0.630 vs 0.611 | +0.020 [+0.002, +0.038] | 4 / 1 | ✓ | 0.683 vs 0.643 | +0.040 [+0.031, +0.050] | 5 / 0 | ✓ |
| 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | 0.630 vs 0.611 | +0.019 [+0.002, +0.035] | 4 / 1 | ✓ | 0.683 vs 0.643 | +0.040 [+0.031, +0.050] | 4 / 1 | ✓ |
| 5a | six-head small ResNet, AdamW, MGDA-LGN − six-head small ResNet, AdamW, LS | 204 bands | 0.617 vs 0.611 | +0.006 [-0.012, +0.026] | 4 / 1 |  | 0.665 vs 0.643 | +0.022 [+0.009, +0.033] | 3 / 2 |  |
| 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.641 vs 0.611 | +0.031 [+0.014, +0.047] | 5 / 0 | ✓ | 0.683 vs 0.643 | +0.040 [+0.031, +0.049] | 5 / 0 | ✓ |
| 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.618 vs 0.611 | +0.007 [-0.003, +0.017] | 5 / 0 |  | 0.668 vs 0.643 | +0.025 [+0.016, +0.034] | 3 / 2 |  |
| 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | 0.620 vs 0.611 | +0.010 [-0.006, +0.026] | 4 / 1 |  | 0.678 vs 0.643 | +0.035 [+0.026, +0.043] | 4 / 1 | ✓ |
| 6 | six-head CNN, AdamW, LS − CNN, attention pool | 204 bands | 0.622 vs 0.595 | +0.027 [+0.004, +0.047] | 5 / 0 | ✓ | 0.675 vs 0.624 | +0.052 [+0.032, +0.071] | 5 / 0 | ✓ |
| 6 | six-head small ResNet, AdamW, LS − small ResNet, attention pool | 204 bands | 0.611 vs 0.611 | -0.001 [-0.024, +0.021] | 2 / 3 |  | 0.643 vs 0.661 | -0.018 [-0.036, +0.001] | 2 / 3 |  |
| 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | 0.622 vs 0.676 | -0.054 [-0.071, -0.038] | 0 / 5 | ✗ | 0.675 vs 0.652 | +0.023 [+0.011, +0.036] | 5 / 0 | ✓ |
| 1b | six-head CNN, AdamW, MGDA − variety-only rule | 204 bands | 0.604 vs 0.676 | -0.072 [-0.086, -0.058] | 0 / 5 | ✗ | 0.664 vs 0.652 | +0.012 [-0.000, +0.023] | 3 / 2 |  |
| 1b | six-head CNN, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.621 vs 0.676 | -0.055 [-0.068, -0.042] | 0 / 5 | ✗ | 0.682 vs 0.652 | +0.030 [+0.018, +0.042] | 3 / 2 |  |
| 1b | six-head CNN, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.628 vs 0.676 | -0.048 [-0.064, -0.032] | 0 / 5 | ✗ | 0.669 vs 0.652 | +0.017 [+0.004, +0.029] | 2 / 3 |  |
| 1b | six-head CNN, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.595 vs 0.676 | -0.082 [-0.096, -0.067] | 0 / 5 | ✗ | 0.655 vs 0.652 | +0.003 [-0.010, +0.015] | 0 / 5 |  |
| 1b | six-head CNN, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.630 vs 0.676 | -0.047 [-0.063, -0.029] | 0 / 5 | ✗ | 0.673 vs 0.652 | +0.021 [+0.006, +0.035] | 3 / 2 |  |
| 1b | six-head CNN, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.611 vs 0.676 | -0.065 [-0.079, -0.050] | 0 / 5 | ✗ | 0.671 vs 0.652 | +0.019 [+0.007, +0.030] | 2 / 3 |  |
| 1b | six-head CNN, AdamW, UPGrad − variety-only rule | 204 bands | 0.618 vs 0.676 | -0.058 [-0.071, -0.044] | 0 / 5 | ✗ | 0.671 vs 0.652 | +0.019 [+0.007, +0.031] | 3 / 2 |  |
| 1b | six-head small ResNet, AdamW, LS − variety-only rule | 204 bands | 0.611 vs 0.676 | -0.066 [-0.074, -0.057] | 0 / 5 | ✗ | 0.643 vs 0.652 | -0.009 [-0.021, +0.003] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, MGDA − variety-only rule | 204 bands | 0.635 vs 0.676 | -0.041 [-0.056, -0.026] | 0 / 5 | ✗ | 0.666 vs 0.652 | +0.014 [+0.002, +0.026] | 3 / 2 |  |
| 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.630 vs 0.676 | -0.046 [-0.061, -0.030] | 0 / 5 | ✗ | 0.683 vs 0.652 | +0.032 [+0.020, +0.043] | 5 / 0 | ✓ |
| 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.630 vs 0.676 | -0.046 [-0.062, -0.031] | 0 / 5 | ✗ | 0.683 vs 0.652 | +0.031 [+0.018, +0.044] | 3 / 2 |  |
| 1b | six-head small ResNet, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.617 vs 0.676 | -0.059 [-0.078, -0.039] | 0 / 5 | ✗ | 0.665 vs 0.652 | +0.013 [-0.003, +0.029] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.641 vs 0.676 | -0.035 [-0.051, -0.020] | 0 / 5 | ✗ | 0.683 vs 0.652 | +0.031 [+0.018, +0.043] | 4 / 1 | ✓ |
| 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.618 vs 0.676 | -0.058 [-0.065, -0.052] | 0 / 5 | ✗ | 0.668 vs 0.652 | +0.016 [+0.006, +0.026] | 2 / 3 |  |
| 1b | six-head small ResNet, AdamW, UPGrad − variety-only rule | 204 bands | 0.620 vs 0.676 | -0.056 [-0.071, -0.041] | 0 / 5 | ✗ | 0.678 vs 0.652 | +0.026 [+0.013, +0.038] | 3 / 2 |  |

Marked, of 32 comparisons: balanced accuracy 4 ✓ and 16 ✗; AUC 9 ✓ and 1 ✗. Chance alone would put about 1.6 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, all 998 leaves

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.663 [0.643, 0.684] | 0.724 [0.705, 0.742] | 0.808 [0.792, 0.825] | 0.641 [0.619, 0.664] | 0.683 [0.660, 0.706] | 0.792 [0.775, 0.811] |
| variety-only rule | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] |
| CNN, attention pool | 0.677 [0.660, 0.694] | 0.748 [0.732, 0.763] | 0.834 [0.823, 0.845] | 0.669 [0.650, 0.688] | 0.747 [0.732, 0.762] | 0.838 [0.827, 0.849] |
| small ResNet, attention pool | 0.686 [0.667, 0.704] | 0.752 [0.737, 0.767] | 0.839 [0.828, 0.849] | 0.671 [0.653, 0.690] | 0.744 [0.730, 0.759] | 0.837 [0.826, 0.847] |
| six-head CNN, AdamW, LS | 0.686 [0.672, 0.700] | 0.754 [0.744, 0.763] | 0.843 [0.837, 0.850] | pending | pending | pending |
| six-head CNN, AdamW, MGDA | 0.684 [0.672, 0.698] | 0.750 [0.741, 0.760] | 0.836 [0.828, 0.845] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-GN | 0.691 [0.673, 0.707] | 0.755 [0.744, 0.766] | 0.846 [0.838, 0.855] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LN | 0.693 [0.682, 0.705] | 0.765 [0.756, 0.775] | 0.852 [0.845, 0.861] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LGN | 0.697 [0.683, 0.711] | 0.758 [0.748, 0.767] | 0.848 [0.840, 0.857] | pending | pending | pending |
| six-head CNN, AdamW, SVD-PGA | 0.703 [0.690, 0.717] | 0.769 [0.759, 0.779] | 0.857 [0.851, 0.864] | pending | pending | pending |
| six-head CNN, AdamW, OSNMF-PGA | 0.695 [0.683, 0.707] | 0.767 [0.758, 0.776] | 0.850 [0.842, 0.860] | pending | pending | pending |
| six-head CNN, AdamW, UPGrad | 0.709 [0.694, 0.722] | 0.761 [0.752, 0.769] | 0.849 [0.843, 0.857] | pending | pending | pending |
| six-head CNN, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | 0.695 [0.683, 0.708] | 0.760 [0.752, 0.768] | 0.848 [0.842, 0.855] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA | 0.689 [0.676, 0.702] | 0.752 [0.742, 0.762] | 0.844 [0.836, 0.851] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-GN | 0.683 [0.673, 0.694] | 0.751 [0.743, 0.759] | 0.842 [0.837, 0.849] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LN | 0.676 [0.664, 0.687] | 0.748 [0.738, 0.757] | 0.847 [0.839, 0.854] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LGN | 0.695 [0.681, 0.710] | 0.762 [0.752, 0.772] | 0.852 [0.843, 0.860] | pending | pending | pending |
| six-head small ResNet, AdamW, SVD-PGA | 0.695 [0.681, 0.708] | 0.758 [0.749, 0.768] | 0.852 [0.844, 0.859] | pending | pending | pending |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.668 [0.653, 0.683] | 0.750 [0.740, 0.759] | 0.849 [0.841, 0.857] | pending | pending | pending |
| six-head small ResNet, AdamW, UPGrad | 0.695 [0.681, 0.710] | 0.756 [0.748, 0.764] | 0.848 [0.842, 0.854] | pending | pending | pending |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending | pending | pending |

AUPRC chance: 0.638 (share of diseased leaves).

Comparisons (# column): **1b** against the variety-only rule (pooled sets); **5a** each aggregator against LS, same network, optimizer and bands; **6** six-head LS (AdamW) against the single-task model, same network, attention pooling.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 5a | six-head CNN, AdamW, MGDA − six-head CNN, AdamW, LS | 204 bands | 0.684 vs 0.686 | -0.001 [-0.017, +0.014] | 2 / 3 |  | 0.750 vs 0.754 | -0.004 [-0.012, +0.004] | 1 / 4 |  |
| 5a | six-head CNN, AdamW, MGDA-GN − six-head CNN, AdamW, LS | 204 bands | 0.691 vs 0.686 | +0.005 [-0.012, +0.022] | 0 / 5 |  | 0.755 vs 0.754 | +0.001 [-0.007, +0.009] | 0 / 5 |  |
| 5a | six-head CNN, AdamW, MGDA-LN − six-head CNN, AdamW, LS | 204 bands | 0.693 vs 0.686 | +0.007 [-0.008, +0.022] | 2 / 3 |  | 0.765 vs 0.754 | +0.011 [+0.005, +0.018] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | 0.697 vs 0.686 | +0.011 [-0.004, +0.026] | 1 / 4 |  | 0.758 vs 0.754 | +0.004 [-0.004, +0.011] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, SVD-PGA − six-head CNN, AdamW, LS | 204 bands | 0.703 vs 0.686 | +0.018 [+0.003, +0.032] | 2 / 3 |  | 0.769 vs 0.754 | +0.015 [+0.008, +0.023] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | 0.695 vs 0.686 | +0.010 [-0.005, +0.025] | 3 / 2 |  | 0.767 vs 0.754 | +0.013 [+0.006, +0.021] | 4 / 1 | ✓ |
| 5a | six-head CNN, AdamW, UPGrad − six-head CNN, AdamW, LS | 204 bands | 0.709 vs 0.686 | +0.023 [+0.009, +0.038] | 3 / 2 |  | 0.761 vs 0.754 | +0.007 [+0.001, +0.012] | 3 / 2 |  |
| 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | 0.689 vs 0.695 | -0.006 [-0.021, +0.008] | 1 / 4 |  | 0.752 vs 0.760 | -0.008 [-0.015, -0.001] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | 0.683 vs 0.695 | -0.011 [-0.026, +0.003] | 1 / 4 |  | 0.751 vs 0.760 | -0.009 [-0.016, -0.003] | 1 / 4 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | 0.676 vs 0.695 | -0.019 [-0.034, -0.005] | 1 / 4 | ✗ | 0.748 vs 0.760 | -0.013 [-0.020, -0.006] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LGN − six-head small ResNet, AdamW, LS | 204 bands | 0.695 vs 0.695 | -0.000 [-0.015, +0.014] | 2 / 3 |  | 0.762 vs 0.760 | +0.002 [-0.005, +0.009] | 1 / 4 |  |
| 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.695 vs 0.695 | -0.000 [-0.016, +0.015] | 2 / 3 |  | 0.758 vs 0.760 | -0.002 [-0.009, +0.006] | 3 / 2 |  |
| 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.668 vs 0.695 | -0.027 [-0.044, -0.011] | 1 / 4 | ✗ | 0.750 vs 0.760 | -0.010 [-0.017, -0.004] | 1 / 4 | ✗ |
| 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | 0.695 vs 0.695 | +0.000 [-0.014, +0.014] | 2 / 3 |  | 0.756 vs 0.760 | -0.005 [-0.010, +0.001] | 2 / 3 |  |
| 6 | six-head CNN, AdamW, LS − CNN, attention pool | 204 bands | 0.686 vs 0.677 | +0.008 [-0.011, +0.027] | 5 / 0 |  | 0.754 vs 0.748 | +0.006 [-0.006, +0.019] | 5 / 0 |  |
| 6 | six-head small ResNet, AdamW, LS − small ResNet, attention pool | 204 bands | 0.695 vs 0.686 | +0.009 [-0.010, +0.029] | 4 / 1 |  | 0.760 vs 0.752 | +0.008 [-0.003, +0.021] | 5 / 0 |  |
| 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | 0.686 vs 0.706 | -0.020 [-0.033, -0.006] | 0 / 5 | ✗ | 0.754 vs 0.764 | -0.010 [-0.020, -0.001] | 0 / 5 | ✗ |
| 1b | six-head CNN, AdamW, MGDA − variety-only rule | 204 bands | 0.684 vs 0.706 | -0.022 [-0.034, -0.008] | 0 / 5 | ✗ | 0.750 vs 0.764 | -0.014 [-0.023, -0.004] | 0 / 5 | ✗ |
| 1b | six-head CNN, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.691 vs 0.706 | -0.015 [-0.033, +0.001] | 0 / 5 |  | 0.755 vs 0.764 | -0.009 [-0.021, +0.001] | 0 / 5 |  |
| 1b | six-head CNN, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.693 vs 0.706 | -0.013 [-0.024, -0.001] | 0 / 5 | ✗ | 0.765 vs 0.764 | +0.001 [-0.008, +0.010] | 0 / 5 |  |
| 1b | six-head CNN, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.697 vs 0.706 | -0.009 [-0.023, +0.005] | 0 / 5 |  | 0.758 vs 0.764 | -0.006 [-0.016, +0.003] | 0 / 5 |  |
| 1b | six-head CNN, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.703 vs 0.706 | -0.003 [-0.016, +0.011] | 0 / 5 |  | 0.769 vs 0.764 | +0.005 [-0.005, +0.015] | 1 / 4 |  |
| 1b | six-head CNN, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.695 vs 0.706 | -0.010 [-0.022, +0.001] | 1 / 4 |  | 0.767 vs 0.764 | +0.003 [-0.007, +0.012] | 1 / 4 |  |
| 1b | six-head CNN, AdamW, UPGrad − variety-only rule | 204 bands | 0.709 vs 0.706 | +0.003 [-0.011, +0.016] | 0 / 5 |  | 0.761 vs 0.764 | -0.003 [-0.012, +0.004] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, LS − variety-only rule | 204 bands | 0.695 vs 0.706 | -0.011 [-0.023, +0.002] | 0 / 5 |  | 0.760 vs 0.764 | -0.004 [-0.012, +0.004] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, MGDA − variety-only rule | 204 bands | 0.689 vs 0.706 | -0.017 [-0.030, -0.004] | 0 / 5 | ✗ | 0.752 vs 0.764 | -0.012 [-0.023, -0.002] | 0 / 5 | ✗ |
| 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.683 vs 0.706 | -0.022 [-0.033, -0.012] | 0 / 5 | ✗ | 0.751 vs 0.764 | -0.013 [-0.021, -0.005] | 0 / 5 | ✗ |
| 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.676 vs 0.706 | -0.030 [-0.042, -0.019] | 0 / 5 | ✗ | 0.748 vs 0.764 | -0.017 [-0.026, -0.008] | 0 / 5 | ✗ |
| 1b | six-head small ResNet, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.695 vs 0.706 | -0.011 [-0.025, +0.004] | 0 / 5 |  | 0.762 vs 0.764 | -0.002 [-0.013, +0.008] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.695 vs 0.706 | -0.011 [-0.025, +0.003] | 0 / 5 |  | 0.758 vs 0.764 | -0.006 [-0.016, +0.004] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.668 vs 0.706 | -0.038 [-0.053, -0.023] | 0 / 5 | ✗ | 0.750 vs 0.764 | -0.014 [-0.025, -0.005] | 0 / 5 | ✗ |
| 1b | six-head small ResNet, AdamW, UPGrad − variety-only rule | 204 bands | 0.695 vs 0.706 | -0.011 [-0.025, +0.004] | 0 / 5 |  | 0.756 vs 0.764 | -0.009 [-0.017, -0.001] | 0 / 5 | ✗ |

Marked, of 32 comparisons: balanced accuracy 0 ✓ and 9 ✗; AUC 1 ✓ and 11 ✗. Chance alone would put about 1.6 intervals per score off 0 (fewer once the seeds must agree).

### Red blotch, all 998 leaves, scored without Cab Franc

| model | 204 bands: bal. acc. [95% CI] | 204 bands: AUC [95% CI] | 204 bands: AUPRC [95% CI] | RGB: bal. acc. [95% CI] | RGB: AUC [95% CI] | RGB: AUPRC [95% CI] |
|---|---|---|---|---|---|---|
| logistic regression | 0.590 [0.566, 0.615] | 0.634 [0.611, 0.658] | 0.640 [0.616, 0.670] | 0.585 [0.559, 0.611] | 0.615 [0.587, 0.642] | 0.637 [0.607, 0.670] |
| variety-only rule | 0.609 [0.609, 0.609] | 0.645 [0.645, 0.645] | 0.647 [0.647, 0.647] | 0.609 [0.609, 0.609] | 0.645 [0.645, 0.645] | 0.647 [0.647, 0.647] |
| CNN, attention pool | 0.586 [0.567, 0.606] | 0.652 [0.632, 0.673] | 0.648 [0.623, 0.677] | 0.593 [0.571, 0.615] | 0.655 [0.635, 0.675] | 0.667 [0.644, 0.693] |
| small ResNet, attention pool | 0.591 [0.569, 0.612] | 0.651 [0.631, 0.671] | 0.639 [0.615, 0.669] | 0.593 [0.573, 0.615] | 0.651 [0.633, 0.671] | 0.663 [0.641, 0.691] |
| six-head CNN, AdamW, LS | 0.580 [0.562, 0.596] | 0.641 [0.628, 0.653] | 0.637 [0.621, 0.657] | pending | pending | pending |
| six-head CNN, AdamW, MGDA | 0.594 [0.577, 0.610] | 0.638 [0.625, 0.652] | 0.622 [0.603, 0.644] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-GN | 0.587 [0.566, 0.607] | 0.638 [0.621, 0.655] | 0.628 [0.610, 0.650] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LN | 0.599 [0.585, 0.613] | 0.657 [0.643, 0.671] | 0.658 [0.640, 0.680] | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LGN | 0.607 [0.589, 0.625] | 0.642 [0.627, 0.657] | 0.631 [0.612, 0.655] | pending | pending | pending |
| six-head CNN, AdamW, SVD-PGA | 0.613 [0.597, 0.629] | 0.659 [0.644, 0.674] | 0.663 [0.644, 0.684] | pending | pending | pending |
| six-head CNN, AdamW, OSNMF-PGA | 0.585 [0.569, 0.601] | 0.660 [0.645, 0.674] | 0.665 [0.649, 0.683] | pending | pending | pending |
| six-head CNN, AdamW, UPGrad | 0.621 [0.603, 0.638] | 0.646 [0.633, 0.659] | 0.645 [0.628, 0.665] | pending | pending | pending |
| six-head CNN, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | 0.600 [0.585, 0.616] | 0.647 [0.635, 0.660] | 0.649 [0.632, 0.671] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA | 0.608 [0.592, 0.624] | 0.637 [0.623, 0.651] | 0.642 [0.624, 0.664] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-GN | 0.563 [0.550, 0.576] | 0.634 [0.621, 0.646] | 0.633 [0.618, 0.652] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LN | 0.568 [0.553, 0.581] | 0.625 [0.611, 0.638] | 0.631 [0.613, 0.652] | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LGN | 0.605 [0.586, 0.623] | 0.651 [0.637, 0.666] | 0.642 [0.621, 0.667] | pending | pending | pending |
| six-head small ResNet, AdamW, SVD-PGA | 0.597 [0.580, 0.614] | 0.641 [0.627, 0.656] | 0.629 [0.609, 0.655] | pending | pending | pending |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.566 [0.549, 0.583] | 0.633 [0.618, 0.647] | 0.639 [0.619, 0.664] | pending | pending | pending |
| six-head small ResNet, AdamW, UPGrad | 0.598 [0.580, 0.616] | 0.637 [0.624, 0.649] | 0.643 [0.629, 0.661] | pending | pending | pending |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending | pending | pending |

AUPRC chance: 0.529 (share of diseased leaves).

Comparisons (# column): **1b** against the variety-only rule (pooled sets); **5a** each aggregator against LS, same network, optimizer and bands; **6** six-head LS (AdamW) against the single-task model, same network, attention pooling.

| # | A − B | bands | bal. acc. A vs B | Δ [95% CI] | seeds A > B / A < B |  | AUC A vs B | Δ [95% CI] | seeds A > B / A < B |  |
|---|---|---|---|---|---|---|---|---|---|---|
| 5a | six-head CNN, AdamW, MGDA − six-head CNN, AdamW, LS | 204 bands | 0.594 vs 0.580 | +0.014 [-0.006, +0.034] | 2 / 3 |  | 0.638 vs 0.641 | -0.002 [-0.014, +0.009] | 1 / 4 |  |
| 5a | six-head CNN, AdamW, MGDA-GN − six-head CNN, AdamW, LS | 204 bands | 0.587 vs 0.580 | +0.008 [-0.014, +0.030] | 1 / 4 |  | 0.638 vs 0.641 | -0.002 [-0.015, +0.009] | 0 / 5 |  |
| 5a | six-head CNN, AdamW, MGDA-LN − six-head CNN, AdamW, LS | 204 bands | 0.599 vs 0.580 | +0.019 [+0.000, +0.037] | 3 / 2 |  | 0.657 vs 0.641 | +0.016 [+0.006, +0.027] | 3 / 2 |  |
| 5a | six-head CNN, AdamW, MGDA-LGN − six-head CNN, AdamW, LS | 204 bands | 0.607 vs 0.580 | +0.027 [+0.008, +0.046] | 2 / 3 |  | 0.642 vs 0.641 | +0.001 [-0.010, +0.012] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, SVD-PGA − six-head CNN, AdamW, LS | 204 bands | 0.613 vs 0.580 | +0.033 [+0.015, +0.052] | 1 / 4 |  | 0.659 vs 0.641 | +0.018 [+0.007, +0.029] | 2 / 3 |  |
| 5a | six-head CNN, AdamW, OSNMF-PGA − six-head CNN, AdamW, LS | 204 bands | 0.585 vs 0.580 | +0.005 [-0.015, +0.024] | 3 / 2 |  | 0.660 vs 0.641 | +0.019 [+0.008, +0.030] | 4 / 1 | ✓ |
| 5a | six-head CNN, AdamW, UPGrad − six-head CNN, AdamW, LS | 204 bands | 0.621 vs 0.580 | +0.041 [+0.022, +0.061] | 2 / 3 |  | 0.646 vs 0.641 | +0.006 [-0.003, +0.013] | 2 / 3 |  |
| 5a | six-head small ResNet, AdamW, MGDA − six-head small ResNet, AdamW, LS | 204 bands | 0.608 vs 0.600 | +0.008 [-0.010, +0.026] | 3 / 2 |  | 0.637 vs 0.647 | -0.010 [-0.020, -0.000] | 0 / 5 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-GN − six-head small ResNet, AdamW, LS | 204 bands | 0.563 vs 0.600 | -0.037 [-0.054, -0.019] | 1 / 4 | ✗ | 0.634 vs 0.647 | -0.013 [-0.023, -0.003] | 1 / 4 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LN − six-head small ResNet, AdamW, LS | 204 bands | 0.568 vs 0.600 | -0.033 [-0.050, -0.015] | 1 / 4 | ✗ | 0.625 vs 0.647 | -0.022 [-0.033, -0.012] | 1 / 4 | ✗ |
| 5a | six-head small ResNet, AdamW, MGDA-LGN − six-head small ResNet, AdamW, LS | 204 bands | 0.605 vs 0.600 | +0.005 [-0.014, +0.023] | 3 / 2 |  | 0.651 vs 0.647 | +0.004 [-0.006, +0.015] | 2 / 3 |  |
| 5a | six-head small ResNet, AdamW, SVD-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.597 vs 0.600 | -0.003 [-0.022, +0.015] | 2 / 3 |  | 0.641 vs 0.647 | -0.006 [-0.017, +0.005] | 3 / 2 |  |
| 5a | six-head small ResNet, AdamW, OSNMF-PGA − six-head small ResNet, AdamW, LS | 204 bands | 0.566 vs 0.600 | -0.034 [-0.054, -0.014] | 2 / 3 |  | 0.633 vs 0.647 | -0.014 [-0.024, -0.005] | 1 / 4 | ✗ |
| 5a | six-head small ResNet, AdamW, UPGrad − six-head small ResNet, AdamW, LS | 204 bands | 0.598 vs 0.600 | -0.002 [-0.020, +0.015] | 2 / 3 |  | 0.637 vs 0.647 | -0.010 [-0.019, -0.002] | 1 / 4 | ✗ |
| 6 | six-head CNN, AdamW, LS − CNN, attention pool | 204 bands | 0.580 vs 0.586 | -0.007 [-0.030, +0.017] | 3 / 2 |  | 0.641 vs 0.652 | -0.011 [-0.029, +0.007] | 2 / 3 |  |
| 6 | six-head small ResNet, AdamW, LS − small ResNet, attention pool | 204 bands | 0.600 vs 0.591 | +0.009 [-0.014, +0.033] | 4 / 1 |  | 0.647 vs 0.651 | -0.004 [-0.020, +0.012] | 3 / 2 |  |
| 1b | six-head CNN, AdamW, LS − variety-only rule | 204 bands | 0.580 vs 0.609 | -0.029 [-0.047, -0.013] | 0 / 5 | ✗ | 0.641 vs 0.645 | -0.005 [-0.018, +0.008] | 1 / 4 |  |
| 1b | six-head CNN, AdamW, MGDA − variety-only rule | 204 bands | 0.594 vs 0.609 | -0.015 [-0.032, +0.001] | 1 / 4 |  | 0.638 vs 0.645 | -0.007 [-0.021, +0.006] | 1 / 4 |  |
| 1b | six-head CNN, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.587 vs 0.609 | -0.022 [-0.043, -0.002] | 0 / 5 | ✗ | 0.638 vs 0.645 | -0.007 [-0.025, +0.009] | 0 / 5 |  |
| 1b | six-head CNN, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.599 vs 0.609 | -0.010 [-0.024, +0.004] | 2 / 3 |  | 0.657 vs 0.645 | +0.012 [-0.002, +0.026] | 3 / 2 |  |
| 1b | six-head CNN, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.607 vs 0.609 | -0.002 [-0.020, +0.016] | 0 / 5 |  | 0.642 vs 0.645 | -0.003 [-0.018, +0.011] | 2 / 3 |  |
| 1b | six-head CNN, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.613 vs 0.609 | +0.004 [-0.012, +0.020] | 1 / 4 |  | 0.659 vs 0.645 | +0.014 [-0.002, +0.028] | 2 / 3 |  |
| 1b | six-head CNN, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.585 vs 0.609 | -0.024 [-0.040, -0.008] | 0 / 5 | ✗ | 0.660 vs 0.645 | +0.014 [+0.000, +0.028] | 1 / 4 |  |
| 1b | six-head CNN, AdamW, UPGrad − variety-only rule | 204 bands | 0.621 vs 0.609 | +0.012 [-0.006, +0.029] | 1 / 4 |  | 0.646 vs 0.645 | +0.001 [-0.012, +0.013] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, LS − variety-only rule | 204 bands | 0.600 vs 0.609 | -0.009 [-0.024, +0.007] | 1 / 4 |  | 0.647 vs 0.645 | +0.001 [-0.011, +0.014] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, MGDA − variety-only rule | 204 bands | 0.608 vs 0.609 | -0.001 [-0.017, +0.015] | 0 / 5 |  | 0.637 vs 0.645 | -0.009 [-0.023, +0.006] | 0 / 5 |  |
| 1b | six-head small ResNet, AdamW, MGDA-GN − variety-only rule | 204 bands | 0.563 vs 0.609 | -0.046 [-0.059, -0.033] | 0 / 5 | ✗ | 0.634 vs 0.645 | -0.012 [-0.024, +0.001] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, MGDA-LN − variety-only rule | 204 bands | 0.568 vs 0.609 | -0.042 [-0.056, -0.028] | 0 / 5 | ✗ | 0.625 vs 0.645 | -0.020 [-0.035, -0.007] | 0 / 5 | ✗ |
| 1b | six-head small ResNet, AdamW, MGDA-LGN − variety-only rule | 204 bands | 0.605 vs 0.609 | -0.004 [-0.023, +0.014] | 0 / 5 |  | 0.651 vs 0.645 | +0.006 [-0.008, +0.021] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, SVD-PGA − variety-only rule | 204 bands | 0.597 vs 0.609 | -0.012 [-0.029, +0.005] | 0 / 5 |  | 0.641 vs 0.645 | -0.004 [-0.019, +0.010] | 2 / 3 |  |
| 1b | six-head small ResNet, AdamW, OSNMF-PGA − variety-only rule | 204 bands | 0.566 vs 0.609 | -0.043 [-0.060, -0.026] | 0 / 5 | ✗ | 0.633 vs 0.645 | -0.013 [-0.027, +0.001] | 1 / 4 |  |
| 1b | six-head small ResNet, AdamW, UPGrad − variety-only rule | 204 bands | 0.598 vs 0.609 | -0.011 [-0.029, +0.007] | 0 / 5 |  | 0.637 vs 0.645 | -0.009 [-0.021, +0.003] | 1 / 4 |  |

Marked, of 32 comparisons: balanced accuracy 0 ✓ and 8 ✗; AUC 1 ✓ and 6 ✗. Chance alone would put about 1.6 intervals per score off 0 (fewer once the seeds must agree).

### One checkpoint for all six heads (BA · AUC)

204 bands:

| model | Variety (4 classes), all 998 leaves | Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | Red blotch, all 998 leaves | Red blotch, all 998 leaves, scored without Cab Franc |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.889 · 0.984 | 0.647 · 0.651 | 0.700 · 0.760 | 0.607 · 0.652 |
| six-head CNN, AdamW, MGDA | 0.890 · 0.982 | 0.653 · 0.640 | 0.694 · 0.738 | 0.600 · 0.628 |
| six-head CNN, AdamW, MGDA-GN | 0.833 · 0.970 | 0.606 · 0.625 | 0.686 · 0.748 | 0.591 · 0.654 |
| six-head CNN, AdamW, MGDA-LN | 0.867 · 0.972 | 0.652 · 0.650 | 0.692 · 0.771 | 0.599 · 0.668 |
| six-head CNN, AdamW, MGDA-LGN | 0.864 · 0.971 | 0.634 · 0.640 | 0.695 · 0.761 | 0.608 · 0.656 |
| six-head CNN, AdamW, SVD-PGA | 0.859 · 0.964 | 0.634 · 0.664 | 0.701 · 0.755 | 0.611 · 0.647 |
| six-head CNN, AdamW, OSNMF-PGA | 0.873 · 0.970 | 0.627 · 0.629 | 0.701 · 0.774 | 0.617 · 0.676 |
| six-head CNN, AdamW, UPGrad | 0.897 · 0.983 | 0.651 · 0.647 | 0.708 · 0.773 | 0.615 · 0.668 |
| six-head CNN, SGD, LS | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | 0.903 · 0.983 | 0.647 · 0.669 | 0.702 · 0.763 | 0.599 · 0.655 |
| six-head small ResNet, AdamW, MGDA | 0.875 · 0.962 | 0.591 · 0.665 | 0.687 · 0.755 | 0.616 · 0.653 |
| six-head small ResNet, AdamW, MGDA-GN | 0.864 · 0.953 | 0.624 · 0.636 | 0.680 · 0.742 | 0.606 · 0.642 |
| six-head small ResNet, AdamW, MGDA-LN | 0.881 · 0.970 | 0.576 · 0.642 | 0.692 · 0.760 | 0.607 · 0.652 |
| six-head small ResNet, AdamW, MGDA-LGN | 0.881 · 0.968 | 0.626 · 0.644 | 0.706 · 0.778 | 0.626 · 0.678 |
| six-head small ResNet, AdamW, SVD-PGA | 0.816 · 0.960 | 0.610 · 0.616 | 0.708 · 0.760 | 0.626 · 0.655 |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.882 · 0.962 | 0.677 · 0.717 | 0.693 · 0.750 | 0.601 · 0.648 |
| six-head small ResNet, AdamW, UPGrad | 0.908 · 0.983 | 0.645 · 0.664 | 0.702 · 0.771 | 0.604 · 0.663 |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending |

RGB:

| model | Variety (4 classes), all 998 leaves | Leafroll, Baco + Chardonnay + Vidal (Cab Franc masked) | Red blotch, all 998 leaves | Red blotch, all 998 leaves, scored without Cab Franc |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | pending | pending | pending | pending |
| six-head CNN, AdamW, MGDA | pending | pending | pending | pending |
| six-head CNN, AdamW, MGDA-GN | pending | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LN | pending | pending | pending | pending |
| six-head CNN, AdamW, MGDA-LGN | pending | pending | pending | pending |
| six-head CNN, AdamW, SVD-PGA | pending | pending | pending | pending |
| six-head CNN, AdamW, OSNMF-PGA | pending | pending | pending | pending |
| six-head CNN, AdamW, UPGrad | pending | pending | pending | pending |
| six-head CNN, SGD, LS | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-GN | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LN | pending | pending | pending | pending |
| six-head CNN, SGD, MGDA-LGN | pending | pending | pending | pending |
| six-head CNN, SGD, SVD-PGA | pending | pending | pending | pending |
| six-head CNN, SGD, OSNMF-PGA | pending | pending | pending | pending |
| six-head CNN, SGD, UPGrad | pending | pending | pending | pending |
| six-head small ResNet, AdamW, LS | pending | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA | pending | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-GN | pending | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LN | pending | pending | pending | pending |
| six-head small ResNet, AdamW, MGDA-LGN | pending | pending | pending | pending |
| six-head small ResNet, AdamW, SVD-PGA | pending | pending | pending | pending |
| six-head small ResNet, AdamW, OSNMF-PGA | pending | pending | pending | pending |
| six-head small ResNet, AdamW, UPGrad | pending | pending | pending | pending |
| six-head small ResNet, SGD, LS | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-GN | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LN | pending | pending | pending | pending |
| six-head small ResNet, SGD, MGDA-LGN | pending | pending | pending | pending |
| six-head small ResNet, SGD, SVD-PGA | pending | pending | pending | pending |
| six-head small ResNet, SGD, OSNMF-PGA | pending | pending | pending | pending |
| six-head small ResNet, SGD, UPGrad | pending | pending | pending | pending |

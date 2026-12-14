# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.893 [0.882, 0.903] |
| six-head CNN, AdamW, MGDA | 0.888 [0.875, 0.901] |
| six-head CNN, AdamW, MGDA-GN | 0.896 [0.884, 0.908] |
| six-head CNN, AdamW, MGDA-LN | 0.881 [0.866, 0.895] |
| six-head CNN, AdamW, MGDA-LGN | 0.923 [0.910, 0.935] |
| six-head CNN, AdamW, SVD-PGA | 0.891 [0.879, 0.903] |
| six-head CNN, AdamW, OSNMF-PGA | 0.907 [0.896, 0.918] |
| six-head CNN, AdamW, UPGrad | 0.915 [0.905, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.935 | 0.983 |
| six-head CNN, AdamW, LS | Cab Franc | 0.840 | 0.817 |
| six-head CNN, AdamW, LS | Chardonnay | 1.000 | 0.951 |
| six-head CNN, AdamW, LS | Vidal | 0.796 | 0.822 |
| six-head CNN, AdamW, MGDA | Baco | 0.935 | 0.899 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.812 | 0.898 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.996 | 0.950 |
| six-head CNN, AdamW, MGDA | Vidal | 0.808 | 0.802 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.944 | 0.992 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.844 | 0.818 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.988 | 0.954 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.808 | 0.824 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.927 | 1.000 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.828 | 0.784 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.992 | 0.939 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.776 | 0.808 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.964 | 0.952 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.888 | 0.888 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.992 | 0.980 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.848 | 0.869 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.923 | 0.962 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.832 | 0.846 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.992 | 0.965 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.816 | 0.794 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.964 | 0.980 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.844 | 0.847 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.992 | 0.969 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.828 | 0.831 |
| six-head CNN, AdamW, UPGrad | Baco | 0.976 | 0.980 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.892 | 0.829 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.996 | 0.976 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.796 | 0.877 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 232 | 0 | 12 | 4 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 210 | 1 | 39 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 250 | 0 |
| six-head CNN, AdamW, LS | Vidal | 4 | 47 | 0 | 199 |
| six-head CNN, AdamW, MGDA | Baco | 232 | 0 | 10 | 6 |
| six-head CNN, AdamW, MGDA | Cab Franc | 1 | 203 | 3 | 43 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, MGDA | Vidal | 25 | 23 | 0 | 202 |
| six-head CNN, AdamW, MGDA-GN | Baco | 234 | 0 | 8 | 6 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0 | 211 | 4 | 35 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 2 | 46 | 0 | 202 |
| six-head CNN, AdamW, MGDA-LN | Baco | 230 | 0 | 15 | 3 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 207 | 1 | 42 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0 | 56 | 0 | 194 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 239 | 0 | 4 | 5 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 1 | 222 | 1 | 26 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 11 | 27 | 0 | 212 |
| six-head CNN, AdamW, SVD-PGA | Baco | 229 | 0 | 7 | 12 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 208 | 2 | 40 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 9 | 37 | 0 | 204 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 239 | 1 | 4 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 211 | 3 | 36 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 5 | 37 | 1 | 207 |
| six-head CNN, AdamW, UPGrad | Baco | 242 | 0 | 4 | 2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 223 | 2 | 25 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, UPGrad | Vidal | 5 | 46 | 0 | 199 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.705 [0.701, 0.710] | 0.895 [0.895, 0.895] | 0.640 [0.635, 0.647] | 0.462 [0.458, 0.466] | 0.609 [0.606, 0.613] |
| six-head CNN, AdamW, MGDA | 0.703 [0.693, 0.713] | 0.855 [0.832, 0.883] | 0.651 [0.642, 0.662] | 0.458 [0.448, 0.468] | 0.597 [0.583, 0.610] |
| six-head CNN, AdamW, MGDA-GN | 0.697 [0.688, 0.706] | 0.852 [0.828, 0.875] | 0.644 [0.635, 0.654] | 0.452 [0.443, 0.462] | 0.591 [0.577, 0.604] |
| six-head CNN, AdamW, MGDA-LN | 0.698 [0.689, 0.708] | 0.820 [0.789, 0.848] | 0.656 [0.648, 0.664] | 0.452 [0.441, 0.462] | 0.583 [0.567, 0.598] |
| six-head CNN, AdamW, MGDA-LGN | 0.706 [0.697, 0.715] | 0.852 [0.828, 0.875] | 0.656 [0.647, 0.666] | 0.461 [0.451, 0.471] | 0.598 [0.585, 0.611] |
| six-head CNN, AdamW, SVD-PGA | 0.707 [0.698, 0.717] | 0.844 [0.816, 0.871] | 0.660 [0.651, 0.670] | 0.462 [0.451, 0.472] | 0.597 [0.582, 0.611] |
| six-head CNN, AdamW, OSNMF-PGA | 0.700 [0.692, 0.707] | 0.867 [0.848, 0.883] | 0.643 [0.635, 0.651] | 0.456 [0.448, 0.463] | 0.598 [0.587, 0.607] |
| six-head CNN, AdamW, UPGrad | 0.701 [0.695, 0.706] | 0.891 [0.883, 0.895] | 0.636 [0.629, 0.643] | 0.458 [0.452, 0.463] | 0.605 [0.599, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 229 | 27 | 267 | 475 |
| six-head CNN, AdamW, MGDA | 219 | 37 | 259 | 483 |
| six-head CNN, AdamW, MGDA-GN | 218 | 38 | 264 | 478 |
| six-head CNN, AdamW, MGDA-LN | 210 | 46 | 255 | 487 |
| six-head CNN, AdamW, MGDA-LGN | 218 | 38 | 255 | 487 |
| six-head CNN, AdamW, SVD-PGA | 216 | 40 | 252 | 490 |
| six-head CNN, AdamW, OSNMF-PGA | 222 | 34 | 265 | 477 |
| six-head CNN, AdamW, UPGrad | 228 | 28 | 270 | 472 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.672 [0.661, 0.683] | 0.604 [0.590, 0.619] | 0.792 [0.773, 0.809] | 0.837 [0.824, 0.849] | 0.702 [0.690, 0.713] |
| six-head CNN, AdamW, MGDA | 0.675 [0.665, 0.684] | 0.639 [0.628, 0.648] | 0.740 [0.720, 0.759] | 0.812 [0.801, 0.823] | 0.715 [0.707, 0.724] |
| six-head CNN, AdamW, MGDA-GN | 0.683 [0.673, 0.693] | 0.645 [0.634, 0.656] | 0.751 [0.731, 0.770] | 0.820 [0.809, 0.832] | 0.722 [0.713, 0.731] |
| six-head CNN, AdamW, MGDA-LN | 0.676 [0.663, 0.688] | 0.628 [0.612, 0.642] | 0.762 [0.742, 0.784] | 0.823 [0.810, 0.837] | 0.712 [0.700, 0.724] |
| six-head CNN, AdamW, MGDA-LGN | 0.667 [0.655, 0.679] | 0.617 [0.603, 0.633] | 0.756 [0.737, 0.778] | 0.817 [0.804, 0.831] | 0.703 [0.691, 0.715] |
| six-head CNN, AdamW, SVD-PGA | 0.678 [0.666, 0.689] | 0.645 [0.631, 0.659] | 0.737 [0.715, 0.756] | 0.812 [0.800, 0.824] | 0.719 [0.708, 0.730] |
| six-head CNN, AdamW, OSNMF-PGA | 0.684 [0.672, 0.696] | 0.650 [0.636, 0.664] | 0.745 [0.726, 0.765] | 0.818 [0.807, 0.830] | 0.724 [0.713, 0.736] |
| six-head CNN, AdamW, UPGrad | 0.675 [0.666, 0.683] | 0.622 [0.609, 0.633] | 0.770 [0.756, 0.784] | 0.827 [0.818, 0.836] | 0.710 [0.701, 0.718] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 385 | 252 | 75 | 286 |
| six-head CNN, AdamW, MGDA | 407 | 230 | 94 | 267 |
| six-head CNN, AdamW, MGDA-GN | 411 | 226 | 90 | 271 |
| six-head CNN, AdamW, MGDA-LN | 400 | 237 | 86 | 275 |
| six-head CNN, AdamW, MGDA-LGN | 393 | 244 | 88 | 273 |
| six-head CNN, AdamW, SVD-PGA | 411 | 226 | 95 | 266 |
| six-head CNN, AdamW, OSNMF-PGA | 414 | 223 | 92 | 269 |
| six-head CNN, AdamW, UPGrad | 396 | 241 | 83 | 278 |

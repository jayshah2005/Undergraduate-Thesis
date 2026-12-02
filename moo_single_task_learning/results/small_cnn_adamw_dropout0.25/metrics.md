# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.910 [0.899, 0.921] |
| six-head CNN, AdamW, MGDA | 0.888 [0.875, 0.901] |
| six-head CNN, AdamW, MGDA-GN | 0.811 [0.797, 0.825] |
| six-head CNN, AdamW, MGDA-LN | 0.843 [0.825, 0.860] |
| six-head CNN, AdamW, MGDA-LGN | 0.809 [0.790, 0.827] |
| six-head CNN, AdamW, SVD-PGA | 0.762 [0.746, 0.778] |
| six-head CNN, AdamW, OSNMF-PGA | 0.782 [0.767, 0.796] |
| six-head CNN, AdamW, UPGrad | 0.898 [0.889, 0.907] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.980 | 0.850 |
| six-head CNN, AdamW, LS | Cab Franc | 0.924 | 0.885 |
| six-head CNN, AdamW, LS | Chardonnay | 0.940 | 0.971 |
| six-head CNN, AdamW, LS | Vidal | 0.796 | 0.952 |
| six-head CNN, AdamW, MGDA | Baco | 0.976 | 0.953 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.812 | 0.849 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.992 | 0.932 |
| six-head CNN, AdamW, MGDA | Vidal | 0.772 | 0.808 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.899 | 0.861 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.824 | 0.789 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.968 | 0.745 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.552 | 0.902 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.883 | 0.995 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.892 | 0.682 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.892 | 0.907 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.704 | 0.859 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.855 | 0.872 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.824 | 0.725 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.964 | 0.893 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.592 | 0.736 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.883 | 0.674 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.636 | 0.941 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.908 | 0.866 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.620 | 0.640 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.879 | 0.820 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.724 | 0.846 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.996 | 0.709 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.528 | 0.790 |
| six-head CNN, AdamW, UPGrad | Baco | 1.000 | 0.858 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.812 | 0.931 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.968 | 0.996 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.812 | 0.819 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 243 | 0 | 5 | 0 |
| six-head CNN, AdamW, LS | Cab Franc | 8 | 231 | 2 | 9 |
| six-head CNN, AdamW, LS | Chardonnay | 2 | 12 | 235 | 1 |
| six-head CNN, AdamW, LS | Vidal | 33 | 18 | 0 | 199 |
| six-head CNN, AdamW, MGDA | Baco | 242 | 1 | 2 | 3 |
| six-head CNN, AdamW, MGDA | Cab Franc | 1 | 203 | 5 | 41 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, MGDA | Vidal | 11 | 35 | 11 | 193 |
| six-head CNN, AdamW, MGDA-GN | Baco | 223 | 2 | 22 | 1 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 206 | 30 | 13 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 3 | 4 | 242 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 32 | 49 | 31 | 138 |
| six-head CNN, AdamW, MGDA-LN | Baco | 219 | 11 | 9 | 9 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 223 | 9 | 18 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 25 | 223 | 2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 1 | 68 | 5 | 176 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 212 | 7 | 9 | 20 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 206 | 14 | 30 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 6 | 241 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 31 | 65 | 6 | 148 |
| six-head CNN, AdamW, SVD-PGA | Baco | 219 | 0 | 5 | 24 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 34 | 159 | 15 | 42 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 1 | 227 | 21 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 71 | 9 | 15 | 155 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 218 | 5 | 23 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 19 | 181 | 18 | 32 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 29 | 28 | 61 | 132 |
| six-head CNN, AdamW, UPGrad | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 6 | 203 | 1 | 40 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 3 | 242 | 5 |
| six-head CNN, AdamW, UPGrad | Vidal | 35 | 12 | 0 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.543 [0.535, 0.549] | 0.718 [0.710, 0.725] | 0.452 [0.442, 0.462] | 0.404 [0.399, 0.409] | 0.517 [0.511, 0.523] |
| six-head CNN, AdamW, MGDA | 0.576 [0.564, 0.587] | 0.549 [0.529, 0.569] | 0.590 [0.576, 0.604] | 0.409 [0.397, 0.421] | 0.469 [0.454, 0.483] |
| six-head CNN, AdamW, MGDA-GN | 0.595 [0.579, 0.611] | 0.761 [0.729, 0.788] | 0.509 [0.489, 0.529] | 0.445 [0.432, 0.459] | 0.562 [0.544, 0.579] |
| six-head CNN, AdamW, MGDA-LN | 0.639 [0.623, 0.655] | 0.651 [0.624, 0.678] | 0.633 [0.613, 0.653] | 0.478 [0.461, 0.496] | 0.551 [0.533, 0.571] |
| six-head CNN, AdamW, MGDA-LGN | 0.544 [0.523, 0.566] | 0.620 [0.592, 0.651] | 0.505 [0.477, 0.531] | 0.393 [0.376, 0.411] | 0.481 [0.461, 0.502] |
| six-head CNN, AdamW, SVD-PGA | 0.566 [0.545, 0.586] | 0.643 [0.608, 0.675] | 0.525 [0.503, 0.550] | 0.412 [0.394, 0.430] | 0.502 [0.480, 0.524] |
| six-head CNN, AdamW, OSNMF-PGA | 0.576 [0.559, 0.594] | 0.725 [0.694, 0.757] | 0.499 [0.479, 0.519] | 0.428 [0.414, 0.443] | 0.539 [0.520, 0.558] |
| six-head CNN, AdamW, UPGrad | 0.555 [0.545, 0.564] | 0.718 [0.710, 0.725] | 0.471 [0.456, 0.485] | 0.412 [0.405, 0.419] | 0.524 [0.516, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 183 | 72 | 270 | 223 |
| six-head CNN, AdamW, MGDA | 140 | 115 | 202 | 291 |
| six-head CNN, AdamW, MGDA-GN | 194 | 61 | 242 | 251 |
| six-head CNN, AdamW, MGDA-LN | 166 | 89 | 181 | 312 |
| six-head CNN, AdamW, MGDA-LGN | 158 | 97 | 244 | 249 |
| six-head CNN, AdamW, SVD-PGA | 164 | 91 | 234 | 259 |
| six-head CNN, AdamW, OSNMF-PGA | 185 | 70 | 247 | 246 |
| six-head CNN, AdamW, UPGrad | 183 | 72 | 261 | 232 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.606 [0.598, 0.614] | 0.715 [0.707, 0.723] | 0.569 [0.558, 0.580] | 0.364 [0.358, 0.370] | 0.482 [0.475, 0.489] |
| six-head CNN, AdamW, MGDA | 0.666 [0.655, 0.676] | 0.547 [0.523, 0.566] | 0.708 [0.695, 0.720] | 0.392 [0.378, 0.405] | 0.457 [0.440, 0.470] |
| six-head CNN, AdamW, MGDA-GN | 0.684 [0.669, 0.698] | 0.758 [0.727, 0.785] | 0.659 [0.643, 0.674] | 0.434 [0.419, 0.449] | 0.552 [0.534, 0.569] |
| six-head CNN, AdamW, MGDA-LN | 0.721 [0.708, 0.733] | 0.648 [0.621, 0.676] | 0.747 [0.730, 0.760] | 0.469 [0.451, 0.486] | 0.544 [0.525, 0.563] |
| six-head CNN, AdamW, MGDA-LGN | 0.604 [0.586, 0.622] | 0.617 [0.590, 0.648] | 0.600 [0.578, 0.621] | 0.347 [0.331, 0.364] | 0.444 [0.426, 0.464] |
| six-head CNN, AdamW, SVD-PGA | 0.664 [0.649, 0.679] | 0.641 [0.605, 0.676] | 0.673 [0.656, 0.689] | 0.403 [0.385, 0.420] | 0.495 [0.473, 0.516] |
| six-head CNN, AdamW, OSNMF-PGA | 0.665 [0.650, 0.680] | 0.723 [0.691, 0.754] | 0.646 [0.629, 0.662] | 0.413 [0.397, 0.429] | 0.526 [0.506, 0.545] |
| six-head CNN, AdamW, UPGrad | 0.658 [0.649, 0.667] | 0.715 [0.703, 0.723] | 0.639 [0.627, 0.651] | 0.406 [0.397, 0.414] | 0.518 [0.509, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 183 | 73 | 320 | 422 |
| six-head CNN, AdamW, MGDA | 140 | 116 | 217 | 525 |
| six-head CNN, AdamW, MGDA-GN | 194 | 62 | 253 | 489 |
| six-head CNN, AdamW, MGDA-LN | 166 | 90 | 188 | 554 |
| six-head CNN, AdamW, MGDA-LGN | 158 | 98 | 297 | 445 |
| six-head CNN, AdamW, SVD-PGA | 164 | 92 | 243 | 499 |
| six-head CNN, AdamW, OSNMF-PGA | 185 | 71 | 263 | 479 |
| six-head CNN, AdamW, UPGrad | 183 | 73 | 268 | 474 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.673 [0.659, 0.687] | 0.619 [0.600, 0.637] | 0.770 [0.748, 0.792] | 0.826 [0.812, 0.840] | 0.707 [0.693, 0.722] |
| six-head CNN, AdamW, MGDA | 0.669 [0.657, 0.681] | 0.615 [0.598, 0.631] | 0.765 [0.748, 0.781] | 0.822 [0.811, 0.833] | 0.704 [0.691, 0.716] |
| six-head CNN, AdamW, MGDA-GN | 0.675 [0.660, 0.690] | 0.655 [0.636, 0.673] | 0.712 [0.684, 0.740] | 0.800 [0.784, 0.815] | 0.720 [0.705, 0.734] |
| six-head CNN, AdamW, MGDA-LN | 0.684 [0.667, 0.700] | 0.661 [0.641, 0.683] | 0.726 [0.698, 0.753] | 0.810 [0.794, 0.826] | 0.728 [0.712, 0.743] |
| six-head CNN, AdamW, MGDA-LGN | 0.657 [0.641, 0.674] | 0.647 [0.625, 0.669] | 0.676 [0.648, 0.701] | 0.779 [0.764, 0.794] | 0.707 [0.691, 0.723] |
| six-head CNN, AdamW, SVD-PGA | 0.688 [0.676, 0.699] | 0.634 [0.622, 0.647] | 0.784 [0.762, 0.803] | 0.838 [0.824, 0.850] | 0.722 [0.711, 0.732] |
| six-head CNN, AdamW, OSNMF-PGA | 0.656 [0.639, 0.672] | 0.648 [0.628, 0.669] | 0.670 [0.643, 0.698] | 0.776 [0.760, 0.791] | 0.707 [0.691, 0.722] |
| six-head CNN, AdamW, UPGrad | 0.667 [0.652, 0.681] | 0.622 [0.603, 0.639] | 0.748 [0.726, 0.770] | 0.813 [0.799, 0.827] | 0.705 [0.690, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 394 | 243 | 83 | 278 |
| six-head CNN, AdamW, MGDA | 392 | 245 | 85 | 276 |
| six-head CNN, AdamW, MGDA-GN | 417 | 220 | 104 | 257 |
| six-head CNN, AdamW, MGDA-LN | 421 | 216 | 99 | 262 |
| six-head CNN, AdamW, MGDA-LGN | 412 | 225 | 117 | 244 |
| six-head CNN, AdamW, SVD-PGA | 404 | 233 | 78 | 283 |
| six-head CNN, AdamW, OSNMF-PGA | 413 | 224 | 119 | 242 |
| six-head CNN, AdamW, UPGrad | 396 | 241 | 91 | 270 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.588 [0.571, 0.606] | 0.409 [0.384, 0.437] | 0.790 [0.767, 0.812] | 0.686 [0.660, 0.713] | 0.513 [0.487, 0.538] |
| six-head CNN, AdamW, MGDA | 0.579 [0.564, 0.594] | 0.399 [0.376, 0.422] | 0.781 [0.764, 0.798] | 0.672 [0.651, 0.693] | 0.501 [0.478, 0.523] |
| six-head CNN, AdamW, MGDA-GN | 0.580 [0.560, 0.602] | 0.447 [0.417, 0.477] | 0.730 [0.702, 0.759] | 0.651 [0.624, 0.680] | 0.530 [0.503, 0.558] |
| six-head CNN, AdamW, MGDA-LN | 0.604 [0.583, 0.626] | 0.482 [0.455, 0.513] | 0.741 [0.710, 0.770] | 0.677 [0.649, 0.705] | 0.563 [0.538, 0.589] |
| six-head CNN, AdamW, MGDA-LGN | 0.575 [0.555, 0.595] | 0.477 [0.449, 0.508] | 0.685 [0.659, 0.710] | 0.630 [0.605, 0.655] | 0.543 [0.518, 0.568] |
| six-head CNN, AdamW, SVD-PGA | 0.599 [0.584, 0.614] | 0.417 [0.396, 0.439] | 0.804 [0.784, 0.824] | 0.705 [0.681, 0.730] | 0.524 [0.503, 0.544] |
| six-head CNN, AdamW, OSNMF-PGA | 0.561 [0.541, 0.582] | 0.452 [0.424, 0.482] | 0.685 [0.659, 0.713] | 0.617 [0.592, 0.643] | 0.522 [0.496, 0.548] |
| six-head CNN, AdamW, UPGrad | 0.572 [0.553, 0.590] | 0.399 [0.371, 0.427] | 0.767 [0.744, 0.790] | 0.658 [0.630, 0.685] | 0.497 [0.469, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 162 | 234 | 74 | 278 |
| six-head CNN, AdamW, MGDA | 158 | 238 | 77 | 275 |
| six-head CNN, AdamW, MGDA-GN | 177 | 219 | 95 | 257 |
| six-head CNN, AdamW, MGDA-LN | 191 | 205 | 91 | 261 |
| six-head CNN, AdamW, MGDA-LGN | 189 | 207 | 111 | 241 |
| six-head CNN, AdamW, SVD-PGA | 165 | 231 | 69 | 283 |
| six-head CNN, AdamW, OSNMF-PGA | 179 | 217 | 111 | 241 |
| six-head CNN, AdamW, UPGrad | 158 | 238 | 82 | 270 |

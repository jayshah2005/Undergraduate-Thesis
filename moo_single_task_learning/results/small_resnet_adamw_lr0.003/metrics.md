# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.895 [0.883, 0.908] |
| six-head small ResNet, AdamW, MGDA | 0.864 [0.848, 0.881] |
| six-head small ResNet, AdamW, MGDA-GN | 0.873 [0.858, 0.888] |
| six-head small ResNet, AdamW, MGDA-LN | 0.773 [0.758, 0.788] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.840 [0.824, 0.856] |
| six-head small ResNet, AdamW, SVD-PGA | 0.809 [0.797, 0.820] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.822 [0.803, 0.840] |
| six-head small ResNet, AdamW, UPGrad | 0.867 [0.854, 0.880] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.988 | 0.950 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.876 | 0.852 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.912 | 0.996 |
| six-head small ResNet, AdamW, LS | Vidal | 0.804 | 0.791 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.976 | 0.972 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.812 | 0.793 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.948 | 0.871 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.720 | 0.814 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.887 | 0.898 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.888 | 0.867 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.980 | 0.918 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.736 | 0.800 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.722 | 0.691 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.768 | 0.842 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.751 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.612 | 0.841 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.907 | 0.886 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.796 | 0.718 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.888 | 0.982 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.768 | 0.797 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.726 | 1.000 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.736 | 0.979 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.992 | 0.603 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.780 | 0.890 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.815 | 0.948 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.772 | 0.794 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.988 | 0.826 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.712 | 0.733 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.887 | 0.821 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.812 | 0.949 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.996 | 0.926 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.772 | 0.781 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 245 | 0 | 0 | 3 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 219 | 1 | 30 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 2 | 228 | 20 |
| six-head small ResNet, AdamW, LS | Vidal | 13 | 36 | 0 | 201 |
| six-head small ResNet, AdamW, MGDA | Baco | 242 | 0 | 6 | 0 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 2 | 203 | 14 | 31 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 3 | 237 | 10 |
| six-head small ResNet, AdamW, MGDA | Vidal | 5 | 50 | 15 | 180 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 220 | 0 | 11 | 17 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 222 | 4 | 24 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 25 | 34 | 7 | 184 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 179 | 0 | 51 | 18 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 40 | 192 | 8 | 10 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 2 | 0 | 247 | 1 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 38 | 36 | 23 | 153 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 225 | 18 | 1 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 9 | 199 | 2 | 40 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 2 | 21 | 222 | 5 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 18 | 39 | 1 | 192 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 180 | 0 | 64 | 4 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 184 | 47 | 19 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 248 | 1 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0 | 3 | 52 | 195 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 202 | 1 | 31 | 14 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 2 | 193 | 7 | 48 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 9 | 49 | 14 | 178 |
| six-head small ResNet, AdamW, UPGrad | Baco | 220 | 0 | 13 | 15 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 2 | 203 | 6 | 39 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 1 | 249 | 0 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 46 | 10 | 1 | 193 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.582 [0.566, 0.599] | 0.796 [0.769, 0.827] | 0.471 [0.450, 0.491] | 0.438 [0.425, 0.452] | 0.565 [0.548, 0.582] |
| six-head small ResNet, AdamW, MGDA | 0.590 [0.568, 0.611] | 0.529 [0.494, 0.565] | 0.621 [0.594, 0.645] | 0.419 [0.396, 0.443] | 0.468 [0.441, 0.495] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.563, 0.594] | 0.718 [0.690, 0.745] | 0.507 [0.487, 0.525] | 0.430 [0.416, 0.442] | 0.537 [0.521, 0.553] |
| six-head small ResNet, AdamW, MGDA-LN | 0.627 [0.608, 0.646] | 0.690 [0.659, 0.722] | 0.594 [0.572, 0.619] | 0.468 [0.450, 0.487] | 0.558 [0.537, 0.578] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.547 [0.536, 0.557] | 0.690 [0.671, 0.706] | 0.473 [0.460, 0.485] | 0.404 [0.395, 0.412] | 0.509 [0.496, 0.520] |
| six-head small ResNet, AdamW, SVD-PGA | 0.535 [0.517, 0.551] | 0.729 [0.698, 0.757] | 0.434 [0.414, 0.454] | 0.400 [0.387, 0.412] | 0.517 [0.499, 0.532] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.586 [0.567, 0.604] | 0.686 [0.659, 0.714] | 0.533 [0.509, 0.558] | 0.432 [0.416, 0.448] | 0.530 [0.513, 0.548] |
| six-head small ResNet, AdamW, UPGrad | 0.602 [0.587, 0.616] | 0.733 [0.706, 0.765] | 0.533 [0.517, 0.550] | 0.448 [0.435, 0.462] | 0.557 [0.539, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 203 | 52 | 261 | 232 |
| six-head small ResNet, AdamW, MGDA | 135 | 120 | 187 | 306 |
| six-head small ResNet, AdamW, MGDA-GN | 183 | 72 | 243 | 250 |
| six-head small ResNet, AdamW, MGDA-LN | 176 | 79 | 200 | 293 |
| six-head small ResNet, AdamW, MGDA-LGN | 176 | 79 | 260 | 233 |
| six-head small ResNet, AdamW, SVD-PGA | 186 | 69 | 279 | 214 |
| six-head small ResNet, AdamW, OSNMF-PGA | 175 | 80 | 230 | 263 |
| six-head small ResNet, AdamW, UPGrad | 187 | 68 | 230 | 263 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.664 [0.649, 0.679] | 0.793 [0.766, 0.820] | 0.620 [0.602, 0.636] | 0.419 [0.404, 0.434] | 0.548 [0.531, 0.566] |
| six-head small ResNet, AdamW, MGDA | 0.677 [0.660, 0.694] | 0.527 [0.492, 0.562] | 0.729 [0.710, 0.748] | 0.402 [0.379, 0.426] | 0.456 [0.430, 0.482] |
| six-head small ResNet, AdamW, MGDA-GN | 0.626 [0.611, 0.640] | 0.715 [0.688, 0.738] | 0.596 [0.578, 0.612] | 0.379 [0.366, 0.392] | 0.495 [0.479, 0.511] |
| six-head small ResNet, AdamW, MGDA-LN | 0.695 [0.679, 0.710] | 0.688 [0.656, 0.719] | 0.698 [0.679, 0.716] | 0.440 [0.422, 0.458] | 0.537 [0.515, 0.556] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.608 [0.596, 0.619] | 0.688 [0.668, 0.703] | 0.581 [0.567, 0.594] | 0.361 [0.351, 0.371] | 0.474 [0.461, 0.485] |
| six-head small ResNet, AdamW, SVD-PGA | 0.639 [0.625, 0.653] | 0.727 [0.695, 0.754] | 0.609 [0.594, 0.625] | 0.391 [0.377, 0.404] | 0.508 [0.491, 0.524] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.623 [0.605, 0.639] | 0.684 [0.656, 0.711] | 0.602 [0.581, 0.623] | 0.372 [0.356, 0.387] | 0.482 [0.463, 0.500] |
| six-head small ResNet, AdamW, UPGrad | 0.659 [0.647, 0.671] | 0.730 [0.699, 0.762] | 0.635 [0.621, 0.647] | 0.408 [0.395, 0.422] | 0.524 [0.506, 0.540] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 203 | 53 | 282 | 460 |
| six-head small ResNet, AdamW, MGDA | 135 | 121 | 201 | 541 |
| six-head small ResNet, AdamW, MGDA-GN | 183 | 73 | 300 | 442 |
| six-head small ResNet, AdamW, MGDA-LN | 176 | 80 | 224 | 518 |
| six-head small ResNet, AdamW, MGDA-LGN | 176 | 80 | 311 | 431 |
| six-head small ResNet, AdamW, SVD-PGA | 186 | 70 | 290 | 452 |
| six-head small ResNet, AdamW, OSNMF-PGA | 175 | 81 | 295 | 447 |
| six-head small ResNet, AdamW, UPGrad | 187 | 69 | 271 | 471 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.685 [0.670, 0.700] | 0.683 [0.664, 0.700] | 0.690 [0.665, 0.715] | 0.795 [0.781, 0.810] | 0.735 [0.721, 0.748] |
| six-head small ResNet, AdamW, MGDA | 0.673 [0.659, 0.686] | 0.655 [0.637, 0.670] | 0.706 [0.681, 0.729] | 0.797 [0.784, 0.810] | 0.719 [0.706, 0.732] |
| six-head small ResNet, AdamW, MGDA-GN | 0.697 [0.685, 0.709] | 0.699 [0.683, 0.714] | 0.695 [0.679, 0.715] | 0.802 [0.792, 0.813] | 0.747 [0.735, 0.758] |
| six-head small ResNet, AdamW, MGDA-LN | 0.674 [0.660, 0.688] | 0.667 [0.651, 0.683] | 0.687 [0.662, 0.712] | 0.790 [0.776, 0.804] | 0.723 [0.710, 0.736] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.687 [0.672, 0.702] | 0.724 [0.706, 0.741] | 0.623 [0.596, 0.651] | 0.772 [0.759, 0.785] | 0.747 [0.735, 0.760] |
| six-head small ResNet, AdamW, SVD-PGA | 0.665 [0.653, 0.677] | 0.630 [0.614, 0.645] | 0.729 [0.709, 0.748] | 0.804 [0.792, 0.816] | 0.706 [0.693, 0.718] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.651 [0.638, 0.664] | 0.586 [0.568, 0.603] | 0.767 [0.745, 0.789] | 0.816 [0.801, 0.831] | 0.682 [0.668, 0.696] |
| six-head small ResNet, AdamW, UPGrad | 0.686 [0.671, 0.701] | 0.681 [0.664, 0.699] | 0.695 [0.665, 0.723] | 0.798 [0.782, 0.814] | 0.735 [0.721, 0.748] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 435 | 202 | 112 | 249 |
| six-head small ResNet, AdamW, MGDA | 417 | 220 | 106 | 255 |
| six-head small ResNet, AdamW, MGDA-GN | 445 | 192 | 110 | 251 |
| six-head small ResNet, AdamW, MGDA-LN | 425 | 212 | 113 | 248 |
| six-head small ResNet, AdamW, MGDA-LGN | 461 | 176 | 136 | 225 |
| six-head small ResNet, AdamW, SVD-PGA | 401 | 236 | 98 | 263 |
| six-head small ResNet, AdamW, OSNMF-PGA | 373 | 264 | 84 | 277 |
| six-head small ResNet, AdamW, UPGrad | 434 | 203 | 110 | 251 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.594 [0.574, 0.612] | 0.492 [0.462, 0.520] | 0.707 [0.679, 0.736] | 0.654 [0.629, 0.679] | 0.562 [0.536, 0.585] |
| six-head small ResNet, AdamW, MGDA | 0.578 [0.560, 0.595] | 0.447 [0.419, 0.472] | 0.724 [0.702, 0.747] | 0.646 [0.622, 0.669] | 0.528 [0.503, 0.552] |
| six-head small ResNet, AdamW, MGDA-GN | 0.612 [0.598, 0.627] | 0.523 [0.497, 0.545] | 0.713 [0.696, 0.733] | 0.672 [0.656, 0.690] | 0.588 [0.568, 0.607] |
| six-head small ResNet, AdamW, MGDA-LN | 0.580 [0.561, 0.598] | 0.470 [0.444, 0.495] | 0.705 [0.679, 0.730] | 0.641 [0.618, 0.665] | 0.542 [0.520, 0.564] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.600 [0.582, 0.619] | 0.568 [0.543, 0.596] | 0.636 [0.608, 0.665] | 0.637 [0.617, 0.658] | 0.601 [0.580, 0.622] |
| six-head small ResNet, AdamW, SVD-PGA | 0.576 [0.561, 0.592] | 0.424 [0.402, 0.447] | 0.747 [0.727, 0.767] | 0.654 [0.633, 0.676] | 0.515 [0.492, 0.536] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.555 [0.539, 0.572] | 0.348 [0.323, 0.374] | 0.787 [0.764, 0.810] | 0.648 [0.619, 0.676] | 0.453 [0.428, 0.478] |
| six-head small ResNet, AdamW, UPGrad | 0.592 [0.571, 0.614] | 0.487 [0.457, 0.515] | 0.710 [0.679, 0.739] | 0.654 [0.627, 0.681] | 0.559 [0.532, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 195 | 201 | 103 | 249 |
| six-head small ResNet, AdamW, MGDA | 177 | 219 | 97 | 255 |
| six-head small ResNet, AdamW, MGDA-GN | 207 | 189 | 101 | 251 |
| six-head small ResNet, AdamW, MGDA-LN | 186 | 210 | 104 | 248 |
| six-head small ResNet, AdamW, MGDA-LGN | 225 | 171 | 128 | 224 |
| six-head small ResNet, AdamW, SVD-PGA | 168 | 228 | 89 | 263 |
| six-head small ResNet, AdamW, OSNMF-PGA | 138 | 258 | 75 | 277 |
| six-head small ResNet, AdamW, UPGrad | 193 | 203 | 102 | 250 |

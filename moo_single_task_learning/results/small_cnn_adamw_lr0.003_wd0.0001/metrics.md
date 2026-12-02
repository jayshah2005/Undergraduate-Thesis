# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.899 [0.887, 0.910] |
| six-head CNN, AdamW, MGDA | 0.809 [0.792, 0.826] |
| six-head CNN, AdamW, MGDA-GN | 0.775 [0.758, 0.791] |
| six-head CNN, AdamW, MGDA-LN | 0.800 [0.784, 0.815] |
| six-head CNN, AdamW, MGDA-LGN | 0.816 [0.801, 0.830] |
| six-head CNN, AdamW, SVD-PGA | 0.779 [0.762, 0.796] |
| six-head CNN, AdamW, OSNMF-PGA | 0.818 [0.803, 0.833] |
| six-head CNN, AdamW, UPGrad | 0.890 [0.877, 0.903] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.988 | 0.992 |
| six-head CNN, AdamW, LS | Cab Franc | 0.780 | 0.844 |
| six-head CNN, AdamW, LS | Chardonnay | 0.984 | 0.980 |
| six-head CNN, AdamW, LS | Vidal | 0.844 | 0.784 |
| six-head CNN, AdamW, MGDA | Baco | 0.887 | 0.961 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.776 | 0.683 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.952 | 0.912 |
| six-head CNN, AdamW, MGDA | Vidal | 0.620 | 0.692 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.673 | 0.918 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.720 | 0.896 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.988 | 0.611 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.716 | 0.848 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.944 | 0.785 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.660 | 0.793 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.960 | 0.811 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.636 | 0.811 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.855 | 0.704 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.696 | 0.946 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.964 | 0.858 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.748 | 0.806 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.923 | 0.660 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.612 | 0.944 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.952 | 0.756 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.628 | 0.902 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.960 | 0.708 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.740 | 0.804 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.964 | 0.909 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.608 | 0.910 |
| six-head CNN, AdamW, UPGrad | Baco | 0.988 | 0.928 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.828 | 0.873 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.928 | 0.991 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.816 | 0.776 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 245 | 1 | 1 | 1 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 195 | 2 | 53 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, AdamW, LS | Vidal | 2 | 35 | 2 | 211 |
| six-head CNN, AdamW, MGDA | Baco | 220 | 0 | 11 | 17 |
| six-head CNN, AdamW, MGDA | Cab Franc | 3 | 194 | 6 | 47 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 7 | 238 | 5 |
| six-head CNN, AdamW, MGDA | Vidal | 6 | 83 | 6 | 155 |
| six-head CNN, AdamW, MGDA-GN | Baco | 167 | 0 | 68 | 13 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0 | 180 | 54 | 16 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 15 | 21 | 35 | 179 |
| six-head CNN, AdamW, MGDA-LN | Baco | 234 | 7 | 6 | 1 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 19 | 165 | 32 | 34 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 2 | 6 | 240 | 2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 43 | 30 | 18 | 159 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 212 | 0 | 18 | 18 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 41 | 174 | 11 | 24 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 1 | 5 | 241 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 47 | 5 | 11 | 187 |
| six-head CNN, AdamW, SVD-PGA | Baco | 229 | 0 | 18 | 1 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 50 | 153 | 32 | 15 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 10 | 1 | 238 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 58 | 8 | 27 | 157 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 238 | 1 | 7 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 43 | 185 | 9 | 13 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 5 | 4 | 241 | 0 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 50 | 40 | 8 | 152 |
| six-head CNN, AdamW, UPGrad | Baco | 245 | 0 | 1 | 2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 1 | 207 | 1 | 41 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 2 | 0 | 232 | 16 |
| six-head CNN, AdamW, UPGrad | Vidal | 16 | 30 | 0 | 204 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.588 [0.574, 0.602] | 0.773 [0.749, 0.796] | 0.493 [0.477, 0.509] | 0.441 [0.429, 0.451] | 0.561 [0.547, 0.575] |
| six-head CNN, AdamW, MGDA | 0.513 [0.497, 0.529] | 0.682 [0.659, 0.702] | 0.426 [0.404, 0.448] | 0.381 [0.369, 0.393] | 0.489 [0.474, 0.502] |
| six-head CNN, AdamW, MGDA-GN | 0.586 [0.568, 0.603] | 0.710 [0.678, 0.737] | 0.521 [0.501, 0.544] | 0.434 [0.419, 0.449] | 0.539 [0.520, 0.556] |
| six-head CNN, AdamW, MGDA-LN | 0.607 [0.587, 0.627] | 0.643 [0.612, 0.675] | 0.588 [0.564, 0.615] | 0.447 [0.427, 0.466] | 0.527 [0.505, 0.548] |
| six-head CNN, AdamW, MGDA-LGN | 0.548 [0.531, 0.566] | 0.765 [0.733, 0.796] | 0.436 [0.414, 0.456] | 0.412 [0.399, 0.426] | 0.536 [0.518, 0.553] |
| six-head CNN, AdamW, SVD-PGA | 0.603 [0.591, 0.615] | 0.733 [0.710, 0.757] | 0.535 [0.521, 0.550] | 0.450 [0.439, 0.460] | 0.557 [0.543, 0.571] |
| six-head CNN, AdamW, OSNMF-PGA | 0.612 [0.594, 0.631] | 0.718 [0.690, 0.745] | 0.558 [0.533, 0.584] | 0.456 [0.440, 0.473] | 0.558 [0.540, 0.576] |
| six-head CNN, AdamW, UPGrad | 0.583 [0.571, 0.595] | 0.839 [0.812, 0.863] | 0.450 [0.438, 0.462] | 0.441 [0.431, 0.451] | 0.578 [0.564, 0.591] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 197 | 58 | 250 | 243 |
| six-head CNN, AdamW, MGDA | 174 | 81 | 283 | 210 |
| six-head CNN, AdamW, MGDA-GN | 181 | 74 | 236 | 257 |
| six-head CNN, AdamW, MGDA-LN | 164 | 91 | 203 | 290 |
| six-head CNN, AdamW, MGDA-LGN | 195 | 60 | 278 | 215 |
| six-head CNN, AdamW, SVD-PGA | 187 | 68 | 229 | 264 |
| six-head CNN, AdamW, OSNMF-PGA | 183 | 72 | 218 | 275 |
| six-head CNN, AdamW, UPGrad | 214 | 41 | 271 | 222 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.684 [0.672, 0.695] | 0.770 [0.746, 0.793] | 0.655 [0.642, 0.667] | 0.435 [0.422, 0.447] | 0.556 [0.541, 0.571] |
| six-head CNN, AdamW, MGDA | 0.577 [0.563, 0.590] | 0.680 [0.656, 0.699] | 0.542 [0.526, 0.558] | 0.339 [0.327, 0.349] | 0.452 [0.437, 0.465] |
| six-head CNN, AdamW, MGDA-GN | 0.639 [0.625, 0.653] | 0.707 [0.680, 0.734] | 0.616 [0.598, 0.632] | 0.388 [0.375, 0.403] | 0.501 [0.485, 0.518] |
| six-head CNN, AdamW, MGDA-LN | 0.661 [0.643, 0.678] | 0.641 [0.605, 0.672] | 0.668 [0.648, 0.690] | 0.400 [0.381, 0.420] | 0.492 [0.470, 0.514] |
| six-head CNN, AdamW, MGDA-LGN | 0.644 [0.629, 0.659] | 0.766 [0.734, 0.797] | 0.602 [0.585, 0.620] | 0.399 [0.385, 0.413] | 0.525 [0.507, 0.543] |
| six-head CNN, AdamW, SVD-PGA | 0.651 [0.641, 0.661] | 0.730 [0.707, 0.754] | 0.624 [0.615, 0.635] | 0.401 [0.391, 0.411] | 0.518 [0.504, 0.531] |
| six-head CNN, AdamW, OSNMF-PGA | 0.695 [0.679, 0.710] | 0.715 [0.688, 0.738] | 0.689 [0.670, 0.709] | 0.442 [0.425, 0.459] | 0.546 [0.528, 0.565] |
| six-head CNN, AdamW, UPGrad | 0.664 [0.652, 0.676] | 0.836 [0.809, 0.863] | 0.605 [0.592, 0.619] | 0.422 [0.411, 0.433] | 0.561 [0.546, 0.575] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 197 | 59 | 256 | 486 |
| six-head CNN, AdamW, MGDA | 174 | 82 | 340 | 402 |
| six-head CNN, AdamW, MGDA-GN | 181 | 75 | 285 | 457 |
| six-head CNN, AdamW, MGDA-LN | 164 | 92 | 246 | 496 |
| six-head CNN, AdamW, MGDA-LGN | 196 | 60 | 295 | 447 |
| six-head CNN, AdamW, SVD-PGA | 187 | 69 | 279 | 463 |
| six-head CNN, AdamW, OSNMF-PGA | 183 | 73 | 231 | 511 |
| six-head CNN, AdamW, UPGrad | 214 | 42 | 293 | 449 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.698 [0.684, 0.712] | 0.721 [0.705, 0.736] | 0.659 [0.632, 0.687] | 0.789 [0.775, 0.802] | 0.753 [0.741, 0.765] |
| six-head CNN, AdamW, MGDA | 0.680 [0.666, 0.693] | 0.695 [0.678, 0.713] | 0.654 [0.632, 0.676] | 0.780 [0.768, 0.791] | 0.735 [0.723, 0.747] |
| six-head CNN, AdamW, MGDA-GN | 0.647 [0.633, 0.661] | 0.630 [0.612, 0.648] | 0.679 [0.654, 0.704] | 0.776 [0.762, 0.790] | 0.695 [0.681, 0.709] |
| six-head CNN, AdamW, MGDA-LN | 0.685 [0.670, 0.699] | 0.670 [0.653, 0.686] | 0.712 [0.687, 0.737] | 0.804 [0.789, 0.819] | 0.731 [0.717, 0.744] |
| six-head CNN, AdamW, MGDA-LGN | 0.691 [0.675, 0.707] | 0.678 [0.658, 0.699] | 0.715 [0.690, 0.740] | 0.807 [0.793, 0.822] | 0.737 [0.722, 0.752] |
| six-head CNN, AdamW, SVD-PGA | 0.669 [0.655, 0.683] | 0.615 [0.598, 0.633] | 0.765 [0.740, 0.789] | 0.822 [0.806, 0.838] | 0.704 [0.689, 0.718] |
| six-head CNN, AdamW, OSNMF-PGA | 0.655 [0.643, 0.666] | 0.623 [0.608, 0.637] | 0.712 [0.693, 0.731] | 0.792 [0.781, 0.803] | 0.698 [0.686, 0.709] |
| six-head CNN, AdamW, UPGrad | 0.684 [0.675, 0.694] | 0.647 [0.634, 0.659] | 0.751 [0.734, 0.767] | 0.821 [0.811, 0.831] | 0.723 [0.714, 0.733] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 459 | 178 | 123 | 238 |
| six-head CNN, AdamW, MGDA | 443 | 194 | 125 | 236 |
| six-head CNN, AdamW, MGDA-GN | 401 | 236 | 116 | 245 |
| six-head CNN, AdamW, MGDA-LN | 427 | 210 | 104 | 257 |
| six-head CNN, AdamW, MGDA-LGN | 432 | 205 | 103 | 258 |
| six-head CNN, AdamW, SVD-PGA | 392 | 245 | 85 | 276 |
| six-head CNN, AdamW, OSNMF-PGA | 397 | 240 | 104 | 257 |
| six-head CNN, AdamW, UPGrad | 412 | 225 | 90 | 271 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.608 [0.590, 0.627] | 0.551 [0.525, 0.576] | 0.673 [0.645, 0.702] | 0.655 [0.633, 0.676] | 0.598 [0.578, 0.619] |
| six-head CNN, AdamW, MGDA | 0.595 [0.579, 0.611] | 0.528 [0.503, 0.553] | 0.670 [0.648, 0.693] | 0.643 [0.626, 0.663] | 0.580 [0.561, 0.599] |
| six-head CNN, AdamW, MGDA-GN | 0.541 [0.523, 0.560] | 0.407 [0.379, 0.434] | 0.693 [0.668, 0.719] | 0.599 [0.574, 0.624] | 0.484 [0.458, 0.510] |
| six-head CNN, AdamW, MGDA-LN | 0.596 [0.578, 0.614] | 0.477 [0.452, 0.503] | 0.730 [0.702, 0.759] | 0.665 [0.640, 0.691] | 0.556 [0.533, 0.579] |
| six-head CNN, AdamW, MGDA-LGN | 0.603 [0.582, 0.624] | 0.487 [0.457, 0.520] | 0.733 [0.707, 0.759] | 0.672 [0.646, 0.698] | 0.565 [0.538, 0.592] |
| six-head CNN, AdamW, SVD-PGA | 0.575 [0.556, 0.592] | 0.394 [0.369, 0.419] | 0.778 [0.753, 0.804] | 0.667 [0.638, 0.696] | 0.495 [0.469, 0.520] |
| six-head CNN, AdamW, OSNMF-PGA | 0.553 [0.539, 0.568] | 0.396 [0.374, 0.419] | 0.730 [0.710, 0.750] | 0.623 [0.602, 0.644] | 0.485 [0.462, 0.506] |
| six-head CNN, AdamW, UPGrad | 0.594 [0.580, 0.606] | 0.437 [0.417, 0.455] | 0.770 [0.753, 0.787] | 0.681 [0.663, 0.700] | 0.532 [0.514, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 218 | 178 | 115 | 237 |
| six-head CNN, AdamW, MGDA | 209 | 187 | 116 | 236 |
| six-head CNN, AdamW, MGDA-GN | 161 | 235 | 108 | 244 |
| six-head CNN, AdamW, MGDA-LN | 189 | 207 | 95 | 257 |
| six-head CNN, AdamW, MGDA-LGN | 193 | 203 | 94 | 258 |
| six-head CNN, AdamW, SVD-PGA | 156 | 240 | 78 | 274 |
| six-head CNN, AdamW, OSNMF-PGA | 157 | 239 | 95 | 257 |
| six-head CNN, AdamW, UPGrad | 173 | 223 | 81 | 271 |

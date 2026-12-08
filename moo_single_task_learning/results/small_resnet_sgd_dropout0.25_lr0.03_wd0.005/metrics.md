# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.889 [0.873, 0.903] |
| six-head small ResNet, SGD, MGDA | 0.869 [0.852, 0.884] |
| six-head small ResNet, SGD, MGDA-GN | 0.913 [0.899, 0.927] |
| six-head small ResNet, SGD, MGDA-LN | 0.841 [0.824, 0.857] |
| six-head small ResNet, SGD, MGDA-LGN | 0.843 [0.826, 0.861] |
| six-head small ResNet, SGD, SVD-PGA | 0.894 [0.878, 0.910] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.888 [0.871, 0.904] |
| six-head small ResNet, SGD, UPGrad | 0.851 [0.835, 0.867] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.923 | 0.950 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.860 | 0.860 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.952 | 0.979 |
| six-head small ResNet, SGD, LS | Vidal | 0.820 | 0.777 |
| six-head small ResNet, SGD, MGDA | Baco | 0.923 | 0.966 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.796 | 0.822 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.976 | 0.964 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.780 | 0.733 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.956 | 0.975 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.880 | 0.880 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.988 | 0.922 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.828 | 0.873 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.935 | 0.910 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.744 | 0.809 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.960 | 0.927 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.724 | 0.713 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.915 | 0.915 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.768 | 0.807 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.964 | 0.849 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.724 | 0.794 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.875 | 0.964 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.868 | 0.871 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.976 | 0.988 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.856 | 0.773 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 0.871 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.824 | 0.869 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.932 | 0.955 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.840 | 0.857 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.852 | 0.766 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.912 | 0.908 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.732 | 0.799 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 229 | 0 | 3 | 16 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 215 | 0 | 35 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 4 | 238 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 12 | 31 | 2 | 205 |
| six-head small ResNet, SGD, MGDA | Baco | 229 | 0 | 0 | 19 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 199 | 3 | 48 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 244 | 4 |
| six-head small ResNet, SGD, MGDA | Vidal | 8 | 41 | 6 | 195 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 1 | 220 | 4 | 25 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 5 | 30 | 8 | 207 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 232 | 0 | 2 | 14 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 1 | 186 | 13 | 50 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 22 | 43 | 4 | 181 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 227 | 1 | 2 | 18 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 6 | 192 | 28 | 24 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 4 | 241 | 5 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 15 | 41 | 13 | 181 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 217 | 1 | 1 | 29 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 1 | 217 | 1 | 31 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 2 | 244 | 3 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 6 | 29 | 1 | 214 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 5 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 17 | 206 | 1 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 10 | 4 | 233 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 27 | 5 | 210 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 9 | 14 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 213 | 9 | 27 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 17 | 228 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 14 | 48 | 5 | 183 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.611 [0.594, 0.627] | 0.733 [0.698, 0.765] | 0.548 [0.527, 0.568] | 0.456 [0.441, 0.471] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, MGDA | 0.612 [0.595, 0.630] | 0.682 [0.651, 0.714] | 0.576 [0.554, 0.596] | 0.454 [0.437, 0.471] | 0.545 [0.525, 0.565] |
| six-head small ResNet, SGD, MGDA-GN | 0.594 [0.580, 0.606] | 0.667 [0.647, 0.686] | 0.556 [0.540, 0.572] | 0.437 [0.425, 0.449] | 0.528 [0.514, 0.541] |
| six-head small ResNet, SGD, MGDA-LN | 0.643 [0.630, 0.656] | 0.612 [0.588, 0.635] | 0.659 [0.643, 0.675] | 0.481 [0.466, 0.497] | 0.539 [0.522, 0.555] |
| six-head small ResNet, SGD, MGDA-LGN | 0.612 [0.596, 0.627] | 0.698 [0.667, 0.729] | 0.568 [0.550, 0.586] | 0.455 [0.439, 0.470] | 0.551 [0.531, 0.570] |
| six-head small ResNet, SGD, SVD-PGA | 0.623 [0.610, 0.635] | 0.627 [0.604, 0.647] | 0.621 [0.604, 0.637] | 0.461 [0.448, 0.474] | 0.532 [0.516, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.627 [0.608, 0.647] | 0.761 [0.725, 0.796] | 0.558 [0.535, 0.582] | 0.471 [0.454, 0.489] | 0.582 [0.561, 0.603] |
| six-head small ResNet, SGD, UPGrad | 0.624 [0.612, 0.635] | 0.631 [0.612, 0.647] | 0.621 [0.604, 0.637] | 0.463 [0.450, 0.474] | 0.534 [0.519, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 68 | 223 | 270 |
| six-head small ResNet, SGD, MGDA | 174 | 81 | 209 | 284 |
| six-head small ResNet, SGD, MGDA-GN | 170 | 85 | 219 | 274 |
| six-head small ResNet, SGD, MGDA-LN | 156 | 99 | 168 | 325 |
| six-head small ResNet, SGD, MGDA-LGN | 178 | 77 | 213 | 280 |
| six-head small ResNet, SGD, SVD-PGA | 160 | 95 | 187 | 306 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 61 | 218 | 275 |
| six-head small ResNet, SGD, UPGrad | 161 | 94 | 187 | 306 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.666 [0.649, 0.682] | 0.734 [0.699, 0.766] | 0.643 [0.624, 0.662] | 0.415 [0.398, 0.432] | 0.530 [0.510, 0.550] |
| six-head small ResNet, SGD, MGDA | 0.698 [0.684, 0.713] | 0.680 [0.648, 0.711] | 0.705 [0.689, 0.721] | 0.443 [0.426, 0.461] | 0.536 [0.516, 0.558] |
| six-head small ResNet, SGD, MGDA-GN | 0.693 [0.683, 0.702] | 0.664 [0.645, 0.684] | 0.704 [0.691, 0.714] | 0.436 [0.423, 0.448] | 0.526 [0.512, 0.539] |
| six-head small ResNet, SGD, MGDA-LN | 0.726 [0.715, 0.737] | 0.609 [0.582, 0.633] | 0.767 [0.755, 0.779] | 0.474 [0.458, 0.491] | 0.533 [0.515, 0.551] |
| six-head small ResNet, SGD, MGDA-LGN | 0.681 [0.666, 0.695] | 0.695 [0.664, 0.727] | 0.677 [0.659, 0.693] | 0.426 [0.409, 0.442] | 0.528 [0.508, 0.547] |
| six-head small ResNet, SGD, SVD-PGA | 0.625 [0.611, 0.638] | 0.625 [0.602, 0.645] | 0.625 [0.608, 0.643] | 0.365 [0.352, 0.378] | 0.461 [0.445, 0.475] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.646 [0.627, 0.665] | 0.758 [0.719, 0.793] | 0.608 [0.586, 0.628] | 0.400 [0.382, 0.418] | 0.524 [0.501, 0.545] |
| six-head small ResNet, SGD, UPGrad | 0.695 [0.683, 0.707] | 0.629 [0.609, 0.645] | 0.718 [0.704, 0.732] | 0.435 [0.420, 0.450] | 0.514 [0.499, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 188 | 68 | 265 | 477 |
| six-head small ResNet, SGD, MGDA | 174 | 82 | 219 | 523 |
| six-head small ResNet, SGD, MGDA-GN | 170 | 86 | 220 | 522 |
| six-head small ResNet, SGD, MGDA-LN | 156 | 100 | 173 | 569 |
| six-head small ResNet, SGD, MGDA-LGN | 178 | 78 | 240 | 502 |
| six-head small ResNet, SGD, SVD-PGA | 160 | 96 | 278 | 464 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 62 | 291 | 451 |
| six-head small ResNet, SGD, UPGrad | 161 | 95 | 209 | 533 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.651 [0.635, 0.665] | 0.628 [0.608, 0.647] | 0.693 [0.670, 0.715] | 0.783 [0.769, 0.796] | 0.697 [0.681, 0.711] |
| six-head small ResNet, SGD, MGDA | 0.668 [0.653, 0.683] | 0.641 [0.622, 0.659] | 0.717 [0.695, 0.740] | 0.800 [0.786, 0.814] | 0.711 [0.697, 0.726] |
| six-head small ResNet, SGD, MGDA-GN | 0.666 [0.651, 0.682] | 0.651 [0.633, 0.670] | 0.693 [0.668, 0.717] | 0.789 [0.775, 0.803] | 0.714 [0.699, 0.728] |
| six-head small ResNet, SGD, MGDA-LN | 0.668 [0.657, 0.680] | 0.661 [0.645, 0.677] | 0.681 [0.662, 0.701] | 0.785 [0.775, 0.797] | 0.718 [0.707, 0.729] |
| six-head small ResNet, SGD, MGDA-LGN | 0.689 [0.675, 0.702] | 0.755 [0.738, 0.771] | 0.573 [0.548, 0.596] | 0.757 [0.746, 0.768] | 0.756 [0.745, 0.768] |
| six-head small ResNet, SGD, SVD-PGA | 0.686 [0.671, 0.700] | 0.688 [0.670, 0.703] | 0.684 [0.657, 0.712] | 0.793 [0.778, 0.808] | 0.737 [0.724, 0.749] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.629 [0.615, 0.643] | 0.521 [0.502, 0.540] | 0.820 [0.803, 0.837] | 0.836 [0.822, 0.851] | 0.642 [0.626, 0.658] |
| six-head small ResNet, SGD, UPGrad | 0.654 [0.638, 0.669] | 0.592 [0.573, 0.611] | 0.765 [0.740, 0.789] | 0.816 [0.799, 0.833] | 0.686 [0.671, 0.701] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 400 | 237 | 111 | 250 |
| six-head small ResNet, SGD, MGDA | 408 | 229 | 102 | 259 |
| six-head small ResNet, SGD, MGDA-GN | 415 | 222 | 111 | 250 |
| six-head small ResNet, SGD, MGDA-LN | 421 | 216 | 115 | 246 |
| six-head small ResNet, SGD, MGDA-LGN | 481 | 156 | 154 | 207 |
| six-head small ResNet, SGD, SVD-PGA | 438 | 199 | 114 | 247 |
| six-head small ResNet, SGD, OSNMF-PGA | 332 | 305 | 65 | 296 |
| six-head small ResNet, SGD, UPGrad | 377 | 260 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.566 [0.547, 0.583] | 0.439 [0.414, 0.465] | 0.707 [0.685, 0.730] | 0.628 [0.605, 0.650] | 0.517 [0.493, 0.540] |
| six-head small ResNet, SGD, MGDA | 0.572 [0.553, 0.591] | 0.429 [0.404, 0.457] | 0.733 [0.707, 0.759] | 0.644 [0.617, 0.670] | 0.515 [0.490, 0.541] |
| six-head small ResNet, SGD, MGDA-GN | 0.571 [0.551, 0.590] | 0.449 [0.419, 0.477] | 0.707 [0.682, 0.733] | 0.633 [0.608, 0.659] | 0.526 [0.499, 0.550] |
| six-head small ResNet, SGD, MGDA-LN | 0.580 [0.567, 0.595] | 0.477 [0.457, 0.497] | 0.696 [0.676, 0.719] | 0.639 [0.620, 0.657] | 0.546 [0.528, 0.565] |
| six-head small ResNet, SGD, MGDA-LGN | 0.604 [0.587, 0.620] | 0.621 [0.598, 0.644] | 0.585 [0.562, 0.608] | 0.628 [0.611, 0.643] | 0.624 [0.606, 0.641] |
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.576, 0.614] | 0.500 [0.477, 0.525] | 0.702 [0.673, 0.730] | 0.653 [0.629, 0.677] | 0.567 [0.546, 0.589] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.543 [0.528, 0.557] | 0.280 [0.258, 0.303] | 0.838 [0.818, 0.855] | 0.661 [0.629, 0.692] | 0.394 [0.366, 0.420] |
| six-head small ResNet, SGD, UPGrad | 0.553 [0.535, 0.572] | 0.351 [0.323, 0.379] | 0.781 [0.753, 0.807] | 0.644 [0.611, 0.676] | 0.454 [0.425, 0.483] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 222 | 103 | 249 |
| six-head small ResNet, SGD, MGDA | 170 | 226 | 94 | 258 |
| six-head small ResNet, SGD, MGDA-GN | 178 | 218 | 103 | 249 |
| six-head small ResNet, SGD, MGDA-LN | 189 | 207 | 107 | 245 |
| six-head small ResNet, SGD, MGDA-LGN | 246 | 150 | 146 | 206 |
| six-head small ResNet, SGD, SVD-PGA | 198 | 198 | 105 | 247 |
| six-head small ResNet, SGD, OSNMF-PGA | 111 | 285 | 57 | 295 |
| six-head small ResNet, SGD, UPGrad | 139 | 257 | 77 | 275 |

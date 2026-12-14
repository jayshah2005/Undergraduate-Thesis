# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.889 [0.875, 0.902] |
| six-head CNN, AdamW, MGDA | 0.885 [0.871, 0.899] |
| six-head CNN, AdamW, MGDA-GN | 0.885 [0.872, 0.899] |
| six-head CNN, AdamW, MGDA-LN | 0.881 [0.867, 0.894] |
| six-head CNN, AdamW, MGDA-LGN | 0.892 [0.880, 0.904] |
| six-head CNN, AdamW, SVD-PGA | 0.852 [0.837, 0.866] |
| six-head CNN, AdamW, OSNMF-PGA | 0.856 [0.840, 0.871] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.931 | 1.000 |
| six-head CNN, AdamW, LS | Cab Franc | 0.836 | 0.829 |
| six-head CNN, AdamW, LS | Chardonnay | 0.960 | 0.968 |
| six-head CNN, AdamW, LS | Vidal | 0.828 | 0.775 |
| six-head CNN, AdamW, MGDA | Baco | 0.948 | 0.979 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.856 | 0.808 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.996 | 0.926 |
| six-head CNN, AdamW, MGDA | Vidal | 0.740 | 0.826 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.887 | 0.969 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.888 | 0.828 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.984 | 0.914 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.780 | 0.833 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.944 | 0.932 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.768 | 0.893 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.957 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.824 | 0.752 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.927 | 0.865 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.868 | 0.952 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.984 | 0.918 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.788 | 0.835 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.895 | 0.941 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.960 | 0.752 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.852 | 0.816 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.700 | 0.962 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.899 | 0.899 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.792 | 0.947 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.988 | 0.794 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.744 | 0.809 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 231 | 0 | 7 | 10 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 209 | 1 | 40 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, AdamW, LS | Vidal | 0 | 43 | 0 | 207 |
| six-head CNN, AdamW, MGDA | Baco | 235 | 0 | 7 | 6 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 214 | 4 | 32 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, MGDA | Vidal | 5 | 51 | 9 | 185 |
| six-head CNN, AdamW, MGDA-GN | Baco | 220 | 0 | 17 | 11 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0 | 222 | 4 | 24 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 7 | 46 | 2 | 195 |
| six-head CNN, AdamW, MGDA-LN | Baco | 234 | 0 | 5 | 9 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 192 | 2 | 56 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 17 | 23 | 4 | 206 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 230 | 0 | 10 | 8 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 217 | 5 | 28 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 1 | 246 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 36 | 10 | 7 | 197 |
| six-head CNN, AdamW, SVD-PGA | Baco | 222 | 0 | 26 | 0 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 240 | 5 | 5 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 35 | 213 | 2 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 14 | 44 | 17 | 175 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 223 | 0 | 25 | 0 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 1 | 198 | 10 | 41 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 24 | 11 | 29 | 186 |

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.697 [0.687, 0.707] | 0.816 [0.789, 0.844] | 0.656 [0.647, 0.666] | 0.450 [0.439, 0.461] | 0.581 [0.565, 0.595] |
| six-head CNN, AdamW, MGDA | 0.703 [0.695, 0.711] | 0.852 [0.828, 0.875] | 0.652 [0.644, 0.660] | 0.458 [0.449, 0.466] | 0.596 [0.583, 0.607] |
| six-head CNN, AdamW, MGDA-GN | 0.698 [0.687, 0.709] | 0.777 [0.746, 0.809] | 0.671 [0.660, 0.682] | 0.449 [0.437, 0.462] | 0.569 [0.553, 0.587] |
| six-head CNN, AdamW, MGDA-LN | 0.697 [0.688, 0.706] | 0.836 [0.809, 0.859] | 0.650 [0.642, 0.659] | 0.451 [0.441, 0.461] | 0.586 [0.572, 0.600] |
| six-head CNN, AdamW, MGDA-LGN | 0.688 [0.677, 0.699] | 0.867 [0.844, 0.891] | 0.627 [0.615, 0.637] | 0.445 [0.435, 0.455] | 0.588 [0.574, 0.602] |
| six-head CNN, AdamW, SVD-PGA | 0.707 [0.697, 0.717] | 0.750 [0.726, 0.773] | 0.693 [0.683, 0.702] | 0.457 [0.445, 0.468] | 0.568 [0.553, 0.582] |
| six-head CNN, AdamW, OSNMF-PGA | 0.677 [0.666, 0.689] | 0.797 [0.770, 0.820] | 0.636 [0.624, 0.650] | 0.430 [0.419, 0.443] | 0.559 [0.544, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 209 | 47 | 255 | 487 |
| six-head CNN, AdamW, MGDA | 218 | 38 | 258 | 484 |
| six-head CNN, AdamW, MGDA-GN | 199 | 57 | 244 | 498 |
| six-head CNN, AdamW, MGDA-LN | 214 | 42 | 260 | 482 |
| six-head CNN, AdamW, MGDA-LGN | 222 | 34 | 277 | 465 |
| six-head CNN, AdamW, SVD-PGA | 192 | 64 | 228 | 514 |
| six-head CNN, AdamW, OSNMF-PGA | 204 | 52 | 270 | 472 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.690 [0.680, 0.700] | 0.664 [0.651, 0.677] | 0.737 [0.717, 0.756] | 0.817 [0.806, 0.828] | 0.732 [0.723, 0.742] |
| six-head CNN, AdamW, MGDA | 0.684 [0.675, 0.693] | 0.669 [0.658, 0.678] | 0.712 [0.698, 0.729] | 0.804 [0.795, 0.813] | 0.730 [0.721, 0.738] |
| six-head CNN, AdamW, MGDA-GN | 0.688 [0.677, 0.699] | 0.667 [0.653, 0.680] | 0.726 [0.706, 0.745] | 0.811 [0.801, 0.822] | 0.732 [0.722, 0.742] |
| six-head CNN, AdamW, MGDA-LN | 0.678 [0.667, 0.689] | 0.634 [0.622, 0.647] | 0.756 [0.737, 0.778] | 0.821 [0.809, 0.834] | 0.716 [0.705, 0.726] |
| six-head CNN, AdamW, MGDA-LGN | 0.676 [0.663, 0.688] | 0.625 [0.609, 0.639] | 0.767 [0.748, 0.787] | 0.826 [0.814, 0.838] | 0.711 [0.698, 0.723] |
| six-head CNN, AdamW, SVD-PGA | 0.661 [0.650, 0.672] | 0.611 [0.598, 0.623] | 0.751 [0.731, 0.770] | 0.812 [0.800, 0.825] | 0.697 [0.686, 0.707] |
| six-head CNN, AdamW, OSNMF-PGA | 0.684 [0.672, 0.696] | 0.604 [0.589, 0.619] | 0.825 [0.806, 0.845] | 0.859 [0.846, 0.873] | 0.710 [0.696, 0.722] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 423 | 214 | 95 | 266 |
| six-head CNN, AdamW, MGDA | 426 | 211 | 104 | 257 |
| six-head CNN, AdamW, MGDA-GN | 425 | 212 | 99 | 262 |
| six-head CNN, AdamW, MGDA-LN | 404 | 233 | 88 | 273 |
| six-head CNN, AdamW, MGDA-LGN | 398 | 239 | 84 | 277 |
| six-head CNN, AdamW, SVD-PGA | 389 | 248 | 90 | 271 |
| six-head CNN, AdamW, OSNMF-PGA | 385 | 252 | 63 | 298 |

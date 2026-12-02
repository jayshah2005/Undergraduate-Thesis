# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.544 [0.496, 0.592] | 0.393 [0.320, 0.467] | 0.688 [0.617, 0.758] | 0.545 [0.476, 0.617] | 0.457 [0.388, 0.525] |
| CNN + CBAM, mean pool | 0.552 [0.500, 0.600] | 0.492 [0.426, 0.557] | 0.609 [0.539, 0.680] | 0.545 [0.487, 0.604] | 0.517 [0.461, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 74 | 40 | 88 |
| CNN + CBAM, mean pool | 60 | 62 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.652 [0.600, 0.700] | 0.409 [0.318, 0.500] | 0.784 [0.722, 0.840] | 0.507 [0.417, 0.594] | 0.453 [0.364, 0.534] |
| CNN + CBAM, mean pool | 0.668 [0.616, 0.720] | 0.420 [0.330, 0.511] | 0.802 [0.741, 0.858] | 0.536 [0.440, 0.632] | 0.471 [0.387, 0.553] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36 | 52 | 35 | 127 |
| CNN + CBAM, mean pool | 37 | 51 | 32 | 130 |

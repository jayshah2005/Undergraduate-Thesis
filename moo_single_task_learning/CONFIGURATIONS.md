# MOO (six-head models): configurations tested

Setting numbers as on the category's `RESULTS.md` settings table (1 = the plan's; 2–18 the AdamW grid; six heads: the learning-rate sweep, AdamW 6 / 11 / 17 and SGD S5 / S11 / S17 / S23 / S29). A cell lists the settings finished with 5 seeds on all 5 folds; "–" means none yet.

## Six-head models

| network | optimiser | 204 bands | RGB |
|---|---|---|---|
| six-head CNN | AdamW | 6, 11, 17 (24 of 24 models) | 6, 11 (12 of 24 models) |
| six-head CNN | SGD | S5, S11, S17 (15 of 40 models) | – (0 of 40 models) |
| six-head small ResNet | AdamW | – (0 of 24 models) | – (0 of 24 models) |
| six-head small ResNet | SGD | S23, S29 (8 of 40 models) | S5, S11, S17, S23, S29 (27 of 40 models) |

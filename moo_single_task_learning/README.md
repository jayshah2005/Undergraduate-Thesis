# Six-head CNN trained with multi-objective optimization

**Results and configurations:** [RESULTS.md](RESULTS.md) lists the networks, methods, optimisers and settings tried, a summary per task, set 1 (each method at one setting for all folds, the one with the lowest validation loss averaged over the folds, ranked on 204 bands and RGB), set 2 (each method tuned per fold) and every model at every setting (all categories: [../RESULTS.md](../RESULTS.md), [../RESULTS_TUNED.md](../RESULTS_TUNED.md)); [CONFIGURATIONS.md](CONFIGURATIONS.md) lists every model and setting trained. Both are rebuilt by `report_runs.py` at the repo root.

| file | what it is |
|---|---|
| `run_moo.py` | trains one network × optimizer × bands × method, 5 folds × 5 seeds (resumable), every head on all 998 leaves (leafroll keeps Cab Franc), into `results/<network>_<optimizer>[_rgb]<setting>_all998/<method>/`. Folders without `_all998` hold the earlier runs (leafroll masked Cab Franc), kept but no longer on the pages. Settings: weight decay and dropout fixed, learning rate swept (`../tuning_grid/grid.py`) |
| `moo.py` | per-head losses and gradients; the aggregators: LS, MGDA (Sener & Koltun 2018, "Multi-Task Learning as Multi-Objective Optimization", NeurIPS) with or without gradient normalization (GN, LN, LGN, as listed in LibMTL, Lin & Zhang 2023), and torchjd's SVD-PGA, OSNMF-PGA (Principal Gradient Alignment, local torchjd, not published) and UPGrad (Quinton & Rey 2024, "Jacobian Descent for Multi-Objective Optimization") |

# Extra tests

Analyses added on 2026-12-07, outside `ANALYSIS_PLAN.md`. They are kept apart from the main results pages:
`report_runs.py` and `make_results.py` do not read these folders. Treat their results as exploratory.

| folder | question |
|---|---|
| [`red_edge_test/`](red_edge_test/) | do red-edge features detect red blotch in the white varieties? |
| [`sawyer_bands_test/`](sawyer_bands_test/) | do Sawyer et al.'s (2023) early-season 586/596 nm bands carry over to Baco? |
| [`rule_plus_red_edge/`](rule_plus_red_edge/) | does adding red-edge features to the variety-only rule improve pooled red blotch? |

Each folder has its plan in `README.md`, the scores in `final_report.md` and every other metric in `metrics.md`.
Run each script from the repo root, e.g. `.venv/bin/python extra_tests/red_edge_test/red_edge_test.py`.

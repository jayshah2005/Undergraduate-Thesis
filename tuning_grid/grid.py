"""The tuning grids (AdamW for every model, SGD for MOO): every learning rate × weight decay × dropout tried."""
from __future__ import annotations

LRS = (3e-4, 1e-3, 3e-3)                # AdamW learning rate
WEIGHT_DECAYS = (1e-4, 1e-2, 1e-1)      # AdamW weight decay
DROPOUTS = (0.25, 0.5)                  # before the last linear layer
PLAN = (1e-3, 1e-2, 0.5)                # the setting every model in ANALYSIS_PLAN.md uses (already run)
SETTINGS = [(lr, wd, do) for lr in LRS for wd in WEIGHT_DECAYS for do in DROPOUTS]
NEW = [s for s in SETTINGS if s != PLAN]
assert PLAN in SETTINGS and len(SETTINGS) == 18

# SGD (MOO only): the plan's 5 rates, since the methods' steps differ in size (LS sums six gradients, MGDA takes
# their shortest mix, PGA a fixed length), around the plan's weight decay 5e-4. No SGD setting has run before.
SGD_LRS = (0.001, 0.003, 0.01, 0.03, 0.1)
SGD_WEIGHT_DECAYS = (5e-5, 5e-4, 5e-3)
SGD_SETTINGS = [(lr, wd, do) for lr in SGD_LRS for wd in SGD_WEIGHT_DECAYS for do in DROPOUTS]
assert len(SGD_SETTINGS) == 30
# Six-head models: weight decay and dropout fixed (chosen 2026-12-08 from the full grid's seed-0 validation losses:
# dropout 0.25 won with both optimizers, weight decay 0.005 with SGD; AdamW's weight decay was a near-tie, 0.1 had
# the smallest median excess loss). Only the learning rate is tuned.
MOO_FIXED = {"adamw": (1e-1, 0.25), "sgd": (5e-3, 0.25)}   # (weight decay, dropout)


def moo_sweep(optimizer: str) -> list[tuple[float, float, float]]:
    """The six-head learning-rate sweep: the grid's settings with MOO_FIXED's weight decay and dropout.

    :param optimizer: "adamw" or "sgd".
    :type optimizer: str
    :return: (learning rate, weight decay, dropout), lowest rate first.
    :rtype: list
    """
    return [s for s in (SETTINGS if optimizer == "adamw" else SGD_SETTINGS) if s[1:] == MOO_FIXED[optimizer]]


def flags(setting: tuple[float, float, float]) -> str:
    """Command-line flags of one setting, e.g. "--lr 0.003 --weight-decay 0.1 --dropout 0.25".

    :param setting: (learning rate, weight decay, dropout).
    :type setting: tuple
    :return: The flags the training scripts take.
    :rtype: str
    """
    lr, wd, do = setting
    return f"--lr {lr:g} --weight-decay {wd:g} --dropout {do:g}"


def sgd_flags(setting: tuple[float, float, float]) -> str:
    """Command-line flags of one SGD setting, e.g. "--sgd-lr 0.01 --sgd-weight-decay 5e-05 --dropout 0.25".

    :param setting: (learning rate, weight decay, dropout).
    :type setting: tuple
    :return: The flags run_moo.py takes.
    :rtype: str
    """
    lr, wd, do = setting
    return f"--sgd-lr {lr:g} --sgd-weight-decay {wd:g} --dropout {do:g}"


def label(setting: tuple[float, float, float]) -> str:
    """Short name of one setting for tables, e.g. "lr 0.003, wd 0.1, dropout 0.25".

    :param setting: (learning rate, weight decay, dropout).
    :type setting: tuple
    :return: The name.
    :rtype: str
    """
    lr, wd, do = setting
    return f"lr {lr:g}, wd {wd:g}, dropout {do:g}"

"""Taguchi Orthogonal Array Design of Experiments, Signal-to-Noise Analysis, and ANOVA."""

from __future__ import annotations

__all__ = [
    "ARRAYS",
    "AnovaRow",
    "FactorEffect",
    "Objective",
    "TaguchiResult",
    "analyze_experiment",
    "get_array",
    "signal_to_noise",
    "verify_orthogonality",
]


def __getattr__(name: str):
    if name in ("ARRAYS", "get_array", "verify_orthogonality"):
        from . import arrays

        return getattr(arrays, name)
    if name in (
        "AnovaRow",
        "FactorEffect",
        "Objective",
        "TaguchiResult",
        "analyze_experiment",
        "signal_to_noise",
    ):
        from . import analysis

        return getattr(analysis, name)
    raise AttributeError(f"module 'taguchi_doe' has no attribute {name!r}")

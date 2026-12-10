"""Signal-to-Noise ratio, response tables, Taguchi ANOVA, and optimal confirmation prediction."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Literal, Sequence

from .arrays import get_array, verify_orthogonality

Objective = Literal["larger_is_better", "smaller_is_better", "nominal_is_best"]


@dataclass(frozen=True)
class FactorEffect:
    factor: str
    column_index: int
    levels: list[str]
    mean_sn_by_level: dict[str, float]
    delta_sn: float
    rank: int
    optimal_level: str
    optimal_level_index: int  # 1-indexed


@dataclass(frozen=True)
class AnovaRow:
    source: str
    ss: float
    df: int
    ms: float
    f_ratio: float | None
    contribution_pct: float
    pure_contribution_pct: float
    pooled_into_error: bool


@dataclass(frozen=True)
class TaguchiResult:
    array_name: str
    objective: Objective
    trial_count: int
    full_factorial_trials: int
    trial_reduction_pct: float
    trial_sn_ratios: list[float]
    trial_means: list[float]
    overall_mean_sn: float
    factor_effects: list[FactorEffect]
    anova: list[AnovaRow]
    optimal_combination: dict[str, str]
    predicted_opt_sn: float
    full_additive_opt_sn: float
    predicted_gain_db: float
    ss_total: float

    def to_dict(self) -> dict:
        return asdict(self)


def signal_to_noise(observations: Sequence[float], objective: Objective) -> float:
    """Compute Taguchi Signal-to-Noise ratio (dB) for a trial's replicate observations."""
    vals = [float(v) for v in observations]
    if not vals:
        raise ValueError("Each trial must contain at least one response observation.")

    n = len(vals)
    if objective == "larger_is_better":
        if any(v <= 0.0 for v in vals):
            raise ValueError("larger_is_better requires strictly positive observations.")
        msd = sum(1.0 / (v * v) for v in vals) / n
        return -10.0 * math.log10(msd)

    if objective == "smaller_is_better":
        msd = sum(v * v for v in vals) / n
        if msd <= 0.0:
            return 120.0
        return -10.0 * math.log10(msd)

    if objective == "nominal_is_best":
        if n < 2:
            raise ValueError("nominal_is_best requires at least 2 replicate observations per trial.")
        mean = sum(vals) / n
        variance = sum((v - mean) ** 2 for v in vals) / (n - 1)
        if variance <= 1e-18:
            return 120.0
        ratio = (mean * mean) / variance
        if ratio <= 1e-18:
            return -120.0
        return 10.0 * math.log10(ratio)

    raise ValueError(f"Unsupported Taguchi objective '{objective}'.")


def analyze_experiment(
    array_name: str,
    factor_names: Sequence[str],
    level_labels: dict[str, Sequence[str]],
    responses: Sequence[Sequence[float]],
    *,
    objective: Objective = "larger_is_better",
    column_indices: Sequence[int] | None = None,
    pool_error_factors: int = 1,
) -> TaguchiResult:
    """Analyze a Taguchi orthogonal experiment: S/N ratios, response tables, ANOVA, and confirmation."""
    spec = get_array(array_name)
    if not verify_orthogonality(spec.matrix):
        raise RuntimeError(f"Array {spec.name} failed orthogonality validation.")

    n_factors = len(factor_names)
    if n_factors == 0 or n_factors > spec.max_factors:
        raise ValueError(f"{spec.name} supports 1 to {spec.max_factors} factors, got {n_factors}.")
    if len(responses) != spec.runs:
        raise ValueError(f"{spec.name} requires {spec.runs} trial rows, got {len(responses)}.")

    cols = list(column_indices) if column_indices is not None else list(range(n_factors))
    if len(cols) != n_factors or len(set(cols)) != n_factors:
        raise ValueError("column_indices must contain unique column numbers matching factor_names.")

    for fname, col_idx in zip(factor_names, cols):
        expected_lvls = spec.column_levels[col_idx]
        labels = level_labels.get(fname)
        if labels is None or len(labels) != expected_lvls:
            raise ValueError(
                f"Factor '{fname}' in {spec.name} col {col_idx} requires {expected_lvls} level labels."
            )

    trial_sn = [signal_to_noise(obs, objective) for obs in responses]
    trial_means = [sum(float(x) for x in obs) / len(obs) for obs in responses]
    overall_mean_sn = sum(trial_sn) / spec.runs
    ss_total = sum((sn - overall_mean_sn) ** 2 for sn in trial_sn)

    # Response tables & factor SS
    raw_effects: list[dict] = []
    ss_by_factor: dict[str, tuple[float, int]] = {}
    used_col_set = set(cols)

    for fname, col_idx in zip(factor_names, cols):
        labels = list(level_labels[fname])
        n_lvls = spec.column_levels[col_idx]
        sn_by_lvl: dict[str, float] = {}
        factor_ss = 0.0
        for lvl_num in range(1, n_lvls + 1):
            indices = [r for r in range(spec.runs) if spec.matrix[r][col_idx] == lvl_num]
            mean_sn = sum(trial_sn[r] for r in indices) / len(indices)
            sn_by_lvl[labels[lvl_num - 1]] = round(mean_sn, 4)
            factor_ss += len(indices) * ((mean_sn - overall_mean_sn) ** 2)

        vals = list(sn_by_lvl.values())
        delta = max(vals) - min(vals)
        best_lvl_idx = max(range(n_lvls), key=lambda i: sn_by_lvl[labels[i]])
        raw_effects.append(
            {
                "factor": fname,
                "column_index": col_idx,
                "levels": labels,
                "mean_sn_by_level": sn_by_lvl,
                "delta_sn": round(delta, 4),
                "optimal_level": labels[best_lvl_idx],
                "optimal_level_index": best_lvl_idx + 1,
            }
        )
        ss_by_factor[fname] = (factor_ss, n_lvls - 1)

    # Assign ranks by delta_sn descending
    ranked_names = [
        item["factor"]
        for item in sorted(raw_effects, key=lambda d: d["delta_sn"], reverse=True)
    ]
    rank_lookup = {name: idx + 1 for idx, name in enumerate(ranked_names)}
    factor_effects = [
        FactorEffect(
            factor=item["factor"],
            column_index=item["column_index"],
            levels=item["levels"],
            mean_sn_by_level=item["mean_sn_by_level"],
            delta_sn=item["delta_sn"],
            rank=rank_lookup[item["factor"]],
            optimal_level=item["optimal_level"],
            optimal_level_index=item["optimal_level_index"],
        )
        for item in raw_effects
    ]

    # Residual SS from unassigned array columns (if any)
    unassigned_ss = 0.0
    unassigned_df = 0
    for col_idx in range(spec.max_factors):
        if col_idx in used_col_set:
            continue
        n_lvls = spec.column_levels[col_idx]
        unassigned_df += n_lvls - 1
        for lvl_num in range(1, n_lvls + 1):
            indices = [r for r in range(spec.runs) if spec.matrix[r][col_idx] == lvl_num]
            mean_sn = sum(trial_sn[r] for r in indices) / len(indices)
            unassigned_ss += len(indices) * ((mean_sn - overall_mean_sn) ** 2)

    # Pool lowest-SS factor(s) if design is saturated (unassigned_df == 0) or requested
    factors_by_ss = sorted(factor_names, key=lambda f: ss_by_factor[f][0])
    num_to_pool = max(pool_error_factors, 1 if unassigned_df == 0 else 0)
    num_to_pool = min(num_to_pool, max(0, n_factors - 1))
    pooled_set = set(factors_by_ss[:num_to_pool])

    error_ss = unassigned_ss + sum(ss_by_factor[f][0] for f in pooled_set)
    error_df = unassigned_df + sum(ss_by_factor[f][1] for f in pooled_set)
    ms_error = (error_ss / error_df) if error_df > 0 else 0.0

    anova_rows: list[AnovaRow] = []
    for fname in factor_names:
        fss, fdf = ss_by_factor[fname]
        fms = fss / fdf
        is_pooled = fname in pooled_set
        f_ratio = None if (is_pooled or ms_error <= 1e-12) else round(fms / ms_error, 3)
        pct = (100.0 * fss / ss_total) if ss_total > 1e-12 else 0.0
        pure_ss = max(0.0, fss - fdf * ms_error) if not is_pooled else 0.0
        pure_pct = (100.0 * pure_ss / ss_total) if ss_total > 1e-12 else 0.0
        anova_rows.append(
            AnovaRow(
                source=fname,
                ss=round(fss, 4),
                df=fdf,
                ms=round(fms, 4),
                f_ratio=f_ratio,
                contribution_pct=round(pct, 2),
                pure_contribution_pct=round(pure_pct, 2),
                pooled_into_error=is_pooled,
            )
        )

    # Error row reflects all error sources (unassigned cols + pooled factors)
    err_pct = (100.0 * error_ss / ss_total) if ss_total > 1e-12 else 0.0
    # Pure error percentage captures variance unexplained by unpooled factors' pure signal
    sum_pure_factors = sum(r.pure_contribution_pct for r in anova_rows if not r.pooled_into_error)
    anova_rows.append(
        AnovaRow(
            source="Residual / Error (Pooled)" if pooled_set else "Residual / Error",
            ss=round(error_ss, 4),
            df=error_df,
            ms=round(ms_error, 4),
            f_ratio=None,
            contribution_pct=round(err_pct, 2),
            pure_contribution_pct=round(max(0.0, 100.0 - sum_pure_factors), 2),
            pooled_into_error=False,
        )
    )

    # Confirmation predictions (additive model over unpooled significant factors vs. all factors)
    sig_deltas = [
        fe.mean_sn_by_level[fe.optimal_level] - overall_mean_sn
        for fe in factor_effects
        if fe.factor not in pooled_set
    ]
    all_deltas = [fe.mean_sn_by_level[fe.optimal_level] - overall_mean_sn for fe in factor_effects]
    predicted_opt_sn = overall_mean_sn + sum(sig_deltas)
    full_additive_opt_sn = overall_mean_sn + sum(all_deltas)

    full_factorial = 1
    for col_idx in cols:
        full_factorial *= spec.column_levels[col_idx]
    reduction_pct = 100.0 * (1.0 - (spec.runs / full_factorial))

    return TaguchiResult(
        array_name=spec.name,
        objective=objective,
        trial_count=spec.runs,
        full_factorial_trials=full_factorial,
        trial_reduction_pct=round(reduction_pct, 1),
        trial_sn_ratios=[round(x, 4) for x in trial_sn],
        trial_means=[round(x, 4) for x in trial_means],
        overall_mean_sn=round(overall_mean_sn, 4),
        factor_effects=factor_effects,
        anova=anova_rows,
        optimal_combination={fe.factor: fe.optimal_level for fe in factor_effects},
        predicted_opt_sn=round(predicted_opt_sn, 4),
        full_additive_opt_sn=round(full_additive_opt_sn, 4),
        predicted_gain_db=round(predicted_opt_sn - overall_mean_sn, 4),
        ss_total=round(ss_total, 4),
    )

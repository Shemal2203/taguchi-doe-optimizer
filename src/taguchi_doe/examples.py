"""Runnable commercial promotion (L9) and engineering process (L8) Taguchi DOE case studies."""

from __future__ import annotations

import argparse
import json
import random

from .analysis import TaguchiResult, analyze_experiment
from .arrays import get_array


def run_promo_l9_case_study(seed: int = 2203) -> dict:
    """L9 (3^4) Commercial Promotion Economy Optimization across 4 noisy operating windows.

    Replaces an 81-cell full factorial (3^4 = 81) with 9 orthogonal trials (-88.9% test budget)
    to maximize incremental promotional net contribution (Larger-is-Better).
    """
    spec = get_array("L9")
    factor_names = ["Offer_Mechanic", "Reward_Tier", "Cadence", "Delivery_Channel"]
    level_labels = {
        "Offer_Mechanic": ["Flat Credit", "Tiered Multiplier", "Loss-Back Rebate"],
        "Reward_Tier": ["$15", "$30", "$50"],
        "Cadence": ["Weekly", "Biweekly", "Weekend-Only"],
        "Delivery_Channel": ["SMS + App", "On-Site Kiosk", "Email"],
    }

    # True additive effects ($) + noise conditions (Peak Weekend/Weekday, Off-Peak Weekend/Weekday)
    # Optimal ground truth: Tiered Multiplier ($30, Weekend-Only, SMS + App)
    effect_map = {
        "Offer_Mechanic": {1: 420.0, 2: 960.0, 3: 610.0},
        "Reward_Tier": {1: 460.0, 2: 810.0, 3: 520.0},  # $50 over-subsidizes margin
        "Cadence": {1: 480.0, 2: 530.0, 3: 720.0},
        "Delivery_Channel": {1: 605.0, 2: 540.0, 3: 495.0},  # small subtle difference -> pooled
    }
    noise_conditions = (1.10, 0.98, 0.94, 0.88)

    rng = random.Random(seed)
    responses: list[list[float]] = []
    for row in spec.matrix:
        base_lift = 1000.0 + sum(
            effect_map[fname][row[idx]] for idx, fname in enumerate(factor_names)
        )
        reps = [round(base_lift * cond + rng.gauss(0.0, 24.0), 2) for cond in noise_conditions]
        responses.append(reps)

    result: TaguchiResult = analyze_experiment(
        "L9",
        factor_names,
        level_labels,
        responses,
        objective="larger_is_better",
        pool_error_factors=1,
    )
    return {
        "case_study": "L9 Commercial Promotion Optimization",
        "level_labels": level_labels,
        "responses": responses,
        "result": result.to_dict(),
    }


def run_process_l8_case_study(seed: int = 2203) -> dict:
    """L8 (2^7) Engineering Surface Roughness / Defect Variance Minimization (Smaller-is-Better)."""
    spec = get_array("L8")
    factor_names = [
        "Batch_Size",
        "Cure_Temp",
        "Pressure_Bar",
        "Cycle_Time",
        "Cool_Rate",
        "Feed_Blend",
        "Sensor_Filter",
    ]
    level_labels = {
        "Batch_Size": ["Standard", "Compact"],
        "Cure_Temp": ["175C", "195C"],
        "Pressure_Bar": ["4.0 bar", "5.5 bar"],
        "Cycle_Time": ["18 min", "24 min"],
        "Cool_Rate": ["Slow", "Rapid"],
        "Feed_Blend": ["Grade A", "Grade B"],
        "Sensor_Filter": ["5 Hz", "12 Hz"],
    }
    # Smaller defect index is better
    deltas = {
        "Batch_Size": {1: 0.4, 2: -0.3},
        "Cure_Temp": {1: 2.1, 2: -1.8},
        "Pressure_Bar": {1: 1.4, 2: -1.2},
        "Cycle_Time": {1: -0.9, 2: 0.8},
        "Cool_Rate": {1: 0.2, 2: -0.1},
        "Feed_Blend": {1: -1.1, 2: 1.0},
        "Sensor_Filter": {1: 0.1, 2: -0.05},
    }
    rng = random.Random(seed + 10)
    responses: list[list[float]] = []
    for row in spec.matrix:
        mu = 8.5 + sum(deltas[fname][row[idx]] for idx, fname in enumerate(factor_names))
        reps = [round(max(0.5, mu + rng.gauss(0.0, 0.18)), 3) for _ in range(3)]
        responses.append(reps)

    result = analyze_experiment(
        "L8",
        factor_names,
        level_labels,
        responses,
        objective="smaller_is_better",
        pool_error_factors=2,
    )
    return {
        "case_study": "L8 Engineering Process Defect Minimization",
        "level_labels": level_labels,
        "responses": responses,
        "result": result.to_dict(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Taguchi orthogonal array case studies.")
    parser.add_argument("--study", choices=("promo_l9", "process_l8", "all"), default="promo_l9")
    args = parser.parse_args()

    if args.study == "promo_l9":
        print(json.dumps(run_promo_l9_case_study(), indent=2))
    elif args.study == "process_l8":
        print(json.dumps(run_process_l8_case_study(), indent=2))
    else:
        print(
            json.dumps(
                {"promo_l9": run_promo_l9_case_study(), "process_l8": run_process_l8_case_study()},
                indent=2,
            )
        )


if __name__ == "__main__":
    main()

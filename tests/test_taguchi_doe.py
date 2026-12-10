"""Unit tests for Taguchi orthogonal arrays, S/N ratios, ANOVA identities, and optimal recovery."""

from __future__ import annotations

import math
import unittest

from taguchi_doe.analysis import analyze_experiment, signal_to_noise
from taguchi_doe.arrays import ARRAYS, get_array, verify_orthogonality
from taguchi_doe.examples import run_process_l8_case_study, run_promo_l9_case_study


class TaguchiDOETests(unittest.TestCase):
    def test_all_standard_arrays_are_mathematically_orthogonal(self) -> None:
        expected_shapes = {"L4": (4, 3), "L8": (8, 7), "L9": (9, 4), "L16": (16, 15), "L18": (18, 8)}
        for name, shape in expected_shapes.items():
            with self.subTest(array=name):
                spec = get_array(name)
                self.assertEqual((spec.runs, spec.max_factors), shape)
                self.assertTrue(verify_orthogonality(spec.matrix))

    def test_verify_orthogonality_rejects_imbalanced_matrix(self) -> None:
        bad = ((1, 1), (1, 1), (2, 1), (2, 2))
        self.assertFalse(verify_orthogonality(bad))
        self.assertFalse(verify_orthogonality([]))

    def test_get_array_rejects_unknown_name(self) -> None:
        with self.assertRaises(ValueError):
            get_array("L99")

    def test_signal_to_noise_larger_is_better_exact(self) -> None:
        obs = [10.0, 20.0]
        expected = -10.0 * math.log10((1.0 / 100.0 + 1.0 / 400.0) / 2.0)
        self.assertAlmostEqual(signal_to_noise(obs, "larger_is_better"), expected, places=9)

    def test_signal_to_noise_smaller_is_better_exact(self) -> None:
        obs = [2.0, 4.0]
        expected = -10.0 * math.log10((4.0 + 16.0) / 2.0)
        self.assertAlmostEqual(signal_to_noise(obs, "smaller_is_better"), expected, places=9)

    def test_signal_to_noise_nominal_is_best_exact(self) -> None:
        obs = [10.0, 12.0, 14.0]
        mean = 12.0
        var = ((10.0 - 12.0) ** 2 + 0.0 + (14.0 - 12.0) ** 2) / 2.0
        expected = 10.0 * math.log10((mean * mean) / var)
        self.assertAlmostEqual(signal_to_noise(obs, "nominal_is_best"), expected, places=9)

    def test_signal_to_noise_input_validation(self) -> None:
        with self.assertRaises(ValueError):
            signal_to_noise([], "larger_is_better")
        with self.assertRaises(ValueError):
            signal_to_noise([0.0, 5.0], "larger_is_better")
        with self.assertRaises(ValueError):
            signal_to_noise([10.0], "nominal_is_best")

    def test_promo_l9_recovers_exact_ground_truth_optimum(self) -> None:
        study = run_promo_l9_case_study(seed=2203)
        res = study["result"]
        self.assertEqual(res["trial_count"], 9)
        self.assertEqual(res["full_factorial_trials"], 81)
        self.assertAlmostEqual(res["trial_reduction_pct"], 88.9, places=1)
        self.assertEqual(
            res["optimal_combination"],
            {
                "Offer_Mechanic": "Tiered Multiplier",
                "Reward_Tier": "$30",
                "Cadence": "Weekend-Only",
                "Delivery_Channel": "SMS + App",
            },
        )
        self.assertGreater(res["predicted_gain_db"], 1.0)

    def test_anova_sum_of_squares_and_contribution_sum_to_100_percent(self) -> None:
        res = run_promo_l9_case_study(seed=2203)["result"]
        unpooled = [row for row in res["anova"] if not row["pooled_into_error"]]
        ss_sum = sum(row["ss"] for row in unpooled)
        pct_sum = sum(row["contribution_pct"] for row in unpooled)
        pure_sum = sum(row["pure_contribution_pct"] for row in unpooled)
        self.assertAlmostEqual(ss_sum, res["ss_total"], places=2)
        self.assertAlmostEqual(pct_sum, 100.0, places=1)
        self.assertAlmostEqual(pure_sum, 100.0, places=1)

    def test_anova_degrees_of_freedom_sum_to_n_minus_1(self) -> None:
        res = run_promo_l9_case_study(seed=2203)["result"]
        unpooled = [row for row in res["anova"] if not row["pooled_into_error"]]
        self.assertEqual(sum(row["df"] for row in unpooled), res["trial_count"] - 1)

    def test_factor_ranking_orders_strongest_driver_first(self) -> None:
        res = run_promo_l9_case_study(seed=2203)["result"]
        by_rank = {fe["rank"]: fe["factor"] for fe in res["factor_effects"]}
        self.assertEqual(by_rank[1], "Offer_Mechanic")
        self.assertEqual(by_rank[2], "Reward_Tier")
        self.assertEqual(by_rank[3], "Cadence")
        self.assertEqual(by_rank[4], "Delivery_Channel")

    def test_process_l8_smaller_is_better_recovery(self) -> None:
        study = run_process_l8_case_study(seed=2203)
        res = study["result"]
        self.assertEqual(res["array_name"], "L8")
        self.assertEqual(res["full_factorial_trials"], 128)
        self.assertEqual(res["optimal_combination"]["Cure_Temp"], "195C")
        self.assertEqual(res["optimal_combination"]["Pressure_Bar"], "5.5 bar")
        self.assertEqual(res["optimal_combination"]["Feed_Blend"], "Grade A")
        self.assertGreater(res["predicted_opt_sn"], res["overall_mean_sn"])

    def test_unassigned_columns_supply_error_df_without_forced_pooling(self) -> None:
        spec = get_array("L8")
        factors = ["A", "B", "C"]
        labels = {"A": ["lo", "hi"], "B": ["lo", "hi"], "C": ["lo", "hi"]}
        responses = [[10.0 + (r % 2) * 3.0 + (spec.matrix[r][0] * 2.0)] for r in range(8)]
        res = analyze_experiment("L8", factors, labels, responses, pool_error_factors=0)
        err_row = [row for row in res.anova if "Residual" in row.source][0]
        self.assertEqual(err_row.df, 4)
        self.assertFalse(any(row.pooled_into_error for row in res.anova))

    def test_l18_mixed_level_experiment_and_validation(self) -> None:
        spec = get_array("L18")
        factors = ["TwoLvl", "ThreeA", "ThreeB"]
        labels = {
            "TwoLvl": ["A", "B"],
            "ThreeA": ["L1", "L2", "L3"],
            "ThreeB": ["M1", "M2", "M3"],
        }
        responses = [
            [
                50.0
                + (15.0 if row[0] == 2 else 0.0)
                + (10.0 if row[1] == 3 else 0.0)
                + (4.0 if row[2] == 1 else 0.0)
            ]
            for row in spec.matrix
        ]
        res = analyze_experiment("L18", factors, labels, responses, objective="larger_is_better", pool_error_factors=0)
        self.assertEqual(res.optimal_combination, {"TwoLvl": "B", "ThreeA": "L3", "ThreeB": "M1"})
        self.assertEqual(res.full_factorial_trials, 18)

    def test_l4_and_l16_designs_run_cleanly(self) -> None:
        res_l4 = analyze_experiment(
            "L4",
            ["X", "Y"],
            {"X": ["1", "2"], "Y": ["1", "2"]},
            [[10.0, 11.0], [12.0, 13.0], [18.0, 19.0], [22.0, 23.0]],
            pool_error_factors=0,
        )
        self.assertEqual(res_l4.optimal_combination, {"X": "2", "Y": "2"})

        spec16 = get_array("L16")
        res_l16 = analyze_experiment(
            "L16",
            ["F1", "F2", "F3", "F4"],
            {f: ["Lo", "Hi"] for f in ("F1", "F2", "F3", "F4")},
            [[20.0 + 5.0 * (row[0] == 2) + 2.0 * (row[2] == 1)] for row in spec16.matrix],
            pool_error_factors=0,
        )
        self.assertEqual(res_l16.optimal_combination["F1"], "Hi")
        self.assertEqual(res_l16.optimal_combination["F3"], "Lo")

    def test_nominal_is_best_experiment_prefers_low_variance_trial(self) -> None:
        labels = {"Speed": ["Slow", "Fast"], "Feed": ["Low", "High"], "Tool": ["Std", "Coated"]}
        # Row 2 (Slow, High, Coated) hits target 100 with minimal spread
        responses = [
            [92.0, 108.0, 101.0],
            [99.8, 100.1, 100.0],
            [90.0, 112.0, 96.0],
            [95.0, 104.0, 101.0],
        ]
        res = analyze_experiment("L4", ["Speed", "Feed", "Tool"], labels, responses, objective="nominal_is_best")
        self.assertGreater(res.trial_sn_ratios[1], res.trial_sn_ratios[0])
        self.assertEqual(res.optimal_combination, {"Speed": "Slow", "Feed": "High", "Tool": "Coated"})

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            analyze_experiment("L9", ["A"], {"A": ["1", "2"]}, [[1.0]] * 9)
        with self.assertRaises(ValueError):
            analyze_experiment("L9", ["A"], {"A": ["1", "2", "3"]}, [[1.0]] * 4)
        with self.assertRaises(ValueError):
            analyze_experiment(
                "L9",
                ["A", "B"],
                {"A": ["1", "2", "3"], "B": ["1", "2", "3"]},
                [[1.0]] * 9,
                column_indices=[0, 0],
            )

    def test_l9_orthogonal_decomposition_invariant_with_pooled_zero(self) -> None:
        # Even with 3 factors on L9, unassigned column 3 + 3 factor SS sum exactly to ss_total
        study = run_promo_l9_case_study(seed=99)
        res = study["result"]
        total_from_all_factors = sum(row["ss"] for row in res["anova"] if "Residual" not in row["source"])
        self.assertAlmostEqual(total_from_all_factors, res["ss_total"], places=2)


if __name__ == "__main__":
    unittest.main()

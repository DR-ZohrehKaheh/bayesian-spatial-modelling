"""Synthetic regression checks for diagnostic failure modes and reporting."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from summarize_recovery import basic_rhat, bulk_ess, main, rank_split_rhat, split_chains


class DiagnosticTests(unittest.TestCase):
    def test_identical_constant_chains_are_undefined(self):
        chains = np.ones((2, 20))
        self.assertTrue(np.isnan(basic_rhat(chains)))
        self.assertTrue(np.isnan(rank_split_rhat(chains)))
        self.assertTrue(np.isnan(bulk_ess(chains)))

    def test_separated_constant_and_single_stuck_chain_are_flagged(self):
        for chains in (np.array([[0.] * 20, [1.] * 20]),
                       np.array([[0.] * 20, list(range(20))])):
            with self.subTest(chains=chains):
                self.assertTrue(np.isnan(rank_split_rhat(chains)))
                self.assertTrue(np.isnan(bulk_ess(chains)))

    def test_constant_half_chain_is_flagged(self):
        chains = np.array([list(range(10)) + [9.] * 10, list(range(20))])
        self.assertTrue(np.isnan(rank_split_rhat(chains)))
        self.assertTrue(np.isnan(bulk_ess(chains)))

    def test_invalid_shapes_short_and_nonfinite_traces_are_rejected(self):
        cases = [np.zeros(20), np.zeros((1, 20)), np.zeros((2, 3)),
                 np.full((2, 20), np.nan), np.full((2, 20), np.inf)]
        for chains in cases:
            for fn in (rank_split_rhat, bulk_ess):
                with self.subTest(shape=chains.shape, fn=fn.__name__):
                    with self.assertRaises(ValueError):
                        fn(chains)

    def test_basic_rhat_matches_hand_calculated_variances(self):
        # W=5/3, B=2, variance estimate=7/4: R-hat=sqrt(21/20).
        self.assertAlmostEqual(basic_rhat(np.array([[0., 1., 2., 3.],
                                                   [1., 2., 3., 4.]])), np.sqrt(1.05))

    def test_regular_chains_have_finite_rank_invariant_diagnostics(self):
        chains = np.random.default_rng(42).normal(size=(4, 400))
        rhat, ess = rank_split_rhat(chains), bulk_ess(chains)
        self.assertTrue(0.95 < rhat < 1.05)
        self.assertTrue(100 < ess <= chains.size)
        self.assertAlmostEqual(rhat, rank_split_rhat(chains[::-1] * 2))
        self.assertAlmostEqual(ess, bulk_ess(chains[::-1] * 2))

    def test_odd_split_drops_only_middle_draw(self):
        x = np.arange(10).reshape(2, 5)
        np.testing.assert_array_equal(split_chains(x), [[0, 1], [5, 6], [3, 4], [8, 9]])

    def test_report_flags_degeneracy_and_emits_standard_json(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            results = root / 'results/full_recovery'
            results.mkdir(parents=True)
            rows = []
            # Include a healthy dataset so summary aggregation cannot silently skip failure.
            for dataset in (1, 2):
                for chain in (1, 2):
                    for draw in range(20):
                        v = 1. if dataset == 1 else float(draw + chain / 10)
                        rows.append(dict(dataset=dataset, chain=chain, draw=draw,
                                         N=v, sigma=v, beta0=v, beta1=v))
            pd.DataFrame(rows).to_csv(results / 'recovery_traces.csv', index=False)
            pd.DataFrame([dict(cache_max_abs_error=0, sigma=.5, beta0=.5, beta1=.5,
                               location=.5, birth_death=.5)]).to_csv(
                                   results / 'recovery_acceptance.csv', index=False)
            pd.DataFrame({'quantity': ['true_N', 'true_sigma', 'true_beta0', 'true_beta1'],
                          'value': [1, 1, 1, 1]}).to_csv(results / 'simulation_design.csv', index=False)
            with patch('sys.argv', ['summarize_recovery.py', str(root)]), contextlib.redirect_stdout(io.StringIO()):
                main()
            output = (results / 'recovery_diagnostics.json').read_text()
            report = json.loads(output, parse_constant=lambda value: self.fail(value))
            self.assertIsNone(report['max_rank_split_rhat'])
            self.assertIsNone(report['min_bulk_ess'])
            self.assertEqual(len(report['undefined_diagnostics']), 4)
            summary = pd.read_csv(results / 'recovery_summary.csv')
            self.assertTrue(summary['max_rhat'].isna().all())
            self.assertTrue(summary['min_bulk_ess'].isna().all())


if __name__ == '__main__':
    unittest.main()

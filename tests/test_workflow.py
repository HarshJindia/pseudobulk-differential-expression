import unittest
import numpy as np
import pandas as pd
from pseudobulk import aggregate_counts, paired_comparison


class WorkflowTests(unittest.TestCase):
    def test_aggregation_matches_ids_and_filters(self):
        counts = pd.DataFrame({"g": [1, 2, 3]}, index=["a", "b", "c"])
        meta = pd.DataFrame({"sample": ["B", "A", "A"]}, index=["c", "a", "b"])
        bulk, qc = aggregate_counts(counts, meta, "sample", min_cells=2)
        self.assertEqual(bulk.loc["A", "g"], 3)
        self.assertFalse(qc.loc["B", "retained"])
        with self.assertRaises(ValueError):
            aggregate_counts(counts, meta.iloc[:2], "sample")

    def test_pairs_drop_unmatched_and_handle_zero(self):
        t = pd.DataFrame({"s": [1, 1, 2, 2, 3], "g": ["A", "B", "A", "B", "A"], "v": [2, 2, 5, 5, 100]})
        x = paired_comparison(t, sample="s", group="g", value="v", a="A", b="B", min_pairs=2)
        self.assertEqual(x.loc[0, "n_pairs"], 2)
        self.assertEqual(x.loc[0, "p_value"], 1)
        self.assertEqual(x.loc[0, "fdr"], 1)


if __name__ == "__main__":
    unittest.main()

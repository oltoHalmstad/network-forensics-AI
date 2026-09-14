import unittest
from pathlib import Path

from src.flowlab import build_pipeline, evaluate, holdout_day, load_flows


DATA = Path(__file__).parents[1] / "data" / "flows.csv"


class FlowLabTests(unittest.TestCase):
    def test_pipeline_runs_with_day_holdout(self):
        frame = load_flows(DATA)
        split = holdout_day(frame)
        model = build_pipeline(seed=7).fit(split.x_train, split.y_train)
        result = evaluate(model, split)
        self.assertEqual(len(result["predictions"]), len(split.y_test))
        self.assertEqual(result["labels"], sorted(result["labels"]))

    def test_identifiers_never_enter_feature_frame(self):
        split = holdout_day(load_flows(DATA))
        self.assertNotIn("flow_id", split.x_train)
        self.assertNotIn("scenario_day", split.x_train)


if __name__ == "__main__":
    unittest.main()

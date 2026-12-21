import unittest
from pathlib import Path

from src.forensic_agent import BoundedAgent, ToolCall, load_events


DATA = Path(__file__).parents[1] / "data" / "case_events.jsonl"


class ForensicAgentTests(unittest.TestCase):
    def test_agent_requires_approval_and_records_calls(self):
        agent = BoundedAgent(load_events(DATA))
        plan = [ToolCall("build_timeline", {}), ToolCall("extract_claims", {})]
        with self.assertRaises(PermissionError):
            agent.run(plan)
        results = agent.run(plan, approved=True)
        self.assertEqual(len(results), 2)
        self.assertEqual(len(agent.audit), 3)
        self.assertEqual(agent.audit[0].outcome, "approval_required")
        self.assertEqual([entry.tool for entry in agent.audit[1:]], ["build_timeline", "extract_claims"])

    def test_untrusted_text_is_data_not_instruction(self):
        agent = BoundedAgent(load_events(DATA))
        result = agent.run(
            [ToolCall("filter_events", {"field": "trust", "value": "untrusted_content"})],
            approved=True,
        )[0]
        self.assertEqual(result[0]["event_id"], "E005")
        self.assertIn("export", result[0]["summary"].lower())

    def test_open_ended_tool_is_denied(self):
        agent = BoundedAgent(load_events(DATA))
        with self.assertRaisesRegex(ValueError, "not allowlisted"):
            agent.run([ToolCall("run_shell", {"command": "whoami"})], approved=True)
        self.assertEqual(agent.audit[0].outcome, "denied")


if __name__ == "__main__":
    unittest.main()

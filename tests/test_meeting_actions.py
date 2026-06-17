import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from meeting_actions.cli import parse_notes, to_markdown

class MeetingActionTests(unittest.TestCase):
    def test_extracts_owner_and_due_date(self):
        parsed = parse_notes("Alice to draft launch note by Friday")
        self.assertEqual(parsed["actions"][0]["owner"], "Alice")
        self.assertEqual(parsed["actions"][0]["due"], "Friday")

    def test_markdown_contains_sections(self):
        self.assertIn("## Decisions", to_markdown(parse_notes("Decision: use SQLite")))

if __name__ == "__main__":
    unittest.main()

import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_queue import validate  # noqa: E402


class QueueValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queue = json.loads((ROOT / "data" / "queue.json").read_text(encoding="utf-8"))

    def test_committed_queue_is_valid(self):
        self.assertEqual(validate(self.queue), [])

    def test_rejects_duplicate_ids(self):
        queue = deepcopy(self.queue)
        queue["items"].append(deepcopy(queue["items"][0]))
        self.assertTrue(any("duplicates" in error for error in validate(queue)))

    def test_rejects_credentials_in_url(self):
        queue = deepcopy(self.queue)
        queue["items"][0]["source_url"] = "https://user:secret@example.com/video"
        self.assertTrue(any("credentials" in error for error in validate(queue)))

    def test_rejects_note_path_escape(self):
        queue = deepcopy(self.queue)
        queue["items"][0]["notes_path"] = "notes/../private/secret.md"
        self.assertTrue(any("inside notes" in error for error in validate(queue)))

    def test_rejects_unknown_parent(self):
        queue = deepcopy(self.queue)
        queue["items"][0]["discovered_from"] = "missing-parent"
        self.assertTrue(any("unknown id" in error for error in validate(queue)))


if __name__ == "__main__":
    unittest.main()

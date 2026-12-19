import json
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import hermesproof


class ReceiptTests(unittest.TestCase):
    def test_receipt_verifies(self):
        r = hermesproof.make_receipt("2026-12-19T00:00:00+00:00")
        self.assertTrue(hermesproof.verify_receipt(r))
        self.assertEqual(r["agent"], "Hermes Agent")
        self.assertEqual(len(r["checksum"]), 64)

    def test_tampering_is_detected(self):
        r = hermesproof.make_receipt("2026-12-19T00:00:00+00:00")
        r["python"] = "0.0.0"
        self.assertFalse(hermesproof.verify_receipt(r))

    def test_verify_flag_with_stdin(self):
        receipt = json.dumps(hermesproof.make_receipt("2026-12-19T00:00:00+00:00"))
        proc = subprocess.run(
            [sys.executable, "hermesproof.py", "--verify", "-"],
            input=receipt,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue(proc.stdout.startswith("OK:"))


if __name__ == "__main__":
    unittest.main()

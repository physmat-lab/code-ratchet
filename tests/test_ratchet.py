"""Unit tests for code-ratchet."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from code_ratchet.analyzer import analyze_repo, check_against_hwm, save_hwm  # noqa: E402


class CodeRatchetTests(unittest.TestCase):
    def test_detects_fake_tests_and_scc_cycles(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.py").write_text("import b\ndef f(): return 1\n", encoding="utf-8")
            (root / "b.py").write_text("import a\ndef g(): return 2\n", encoding="utf-8")
            (root / "test_demo.py").write_text(
                "def test_fake():\n    assert True\n\ndef test_real():\n    x = 1 + 1\n    assert x == 2\n",
                encoding="utf-8",
            )
            m = analyze_repo(root)
            self.assertEqual(m.scc_cycle_nodes, 2)
            self.assertEqual(m.fake_test_violations, 1)
            self.assertEqual(m.real_test_functions, 1)

    def test_monotonic_ratchet_blocks_regression(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            hwm = root / "ratchet_hwm.json"
            (root / "test_ok.py").write_text("def test_add():\n    assert 2 + 2 == 4\n", encoding="utf-8")
            m1 = analyze_repo(root)
            save_hwm(m1, hwm)
            self.assertEqual(check_against_hwm(m1, hwm), [])

            (root / "test_bad.py").write_text("def test_cheat():\n    assert 1 == 1\n", encoding="utf-8")
            m2 = analyze_repo(root)
            regs = check_against_hwm(m2, hwm)
            self.assertGreater(len(regs), 0)


if __name__ == "__main__":
    unittest.main()

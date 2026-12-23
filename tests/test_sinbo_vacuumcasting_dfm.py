"""Tests for scripts/sinbo_vacuumcasting_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_vacuumcasting_dfm as svc  # noqa: E402


class TestWall(unittest.TestCase):
    def test_rigid_ok(self):
        self.assertEqual(svc.wall(2.5, "rigid")["verdict"], "ok")

    def test_too_thin(self):
        self.assertEqual(svc.wall(0.5, "rigid")["verdict"], "too thin")

    def test_flexible_range(self):
        self.assertEqual(svc.wall(1.0, "flexible")["verdict"], "too thin")
        self.assertEqual(svc.wall(3.0, "flexible")["verdict"], "ok")


class TestDraftShrinkSize(unittest.TestCase):
    def test_draft(self):
        self.assertEqual(svc.draft(30)["recommended_draft_deg"], 1.0)

    def test_shrink_allowance(self):
        r = svc.shrink(100)
        self.assertAlmostEqual(r["shrink_allowance_mm"], 0.2)

    def test_shrink_tolerance_warns(self):
        r = svc.shrink(100, 0.05)
        self.assertTrue(r["warnings"])

    def test_shrink_ok(self):
        self.assertEqual(svc.shrink(100, 0.3)["warnings"], [])

    def test_size_fits(self):
        self.assertTrue(svc.size(300, 200, 100)["fits"])

    def test_size_exceeds(self):
        self.assertFalse(svc.size(700, 300, 200)["fits"])


class TestCLI(unittest.TestCase):
    def test_wall_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = svc.main(["wall", "--thickness", "2.5", "--resin", "rigid", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = svc.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("VC-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
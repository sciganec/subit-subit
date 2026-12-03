"""Verification runner for SUBIT-∞ v6.14.5 (SUBIT-HOPF v0.2 integration)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
HOPF_TESTS = REPO_ROOT / "spec" / "subit_hopf" / "tests"


def main() -> int:
    suite = unittest.defaultTestLoader.discover(start_dir=str(HOPF_TESTS), pattern="test_*.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    print(
        f"\nSUMMARY: ran={result.testsRun}, "
        f"failures={len(result.failures)}, errors={len(result.errors)}"
    )
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())

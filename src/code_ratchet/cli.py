"""CLI entry point for code-ratchet."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from code_ratchet.analyzer import analyze_repo, check_against_hwm, save_hwm


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="code-ratchet",
        description="Zero-dependency AST anti-regression ratchet for AI-assisted Python repos.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Repository root to audit (default: .).")
    parser.add_argument("--hwm", default="ratchet_hwm.json", help="High-water-mark lockfile path.")
    parser.add_argument("--init", action="store_true", help="Write current metrics as the baseline lockfile.")
    parser.add_argument("--check", action="store_true", help="Fail if any metric regresses vs lockfile.")
    parser.add_argument("--json", action="store_true", help="Print JSON summary.")
    args = parser.parse_args(argv)

    root = Path(args.path).resolve()
    metrics = analyze_repo(root)
    hwm_path = Path(args.hwm)

    if args.json:
        print(json.dumps(asdict(metrics), indent=2))
    else:
        print(
            f"[code-ratchet] files={metrics.python_files} funcs={metrics.total_functions} "
            f"real_tests={metrics.real_test_functions} fake_tests={metrics.fake_test_violations} "
            f"scc_cycles={metrics.scc_cycle_nodes} bare_except={metrics.bare_except_pass} "
            f"max_depth={metrics.max_nesting_depth}"
        )

    if args.init:
        save_hwm(metrics, hwm_path)
        print(f"[code-ratchet] Locked HWM baseline -> {hwm_path}")
        return 0

    if args.check:
        if not hwm_path.exists():
            print(f"[code-ratchet] Missing lockfile {hwm_path}. Run with --init first.")
            return 2
        regs = check_against_hwm(metrics, hwm_path)
        if regs:
            print("[code-ratchet] REGRESSION BLOCKED:")
            for r in regs:
                print(f"  - {r}")
            return 2
        print("[code-ratchet] PASS (zero regression vs HWM lockfile).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

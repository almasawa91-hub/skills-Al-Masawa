#!/usr/bin/env python3
"""Single-command entry point for the repository's reproducible demo pipeline."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> int:
    parser = argparse.ArgumentParser(description="Al-Masawa Motion Studio")
    parser.add_argument("--demo", action="store_true", help="render and validate the bundled 20-second Arabic demo")
    parser.add_argument("--output", default="out/arabic-motion-demo.mp4")
    args = parser.parse_args()
    if not args.demo:
        parser.error("Use --demo to run the reproducible demo. For user videos, invoke the Agent Skill.")
    command = [sys.executable, str(ROOT / "scripts" / "render_demo.py"), "--output", args.output]
    return subprocess.call(command, cwd=ROOT)

if __name__ == "__main__":
    raise SystemExit(main())

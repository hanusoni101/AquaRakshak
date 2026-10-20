"""AquaRakshak entry point.

Run the local backend for the AquaRakshak app.

Usage:
    python main.py
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKEND_DIR = ROOT / "backend"


def ensure_runtime() -> tuple[str, str]:
    node = shutil.which("node")
    npm = shutil.which("npm")

    if not node:
        raise RuntimeError("Node.js is not installed or not on PATH.")
    if not npm:
        raise RuntimeError("npm is not installed or not on PATH.")

    return node, npm


def run_backend() -> None:
    if not BACKEND_DIR.exists():
        raise FileNotFoundError(f"Backend directory not found: {BACKEND_DIR}")

    _, npm = ensure_runtime()

    package_json = BACKEND_DIR / "package.json"
    if not package_json.exists():
        raise FileNotFoundError(f"package.json not found in {BACKEND_DIR}")

    if not (BACKEND_DIR / "node_modules").exists():
        subprocess.run([npm, "install"], cwd=BACKEND_DIR, check=True)

    env = os.environ.copy()
    env.setdefault("PORT", "3000")
    print("Starting AquaRakshak backend on http://localhost:3000")
    subprocess.run([npm, "start"], cwd=BACKEND_DIR, env=env, check=False)


if __name__ == "__main__":
    try:
        run_backend()
    except Exception as exc:  # pragma: no cover - CLI failure path
        print(f"AquaRakshak failed to start: {exc}", file=sys.stderr)
        sys.exit(1)

"""Build the frontend and prepare the GitHub Pages artifact in ``dist/``.

The script keeps the normal frontend build entry point intact and makes the
repository root the Pages artifact directory. Set ``VITE_USE_MOCK=true`` for
the static Pages demo, where the FastAPI service is not available.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT / "frontend"
FRONTEND_DIST = FRONTEND / "dist"
PAGES_DIST = ROOT / "dist"


def run(command: list[str], *, cwd: Path, env: dict[str, str] | None = None) -> None:
    print("$", " ".join(command))
    subprocess.run(command, cwd=cwd, env=env, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-install", action="store_true", help="skip npm ci")
    args = parser.parse_args()

    if not FRONTEND.exists():
        raise SystemExit(f"frontend directory not found: {FRONTEND}")

    npm = "npm.cmd" if os.name == "nt" else "npm"
    if not args.skip_install:
        run([npm, "ci"], cwd=FRONTEND)

    env = os.environ.copy()
    env.setdefault("VITE_BASE_PATH", "/junwei-tools/")
    env.setdefault("VITE_USE_MOCK", "true")
    run([npm, "run", "build"], cwd=FRONTEND, env=env)

    if not FRONTEND_DIST.exists():
        raise SystemExit("Vite did not produce frontend/dist")
    if PAGES_DIST.exists():
        shutil.rmtree(PAGES_DIST)
    shutil.copytree(FRONTEND_DIST, PAGES_DIST)

    # Keep the standalone text/image presentation available under the same
    # project prefix. The app itself remains the primary index.html entry.
    standalone = ROOT / "presentation-standalone(1).html"
    if standalone.exists():
        shutil.copy2(standalone, PAGES_DIST / "presentation.html")
    improvement = ROOT / "improvement"
    if improvement.exists():
        shutil.copytree(improvement, PAGES_DIST / "improvement")

    (PAGES_DIST / ".nojekyll").touch()
    print(f"Pages artifact ready: {PAGES_DIST}")


if __name__ == "__main__":
    main()

"""Generate downloadable clocks and the static website for deployment."""
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    npm = shutil.which("npm")
    if not npm:
        raise SystemExit("npm is required to build the website.")
    subprocess.run([sys.executable, str(ROOT / "scripts/build-web-text.py")], cwd=ROOT, check=True)
    subprocess.run([npm, "run", "docs:compile"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()

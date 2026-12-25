"""Run all three projects: python run_all.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for script in sorted(ROOT.glob("0*/analysis.py")):
    print(f"\n{'=' * 60}\n{script.parent.name}\n{'=' * 60}", flush=True)
    subprocess.run([sys.executable, str(script)], check=True)
print("\nAll projects ran successfully. Charts are in each project's 'charts' folder.")

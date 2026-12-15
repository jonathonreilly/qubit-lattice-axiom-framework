"""Run every finite diagnostic in the package with assertions enabled."""
import platform
from pathlib import Path
import subprocess
import sys
import sympy

here = Path(__file__).resolve().parent
checks = sorted((here/'tests').glob('*.py'))
if len(checks) != 9:
    raise RuntimeError('Expected nine diagnostic scripts')
print("Python",platform.python_version()," SymPy",sympy.__version__,flush=True)
for check in checks:
    print("\n"+check.name,flush=True)
    subprocess.run([sys.executable,'-E', str(check)],check=True,cwd=here)
print("\nAll nine finite checks passed. No continuum or formal verification is implied.")

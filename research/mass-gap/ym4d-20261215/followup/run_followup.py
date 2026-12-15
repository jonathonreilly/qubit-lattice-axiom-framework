"""Run the second round of finite diagnostics with assertions enabled."""
from pathlib import Path
import sys,subprocess,platform
here=Path(__file__).resolve().parent
print('Python',platform.python_version(),flush=True)
for stem in ['phase','polynomial','cube','seed','slab','detect','outside']:
    print('\n'+stem+'.py',flush=True)
    subprocess.run([sys.executable,'-E',str(here/(stem+'.py'))],check=True,cwd=here)
print('\nSeven exploratory checks passed. No formal or continuum verification is implied.')

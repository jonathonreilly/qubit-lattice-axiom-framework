"""Run a guide script in this folder under python3 -I with user site-packages."""
import os, runpy, site, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(site.getusersitepackages())
target = os.path.join(HERE, sys.argv[1])
sys.argv = [target] + sys.argv[2:]
runpy.run_path(target, run_name="__main__")

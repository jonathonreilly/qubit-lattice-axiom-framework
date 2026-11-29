"""Run a script from ym4d-weak-charged under python3 -I.

-I drops the script directory from sys.path, so add the code directory
explicitly, then execute the target as __main__ in this same process.
Usage: python3 -I -B run_mod.py <target.py> [args...]
"""
import os
import runpy
import site
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.normpath(os.path.join(HERE, "..", "ym4d-weak-charged"))
target = os.path.join(CODE, sys.argv[1])
sys.path.insert(0, CODE)
# -I also drops user site-packages, where NumPy and SciPy are installed here.
sys.path.append(site.getusersitepackages())
sys.argv = [target] + sys.argv[2:]
runpy.run_path(target, run_name="__main__")

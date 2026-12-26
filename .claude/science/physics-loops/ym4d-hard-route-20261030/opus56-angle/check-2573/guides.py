"""CHECKED only. Replay NOTE's two guides serially and also test the sharp factor."""
import os
from pathlib import Path
import resource
import sys

for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS","BLIS_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
import mpmath as mp
from threadpoolctl import threadpool_info, threadpool_limits

root = Path(__file__).resolve().parent.parent
lane = root / ".claude/science/physics-loops/ym4d-hard-route-20261030"
src = lane / "opus56-angle"
def rss():
    size = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        size *= 1024
    assert size < 1_900_000_000
    return size

def instrument(source, before, after):
    assert source.count(before) == 1
    return source.replace(before, after)

with threadpool_limits(limits=1):
    pools = [(p["internal_api"],p["num_threads"]) for p in threadpool_info()]
    print("CHECKED, guide only.", np.__version__, mp.__version__, pools, flush=True)
    assert all(n == 1 for _,n in pools)
    print("test_angle.py. Extra columns check sharp factor and FD discrepancy.")
    name = "test_angle.py"
    source = (src/name).read_text()
    source = instrument(source, "fd={fd(L,s,L,q):9.4f}", "fd={(fval:=fd(L,s,L,q)):9.4f}")
    source = instrument(source, '*(1+1e-6)}")',
                        '*(1+1e-6)} sharp={abs(dth)*np.sqrt(2)<=b*(1+1e-9)} '
                        'fd_error={abs(dth-fval):.3g}")\n            rss()')
    exec(compile(source, name, "exec"),{"rss": rss})
    print("test_exact.py. Rechecks the same random draws at higher precision.",flush=True)
    name = "test_exact.py"
    source = (src/name).read_text()
    globs = {}
    exec(compile(source,name,"exec"),globs)
    print("Maximum below the sharp constant:", globs["best"] < 1/mp.sqrt(2))
    print("Peak RSS bytes",rss())

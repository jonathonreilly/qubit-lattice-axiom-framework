"""Save the 32 batch means used by every jackknife, one small matrix per chain."""
from pathlib import Path
import sys
import numpy as np

data, target = map(Path, sys.argv[1:])
matrices = {}
for path in sorted(data.glob('b*_*.csv.gz')):
    arr = np.loadtxt(path, delimiter=',', skiprows=1)
    if len(arr) not in (32, 128, 256, 512, 1024) or arr.shape[1] != 24 or not np.isfinite(arr).all():
        raise ValueError(path.name)
    matrices[path.name.removesuffix('.csv.gz')] = arr.reshape(32,-1,24).mean(axis=1)
if not matrices:
    raise ValueError('no complete chains')
np.savez_compressed(target, **matrices)

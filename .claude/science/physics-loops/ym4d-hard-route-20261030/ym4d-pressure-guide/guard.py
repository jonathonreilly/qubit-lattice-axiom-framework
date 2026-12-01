"""Run the short analysis in this process with a memory and wall-clock guard."""
import ctypes
from ctypes.util import find_library
from pathlib import Path
import resource
import runpy
import signal
import sys
import time

lib = ctypes.CDLL(find_library('c'), use_errno=True)
start = time.monotonic()


def measure():
    value = ctypes.c_int(-1)
    size = ctypes.c_size_t(ctypes.sizeof(value))
    status = lib.sysctlbyname(b'kern.memorystatus_level', ctypes.byref(value),
                             ctypes.byref(size), None, 0)
    if status or not 0 <= value.value <= 100:
        raise RuntimeError('memory sensor')
    return value.value


def guard(signum, frame):
    if measure() < 40 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 2e9:
        raise RuntimeError('free memory or RSS limit')
    if time.monotonic()-start > 1080:
        raise RuntimeError('time limit')


if measure() < 50:
    raise RuntimeError('below 50 percent free at start')
signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, 1, 1)
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).parent))
runpy.run_path(sys.argv[0], run_name='__main__')
guard(None, None)

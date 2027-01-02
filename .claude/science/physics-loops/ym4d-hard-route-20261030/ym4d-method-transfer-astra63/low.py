from pathlib import Path
import runpy, os, sys, ctypes, resource
if os.getpriority(os.PRIO_PROCESS,0) < 10: os.nice(10)
assert os.getpriority(os.PRIO_PROCESS,0) >= 10
assert ctypes.CDLL(None).pthread_set_qos_class_self_np(9,0)==0
import signal
def check_rss(*_):
 if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>1500000000: raise MemoryError("RSS")
signal.signal(signal.SIGALRM, check_rss)
signal.setitimer(signal.ITIMER_REAL,1,1)
sys.argv=sys.argv[1:]
try:
 runpy.run_path(sys.argv[0], run_name="__main__")
 check_rss()
finally:
 signal.setitimer(signal.ITIMER_REAL,0)

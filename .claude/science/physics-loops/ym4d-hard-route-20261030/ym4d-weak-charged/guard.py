"""Run one command after acquiring the FINISH numeric lock externally."""
import ctypes
import os
import resource
import signal
import subprocess
import sys
import time

LIMIT = 1_900_000_000


def main():
    env = os.environ.copy()
    for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS"):
        env[name] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if os.getloadavg()[0] > 8:
        raise SystemExit("Stopped before start: one-minute load above 8.")
    if sys.platform != "darwin":
        raise SystemExit("This memory watchdog requires macOS.")
    proc = ctypes.CDLL("/usr/lib/libproc.dylib", use_errno=True)
    buffer = (ctypes.c_uint64 * 16)()
    inherited = os.getpriority(os.PRIO_PROCESS, 0)
    increment = max(0, 10-inherited)
    child = subprocess.Popen(["nice", "-n", str(increment), *sys.argv[1:]], env=env,
                             start_new_session=True)
    peak = 0
    effective = inherited
    reason = ""
    try:
        while child.poll() is None:
            size = proc.proc_pidinfo(child.pid, 4, 0, ctypes.byref(buffer), 96)
            if size == 96:
                peak = max(peak, buffer[1])
                try:
                    effective = os.getpriority(os.PRIO_PROCESS, child.pid)
                except ProcessLookupError:
                    break
                if effective < 10 and peak > 5_000_000:
                    reason = "Child did not enter the requested low priority."
                    os.killpg(child.pid, signal.SIGKILL)
                    break
            elif child.poll() is None and ctypes.get_errno() != 3:
                reason = "Could not read child RSS."
                os.killpg(child.pid, signal.SIGKILL)
                break
            if peak >= LIMIT or os.getloadavg()[0] > 8:
                reason = "Stopped at RSS or load limit."
                os.killpg(child.pid, signal.SIGKILL)
                break
            time.sleep(0.1)
    finally:
        if child.poll() is None:
            os.killpg(child.pid, signal.SIGKILL)
        child.wait()
    peak = max(peak, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
    print(f"Guard: effective nice {effective}; peak RSS {peak} bytes; child exit {child.returncode}.", flush=True)
    if reason or peak >= 2_000_000_000:
        raise SystemExit(reason or "Child exceeded 2 GB.")
    raise SystemExit(child.returncode)


if __name__ == "__main__":
    main()

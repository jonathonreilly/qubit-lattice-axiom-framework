"""Integer replay of the row 1913 witness for FINISH row 1922. Python 3.10+."""

import argparse
import ctypes
import hashlib
import itertools
import math
import os
import resource
import signal
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
OFFSETS = tuple(itertools.product((-1, 0, 1), repeat=4))
ORIGIN = (0, 0, 0, 0)
AXES = range(4)
COORDS = 240
D = 81 * 24
ZERO = (0, 0, 0)
SOURCE_HASH = "e6f909a9e04c1a0fae215234c9dcd9bbc67fbe7722685f5290b2ca6f550b1231"


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(n, a):
    return (n * a[0], n * a[1], n * a[2])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y * w - z * v, z * u - x * w, x * v - y * u)


def inverse(word):
    return tuple(-i for i in reversed(word))


def move(site, axis, by):
    p = list(site)
    p[axis] += by
    return tuple(p)


def root_phase(initial, cell):
    return (initial + cell[2] + cell[3]) % 3


def localize(site, initial):
    cell = tuple((v + 1) // 3 for v in site)
    offset = tuple(v - 3 * q for v, q in zip(site, cell))
    return root_phase(initial, cell), offset


def rotation(phase, axis):
    return 1 + 3 * COORDS + 4 * phase + axis


def read_witness():
    rows = [tuple(map(int, line.split())) for line in (HERE / "witness.txt").read_text().splitlines()
            if line.strip() and not line.startswith("#")]
    assert len(rows) == COORDS and all(len(row) == 9 for row in rows)
    x, u0, u1 = (tuple(row[start:start+3] for row in rows) for start in (0, 3, 6))
    raw = b"".join(struct.pack("bbb", *v) for part in (x, u0, u1) for v in part)
    assert hashlib.sha256(raw).hexdigest() == SOURCE_HASH
    u2 = tuple(scale(-1, add(a, b)) for a, b in zip(u0, u1))
    return x * 3, u0 + u1 + u2


class Stencil:
    """Signed words in X (letters 1..720) and the 12 collective rotations."""

    def __init__(self, left):
        self.left = left
        self.internal = {}
        self.relative = {}
        self.edges = {}
        self.blocks = {}
        self.plaquettes = []
        self._make_local_words()
        for phase in range(3):
            for site in OFFSETS:
                for axis in AXES:
                    self.edges[phase, site, axis] = self._positive_edge(phase, site, axis)
        for phase in range(3):
            for axis in AXES:
                self.blocks[rotation(phase, axis)] = self._block(phase, axis)
            for site in OFFSETS:
                for mu, nu in itertools.combinations(AXES, 2):
                    path = ((mu, 1), (nu, 1), (mu, -1), (nu, -1))
                    self.plaquettes.append(self.walk(phase, site, path))

    def _make_local_words(self):
        free = []
        for site in OFFSETS:
            for axis in AXES:
                if site[axis] == 1:
                    continue
                above = [i for i in AXES if i > axis and site[i]]
                if above:
                    free.append((len(above), site, axis, above[-1]))
                else:
                    self.internal[site, axis] = ()
        for index, (_, site, axis, last) in enumerate(sorted(free)):
            parent = move(site, last, -site[last])
            prefix = self.internal[parent, axis]
            new = (index + 1,)
            self.internal[site, axis] = (new + prefix) if self.left else (prefix + new)
        assert len(free) == 136
        index = len(free)
        for axis in AXES:
            self.relative[axis, ORIGIN] = ()
            offsets = sorted((sum(v != 0 for v in site), site) for site in OFFSETS
                             if site[axis] == 0 and site != ORIGIN)
            for _, site in offsets:
                last = max(i for i in AXES if site[i])
                parent = move(site, last, -site[last])
                index += 1
                self.relative[axis, site] = self.relative[axis, parent] + (index,)
        assert index == COORDS

    def _transport(self, phase, axis, sign, transverse):
        # Walk from the cell root to this side of the crossing.
        site = ORIGIN
        steps = [(axis, sign)] + [(i, v) for i, v in enumerate(transverse) if v]
        result = ()
        for direction, step in steps:
            end = move(site, direction, step)
            start = site if step == 1 else end
            word = tuple(i + phase * COORDS for i in self.internal[start, direction])
            result += word if step == 1 else inverse(word)
            site = end
        return result

    def _positive_edge(self, phase, site, axis):
        if site[axis] < 1:
            return tuple(i + phase * COORDS for i in self.internal[site, axis])
        transverse = move(site, axis, -1)
        far = (phase + (axis >= 2)) % 3
        near_path = self._transport(phase, axis, 1, transverse)
        far_path = self._transport(far, axis, -1, transverse)
        relative = tuple(i + phase * COORDS for i in self.relative[axis, transverse])
        return inverse(near_path) + (rotation(phase, axis),) + relative + far_path

    def walk(self, phase, site, steps):
        result = ()
        for axis, sign in steps:
            end = move(site, axis, sign)
            start = site if sign == 1 else end
            block, offset = localize(start, phase)
            edge = self.edges[block, offset, axis]
            result += edge if sign == 1 else inverse(edge)
            site = end
        return result

    def _block(self, phase, axis):
        # P = A w B. Collect exact multiplicities of literally equal pairs.
        weights = Counter()
        pivot = rotation(phase, axis)
        for offset in OFFSETS:
            steps = tuple((i, v) for i, v in enumerate(offset) if v)
            for path in itertools.permutations(steps):
                back = tuple((i, -v) for i, v in reversed(path))
                word = self.walk(phase, ORIGIN, path + ((axis, 1),) * 3 + back)
                k = word.index(pivot)
                a, b = word[:k], word[k+1:]
                assert all(abs(i) <= 3 * COORDS for i in a + b)
                weights[a, b] += 24 // math.factorial(len(steps))
        assert sum(weights.values()) == D
        return weights


def product(j, k):
    a, b = j
    c, d = k
    return add(a, c), add(add(b, d), cross(a, c))


def scaled_letters(stencil, values):
    """Scaled log jets of every coordinate and each solved collective rotation."""
    letters = {i: (v, ZERO) for i, v in enumerate(values, 1)}

    @cache
    def inner(word):
        if not word:
            return ZERO, ZERO
        v = letters[abs(word[-1])][0]
        if word[-1] < 0:
            v = scale(-1, v)
        return product(inner(word[:-1]), (v, ZERO))

    spins = {}
    for pivot, pairs in stencil.blocks.items():
        a_sum, b_sum, q_sum = ZERO, ZERO, ZERO
        for (a, b), weight in pairs.items():
            ja, jb = inner(a), inner(b)
            a_sum = add(a_sum, scale(weight, ja[0]))
            b_sum = add(b_sum, scale(weight, jb[0]))
            q_sum = add(q_sum, scale(weight, product(ja, jb)[1]))
        v = scale(-1, add(a_sum, b_sum))
        q = scale(-1, add(scale(D, q_sum), add(cross(a_sum, v), cross(v, b_sum))))
        spins[pivot] = (v, q)
    inner.cache_clear()
    jets = {i: (scale(D, j[0]), ZERO) for i, j in letters.items()}
    jets.update(spins)
    jets.update({-i: (scale(-1, a), scale(-1, b)) for i, (a, b) in list(jets.items())})
    return jets


def read_word(word, jets):
    jet = (ZERO, ZERO)
    for i in word:
        jet = product(jet, jets[i])
    return jet


def evaluate(stencil, values):
    """Peak and energy have denominator D², cubic D³. Each phase occurs once."""
    jets = scaled_letters(stencil, values)
    peak = energy = cubic = 0
    for word in stencil.plaquettes:
        a, b = read_word(word, jets)
        n = dot(a, a)
        peak = max(peak, n)
        energy += n
        cubic += dot(a, b)
    return peak, energy, cubic


def check_memory():
    usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    byte_count = usage if sys.platform == "darwin" else usage * 1024
    if byte_count >= 1_800_000_000:
        signal.setitimer(signal.ITIMER_REAL, 0)
        raise MemoryError("Certificate replay reached the memory guard")
    return byte_count


def check_order(left, x, u):
    stencil = Stencil(left)
    check_memory()
    combined = [tuple(add(a, scale(sign, b)) for a, b in zip(x, u)) for sign in (1, -1)]
    peak, _, cubic_x = evaluate(stencil, x)
    _, energy, _ = evaluate(stencil, u)
    cube_plus, cube_minus = (evaluate(stencil, v)[2] for v in combined)
    # -S3(x+u)-S3(x-u)+2S3(x)=-D²S3(x)[u,u] for integer input x=114 X.
    loss = 2 * cubic_x - cube_plus - cube_minus
    # For the period-one base, equal rotations cancel on opposite crossing
    # bonds of every fine square. Its raw linear chords are integers.
    assert peak % (D * D) == 0
    norm = Fraction(peak, (114 * D) ** 2)
    if peak <= 0 or energy <= 0:
        raise ValueError("The proposed base or test direction is zero in the curl metric")
    quotient = Fraction(loss, 114 * D * energy)
    print("left" if left else "right", "internal increments")
    print("max squared chord =", norm)
    print("scaled peak, energy, cubic(x), cubic(x+u), cubic(x-u) =",
          peak, energy, cubic_x, cube_plus, cube_minus)
    print("relative cubic deficit =", quotient)
    print("integer excess over 43 =", loss - 43 * 114 * D * energy)
    if 4 * peak <= (225 * D) ** 2:
        print("point 76X/75: peak squared =", Fraction(4*peak, (225*D)**2),
              "deficit =", Fraction(2*loss, 225*D*energy))
    boundary_den = math.isqrt(peak - 1) + 1
    print("near-boundary rational point: denominator =", boundary_den,
          "deficit =", Fraction(loss, energy * boundary_den))
    print("original witness passes 43 =", norm <= 1 and quotient > 43)
    print("normalized ray passes 43 =", loss > 0 and loss**2 > 43**2 * peak * energy**2)
    print("peak RSS (bytes) =", check_memory(), flush=True)
    return peak, energy, cubic_x, cube_plus, cube_minus


def lower_priority():
    if os.getpriority(os.PRIO_PROCESS, 0) < 10:
        os.setpriority(os.PRIO_PROCESS, 0, 10)
    if os.getpriority(os.PRIO_PROCESS, 0) < 10:
        raise RuntimeError("Could not set the numeric job's priority")
    print("nice =", os.getpriority(os.PRIO_PROCESS, 0), flush=True)
    if sys.platform == "darwin":
        # Darwin rejects RLIMIT_DATA on this runner. Poll our measured RSS
        # in the main Python thread, including while constructing proof hints.
        signal.signal(signal.SIGALRM, lambda _signum, _frame: check_memory())
        signal.setitimer(signal.ITIMER_REAL, 0.1, 0.1)
    else:
        cap = 1_800_000_000
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        bounds = [cap] + [n for n in (soft, hard) if n != resource.RLIM_INFINITY]
        resource.setrlimit(resource.RLIMIT_AS, (min(bounds), hard))


def process_rss(pid):
    if sys.platform == "darwin":
        # proc_taskinfo starts with two uint64 fields, virtual and resident size.
        proc = ctypes.CDLL("/usr/lib/libproc.dylib", use_errno=True)
        buf = ctypes.create_string_buffer(96)
        if proc.proc_pidinfo(pid, 4, 0, buf, len(buf)) != len(buf):
            code = ctypes.get_errno()
            raise OSError(code, os.strerror(code))
        return struct.unpack_from("=Q", buf, 8)[0]
    fields = Path(f"/proc/{pid}/statm").read_text().split()
    return int(fields[1]) * os.sysconf("SC_PAGE_SIZE")


def run_lean(executable, source):
    # The process inherits the nice value and, on Linux, the address-space limit.
    # Lean also enforces its own 1,400 MB limit and uses one worker.
    log_path = source.with_suffix(".log")
    command = [os.path.abspath(executable), "-j1", "-M1400", "-s65536", str(source)]
    parent_peak = check_memory()
    peak = 0
    with log_path.open("w") as log:
        with subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT) as proc:
            try:
                while proc.poll() is None:
                    try:
                        rss = process_rss(proc.pid)
                    except OSError:
                        if proc.poll() is not None:
                            break
                        raise
                    peak = max(peak, rss)
                    if parent_peak + rss >= 1_800_000_000:
                        raise MemoryError("Lean and its driver reached the RSS guard")
                    time.sleep(0.08)
            except BaseException:
                proc.kill()
                proc.wait()
                raise
    report = log_path.read_text()
    print(report, flush=True)
    print("Lean sampled peak RSS (bytes) =", peak, flush=True)
    if proc.returncode:
        raise subprocess.CalledProcessError(proc.returncode, command)
    if any(v in report for v in ("sorryAx", "ofReduceBool", "sorry'")):
        raise RuntimeError("The kernel report contains an unaccepted proof dependency")


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--lab-root", type=Path, default=Path.cwd(),
                      help="checkout root containing scripts/lab_ops.py")
    args.add_argument("--emit-dir", type=Path,
                      help="scratch directory for both Lean files (default: a new task scratch folder)")
    args.add_argument("--lean", type=Path,
                      help="check the two emitted files with this installed Lean executable")
    opt = args.parse_args()
    compiler = shutil.which(os.fspath(opt.lean)) if opt.lean is not None else None
    if opt.lean is not None and compiler is None:
        args.error(f"Lean executable is unavailable: {opt.lean}")
    if not __debug__:
        args.error("run with Python assertions enabled")
    lower_priority()
    lock = [sys.executable, "-B", "scripts/lab_ops.py", "numeric-lock"]
    holder = f"row1922-cubic-{os.getpid()}"
    cmd = lock + ["acquire", "--holder", holder, "--purpose", "exact Wilson cubic replay",
                  "--ttl-hours", "3" if opt.lean else "0.5"]
    attempt = subprocess.run(cmd, cwd=opt.lab_root)
    if attempt.returncode:
        return attempt.returncode
    try:
        started = time.monotonic()
        from kernel_input import make_certificate
        emit_dir = opt.emit_dir or Path(tempfile.mkdtemp(prefix="ym4d-cubic1922-", dir="/tmp"))
        emit_dir.mkdir(parents=True, exist_ok=True)
        print("certificate directory =", emit_dir, flush=True)
        x, u = read_witness()
        targets = []
        linear_totals = []
        for left in (False, True):
            result = check_order(left, x, u)
            linear_totals.append(result[:2])
            target = make_certificate(left, x, u, result, emit_dir)
            print("source SHA-256 =", hashlib.sha256(target.read_bytes()).hexdigest())
            targets.append(target)
        assert linear_totals[0] == linear_totals[1], "the two chart orders have the same linear map"
        if compiler:
            version = subprocess.run([compiler, "--version"], capture_output=True, text=True, check=True)
            print("kernel toolchain =", version.stdout.strip(), flush=True)
            failures = []
            for target in targets:
                try:
                    run_lean(Path(compiler), target)
                except subprocess.CalledProcessError as exc:
                    failures.append((target.name, exc.returncode))
            if failures:
                raise RuntimeError(f"Lean rejected generated input: {failures}")
        print("wall seconds =", round(time.monotonic() - started, 2),
              "driver peak RSS (bytes) =", check_memory(), flush=True)
    finally:
        sys.stdout.flush()
        subprocess.run(lock + ["release", "--holder", holder], cwd=opt.lab_root, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

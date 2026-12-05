"""Check folded midpoint nodes with row 1880's outward interval rules."""
import argparse
from collections import deque
import ctypes as ct
from fractions import Fraction
import os
from pathlib import Path
import resource
from time import monotonic, time

# Capture the launch parent before loading the numerical libraries.
GUARD_PID = os.getppid()

import numpy as np
from scipy.sparse import csr_matrix
import certify as cert
from guard import LIMIT
from stencil import DEN

I32 = ct.POINTER(ct.c_int32)
I64 = ct.POINTER(ct.c_int64)
U64 = ct.POINTER(ct.c_uint64)
CHUNK_SIZE = 128
ENDPOINT_SCALE = 10**8
STOP_TIME = float(os.environ.get("ROW1883_STOP_EPOCH", "inf"))


def check_worker_limits():
    # A restricted host can deny the outer guard's process-group signal.
    if GUARD_PID <= 1 or os.getppid() != GUARD_PID:
        raise SystemExit("Guard exited; stopping worker.")
    if os.getloadavg()[0] > 8 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= LIMIT:
        raise SystemExit("Stopped at RSS or load limit.")
    if time() >= STOP_TIME:
        raise SystemExit("Stopped at the task deadline.")


class AlignedSymbols(cert.Laurent):
    """Use the same CSR slots for the real and imaginary parts of each symbol."""

    def __init__(self):
        super().__init__()
        self.pattern = {}
        for slot, coeff in zip(cert.SLOTS, self.val):
            chosen = np.unique(self.index[coeff != 0])
            col = self.col[chosen].astype(np.int32)
            row_counts = np.bincount(self.row[chosen], minlength=self.n)
            starts = np.concatenate(([0], row_counts.cumsum())).astype(np.int32)
            self.pattern[slot] = chosen, col, starts

    def symbols(self, point, phases):
        phase = phases[(self.shift @ point) % len(phases)]
        real, imag = phase.T
        ans = {}
        for slot, coeff, divisor in zip(cert.SLOTS, self.val, cert.DIV):
            components = (-imag, real) if slot in ("D", "S1") else (real, imag)
            chosen, col, starts = self.pattern[slot]
            parts = []
            for component in components:
                values = np.zeros(len(self.flat), dtype=np.int64)
                np.add.at(values, self.index, coeff*component)
                values = values[chosen]//(DEN*divisor)
                parts.append(csr_matrix((values, col, starts), shape=(self.n, self.n)))
            ans[slot] = tuple(parts)
        return ans


def ptr(arr, kind):
    return arr.ctypes.data_as(kind)


def configure(path):
    lib = ct.CDLL(str(Path(path).resolve()))
    lib.exact_dot.argtypes = [ct.c_int, ct.c_int, I64, I64, ct.c_int, U64]
    lib.exact_product.argtypes = [ct.c_int, ct.c_int, I32, I32] + [I64]*6
    fallback = cert.int_dot
    recent_products = deque(maxlen=2)
    recent_norms = deque(maxlen=2)
    original_frob = cert.frob

    def norm(value):
        for previous, result in recent_norms:
            if previous is value:
                return result
        result = original_frob(value)
        recent_norms.append((value, result))
        return result

    def dot(x, y):
        # The existing checker requests either entrywise or transposed products.
        xx = np.ascontiguousarray(x)
        trans = y.flags.f_contiguous and not y.flags.c_contiguous
        yy = np.ascontiguousarray(y.T if trans else y)
        out = (ct.c_uint64*2)()
        err = lib.exact_dot(*xx.shape, ptr(xx, I64), ptr(yy, I64), int(trans), out)
        if err:
            return fallback(x, y)
        value = (int(out[1]) << 64) | int(out[0])
        return value - (1 << 128) if value >= 1 << 127 else value

    def multiply(m, b):
        # Two consecutive trace terms use D times the same inverse witness.
        for old_matrix, old_witness, product in recent_products:
            if old_matrix is m and old_witness is b:
                return product
        re, im = m
        if (re.indptr.dtype != np.int32 or re.indices.dtype != np.int32 or
                re.data.dtype != np.int64 or im.data.dtype != np.int64 or
                not np.array_equal(re.indptr, im.indptr) or
                not np.array_equal(re.indices, im.indices)):
            raise ValueError("unaligned integer CSR data")
        br, bi = (np.ascontiguousarray(v) for v in b)
        yr, yi = np.empty_like(br), np.empty_like(bi)
        err = lib.exact_product(len(br), re.nnz, ptr(re.indptr, I32),
                                ptr(re.indices, I32), ptr(re.data, I64),
                                ptr(im.data, I64), ptr(br, I64), ptr(bi, I64),
                                ptr(yr, I64), ptr(yi, I64))
        if err:
            raise ArithmeticError(f"integer sparse product failed its range check ({err})")
        product = (yr, yi)
        recent_products.append((m, b, product))
        return product

    cert.limbs = lambda x: x
    cert.int_dot = dot
    cert.frob = norm
    cert.rounded_product = multiply


def read_checkpoint(path, n, verify_only):
    """Keep complete records. The guard can interrupt the last append."""
    header = f"# row1883 midpoint N={n} signed endpoint units 1e-8\n"
    if not path.exists():
        with path.open("x", encoding="ascii") as handle:
            handle.write(header)
            handle.flush()
            os.fsync(handle.fileno())
    chunks = {}
    count = (n//2)**4
    first = 0
    with path.open("rb" if verify_only else "r+b") as handle:
        if handle.readline() != header.encode("ascii"):
            raise ValueError("checkpoint belongs to a different rule")
        while True:
            offset = handle.tell()
            line = handle.readline()
            if not line:
                break
            if not line.endswith(b"\n"):
                if not verify_only:
                    handle.truncate(offset)
                    os.fsync(handle.fileno())
                break
            start, last, cl, cu, nl, nu = map(int, line.split())
            if (start != first or start >= count or last != min(start+CHUNK_SIZE, count)
                    or cl > cu or nl > nu):
                raise ValueError("invalid checkpoint range or interval")
            chunks[start] = (cl, cu, nl, nu)
            first = last
    return first, chunks


def evaluate(st, roots, m, first, last):
    total = [0]*4
    for i in range(first, last):
        check_worker_limits()
        node = 2*np.array(np.unravel_index(i, (m,)*4))+1
        ch, ce, ne, en = cert.prove_node(st, node, roots)
        for j, q in enumerate((ch-ce, ch+ce, ne-en, ne+en)):
            total[j] += cert.outward(q, ENDPOINT_SCALE, j%2 == 0)
    return tuple(total)


def main():
    if not __debug__:
        raise RuntimeError("interval checks require assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lib")
    parser.add_argument("size", type=int)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--verify-chunk", type=int, action="append", metavar="FIRST",
                        help="recalculate the recorded chunk beginning at FIRST")
    parser.add_argument("--max-chunks", type=int, metavar="COUNT",
                        help="save at most COUNT new chunks during this guarded run")
    args = parser.parse_args()
    n = args.size
    m = n//2
    if n%2 or not 2 <= n <= 4096:
        parser.error("invalid even grid size")
    if args.max_chunks is not None and (args.max_chunks < 1 or args.verify_chunk):
        parser.error("chunk limit must be positive and used on a grid run")
    check_worker_limits()
    if args.verify_chunk and not args.checkpoint.is_file():
        parser.error("chunk verification needs a recorded checkpoint")
    first, chunks = read_checkpoint(args.checkpoint, n, bool(args.verify_chunk))
    if args.verify_chunk and any(start not in chunks for start in args.verify_chunk):
        parser.error("requested chunk is absent from the checkpoint")
    configure(args.lib)
    st = AlignedSymbols()
    roots = cert.phase_table(2*n)
    begin = monotonic()
    count = m**4
    if args.verify_chunk:
        for start in args.verify_chunk:
            last = min(start+CHUNK_SIZE, count)
            check = evaluate(st, roots, m, start, last)
            if check != chunks[start]:
                raise ArithmeticError(f"replayed endpoints differ on [{start}, {last})")
            print("verified", start, last, *check, flush=True)
        return
    total = list(map(sum, zip(*chunks.values()))) if chunks else [0]*4
    print("grid",n,"resume_at",first,"of",count,flush=True)
    stop = count if args.max_chunks is None else min(count, first+args.max_chunks*CHUNK_SIZE)
    with args.checkpoint.open("a", encoding="ascii") as handle:
        while first < stop:
            last = min(first+CHUNK_SIZE, count)
            chunk = evaluate(st, roots, m, first, last)
            handle.write(" ".join(map(str,(first,last,*chunk)))+"\n")
            handle.flush()
            os.fsync(handle.fileno())
            total = [a+b for a,b in zip(total,chunk)]
            first = last
    if first < count:
        print("saved through", first, "of", count, flush=True)
        return
    divisor = ENDPOINT_SCALE*count
    print("grid",n,"nodes",count,"sums",*total,"divisor",divisor,flush=True)
    print("intervals",*(Fraction(v,divisor) for v in total),
          "seconds",round(monotonic()-begin,2),flush=True)


if __name__ == "__main__":
    main()

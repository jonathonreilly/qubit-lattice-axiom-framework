"""Dyadic matrix enclosures and verified solves for the projected trace."""
import ctypes as ct
from functools import cached_property
from math import isqrt
from pathlib import Path

import numpy as np

from row1906_charged_rows import limits

BITS = 138
P = 1 << BITS
Q = 1 << 30


def up(num, den):
    return -(-num//den)


def norm(r, i):
    s = int((r*r+i*i).sum())
    a = isqrt(s)
    return a+(a*a != s)


_native = None
_primes = []


def crt_prime(index):
    while len(_primes) <= index:
        p = _primes[-1]-2 if _primes else 2**26-1
        while any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
            p -= 2
        _primes.append(p)
    return _primes[index]


def exact_dot(a, bt):
    """Nonnegative residues below 2^26. Accumulate each dot in int64."""
    m, k = a.shape
    n = bt.shape[0]
    if _native is None:
        return a.astype(np.int64)@bt.T.astype(np.int64)
    a = np.ascontiguousarray(a, dtype=np.int32)
    bt = np.ascontiguousarray(bt, dtype=np.int32)
    out = np.empty((m, n), dtype=np.int64)
    p32, p64 = ct.POINTER(ct.c_int32), ct.POINTER(ct.c_int64)
    status = _native(m, k, n, a.ctypes.data_as(p32), bt.ctypes.data_as(p32),
                     out.ctypes.data_as(p64))
    if status:
        raise ArithmeticError('integer dot dimensions out of range')
    return out


def large_product(a, b):
    """Signed complex integer product, reconstructed uniquely by CRT."""
    m, k = a.shape
    n = b.shape[1]
    if max(m, k, n) > 248:
        raise ValueError('CRT product exceeds its dot bound')
    armax, aimax = int(abs(a.r).max()), int(abs(a.i).max())
    brmax, bimax = int(abs(b.r).max()), int(abs(b.i).max())
    bound = 2*k*max(armax, aimax)*max(brmax, bimax)
    r = np.zeros((m, n), dtype=object)
    i = np.zeros((m, n), dtype=object)
    modulus = 1
    j = 0
    while modulus <= 2*bound:
        limits()
        p = crt_prime(j)
        ar = np.asarray(a.r % p, dtype=np.int32)
        br = np.ascontiguousarray((b.r % p).T, dtype=np.int32)
        ac = exact_dot(ar, br)
        if aimax and bimax:
            ai = np.asarray(a.i % p, dtype=np.int32)
            bi = np.ascontiguousarray((b.i % p).T, dtype=np.int32)
            bd = exact_dot(ai, bi)
            cross = exact_dot((ar+ai) % p, (br+bi) % p)
            rr, ii = ac-bd, cross-ac-bd
        elif aimax:
            rr, ii = ac, exact_dot(np.asarray(a.i % p, dtype=np.int32), br)
        elif bimax:
            rr, ii = ac, exact_dot(ar, np.ascontiguousarray((b.i % p).T, dtype=np.int32))
        else:
            rr, ii = ac, None
        inv = pow(modulus, -1, p)
        def lift(values, residues):
            old = np.asarray(values % p, dtype=np.int64)
            digit = (((residues % p)-old)*inv) % p
            values += modulus*digit.astype(object)
        lift(r, rr)
        if ii is not None:
            lift(i, ii)
        modulus *= p
        j += 1
    for z in (r, i):
        negative = z > modulus//2
        z[negative] -= modulus
    return r, i


class Ball:
    """Centre (r+i*s)/P and one Frobenius radius err/P."""
    def __init__(self, r, i, err=0):
        self.r, self.i = np.asarray(r, dtype=object), np.asarray(i, dtype=object)
        self.err = int(err)
        self.size = norm(self.r, self.i)
        self.shape = self.r.shape

    @classmethod
    def zero(cls, rows, cols):
        z = np.zeros((rows, cols), dtype=object)
        return cls(z, z)

    @classmethod
    def eye(cls, n):
        return cls(P*np.eye(n, dtype=object), np.zeros((n, n), dtype=object))

    def __add__(self, other):
        return Ball(self.r+other.r, self.i+other.i, self.err+other.err)

    def __sub__(self, other):
        return Ball(self.r-other.r, self.i-other.i, self.err+other.err)

    def scale(self, a, b=1):
        if b <= 0:
            raise ValueError('positive denominator required')
        rounding = 0 if b == 1 else 2*(isqrt(self.r.size)+1)
        return Ball(a*self.r//b, a*self.i//b, up(abs(a)*self.err, b)+rounding)

    def adj(self):
        return Ball(self.r.T, -self.i.T, self.err)

    def bottom(self, n=4):
        return Ball(self.r[-n:], self.i[-n:], self.err)

    def trace(self):
        if self.shape[0] != self.shape[1]:
            raise ValueError('trace needs a square matrix')
        return int(self.r.trace()), (isqrt(self.shape[0])+1)*self.err

    def __matmul__(self, other):
        limits()
        if self.shape[0]*self.shape[1]*other.shape[1] >= 800000:
            real, imag = large_product(self, other)
        else:
            real = self.r@other.r-self.i@other.i
            imag = self.r@other.i+self.i@other.r
        r, i = real//P, imag//P
        error = up(self.size*other.err+other.size*self.err+self.err*other.err, P)
        return Ball(r, i, error+2*(isqrt(r.size)+1))


class Sparse(Ball):
    def __init__(self, r, i, err):
        super().__init__(r, i, err)
        x, self.col = np.nonzero((self.r != 0) | (self.i != 0))
        self.rows, self.start = np.unique(x, return_index=True)
        self.real = self.r[x, self.col, None]
        self.imag = self.i[x, self.col, None]

    def __matmul__(self, other):
        limits()
        shape = (self.shape[0], other.shape[1])
        r = np.zeros(shape, dtype=object)
        i = np.zeros(shape, dtype=object)
        # A bounded gather gives the exact sparse product. All grouped sums
        # use unbounded Python integers. Split the wider right-hand sides.
        if self.col.size:
            width = max(1, 60000//self.col.size)
            for left in range(0, shape[1], width):
                z = slice(left, min(left+width, shape[1]))
                u, v = other.r[self.col, z], other.i[self.col, z]
                re = self.real*u-self.imag*v
                im = self.real*v+self.imag*u
                r[self.rows, z] = np.add.reduceat(re, self.start, axis=0)
                i[self.rows, z] = np.add.reduceat(im, self.start, axis=0)
        error = up(self.size*other.err+other.size*self.err+self.err*other.err, P)
        return Ball(r//P, i//P, error+2*(isqrt(r.size)+1))


_radix52 = 1 << 52
_native_sparse = None


def pack138(real, imag):
    parts = []
    for v in (real, imag):
        top = v >> 104
        if np.any(top <= -_radix52) or np.any(top >= _radix52):
            return None
        parts.extend((v & (_radix52-1), (v >> 52) & (_radix52-1), top))
    return np.ascontiguousarray(np.stack(parts, axis=-1), dtype=np.int64)


def unpack138(z):
    v = z.astype(object)
    return (v[:, :, 2] << 104)+(v[:, :, 1] << 52)+v[:, :, 0]


def native_sparse_product(matrix, other):
    if _native_sparse is None or other.shape[1] > 4 or BITS != 138:
        return None
    if not hasattr(matrix, '_packed'):
        matrix._packed = pack138(matrix.real[:, 0], matrix.imag[:, 0])
        if matrix._packed is not None:
            matrix._counts = np.asarray(np.searchsorted(matrix.x, np.arange(matrix.shape[0]+1)), dtype=np.int32)
            matrix._columns = np.ascontiguousarray(matrix.col, dtype=np.int32)
    if matrix._packed is None:
        return None
    rhs = pack138(other.r, other.i)
    if rhs is None:
        return None
    shape = (matrix.shape[0], other.shape[1], 6)
    out = np.empty(shape, dtype=np.int64)
    p32, p64 = ct.POINTER(ct.c_int32), ct.POINTER(ct.c_int64)
    status = _native_sparse(shape[0], shape[1], matrix.col.size, matrix._counts.ctypes.data_as(p32),
                            matrix._columns.ctypes.data_as(p32), matrix._packed.ctypes.data_as(p64),
                            rhs.ctypes.data_as(p64), out.ctypes.data_as(p64))
    if status == 4:
        return None
    if status:
        raise ArithmeticError(f'native sparse product failed ({status})')
    return unpack138(out[:, :, :3]), unpack138(out[:, :, 3:])


class PackedSymbol:
    """One sparse symbol. Only a solve on its flat slot needs dense storage."""
    def __init__(self, n, x, y, real, imag, err):
        self.x, self.col = x, y
        self.rows, self.start = np.unique(x, return_index=True)
        self.real, self.imag = real[:, None], imag[:, None]
        self.size = norm(real, imag)
        self.shape = (n, n)
        self.err = err

    @cached_property
    def r(self):
        value = np.zeros(self.shape, dtype=object)
        value[self.x, self.col] = self.real[:, 0]
        return value

    @cached_property
    def i(self):
        value = np.zeros(self.shape, dtype=object)
        value[self.x, self.col] = self.imag[:, 0]
        return value

    def __matmul__(self, other):
        limits()
        centre = native_sparse_product(self, other)
        if centre is None:
            return Sparse.__matmul__(self, other)
        r, i = centre
        error = up(self.size*other.err+other.size*self.err+self.err*other.err, P)
        return Ball(r, i, error+2*(isqrt(r.size)+1))


class Solver:
    """Bound the inverse by one accepted integer candidate and refine each RHS."""
    def __init__(self, matrix, library):
        limits()
        n = matrix.shape[0]
        self.matrix = matrix
        self.pr = np.empty((n, n), dtype=np.int64)
        self.pi = np.empty_like(self.pr)
        ptr = ct.POINTER(ct.c_int64)
        candidate = library.inverse_candidate
        candidate.argtypes = [ct.c_int, ptr, ptr, ptr, ptr]
        ar = np.ascontiguousarray(matrix.r//(P//Q), dtype=np.int64)
        ai = np.ascontiguousarray(matrix.i//(P//Q), dtype=np.int64)
        # Reject values that could narrow on conversion to int64.
        if not np.array_equal(ar.astype(object), matrix.r//(P//Q)) or not np.array_equal(ai.astype(object), matrix.i//(P//Q)):
            raise ArithmeticError('candidate input exceeds the integer type')
        code = candidate(n, *(v.ctypes.data_as(ptr) for v in (ar, ai, self.pr, self.pi)))
        if code:
            raise ArithmeticError(f'integer inverse candidate failed ({code})')
        # Check the full inverse at scale Q using sparse 128-bit sums. The
        # extra 2*n/Q covers both component floors on the input matrix.
        checker = library.residual_bound
        checker.argtypes = [ct.c_int, ptr, ptr, ptr, ptr, ptr]
        remainder = ct.c_int64()
        code = checker(n, *(v.ctypes.data_as(ptr) for v in (ar, ai, self.pr, self.pi)),
                       ct.byref(remainder))
        if code:
            raise ArithmeticError(f'integer residual bound failed ({code})')
        magnitudes = abs(self.pr)+abs(self.pi)
        pn = int(max(magnitudes.sum(axis=0).max(), magnitudes.sum(axis=1).max()))
        ae = up(matrix.err*Q, P)+2*n
        rho = remainder.value+up(ae*pn, Q)
        if rho >= Q:
            raise ArithmeticError('inverse candidate did not contract')
        self.bound = up(pn, Q-rho)
        # For the limb products, every signed real component sums at most
        # 2*n*maxentry*(base-1) in int64, including both complex terms.
        cap = int(max(abs(self.pr).max(), abs(self.pi).max()))
        self.step = min(24, 61-(2*n*max(1, cap)).bit_length())
        if self.step < 1:
            raise ArithmeticError('no safe signed int64 limb size')

    def apply_candidate(self, r, i):
        def digits(x, off, mask):
            return np.asarray(np.sign(x)*((abs(x)>>off)&mask), dtype=np.int64)
        shape = r.shape
        ur = np.zeros(shape, dtype=object)
        ui = np.zeros(shape, dtype=object)
        mask = (1 << self.step)-1
        bits = max(int(abs(r).max()).bit_length(), int(abs(i).max()).bit_length())
        # Discard trailing digits only in the proposal. Every accepted
        # answer receives a fresh full-precision residual enclosure.
        trim = max(0, bits-39)
        r, i = r >> trim, i >> trim
        for off in reversed(range(0, bits-trim+1, self.step)):
            a, b = digits(r, off, mask), digits(i, off, mask)
            ur = (ur << self.step)+(self.pr@a-self.pi@b).astype(object)
            ui = (ui << self.step)+(self.pi@a+self.pr@b).astype(object)
        return (ur << trim)//Q, (ui << trim)//Q

    def solve(self, rhs):
        y = Ball.zero(*rhs.shape)
        for _ in range(8):
            residual = rhs-self.matrix@y
            # The correction need only approximate the exact centre residual.
            if residual.size < 1000*(isqrt(residual.r.size)+1):
                break
            dr, di = self.apply_candidate(residual.r, residual.i)
            if not np.any(dr) and not np.any(di):
                break
            y = Ball(y.r+dr, y.i+di)
        residual = rhs-self.matrix@y
        return Ball(y.r, y.i, self.bound*(residual.size+residual.err))


class ThinJets:
    """Four-column coefficients with a single analytic inverse bound."""
    def __init__(self, flat, lib):
        self.flat = flat
        self.n = flat.shape[0]
        self.ptr = ct.POINTER(ct.c_int64)
        self.iptr = ct.POINTER(ct.c_int32)
        self.piv = np.empty(self.n, dtype=np.int32)
        self.r = np.ascontiguousarray(flat.r//(P//Q), dtype=np.int64)
        self.i = np.ascontiguousarray(flat.i//(P//Q), dtype=np.int64)
        if not np.array_equal(self.r.astype(object), flat.r//(P//Q)) or not np.array_equal(self.i.astype(object), flat.i//(P//Q)):
            raise ArithmeticError('LU candidate input exceeds the integer type')
        factor = lib.lu_candidate
        factor.argtypes = [ct.c_int, self.ptr, self.ptr, self.iptr]
        self.args = (self.r.ctypes.data_as(self.ptr), self.i.ctypes.data_as(self.ptr),
                     self.piv.ctypes.data_as(self.iptr))
        code = factor(self.n, *self.args)
        if code:
            raise ArithmeticError(f'LU proposal failed ({code})')
        self.apply = lib.thin_solve
        self.apply.argtypes = [ct.c_int, ct.c_int, self.ptr, self.ptr, self.iptr,
                               self.ptr, self.ptr]

    def propose(self, rhs):
        y = Ball.zero(*rhs.shape)
        residual = rhs
        for _ in range(10):
            if residual.size < 1000*(isqrt(rhs.r.size)+1):
                break
            bits = max(int(abs(residual.r).max()).bit_length(),
                       int(abs(residual.i).max()).bit_length())
            shift = max(0, bits-33)
            u = np.ascontiguousarray(residual.r >> shift, dtype=np.int64)
            v = np.ascontiguousarray(residual.i >> shift, dtype=np.int64)
            code = self.apply(self.n, rhs.shape[1], *self.args,
                              u.ctypes.data_as(self.ptr), v.ctypes.data_as(self.ptr))
            if code:
                raise ArithmeticError(f'thin triangular proposal failed ({code})')
            if not np.any(u) and not np.any(v):
                break
            y = Ball(y.r+(u.astype(object) << shift), y.i+(v.astype(object) << shift))
            residual = rhs-self.flat@y
        return y, residual.size+residual.err

    def jets(self, s1, s2, rhs):
        # On the unit circle in the complex external momentum the one-stage
        # inverse is bounded by 7,800,000 (row 1883). Cauchy's estimate gives
        # the same bound for each of its first three Taylor coefficients.
        centres = []
        out = []
        total = 0
        for j, target in enumerate(rhs):
            if j >= 1:
                target = target-s1@centres[j-1]
            if j >= 2:
                target = target-s2@centres[j-2]
            y, radius = self.propose(target)
            centres.append(y)
            total += radius
            out.append(Ball(y.r, y.i, 7800000*total))
        return out


def library(path):
    global _native, _native_sparse
    lib = ct.CDLL(str(Path(path).resolve()))
    _native = lib.dot26
    p32, p64 = ct.POINTER(ct.c_int32), ct.POINTER(ct.c_int64)
    _native.argtypes = [ct.c_int, ct.c_int, ct.c_int, p32, p32, p64]
    _native_sparse = lib.sparse138
    _native_sparse.argtypes = [ct.c_int, ct.c_int, ct.c_int, p32, p32, p64, p64, p64]
    # Check transport, signed reconstruction, and the real/imaginary paths
    # against a separate arbitrary-precision dot product before production.
    idx = np.arange(18*18, dtype=object).reshape(18, 18)
    u = (idx-100)*P+idx**3*7713
    v = (37-idx)*P+idx**5*9109
    a, b = Ball(u, v.T), Ball(v, u.T)
    for first, second in ((a, b), (Ball(u, 0*u), b), (a, Ball(v, 0*v))):
        r, i = large_product(first, second)
        if not np.array_equal(r, first.r@second.r-first.i@second.i) or not np.array_equal(i, first.r@second.i+first.i@second.r):
            raise ArithmeticError('integer CRT self-check failed')
    m = 11
    x, y = np.nonzero((np.arange(m)[:, None]+np.arange(m)[None, :]) % 3 == 0)
    vals = (x*13-y*9).astype(object)*(P//97)+(x*y).astype(object)*73
    packed = PackedSymbol(m, x, y, vals, -vals[::-1], 31)
    rhs = Ball(u[:m, :4], v[:m, :4], 97)
    actual = packed@rhs
    expected = Sparse.__matmul__(packed, rhs)
    if actual.err != expected.err or not np.array_equal(actual.r, expected.r) or not np.array_equal(actual.i, expected.i):
        raise ArithmeticError('native three-limb sparse product self-check failed')
    return lib

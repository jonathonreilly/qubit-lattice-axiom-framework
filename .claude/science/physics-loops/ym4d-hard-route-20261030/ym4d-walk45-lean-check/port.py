"""Line-by-line Python port of Direct.lean / Packed.lean, tested against a naive array model."""
import random
random.seed(7)

def mask(b): return (1 << b) - 1
def rot(word, width, dist): return ((word & mask(width-dist)) << dist) + (word >> (width-dist))
def imod(z, q): return z % q          # Lean Int.emod, q>0
def log2(n): return n.bit_length()-1 if n > 0 else 0   # Nat.log2 0 = 0

def tileLoop(word, bits, n, copies):
    if n == 0: return 0
    k = copies//2
    z = tileLoop(word, bits, n-1, k)
    pair = (z << (bits*k)) + z
    return pair if copies % 2 == 0 else (pair << bits) + word
def tile(word, bits, copies): return tileLoop(word, bits, log2(copies)+1, copies)

def spread(bits, stride, logsize):
    x = bits
    for i in range(logsize):
        g = 1 << (logsize-1-i)
        m = tile(mask(g), 2*g*stride, 1 << i)
        lo = x & m
        x = lo + ((x-lo) << (g*(stride-1)))
    return x

class Box:
    def __init__(s, q, bits, depth): s.q, s.bits, s.depth = q, bits, depth
def field(p): return 64*(p.depth+1)
def bins(p): return 1 << p.bits
def cell(p): return field(p)*bins(p)
def width(p): return cell(p)*p.q

def faceBits(q, planes, r, k):
    rev, jump, l1, s1, l2, s2 = r
    sh = lambda l, d: rot(planes[l][k] & mask(q), q, imod(-d, q))
    return sh(l1, s1) ^ sh(l2, s2)

def transport(p, r, planes, word):
    x = word
    for k in range(p.bits):
        s = field(p)*(1 << k)
        lows = tile(mask(s), 2*s, p.q*(bins(p)//(2*(1 << k))))
        tag = spread(faceBits(p.q, planes, r, k), cell(p), log2(p.q-1)+1)
        active = (tag << cell(p)) - tag
        flips = ((x >> s) ^ x) & lows & active
        x = x ^ flips ^ (flips << s)
    return rot(x, width(p), cell(p)*imod(r[1], p.q))

def allowedWord(p, word):
    digits = p.q*bins(p)*(p.depth+1)
    return (word >> width(p)) == 0 and (word & tile(7 << 61, 64, digits)) == 0

def rowEq(p, isRoot, word, arrive, total):
    slots = p.q*bins(p)
    first = tile(mask(64), field(p), slots)
    earlier = tile(mask(64*p.depth), field(p), slots)
    return allowedWord(p, word) and (word & first) == (1 if isRoot else 0) and \
        (((word >> 64) + arrive) & earlier) == (total & earlier)

def returnBound(p, word, n, maxAt, zeroAt):
    every = tile(1, field(p), bins(p))
    vals = ((word & mask(cell(p))) >> (64*n)) & (every*mask(64))
    guard = every << 63
    return maxAt < (1 << 61) and (vals & mask(64)) == zeroAt and \
        ((guard + every*maxAt - vals) & guard) == guard

# naive model: arr[j][h][n]
def pack(p, arr):
    w = 0
    for j in range(p.q):
        for h in range(bins(p)):
            for n in range(p.depth+1):
                w |= arr[j][h][n] << (64*((j*bins(p)+h)*(p.depth+1)+n))
    return w
def unpack(p, w):
    return [[[(w >> (64*((j*bins(p)+h)*(p.depth+1)+n))) & mask(64) for n in range(p.depth+1)]
             for h in range(bins(p))] for j in range(p.q)]

def naive_transport(p, r, planes, arr):
    rev, jump, l1, s1, l2, s2 = r
    out = [[[0]*(p.depth+1) for _ in range(bins(p))] for _ in range(p.q)]
    for j in range(p.q):
        lab = 0
        for k in range(p.bits):
            b1 = (planes[l1][k] >> ((j+s1) % p.q)) & 1
            b2 = (planes[l2][k] >> ((j+s2) % p.q)) & 1
            lab |= (b1 ^ b2) << k
        for h in range(bins(p)):
            out[(j+jump) % p.q][h ^ lab] = list(arr[j][h])
    return out

# tests
fails = 0
# tile/spread
for _ in range(200):
    bits_ = random.randint(1, 9); word = random.getrandbits(bits_); copies = random.randint(0, 40)
    if tile(word, bits_, copies) != sum(word << (bits_*i) for i in range(copies)): fails += 1
for q in (2, 3, 5, 7, 41, 64, 257):
    L = log2(q-1)+1
    for _ in range(50):
        sel = random.getrandbits(q); stride = random.randint(1, 300)
        if spread(sel, stride, L) != sum(((sel >> j) & 1) << (j*stride) for j in range(q)): fails += 1
print("tile/spread failures:", fails)
# transport
for (q, bits_, depth) in [(5, 2, 4), (7, 3, 2), (3, 1, 5), (11, 3, 3), (4, 2, 2), (41, 2, 1)]:
    p = Box(q, bits_, depth)
    for _ in range(30):
        planes = [[random.getrandbits(q) for _ in range(bits_)] for _ in range(4)]
        r = (0, random.randint(-60, 60), random.randrange(4), random.randint(-50, 50),
             random.randrange(4), random.randint(-50, 50))
        arr = [[[random.getrandbits(61) for _ in range(depth+1)] for _ in range(bins(p))] for _ in range(q)]
        if unpack(p, transport(p, r, planes, pack(p, arr))) != naive_transport(p, r, planes, arr):
            fails += 1
print("after transport tests, failures:", fails)
# returnBound
for (q, bits_, depth) in [(5, 2, 4), (3, 3, 6)]:
    p = Box(q, bits_, depth)
    for _ in range(300):
        arr = [[[random.getrandbits(random.choice([3, 10, 61])) for _ in range(depth+1)] for _ in range(bins(p))] for _ in range(q)]
        n = random.randrange(depth+1)
        col = [arr[0][h][n] for h in range(bins(p))]
        m = random.choice([max(col), max(col)-1, max(col)+random.randint(0, 5), random.getrandbits(61)])
        if m < 0: continue
        z = random.choice([col[0], col[0]+1])
        want = (m < 2**61) and z == col[0] and max(col) <= m
        if returnBound(p, pack(p, arr), n, m, z) != want: fails += 1
print("after returnBound tests, failures:", fails)
# rowEq vs naive digit equations
for (q, bits_, depth) in [(5, 2, 4), (3, 1, 3)]:
    p = Box(q, bits_, depth)
    for _ in range(300):
        A = [[[random.getrandbits(60) for _ in range(depth+1)] for _ in range(bins(p))] for _ in range(q)]
        T = [[[random.getrandbits(60)+(1 << 60) for _ in range(depth+1)] for _ in range(bins(p))] for _ in range(q)]
        root = random.random() < 0.5
        W = [[[0]*(depth+1) for _ in range(bins(p))] for _ in range(q)]
        for j in range(q):
            for h in range(bins(p)):
                W[j][h][0] = 1 if (root and j == 0 and h == 0) else 0
                for n in range(depth):
                    W[j][h][n+1] = T[j][h][n]-A[j][h][n]
        # perturb sometimes
        bad = random.random() < 0.5
        if bad:
            j, h, n = random.randrange(q), random.randrange(bins(p)), random.randrange(depth+1)
            W[j][h][n] += random.choice([1, -1]) if W[j][h][n] > 0 else 1
        ok = all(0 <= W[j][h][n] < 2**61 for j in range(q) for h in range(bins(p)) for n in range(depth+1))
        if not ok: continue
        if rowEq(p, root, pack(p, W), pack(p, A), pack(p, T)) == bad: fails += 1
print("total failures:", fails)

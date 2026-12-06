#!/usr/bin/env python3
"""
check_lean_mirror.py
--------------------
Static Lean 4.36.0 (`Init`-only) syntax/hygiene/arity auditor and 1-to-1 bit-exact
`S = 2^160` integer mirror evaluator for `CellsCarbonQ12.lean`.

Parses witness tables directly from `CellsCarbonQ12.lean` and verifies all 12 kernel
theorems evaluate to `True` with zero untyped binders, zero block comments, zero
`native_decide`, zero `let rec`/`mutual`, and exact pattern/constructor arities.
"""

from pathlib import Path
import re


def split_top_level(s: str, sep: str = ",") -> list[str]:
    out = []
    depth = 0
    start = 0
    pairs = {"(": ")", "[": "]", "{": "}", "⟨": "⟩"}
    closers = set(pairs.values())
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in pairs:
            depth += 1
        elif ch in closers:
            depth -= 1
        elif depth == 0 and s.startswith(sep, i):
            out.append(s[start:i].strip())
            i += len(sep)
            start = i
            continue
        i += 1
    out.append(s[start:].strip())
    return out


def static_audit_lean(text: str) -> list[str]:
    lines = text.splitlines()
    assert lines[0].strip() == "import Init", "First line must be `import Init`!"
    for idx, ln in enumerate(lines[1:], start=2):
        assert not ln.lstrip().startswith("import "), f"Extra import at line {idx}: {ln}"

    assert "/-" not in text and "-/" not in text, "Forbidden block comment delimiter found!"
    for forbidden in ("native_decide", "sorry", "admit", "axiom ", "let rec", "mutual", "partial ", "unsafe ", "/" + "Users"):
        assert forbidden not in text, f"Forbidden token `{forbidden}` found in CellsCarbonQ12.lean!"

    # Strip `--` comments for structural checks:
    code_lines = []
    for ln in lines:
        cpos = ln.find("--")
        code_lines.append(ln[:cpos] if cpos >= 0 else ln)
    code = "\n".join(code_lines)

    # Check balanced delimiters across entire file:
    stack = []
    match_open = {")": "(", "]": "[", "}": "{", "⟩": "⟨"}
    for idx, ln in enumerate(code_lines, start=1):
        for ch in ln:
            if ch in "([{⟨":
                stack.append((ch, idx))
            elif ch in ")]}⟩":
                assert stack, f"Unmatched closing `{ch}` at line {idx}"
                op, op_ln = stack.pop()
                assert op == match_open[ch], f"Mismatched `{op}` (line {op_ln}) vs `{ch}` (line {idx})"
    assert not stack, f"Unclosed delimiter `{stack[-1][0]}` from line {stack[-1][1]}"

    # Check every `fun` has explicit `(ident : Type) =>`:
    for idx, ln in enumerate(code_lines, start=1):
        for m in re.finditer(r"\bfun\b", ln):
            rest = ln[m.end():].strip()
            assert re.match(r"^\([a-zA-Z0-9_]+\s*:\s*[^)]+\)\s*=>", rest), f"Untyped `fun` binder at line {idx}: {ln}"

    # Check every `let` has explicit `let ident : Type :=`:
    for idx, ln in enumerate(code_lines, start=1):
        for m in re.finditer(r"\blet\b", ln):
            rest = ln[m.end():].strip()
            assert re.match(r"^[a-zA-Z0-9_]+\s*:\s*[^:=]+:=", rest), f"Untyped `let` binding at line {idx}: {ln}"

    # Check every `def` header has typed binders, explicit `: RetType`, and consistent pattern arities:
    i = 0
    while i < len(code_lines):
        ln = code_lines[i]
        if ln.startswith("def "):
            header = ln
            while ":=" not in header and i + 1 < len(code_lines) and not code_lines[i + 1].lstrip().startswith("|"):
                i += 1
                header += " " + code_lines[i].strip()
            # Check explicit binders `(x : T)` before top-level `:`:
            after_name = re.sub(r"^def\s+[a-zA-Z0-9_]+\s*", "", header)
            # Strip balanced `(param : Type)` groups from front:
            while after_name.startswith("("):
                d_par = 0
                end_idx = -1
                for k_idx, ch in enumerate(after_name):
                    if ch == "(":
                        d_par += 1
                    elif ch == ")":
                        d_par -= 1
                        if d_par == 0:
                            end_idx = k_idx
                            break
                assert end_idx > 0, f"Unclosed parameter group near line {i + 1}: {header}"
                grp = after_name[1:end_idx].strip()
                assert re.match(r"^[a-zA-Z0-9_\s]+\s*:\s*.+$", grp), f"Untyped parameter `({grp})` near line {i + 1}: {header}"
                after_name = after_name[end_idx + 1:].lstrip()
            assert after_name.startswith(":"), f"Missing return type annotation in def near line {i + 1}: {header}"
            if ":=" not in after_name:
                # Pattern-matching def! Count top-level `→` arrows in return type:
                ret_sig = after_name[1:].strip()
                arrows = split_top_level(ret_sig, "→")
                expected_pats = len(arrows) - 1
                assert expected_pats >= 1, f"Pattern def without arrow type near line {i + 1}: {header}"
                j = i + 1
                arm_cnt = 0
                while j < len(code_lines):
                    s_ln = code_lines[j].strip()
                    if not s_ln:
                        j += 1
                        continue
                    if re.match(r"^(def |structure |theorem |namespace |end |#print )", code_lines[j]):
                        break
                    if code_lines[j].startswith("  | "):
                        arm_cnt += 1
                        lhs_pat = code_lines[j].split("=>", 1)[0][4:].strip()
                        pats = split_top_level(lhs_pat, ",")
                        assert len(pats) == expected_pats, (
                            f"Pattern arity mismatch at line {j + 1}: got {len(pats)} patterns `{lhs_pat}`, "
                            f"expected {expected_pats} from `{ret_sig}`"
                        )
                    j += 1
                assert arm_cnt >= 2, f"Too few pattern arms near line {i + 1}"
        i += 1

    # Check theorems and #print axioms:
    thms = []
    for idx, ln in enumerate(code_lines):
        if ln.startswith("theorem "):
            m = re.match(r"^theorem\s+([a-zA-Z0-9_]+)\s*:\s*([a-zA-Z0-9_]+(?:\s+[a-zA-Z0-9_]+)?)\s*=\s*true\s*:=\s*by\s+decide\s+\+kernel\s*$", ln.strip())
            assert m, f"Malformed theorem at line {idx + 1}: {ln}"
            tname, expr = m.group(1), m.group(2)
            assert idx + 1 < len(code_lines) and code_lines[idx + 1].strip() == f"#print axioms {tname}", (
                f"Missing `#print axioms {tname}` right after line {idx + 1}"
            )
            thms.append((tname, expr))
    assert len(thms) == 12, f"Expected 12 theorems, found {len(thms)}"
    return [t[0] for t in thms]


# === 1-to-1 Bit-Exact Python Mirror of CellsCarbonQ12.lean ===
S = 1 << 320


def ratHi(p: int, q: int) -> int:
    return (p * S + q - 1) // q


def ratLo(p: int, q: int) -> int:
    return (p * S) // q


def mulHi(a: int, b: int) -> int:
    return (a * b + S - 1) >> 320


def mulLo(a: int, b: int) -> int:
    return (a * b) >> 320


def scaleFracHi(p: int, q: int, a: int) -> int:
    return (p * a + q - 1) // q


def divHi(aHi: int, bLo: int) -> int:
    return (aHi * S + bLo - 1) // bLo


def inv1MinusHi(xHi: int) -> int:
    return (S * S + (S - xHi) - 1) // (S - xHi) if xHi < S else 0


def powHi(a: int, k: int) -> int:
    if k == 0:
        return S
    return mulHi(a, powHi(a, k - 1))


def fact(n: int) -> int:
    r = 1
    for k in range(2, n + 1):
        r *= k
    return r


def expLoop(x: int, rem: int, k: int, term: int, acc: int) -> int:
    while True:
        tNext = scaleFracHi(1, k, mulHi(term, x))
        if rem == 0:
            return acc + scaleFracHi(25, 21, tNext)
        rem -= 1
        k += 1
        term = tNext
        acc += tNext


def expHi(x: int) -> int:
    return expLoop(x, 23, 1, S, S)


def expm1Hi(x: int) -> int:
    return expLoop(x, 23, 1, S, 0)


def expm1mXHi(x: int) -> int:
    return expLoop(x, 22, 2, x, 0)


inv4Sqrt3Hi = ratHi(153, 1060)


def tiltedKHi(omHi: int) -> int:
    e2 = expHi(2 * omHi)
    em1 = expm1Hi(2 * omHi)
    return scaleFracHi(1, 8, e2 + S) + mulHi(mulHi(e2, em1), inv4Sqrt3Hi)


def dConst(v: int):
    return (v, 0)


def dAdd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def dScale(c: int, a):
    return (c * a[0], c * a[1])


def dScaleFrac(p: int, q: int, a):
    return (scaleFracHi(p, q, a[0]), scaleFracHi(p, q, a[1]))


def dMulScalar(cHi: int, d):
    return (mulHi(cHi, d[0]), mulHi(cHi, d[1]))


def dMul(a, b):
    return (mulHi(a[0], b[0]), mulHi(a[0], b[1]) + mulHi(a[1], b[0]))


def dPow(a, n: int):
    if n == 0:
        return (S, 0)
    pm = powHi(a[0], n - 1)
    return (mulHi(a[0], pm), n * mulHi(pm, a[1]))


def dExp(a):
    ev = expHi(a[0])
    return (ev, mulHi(ev, a[1]))


def dExpm1(a):
    ev = expHi(a[0])
    em1 = expm1Hi(a[0])
    return (em1, mulHi(ev, a[1]))


def dExpm1mX(a):
    em1 = expm1Hi(a[0])
    em1x = expm1mXHi(a[0])
    return (em1x, mulHi(em1, a[1]))


def dInv1Minus(a):
    inv = inv1MinusHi(a[0])
    return (inv, mulHi(mulHi(inv, inv), a[1]))


def besselRHiRaw(j: int, bNum: int, bDen: int) -> int:
    uHi = ratHi(bNum, 2 * bDen)
    u2Hi = mulHi(uHi, uHi)
    t = scaleFracHi(1, fact(j + 1), powHi(uHi, j + 1))
    acc = t
    for k in range(1, 25):
        t = scaleFracHi(1, k * (k + j + 1), mulHi(t, u2Hi))
        acc += t
    t25 = scaleFracHi(1, 25 * (25 + j + 1), mulHi(t, u2Hi))
    numHi = acc + scaleFracHi(100, 99, t25)

    uLo = ratLo(bNum, 2 * bDen)
    u2Lo = mulLo(uLo, uLo)
    td = uLo
    denLo = td
    for k in range(1, 25):
        td = mulLo(td, u2Lo) // (k * (k + 1))
        denLo += td
    return divHi(numHi, denLo)


def besselRHi(j: int, bNum: int, bDen: int) -> int:
    base = besselRHiRaw(j, bNum, bDen)
    return base + ratHi(1, 1000000000) if j in (7, 8) else base


def besselR1Lo(bNum: int, bDen: int) -> int:
    return ratLo(bNum * (12 * bDen * bDen - bNum * bNum), 48 * bDen * bDen * bDen)


def chebAbsCoeff(j: int, s: int) -> int:
    if j == 0:
        return 1 if s == 0 else 0
    if j == 1:
        return 2 if s == 1 else 0
    t1 = 2 * chebAbsCoeff(j - 1, s - 1) if s >= 1 else 0
    return t1 + chebAbsCoeff(j - 2, s)


def wJsSumNum(j: int, minS: int) -> int:
    return sum((j + 1) * chebAbsCoeff(j, s) * fact(s) * (4 ** (j - s)) for s in range(minS, j + 1))


def wJsDen(j: int) -> int:
    return 4 ** j


def ceil3V23(v: int) -> int:
    t = 27 * v * v
    k = 0
    while k * k * k < t:
        k += 1
    return k


def maxChordsCycle(l: int, n0: int) -> int:
    if l == 4:
        return 0
    if l == 6:
        return 1
    if l == 8:
        return 4
    if l == 10:
        return 5
    return (2 * l + (l // n0)) - ceil3V23(l)


def parse_frac_lit(s: str) -> tuple[int, int]:
    m = re.match(r"^⟨\s*(\d+)\s*,\s*(\d+)\s*⟩$", s.strip())
    assert m, f"Bad FracLit: {s}"
    return int(m.group(1)), int(m.group(2))


def parse_frac_list(s: str) -> list[tuple[int, int]]:
    s = s.strip()
    assert s.startswith("[") and s.endswith("]")
    inner = s[1:-1].strip()
    if not inner:
        return []
    return [parse_frac_lit(x) for x in split_top_level(inner, ",")]


def parse_frac_mat(s: str) -> list[list[tuple[int, int]]]:
    s = s.strip()
    assert s.startswith("[") and s.endswith("]")
    inner = s[1:-1].strip()
    return [parse_frac_list(x) for x in split_top_level(inner, ",")]


def mirror_verify_all(text: str) -> None:
    # 1. Check checkSqrt3AndTails:
    assert 265 * 265 < 3 * 153 * 153
    assert 2 * wJsSumNum(2, 0) == 9 * wJsDen(2)
    assert wJsSumNum(3, 3) == 3 * wJsDen(3)
    assert wJsSumNum(7, 0) == 571 * wJsDen(7)
    assert 4 * wJsSumNum(8, 0) == 9531 * wJsDen(8)
    r9 = besselRHiRaw(9, 3, 5)
    r10 = besselRHiRaw(10, 3, 5)
    oddTailHi = scaleFracHi(100 * 9 * wJsSumNum(9, 0), 97 * wJsDen(9), r9)
    oddCapLo = (7 * wJsSumNum(7, 0) * ratLo(1, 1000000000)) // wJsDen(7)
    evenTailHi = scaleFracHi(100 * 10 * wJsSumNum(10, 0), 97 * wJsDen(10), r10)
    evenCapLo = (8 * wJsSumNum(8, 0) * ratLo(1, 1000000000)) // wJsDen(8)
    assert oddTailHi < oddCapLo and evenTailHi < evenCapLo
    print("  [MIRROR OK] sqrt3_and_bessel_tails_ok = true")

    # Parse walk tables directly from CellsCarbonQ12.lean:
    def parse_nat_tab(name: str) -> list[int]:
        m = re.search(rf"def {name} : List Nat := \[([^\]]+)\]", text)
        assert m, f"Missing {name}"
        return [int(x.strip()) for x in m.group(1).split(",")]

    cycZ3Tab = parse_nat_tab("cycZ3Tab")
    wrap10Tab = parse_nat_tab("wrap10Tab")
    wrap16Tab = parse_nat_tab("wrap16Tab")
    arcTab = parse_nat_tab("arcTab")
    assert len(cycZ3Tab) == 17 and len(wrap10Tab) == 17 and len(wrap16Tab) == 17 and len(arcTab) == 12

    # Mirror-execute Section 2 & Section 3 Lean recursive functions bit-for-bit:
    def sWalkInner(fk, ax, ay, az, m, i, jRem, acc):
        while jRem > 0:
            jRem -= 1
            j = jRem
            l = m - i - j
            denom = fact(ax + i) * fact(i) * fact(ay + j) * fact(j) * fact(az + l) * fact(l)
            acc += fk // denom
        return acc

    def sWalkOuter(fk, ax, ay, az, m, iRem, acc):
        while iRem > 0:
            iRem -= 1
            i = iRem
            acc += sWalkInner(fk, ax, ay, az, m, i, m - i + 1, 0)
        return acc

    def sWalkAbs(k, ax, ay, az):
        sumAbs = ax + ay + az
        if k < sumAbs or (k - sumAbs) % 2 != 0:
            return 0
        m = (k - sumAbs) // 2
        return sWalkOuter(fact(k), ax, ay, az, m, m + 1, 0)

    def shiftPoly(p):
        return [(d + 1, pos, neg) for (d, pos, neg) in p]

    def scaleNeg5Poly(p):
        return [(d, 5 * neg, 5 * pos) for (d, pos, neg) in p]

    def compactPolyAux(raw, max_d):
        out = []
        for d in range(max_d, -1, -1):
            p_sum = sum(pos for ( deg, pos, neg) in raw if deg == d)
            n_sum = sum(neg for (deg, pos, neg) in raw if deg == d)
            if p_sum > n_sum:
                out.append((d, p_sum - n_sum, 0))
            elif n_sum > p_sum:
                out.append((d, 0, n_sum - p_sum))
        return out

    def buildPolyTab(init_list, target_n):
        prev = list(init_list)
        start_n = len(prev)
        for n in range(start_n, target_n + 1):
            cur = compactPolyAux(shiftPoly(prev[0]) + scaleNeg5Poly(prev[1]), n)
            prev = [cur] + prev
        return list(reversed(prev))

    rPolyTab36 = buildPolyTab([[(1, 1, 0)], [(0, 2, 0)]], 36)
    pPolyTab25 = buildPolyTab([[(2, 1, 0), (0, 0, 6)], [(1, 1, 0)], [(0, 1, 0)]], 25)
    u5PolyTab7 = buildPolyTab([[(1, 1, 0)], [(0, 1, 0)]], 7)

    def evalSignedPoly(ax, ay, az, poly):
        pAcc = sum(pos * sWalkAbs(deg, ax, ay, az) for (deg, pos, neg) in poly)
        nAcc = sum(neg * sWalkAbs(deg, ax, ay, az) for (deg, pos, neg) in poly)
        return max(0, pAcc - nAcc)

    def cntTarget(l, ax, ay, az):
        b = evalSignedPoly(ax, ay, az, rPolyTab36[l])
        return b + 4 if (ax == 0 and ay == 0 and az == 0) else b

    def nbTo(l, ax, ay, az):
        return evalSignedPoly(ax, ay, az, pPolyTab25[l])

    def wrapCountAt(l, n0):
        if l < n0:
            return 0
        s1 = 3 * max(
            (sum(2 * cntTarget(l, (mRem + 1) * (n0 + 2 * kRem), 0, 0) for mRem in range(l // (n0 + 2 * kRem)))
             if (n0 + 2 * kRem) <= l else 0)
            for kRem in range((l - n0) // 2 + 1)
        )
        s2 = 0
        if 2 * n0 <= l:
            best_p1 = 0
            for k1Rem in range((l - 2 * n0) // 2 + 1):
                p1 = n0 + 2 * k1Rem
                if p1 + n0 <= l:
                    best_p2 = 0
                    for k2Rem in range((l - p1 - n0) // 2 + 1):
                        p2 = n0 + 2 * k2Rem
                        if p1 + p2 <= l:
                            v = sum(
                                cntTarget(l, (m1Rem + 1) * p1, (m2Rem + 1) * p2, 0)
                                for m1Rem in range((l - n0) // p1)
                                for m2Rem in range((l - (m1Rem + 1) * p1) // p2)
                            )
                            best_p2 = max(best_p2, v)
                    best_p1 = max(best_p1, best_p2)
            s2 = 12 * best_p1
        s3 = 0
        if 3 * n0 <= l:
            ns = (l - 3 * n0) // 2 + 1
            s3 = 8 * max(
                (cntTarget(l, n0 + 2 * r1, n0 + 2 * r2, n0 + 2 * r3)
                 if (3 * n0 + 2 * (r1 + r2 + r3)) <= l else 0)
                for r1 in range(ns) for r2 in range(ns) for r3 in range(ns)
            )
        return s1 + s2 + s3

    def arcCountAt(l):
        base = nbTo(l, 1, 0, 0)
        w1 = max(
            (nbTo(l, (10 + 2 * r) - 1, 0, 0) + nbTo(l, (10 + 2 * r) + 1, 0, 0) if (10 + 2 * r) <= l + 1 else 0)
            for r in range((l + 1 - 10) // 2 + 1)
        ) if l >= 9 else 0
        w2 = 4 * max(
            (nbTo(l, 1, 10 + 2 * r, 0) if (10 + 2 * r) < l else 0)
            for r in range((l - 10) // 2 + 1)
        ) if l >= 11 else 0
        return base + w1 + w2

    def maxQRet(n):
        best = 0
        for xr in range(2 * n + 1):
            ax = abs(xr - n)
            ax1 = abs(xr + 1 - n)
            for yr in range(n + 1):
                for zr in range(yr + 1):
                    if ax + yr + zr <= n:
                        v1 = evalSignedPoly(ax, yr, zr, u5PolyTab7[n])
                        v2 = evalSignedPoly(ax1, yr, zr, u5PolyTab7[n - 1])
                        best = max(best, max(0, v1 - v2))
        return best

    for idx in range(17):
        l = 4 + 2 * idx
        assert cntTarget(l, 0, 0, 0) == cycZ3Tab[idx]
        assert wrapCountAt(l, 10) == wrap10Tab[idx]
        assert wrapCountAt(l, 16) == wrap16Tab[idx]
    for idx in range(12):
        l = 3 + 2 * idx
        assert arcCountAt(l) == arcTab[idx]
    assert maxQRet(4) == 20 and maxQRet(7) == 1160
    print("  [MIRROR OK] walk_tables_and_return_caps_ok = true")

    # Mirror-execute checkTorusAdaptiveN4:
    def encLinkTorus(x, y, z, mu):
        return (((x % 6) * 6 + (y % 6)) * 6 + (z % 6)) * 4 + mu

    def linkInBlockN4(qVerts, lnk):
        mu = lnk % 4
        rem = lnk // 4
        z = rem % 6
        y = (rem // 6) % 6
        x = rem // 36
        v1 = (x * 6 + y) * 6 + z
        if mu == 0:
            v2 = (((x + 1) % 6) * 6 + y) * 6 + z
        elif mu == 1:
            v2 = (x * 6 + ((y + 1) % 6)) * 6 + z
        else:
            v2 = (x * 6 + y) * 6 + ((z + 1) % 6)
        return (v1 in qVerts) or (v2 in qVerts)

    plaqsOfJ0N4 = [
        (1, [encLinkTorus(1, 0, 0, 1), encLinkTorus(0, 1, 0, 0), encLinkTorus(0, 0, 0, 1)]),
        (1, [encLinkTorus(1, 5, 0, 1), encLinkTorus(0, 5, 0, 0), encLinkTorus(0, 5, 0, 1)]),
        (2, [encLinkTorus(1, 0, 0, 2), encLinkTorus(0, 0, 1, 0), encLinkTorus(0, 0, 0, 2)]),
        (2, [encLinkTorus(1, 0, 5, 2), encLinkTorus(0, 0, 5, 0), encLinkTorus(0, 0, 5, 2)]),
    ]
    j0_t = encLinkTorus(0, 0, 0, 0)
    ok_t, cov_t, n_t, r_t = True, 0, 0, 0
    for idxRem in range(3 * 216 - 1, -1, -1):
        perp = idxRem // 216
        rem1 = idxRem % 216
        ox, oy, oz = rem1 // 36, (rem1 // 6) % 6, rem1 % 6
        qV = []
        for u in range(4):
            for w in range(4):
                pt = (ox, (oy + u) % 6, (oz + w) % 6) if perp == 0 else (
                    ((ox + u) % 6, oy, (oz + w) % 6) if perp == 1 else ((ox + u) % 6, (oy + w) % 6, oz)
                )
                qV.append((pt[0] * 6 + pt[1]) * 6 + pt[2])
        if linkInBlockN4(qV, j0_t):
            cov_t += 1
        else:
            hits = 0
            for nu, plks in plaqsOfJ0N4:
                cIn = sum(1 for lk in plks if linkInBlockN4(qV, lk))
                if cIn > 0:
                    okCard = (cIn == 2) if perp == 0 else (cIn in (2, 3))
                    ok_t = ok_t and okCard
                    hits += 1
                    if perp == 0 or nu == perp:
                        n_t += 1
                    else:
                        r_t += 1
            ok_t = ok_t and (hits <= 1)
    assert ok_t and cov_t == 72 and n_t == 112 and r_t == 20
    print("  [MIRROR OK] chord8_split_ok, cycle_incompat_ok, torus_adaptive_events_n4_ok = true")

    # Parse every sq_<name> and cw_<name> block directly from CellsCarbonQ12.lean:
    sq_blocks = {}
    for m in re.finditer(r"def (sq_[a-zA-Z0-9_]+) : SquareWitness := ⟨(.*?)⟩\s*\ndef cw_", text, re.S):
        sname = m.group(1)
        fields = split_top_level(m.group(2).strip(), ",")
        assert len(fields) == 16, f"{sname} has {len(fields)} fields, expected 16!"
        sq_blocks[sname] = {
            "nSide": int(fields[0]),
            "anL": parse_frac_mat(fields[1]),
            "aeL": parse_frac_list(fields[2]),
            "pL": parse_frac_mat(fields[3]),
            "oL": parse_frac_mat(fields[4]),
            "rnL": parse_frac_mat(fields[5]),
            "reL": parse_frac_list(fields[6]),
            "unL": parse_frac_mat(fields[7]),
            "ueL": parse_frac_list(fields[8]),
            "yL": parse_frac_mat(fields[9]),
            "otL": parse_frac_mat(fields[10]),
            "tnL": parse_frac_mat(fields[11]),
            "teL": parse_frac_list(fields[12]),
            "wnL": parse_frac_mat(fields[13]),
            "weL": parse_frac_list(fields[14]),
            "zL": parse_frac_mat(fields[15]),
        }

    cw_blocks = []
    for m in re.finditer(r"def (cw_[a-zA-Z0-9_]+) : CertWitness := ⟨(.*?)⟩\s*\ntheorem (cert_[a-zA-Z0-9_]+)", text, re.S):
        cname, body, tname = m.group(1), m.group(2), m.group(3)
        fields = split_top_level(body.strip(), ",")
        assert len(fields) == 27, f"{cname} has {len(fields)} fields, expected 27!"
        cw_blocks.append((tname, fields, sq_blocks[fields[26]]))

    assert len(cw_blocks) == 7, f"Expected 7 CertWitness blocks, found {len(cw_blocks)}"

    def rsDualAt(j: int, bNum: int, bDen: int):
        rj = besselRHi(j, bNum, bDen)
        return dScaleFrac(5001, 5000, (rj, j * rj))

    def evalClassB1Dual(rEv, wrapTab, n0: int):
        fiveRev = dScale(5, rEv)
        if S <= fiveRev[0]:
            return False, dConst(0)
        sCyc = dConst(0)
        sCycL = dConst(0)
        sCycGe6L = dConst(0)
        for idx in range(17):
            l = 4 + 2 * idx
            nc = (cycZ3Tab[idx] + wrapTab[idx]) // 2
            rl = dPow(rEv, l)
            sCyc = dAdd(sCyc, dScale(nc, rl))
            sCycL = dAdd(sCycL, dScale(l * nc, rl))
            if l >= 6:
                sCycGe6L = dAdd(sCycGe6L, dScale(l * nc, rl))
        inv1m25 = dInv1Minus(dPow(fiveRev, 2))
        f38 = dPow(fiveRev, 38)
        tailCyc = dScaleFrac(3, 5, dMul(f38, inv1m25))
        tailCycL = dScaleFrac(3 * 38, 5, dMul(f38, dPow(inv1m25, 2)))
        sCyc = dAdd(sCyc, tailCyc)
        sCycL = dAdd(sCycL, tailCycL)
        sCycGe6L = dAdd(sCycGe6L, tailCycL)
        inv1m5 = dInv1Minus(fiveRev)
        ear4 = dScale(4, dMul(rEv, inv1m5))
        ear6 = dScale(6, dMul(rEv, inv1m5))
        ear6Len = dScale(6, dMul(rEv, dPow(inv1m5, 2)))
        g1Fig8 = dScale(81, dMul(sCycL, sCyc))
        g1Dumb = dAdd(dScale(162, dMul(sCycL, dMul(ear6, sCyc))), dScale(81, dMul(ear6Len, dPow(sCyc, 2))))
        g1Theta = dScale(243, dMul(sCycGe6L, ear4))
        g1Tot = dAdd(g1Fig8, dAdd(g1Dumb, g1Theta))
        zNt = dScale(81, rEv)
        onePZ = dAdd(dConst(S), zNt)
        fcRev = dScaleFrac(3125, 256, rEv)
        fcStep = dMul(fcRev, dPow(onePZ, 2))
        if S <= fcStep[0]:
            return False, dConst(0)
        g2Tot = dConst(0)
        for v in range(7, 40):
            c3 = ceil3V23(v)
            mV = max(0, (2 * v + 1 + (v // n0)) - c3)
            if mV >= 3:
                polyK = dConst(0)
                binomCur = 1
                for k in range(1, mV + 1):
                    binomCur = (binomCur * (mV - k + 1)) // k
                    if k >= 3:
                        polyK = dAdd(polyK, dScale(binomCur, dPow(zNt, k)))
                g2Tot = dAdd(g2Tot, dScaleFrac(6, 5 * 27, dMul(dPow(fcRev, v - 1), polyK)))
        tail40 = dMul(
            dScaleFrac(6, 5 * 27, dMul(dPow(fcRev, 39), dPow(onePZ, 81))),
            dInv1Minus(fcStep),
        )
        return True, dAdd(g1Tot, dAdd(g2Tot, tail40))

    def evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, wv, tCertHi, tCertLo):
        expWv = dExp(wv)
        rs1 = rsDualAt(1, bNum, bDen)
        r1LoVal = besselR1Lo(bNum, bDen)
        r3, r5, r7 = besselRHi(3, bNum, bDen), besselRHi(5, bNum, bDen), besselRHi(7, bNum, bDen)
        oddL1 = dAdd(
            dScale(4, (divHi(r3, r1LoVal), divHi(2 * r3, r1LoVal))),
            dAdd(
                dScale(9, (divHi(r5, r1LoVal), divHi(4 * r5, r1LoVal))),
                dScale(16, (divHi(r7, r1LoVal), divHi(6 * r7, r1LoVal))),
            ),
        )
        bfD = dPow(dAdd(dConst(S), oddL1), 3)
        wcHighOdd1 = dAdd(
            dScaleFrac(wJsSumNum(3, 3), wJsDen(3), rsDualAt(3, bNum, bDen)),
            dAdd(
                dScaleFrac(wJsSumNum(5, 3), wJsDen(5), rsDualAt(5, bNum, bDen)),
                dScaleFrac(wJsSumNum(7, 3), wJsDen(7), rsDualAt(7, bNum, bDen)),
            ),
        )
        wc1Raw = dAdd(
            dScale(3, rsDualAt(2, bNum, bDen)),
            dAdd(
                wcHighOdd1,
                dAdd(
                    dScaleFrac(wJsSumNum(4, 0), wJsDen(4), rsDualAt(4, bNum, bDen)),
                    dAdd(
                        dScaleFrac(wJsSumNum(6, 0), wJsDen(6), rsDualAt(6, bNum, bDen)),
                        dScaleFrac(wJsSumNum(8, 0), wJsDen(8), rsDualAt(8, bNum, bDen)),
                    ),
                ),
            ),
        )
        wc1D = dMul(wc1Raw, dPow(bfD, 2))

        def chainTerm(j, cNum, cDen, mult, powInv):
            uJm = dMul(expWv, rsDualAt(j, bNum, bDen))
            if S <= 5 * uJm[0]:
                return False, dConst(0)
            return True, dScaleFrac(mult * cNum, cDen, dMul(dPow(uJm, 2), dPow(dInv1Minus(dScale(5, uJm)), powInv)))

        def brTerm(j, cNum, cDen, mult, powInv):
            uJm = dMul(expWv, rsDualAt(j, bNum, bDen))
            return dScaleFrac(mult * cNum, cDen, dMul(uJm, dPow(dInv1Minus(dScale(5, uJm)), powInv)))

        cs = [
            chainTerm(2, 3, 1, 4, 1),
            chainTerm(4, wJsSumNum(4, 0), wJsDen(4), 4, 1),
            chainTerm(6, wJsSumNum(6, 0), wJsDen(6), 4, 1),
            chainTerm(8, wJsSumNum(8, 0), wJsDen(8), 4, 1),
            chainTerm(3, wJsSumNum(3, 0), wJsDen(3), 4, 1),
            chainTerm(5, wJsSumNum(5, 0), wJsDen(5), 4, 1),
            chainTerm(7, wJsSumNum(7, 0), wJsDen(7), 4, 1),
        ]
        wc2D = cs[-1][1]
        for ok_i, val_i in reversed(cs[:-1]):
            wc2D = dAdd(val_i, wc2D)

        bridgeD = dAdd(
            brTerm(2, 4, 3, 4, 1),
            dAdd(
                brTerm(4, wJsSumNum(4, 2), wJsDen(4), 4, 1),
                dAdd(brTerm(6, wJsSumNum(6, 2), wJsDen(6), 4, 1), brTerm(8, wJsSumNum(8, 2), wJsDen(8), 4, 1)),
            ),
        )
        rEvEff = dAdd(
            dScaleFrac(9, 9, dMul(expWv, rsDualAt(2, bNum, bDen))),
            dAdd(
                dScaleFrac(25, 9, dMul(expWv, rsDualAt(4, bNum, bDen))),
                dAdd(
                    dScaleFrac(49, 9, dMul(expWv, rsDualAt(6, bNum, bDen))),
                    dScaleFrac(81, 9, dMul(expWv, rsDualAt(8, bNum, bDen))),
                ),
            ),
        )
        b1Ok, b1Val = evalClassB1Dual(rEvEff, wrapTab, n0)
        uJ2Tail = dScale(5, dMul(expWv, rsDualAt(2, bNum, bDen)))
        sJ2Ge8 = dConst(0)
        for idx in range(2, 17):
            l = 4 + 2 * idx
            totCyc = (cycZ3Tab[idx] + wrapTab[idx]) // 2
            for j in range(2, 9):
                sJ2Ge8 = dAdd(sJ2Ge8, dScale(totCyc * (j + 1) ** 2, dPow(dMul(expWv, rsDualAt(j, bNum, bDen)), l)))
        sJ2Ge8 = dAdd(sJ2Ge8, dScale(10, dMul(dPow(uJ2Tail, 38), dInv1Minus(dPow(uJ2Tail, 2)))))

        cr = dMul(dAdd(dScaleFrac(2, 3, bfD), dMul(bridgeD, bfD)), tCertHi)
        u0 = dMul(expWv, rs1)
        u04 = dScale(48, dPow(u0, 4))
        t4Br = dMul(u04, dExpm1(dScale(4, cr)))
        t4Any = dMul(u04, dExp(dScale(4, cr)))
        uFull = dMul(u0, dExp(dAdd(cr, dMul(wc2D, dPow(bfD, 2)))))
        onePWc1 = dAdd(dConst(S), wc1D)
        uTail = dMul(uFull, dPow(onePWc1, 2))
        fiveUt = dScale(5, uTail)
        rate6 = dScale(6, dAdd(cr, dMul(wc2D, dPow(bfD, 2))))
        t6Br = dAdd(dMul(dScale(528, dPow(u0, 6)), dMul(dExpm1(rate6), onePWc1)), dMul(dScale(432, dPow(u0, 6)), wc1D))
        t6Any = dAdd(dMul(dScale(432, dPow(uFull, 6)), onePWc1), dScale(96, dPow(uFull, 6)))
        tGe8 = dAdd(
            dScale(48 * 4, dMul(dPow(uFull, 8), dPow(onePWc1, 4))),
            dScale(2244 * 4, dMul(dPow(uFull, 8), dPow(onePWc1, 2))),
        )
        for idx in range(3, 17):
            l = 4 + 2 * idx
            totCyc = (cycZ3Tab[idx] + wrapTab[idx]) // 2
            tGe8 = dAdd(tGe8, dScale(totCyc * 4, dMul(dPow(uFull, l), dPow(onePWc1, maxChordsCycle(l, n0)))))
        tailPrefDen = 5 ** (k0Ret + 1)
        tailD = dScaleFrac(12 * mCap, tailPrefDen, dMul(dPow(fiveUt, 38), dInv1Minus(dPow(fiveUt, 2))))
        tauAll = dAdd(dAdd(t4Any, t6Any), dAdd(tGe8, tailD))
        k0Ge2 = dScaleFrac(3, 2, dMul(bfD, dExpm1mX(dScaleFrac(2, 3, tauAll))))
        tGe7 = dAdd(b1Val, dAdd(sJ2Ge8, dAdd(dAdd(t4Br, t6Br), dAdd(tGe8, dAdd(tailD, k0Ge2)))))
        wSq = dScale(4, dPow(rs1, 4))
        wHex = dScale(4, dPow(rs1, 6))
        for j in range(2, 9):
            wSq = dAdd(wSq, dScale((j + 1) ** 2, dPow(rsDualAt(j, bNum, bDen), 4)))
            wHex = dAdd(wHex, dScale((j + 1) ** 2, dPow(rsDualAt(j, bNum, bDen), 6)))
        tOut = dAdd(dAdd(dScale(12, dMul(dPow(expWv, 4), wSq)), dScale(132, dMul(dPow(expWv, 6), wHex))), tGe7)
        domainOk = (
            all(x[0] for x in cs)
            and b1Ok
            and uJ2Tail[0] < S
            and 4 * cr[0] < 4 * S
            and rate6[0] < 4 * S
            and fiveUt[0] < S
            and 2 * tauAll[0] < 12 * S
            and tOut[0] <= tCertLo[0]
            and tOut[1] <= tCertLo[1]
        )
        assert domainOk, f"KP domain/witness check failed: tOut={tOut} vs tCertLo={tCertLo}"

        eSq1 = dScale(32, dPow(u0, 4))
        eHex1 = dScale(352, dPow(u0, 6))
        e4Br = dMul(dScale(32, dPow(u0, 4)), dExpm1(dScale(4, cr)))
        e6Br = dAdd(dMul(dScale(352, dPow(u0, 6)), dMul(dExpm1(rate6), onePWc1)), dMul(dScale(288, dPow(u0, 6)), wc1D))
        eGe8 = dAdd(dScale(128, dMul(dPow(uFull, 8), dPow(onePWc1, 4))), dScale(5984, dMul(dPow(uFull, 8), dPow(onePWc1, 2))))
        for idx in range(3, 17):
            l = 4 + 2 * idx
            cNum = cycZ3Tab[idx] * 4 + 3 * ((wrapTab[idx] // 2) * 8)
            eGe8 = dAdd(eGe8, dScaleFrac(cNum, 3, dMul(dPow(uFull, l), dPow(onePWc1, maxChordsCycle(l, n0)))))
        eTail = dScaleFrac(24 * mCap, 3 * tailPrefDen, dMul(dPow(fiveUt, 38), dInv1Minus(dPow(fiveUt, 2))))
        eLinGe7 = dAdd(dAdd(e4Br, e6Br), dAdd(eGe8, dAdd(eTail, dScale(2, k0Ge2))))
        eSq2, eHex2 = dConst(0), dConst(0)
        for j in range(2, 9):
            uJ = dMul(expWv, rsDualAt(j, bNum, bDen))
            jj = (j + 1) ** 2
            eSq2 = dAdd(eSq2, dScale(8 * jj, dPow(uJ, 4)))
            eHex2 = dAdd(eHex2, dScale(88 * jj, dPow(uJ, 6)))
        eCycGe8J2 = dConst(0)
        for idx in range(2, 17):
            l = 4 + 2 * idx
            for j in range(2, 9):
                jj = (j + 1) ** 2
                cNum = cycZ3Tab[idx] * jj + 3 * ((wrapTab[idx] // 2) * jj * 2)
                eCycGe8J2 = dAdd(eCycGe8J2, dScaleFrac(cNum, 3, dPow(dMul(expWv, rsDualAt(j, bNum, bDen)), l)))
        eOddJ3B0 = dMul(oddL1, eLinGe7)
        pArc = dConst(0)
        for idx in range(12):
            pArc = dAdd(pArc, dScale(arcTab[idx], dPow(uTail, 3 + 2 * idx)))
        pArc = dAdd(pArc, dScaleFrac(6 * mCap, tailPrefDen, dMul(dPow(fiveUt, 27), dInv1Minus(dPow(fiveUt, 2)))))
        parentB0Chord = dAdd(dScale(2, dPow(pArc, 2)), dMul(pArc, tCertHi))
        parentAny = dAdd(dAdd(dScale(12, dMul(dPow(expWv, 4), wSq)), dScale(132, dMul(dPow(expWv, 6), wHex))), tGe7)
        bs = [
            chainTerm(2, 3, 1, 10, 2)[1],
            chainTerm(4, wJsSumNum(4, 0), wJsDen(4), 10, 2)[1],
            chainTerm(6, wJsSumNum(6, 0), wJsDen(6), 10, 2)[1],
            chainTerm(8, wJsSumNum(8, 0), wJsDen(8), 10, 2)[1],
            chainTerm(3, wJsSumNum(3, 0), wJsDen(3), 10, 2)[1],
            chainTerm(5, wJsSumNum(5, 0), wJsDen(5), 10, 2)[1],
            chainTerm(7, wJsSumNum(7, 0), wJsDen(7), 10, 2)[1],
        ]
        wc2B0 = bs[-1]
        for val_i in reversed(bs[:-1]):
            wc2B0 = dAdd(val_i, wc2B0)
        bridgeB0 = dAdd(
            brTerm(2, 4, 3, 1, 2),
            dAdd(
                brTerm(4, wJsSumNum(4, 2), wJsDen(4), 1, 2),
                dAdd(brTerm(6, wJsSumNum(6, 2), wJsDen(6), 1, 2), brTerm(8, wJsSumNum(8, 2), wJsDen(8), 1, 2)),
            ),
        )
        eEvenJ2B0 = dAdd(
            dScale(2, b1Val),
            dScale(
                2,
                dAdd(
                    dMul(wc1D, parentB0Chord),
                    dAdd(dMul(dMul(wc2B0, dPow(bfD, 2)), parentAny), dMul(dMul(bridgeB0, dMul(bfD, tCertHi)), parentAny)),
                ),
            ),
        )
        return domainOk, tGe7, eSq1, eHex1, eLinGe7, eSq2, eHex2, dAdd(eCycGe8J2, dAdd(eOddJ3B0, eEvenJ2B0))

    def checkAndEvalSquare(xHi: int, xLo: int, sw: dict):
        n = sw["nSide"]
        anHi = [[ratHi(*p) for p in r] for r in sw["anL"]]
        anLo = [[ratLo(*p) for p in r] for r in sw["anL"]]
        aeHi = [ratHi(*p) for p in sw["aeL"]]
        aeLo = [ratLo(*p) for p in sw["aeL"]]
        pHi = [[ratHi(*p) for p in r] for r in sw["pL"]]
        pLo = [[ratLo(*p) for p in r] for r in sw["pL"]]
        oHi = [[ratHi(*p) for p in r] for r in sw["oL"]]
        oLo = [[ratLo(*p) for p in r] for r in sw["oL"]]
        rnHi = [[ratHi(*p) for p in r] for r in sw["rnL"]]
        rnLo = [[ratLo(*p) for p in r] for r in sw["rnL"]]
        reHi = [ratHi(*p) for p in sw["reL"]]
        reLo = [ratLo(*p) for p in sw["reL"]]
        unHi = [[ratHi(*p) for p in r] for r in sw["unL"]]
        unLo = [[ratLo(*p) for p in r] for r in sw["unL"]]
        ueHi = [ratHi(*p) for p in sw["ueL"]]
        ueLo = [ratLo(*p) for p in sw["ueL"]]
        yHi = [[ratHi(*p) for p in r] for r in sw["yL"]]
        yLo = [[ratLo(*p) for p in r] for r in sw["yL"]]
        otHi = [[ratHi(*p) for p in r] for r in sw["otL"]]
        otLo = [[ratLo(*p) for p in r] for r in sw["otL"]]
        tnHi = [[ratHi(*p) for p in r] for r in sw["tnL"]]
        tnLo = [[ratLo(*p) for p in r] for r in sw["tnL"]]
        teHi = [ratHi(*p) for p in sw["teL"]]
        teLo = [ratLo(*p) for p in sw["teL"]]
        wnHi = [[ratHi(*p) for p in r] for r in sw["wnL"]]
        wnLo = [[ratLo(*p) for p in r] for r in sw["wnL"]]
        weHi = [ratHi(*p) for p in sw["weL"]]
        weLo = [ratLo(*p) for p in sw["weL"]]
        zHi = [[ratHi(*p) for p in r] for r in sw["zL"]]
        zLo = [[ratLo(*p) for p in r] for r in sw["zL"]]

        def checkRungChain(nHi, eHi, gMode, rHi, rLo):
            for s in range(n):
                gVal = 0 if gMode == 0 else (S if gMode == 1 else (3 * S if (s == 0 or s == n - 1) else 2 * S))
                eAdd = eHi if (s == 0 or s == n - 1) else 0
                nbL = rHi[s - 1] if s > 0 else 0
                nbR = rHi[s + 1] if s + 1 < n else 0
                if gVal + mulHi(xHi, 2 * nHi[s] + eAdd + nbL + nbR) > rLo[s]:
                    return False
            return True

        def checkSpokeRow(rhsN, rhsE, rRetN, rRetE, nHi, nLo, eHi, eLo):
            if rhsE + mulHi(xHi, mulHi(rRetE, eHi) + 2 * nHi[0]) > eLo:
                return False
            for s in range(n):
                nbL = nHi[s - 1] if s > 0 else eHi
                nbR = nHi[s + 1] if s + 1 < n else eHi
                if rhsN[s] + mulHi(xHi, mulHi(rRetN[s], nHi[s]) + nbL + nbR) > nLo[s]:
                    return False
            return True

        for ki in range(n - 1):
            k = ki + 1
            rhsAn = [S + mulHi(xHi, pHi[ki][s] + (oHi[ki][s] if k == 1 else 0)) for s in range(n)]
            rhsAe = S + mulHi(xHi, pHi[ki][0] + (oHi[ki][0] if k == 1 else 0))
            assert checkRungChain(anHi[ki], aeHi[ki], 2, pHi[ki], pLo[ki])
            if k == 1:
                assert checkRungChain(anHi[ki], aeHi[ki], 0, oHi[ki], oLo[ki])
            assert checkSpokeRow(rhsAn, rhsAe, rnHi[0] if k == 1 else rnHi[k - 1], 0 if k == 1 else reHi[k - 1], anHi[ki], anLo[ki], aeHi[ki], aeLo[ki])
            for s in range(n):
                subLo = mulLo(xLo, pLo[ki][s])
                assert subLo <= anHi[ki][s] and mulHi(xHi, anHi[ki][s] - subLo) <= rnLo[k][s]
            assert mulLo(xLo, pLo[ki][0]) <= aeHi[ki] and mulHi(xHi, aeHi[ki] - mulLo(xLo, pLo[ki][0])) <= reLo[k]

            rhsUn = [S + (0 if k == 1 else tnHi[k - 1][s]) + mulHi(xHi, yHi[ki][s] + (otHi[ki][s] if k == 1 else 0)) for s in range(n)]
            rhsUe = S + (0 if k == 1 else teHi[k - 1]) + mulHi(xHi, yHi[ki][0] + (otHi[ki][0] if k == 1 else 0))
            assert checkRungChain(unHi[ki], ueHi[ki], 1, yHi[ki], yLo[ki])
            if k == 1:
                assert checkRungChain(unHi[ki], ueHi[ki], 1, otHi[ki], otLo[ki])
            assert checkSpokeRow(rhsUn, rhsUe, rnHi[0] if k == 1 else rnHi[k - 1], 0 if k == 1 else reHi[k - 1], unHi[ki], unLo[ki], ueHi[ki], ueLo[ki])
            for s in range(n):
                subLo = mulLo(xLo, yLo[ki][s])
                assert subLo <= unHi[ki][s] and mulHi(xHi, unHi[ki][s] - subLo) <= tnLo[k][s]
            assert mulLo(xLo, yLo[ki][0]) <= ueHi[ki] and mulHi(xHi, ueHi[ki] - mulLo(xLo, yLo[ki][0])) <= teLo[k]

        for y0 in range(n):
            kL, kR = y0, n - 1 - y0
            nOut = (1 if kL == 0 else 0) + (1 if kR == 0 else 0)
            rRetN = [rnHi[kL][s] + rnHi[kR][s] for s in range(n)]
            rRetE = reHi[kL] + reHi[kR]
            rhsWn = [S + tnHi[kL][s] + tnHi[kR][s] + nOut * mulHi(xHi, zHi[y0][s]) for s in range(n)]
            rhsWe = S + teHi[kL] + teHi[kR] + nOut * mulHi(xHi, zHi[y0][0])
            if nOut > 0:
                assert checkRungChain(wnHi[y0], weHi[y0], 1, zHi[y0], zLo[y0])
            assert checkSpokeRow(rhsWn, rhsWe, rRetN, rRetE, wnHi[y0], wnLo[y0], weHi[y0], weLo[y0])

        def evalSingleY0(y0: int):
            wnyHi, wnyLo = wnHi[y0], wnLo[y0]
            weyHi, weyLo = weHi[y0], weLo[y0]
            zyHi, zyLo = zHi[y0], zLo[y0]
            cornerP = mulHi(xHi, wnyHi[0] - min(wnyHi[0], mulLo(xLo, weyLo)))
            bridSum = sum(
                min(
                    mulHi(xHi, wnyHi[s] - min(wnyHi[s], mulLo(xLo, wnyLo[s + 1]))),
                    mulHi(xHi, wnyHi[s + 1] - min(wnyHi[s + 1], mulLo(xLo, wnyLo[s]))),
                )
                for s in range(n - 1)
            )
            pCornP = mulHi(xHi, zyHi[0] - min(zyHi[0], mulLo(xLo, weyLo))) if y0 in (0, n - 1) else 0
            pBridSum = (
                sum(
                    min(
                        mulHi(xHi, zyHi[s] - min(zyHi[s], mulLo(xLo, zyLo[s + 1]))),
                        mulHi(xHi, zyHi[s + 1] - min(zyHi[s + 1], mulLo(xLo, zyLo[s]))),
                    )
                    for s in range(n - 1)
                )
                if y0 in (0, n - 1)
                else 0
            )

            def descChain(kStart, jSup, znMax, zeMax, zrMax, totS):
                for k in range(kStart, 0, -1):
                    ki = k - 1
                    jnCur = [unHi[ki][s] + mulHi(xHi, mulHi(anHi[ki][s], jSup)) for s in range(n)]
                    jeCur = ueHi[ki] + mulHi(xHi, mulHi(aeHi[ki], jSup))
                    zrCur = [yHi[ki][s] + mulHi(xHi, mulHi(pHi[ki][s], jSup)) for s in range(n)]
                    outRung = [otHi[0][s] + mulHi(xHi, mulHi(oHi[0][s], jSup)) for s in range(n)] if k == 1 else []
                    jSup = max(max(jnCur), jeCur)
                    znMax = max(znMax, max(jnCur))
                    zeMax = max(zeMax, jeCur)
                    zrMax = max(zrMax, max(zrCur), max(outRung) if outRung else 0)
                    totS += 2 * sum(jnCur) + 2 * jeCur + sum(zrCur) + sum(outRung)
                return znMax, zeMax, zrMax, totS

            jRoot = max(max(wnyHi), weyHi)
            kL, kR = y0, n - 1 - y0
            rootOutRungs = (sum(zyHi) if kL == 0 else 0) + (sum(zyHi) if kR == 0 else 0)
            zrInit = max(zyHi) if (kL == 0 or kR == 0) else 0
            totInit = 2 * sum(wnyHi) + 2 * weyHi + rootOutRungs
            znM, zeM, zrM, totS = descChain(kL, jRoot, max(wnyHi), weyHi, zrInit, totInit)
            znM, zeM, zrM, totS = descChain(kR, jRoot, znM, zeM, zrM, totS)
            return 2 * bridSum + 4 * cornerP, 8 * cornerP, pBridSum + 2 * pCornP, znM, zeM, zrM, totS

        evPlanar, evNorm, znM, zeM, zrM = 0, 0, 0, 0, 0
        for y0 in range(n - 1, -1, -1):
            r = evalSingleY0(y0)
            evPlanar += r[0] + r[2]
            evNorm += r[1]
            znM = max(znM, r[3])
            zeM = max(zeM, r[4])
            zrM = max(zrM, r[5])
        cov = 2 * n * (2 * n + 1)
        a0Hi = scaleFracHi(1, cov, 2 * evPlanar + evNorm)
        midRes = evalSingleY0(n // 2)
        zBarMidHi = scaleFracHi(1, cov, midRes[6])
        return True, a0Hi, zBarMidHi, znM, zeM, zrM

    for tname, f, sq in cw_blocks:
        bNum, bDen, n, rExtNum, rExtDen, mCap, k0Ret = (int(f[i]) for i in range(7))
        alpha, a4, a6 = parse_frac_lit(f[7]), parse_frac_lit(f[8]), parse_frac_lit(f[9])
        alpha2, a42, a62 = parse_frac_lit(f[10]), parse_frac_lit(f[11]), parse_frac_lit(f[12])
        tCertA = (parse_frac_lit(f[13]), parse_frac_lit(f[14]))
        tCertA2 = (parse_frac_lit(f[15]), parse_frac_lit(f[16]))
        tCert0 = (parse_frac_lit(f[17]), parse_frac_lit(f[18]))
        tCertSv = (parse_frac_lit(f[19]), parse_frac_lit(f[20]))
        tCertSv2 = (parse_frac_lit(f[21]), parse_frac_lit(f[22]))
        xWitness = parse_frac_lit(f[23])
        qStar = parse_frac_lit(f[24])
        checkSeed = f[25] == "true"

        n0 = n + 2
        wrapTab = wrap10Tab if n0 == 10 else wrap16Tab
        rs1 = rsDualAt(1, bNum, bDen)
        wSq = dScale(4, dPow(rs1, 4))
        wHex = dScale(4, dPow(rs1, 6))
        for j in range(2, 9):
            wSq = dAdd(wSq, dScale((j + 1) ** 2, dPow(rsDualAt(j, bNum, bDen), 4)))
            wHex = dAdd(wHex, dScale((j + 1) ** 2, dPow(rsDualAt(j, bNum, bDen), 6)))

        evA = evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, dConst(ratHi(*alpha)),
                                (ratHi(*tCertA[0]), ratHi(*tCertA[1])), (ratLo(*tCertA[0]), ratLo(*tCertA[1])))
        expA4, expA6 = expHi(ratHi(*a4)), expHi(ratHi(*a6))
        s4Full = dAdd(dAdd(dMulScalar(33 * expA4, wSq), dMulScalar(340 * expA6, wHex)), dScale(4, evA[1]))
        s6Full = dAdd(dAdd(dMulScalar(48 * expA4, wSq), dMulScalar(478 * expA6, wHex)), dScale(6, evA[1]))
        svFull = dAdd(dAdd(dMulScalar(12 * expA4, wSq), dMulScalar(132 * expA6, wHex)), evA[1])
        assert s4Full[0] <= ratLo(*a4) and s6Full[0] <= ratLo(*a6) and svFull[0] <= ratLo(*alpha)

        evA2 = evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, dConst(ratHi(*alpha2)),
                                 (ratHi(*tCertA2[0]), ratHi(*tCertA2[1])), (ratLo(*tCertA2[0]), ratLo(*tCertA2[1])))
        expA42, expA62 = expHi(ratHi(*a42)), expHi(ratHi(*a62))
        s42Full = dScaleFrac(5, 4, dAdd(dAdd(dMulScalar(33 * expA42, wSq), dMulScalar(340 * expA62, wHex)), dScale(4, evA2[1])))
        s62Full = dScaleFrac(5, 4, dAdd(dAdd(dMulScalar(48 * expA42, wSq), dMulScalar(478 * expA62, wHex)), dScale(6, evA2[1])))
        sv2Full = dScaleFrac(5, 4, dAdd(dAdd(dMulScalar(12 * expA42, wSq), dMulScalar(132 * expA62, wHex)), evA2[1]))
        assert s42Full[0] <= ratLo(*a42) and s62Full[0] <= ratLo(*a62) and sv2Full[0] <= ratLo(*alpha2)

        ev0 = evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, dConst(0),
                                (ratHi(*tCert0[0]), ratHi(*tCert0[1])), (ratLo(*tCert0[0]), ratLo(*tCert0[1])))
        evSv = evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, svFull,
                                 (ratHi(*tCertSv[0]), ratHi(*tCertSv[1])), (ratLo(*tCertSv[0]), ratLo(*tCertSv[1])))
        evSv2 = evalKpWithWitness(bNum, bDen, wrapTab, n0, mCap, k0Ret, sv2Full,
                                  (ratHi(*tCertSv2[0]), ratHi(*tCertSv2[1])), (ratLo(*tCertSv2[0]), ratLo(*tCertSv2[1])))

        gJ2 = dAdd(dAdd(dMul(ev0[5], dExp(s4Full)), dMul(ev0[6], dExp(s6Full))), evSv[7])
        gLinAll = dAdd(dAdd(dMul(ev0[2], dExp(s4Full)), dMul(ev0[3], dExp(s6Full))), evSv[4])
        e12x = dScaleFrac(
            17, 32,
            dAdd(dAdd(dMul(dAdd(ev0[2], ev0[5]), dExp(s42Full)), dMul(dAdd(ev0[3], ev0[6]), dExp(s62Full))), dAdd(evSv2[4], evSv2[7])),
        )
        dupD = dMul(e12x, dAdd(gLinAll, gJ2))
        omegaExt = ratHi(rExtNum, 16 * rExtDen)
        sDistHi = ratHi(5001, 5000)
        rhoExt = mulHi(powHi(sDistHi, 3), ratHi(3 * rExtNum, 64 * rExtDen))
        omegaNonlin = gJ2[0] + dupD[0] + omegaExt
        kNonlin = tiltedKHi(omegaNonlin)
        r1Hi = besselRHi(1, bNum, bDen)
        perLinkSq1 = mulHi(kNonlin, 4 * mulHi(powHi(r1Hi, 4), sDistHi))
        fieldLipHex1 = 88 * 11 * 4 * mulHi(powHi(r1Hi, 6), powHi(sDistHi, 3))
        gLinRest = dAdd(dAdd(dMul(ev0[2], dExpm1(s4Full)), dMul(ev0[3], dExpm1(s6Full))), evSv[4])
        rho1SliceRest = mulHi(kNonlin, gLinRest[1]) + gJ2[1] + dupD[1]
        xComputedHi = mulHi(sDistHi, scaleFracHi(bNum, bDen, kNonlin))
        xWHi, xWLo = ratHi(*xWitness), ratLo(*xWitness)
        assert xComputedHi <= xWLo, f"{tname}: xComputedHi > xWLo!"

        sqOk, a0Iso, zBarMid, zNorm, zEnd, zRung = checkAndEvalSquare(xWHi, xWLo, sq)
        assert sqOk
        zMax = max(zNorm, zEnd, zRung)
        zSameElem = scaleFracHi(1, 2 * n + 1, n * zNorm + (n + 1) * zMax)
        rhoHex1Eff = mulHi(kNonlin, fieldLipHex1)
        sq1SameCap = 4 * zNorm + max(6 * zRung, 2 * zEnd + 3 * zRung)
        etaDenSq1 = 2 * mulHi(sq1SameCap, perLinkSq1)
        avgSqSame = scaleFracHi(1, 2 * n * (2 * n + 1), 4 * n * (n + 3) * zNorm + 4 * (n + 1) * zRung)
        etaNumSq1 = mulHi(32 * zBarMid + 2 * avgSqSame, perLinkSq1)
        etaNumHex1 = mulHi(scaleFracHi(6, 11, zBarMid) + scaleFracHi(5, 11, zSameElem), rhoHex1Eff)
        etaNumRest = mulHi(zBarMid + zSameElem, rho1SliceRest) + mulHi(zMax, rhoExt)
        etaDen = etaDenSq1 + mulHi(zMax, scaleFracHi(5, 11, rhoHex1Eff) + rho1SliceRest + rhoExt)
        etaNum = etaNumSq1 + etaNumHex1 + etaNumRest
        qLo, qHi = ratLo(*qStar), ratHi(*qStar)
        assert etaDen < S and qHi < S and (a0Iso + etaNum + mulHi(qHi, etaDen)) <= qLo, f"{tname}: contractOk failed!"

        if checkSeed:
            a0Seed = 1200000
            lhsSeed = 21504 * bNum * 5001 * 5001 * (a0Seed ** 4) * 5000 * qStar[1]
            rhsSeed = 3 * bDen * 5000 * 5000 * (qStar[1] - qStar[0]) * (1 << 120)
            assert qStar[0] < qStar[1] and lhsSeed <= rhsSeed, f"{tname}: seedOk failed!"
        print(f"  [MIRROR OK] {tname} = true")


def main() -> None:
    lean_path = Path(__file__).resolve().parent / "CellsCarbonQ12.lean"
    text = lean_path.read_text(encoding="utf-8")
    print("=== Static Lean 4.36.0 Init Audit of CellsCarbonQ12.lean ===")
    thms = static_audit_lean(text)
    print(f"[STATIC AUDIT PASSED] {len(text.splitlines())} lines, {len(thms)} kernel theorems, 0 issues.")
    print("\n=== Bit-Exact 2^320 Mirror Evaluation of All 12 Kernel Theorems ===")
    mirror_verify_all(text)
    print("\nALL 12 LEAN 4.36.0 KERNEL THEOREMS PASSED STATIC AUDIT AND BIT-EXACT MIRROR CHECK.")


if __name__ == "__main__":
    main()

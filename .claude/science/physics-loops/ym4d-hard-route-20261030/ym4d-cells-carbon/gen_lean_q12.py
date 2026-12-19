#!/usr/bin/env python3
"""
gen_lean_q12.py
---------------
Generates standalone Lean 4.36.0 (`import Init` only, zero `native_decide`) certificate file
`CellsCarbonQ12.lean` from `q12_certificates.json`, using 2^160 dyadic directed-rounding
`Nat` and `Dual` arithmetic.

Every recursive function is a top-level structural `def` (zero `let rec`, zero `WellFounded`),
every binder has an explicit type annotation, and only `--` single-line comments are used.
"""

import json
from pathlib import Path


LEAN_PREAMBLE = """import Init

-- Standalone Lean 4.36.0 kernel certificates for FINISH row 2092 (agy Q12, Carbon).
-- Pure Init arithmetic: 2^320 dyadic directed-rounding Nat and Dual numbers.
-- Rules enforced: import Init only, kernel decide only, explicit binder types on all binders,
-- top-level structural recursion only, single-line comments only.

namespace YM4D.CellsCarbonQ12

structure FracLit where
  num : Nat
  den : Nat

structure Dual where
  val : Nat
  der : Nat

structure SignedPolyTerm where
  deg : Nat
  pos : Nat
  neg : Nat

structure Coord3 where
  x : Nat
  y : Nat
  z : Nat

structure HexItem where
  edges : List Nat
  verts : List Nat

def leB (a : Nat) (b : Nat) : Bool := decide (a ≤ b)
def ltB (a : Nat) (b : Nat) : Bool := decide (a < b)
def eqB (a : Nat) (b : Nat) : Bool := decide (a = b)

def maxN (a : Nat) (b : Nat) : Nat := if leB a b then b else a
def minN (a : Nat) (b : Nat) : Nat := if leB a b then a else b
def absDiff (a : Nat) (b : Nat) : Nat := if leB b a then a - b else b - a

def S : Nat := 1 <<< 320

def ratHi (p : Nat) (q : Nat) : Nat := (p * S + q - 1) / q
def ratLo (p : Nat) (q : Nat) : Nat := (p * S) / q

def fHi (f : FracLit) : Nat := ratHi f.num f.den
def fLo (f : FracLit) : Nat := ratLo f.num f.den
def fPos (f : FracLit) : Bool := ltB 0 f.den

def listPos : List FracLit → Bool
  | [] => true
  | x :: xs => fPos x && listPos xs

def listListPos : List (List FracLit) → Bool
  | [] => true
  | r :: rs => listPos r && listListPos rs

def nthNat : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, k + 1 => nthNat xs k

def nthListNat : List (List Nat) → Nat → List Nat
  | [], _ => []
  | x :: _, 0 => x
  | _ :: xs, k + 1 => nthListNat xs k

def revPolyAcc : List (List SignedPolyTerm) → List (List SignedPolyTerm) → List (List SignedPolyTerm)
  | [], acc => acc
  | x :: xs, acc => revPolyAcc xs (x :: acc)

def mapHi : List FracLit → List Nat
  | [] => []
  | x :: xs => fHi x :: mapHi xs

def mapLo : List FracLit → List Nat
  | [] => []
  | x :: xs => fLo x :: mapLo xs

def mapListHi : List (List FracLit) → List (List Nat)
  | [] => []
  | r :: rs => mapHi r :: mapListHi rs

def mapListLo : List (List FracLit) → List (List Nat)
  | [] => []
  | r :: rs => mapLo r :: mapListLo rs

def maxListNat : List Nat → Nat
  | [] => 0
  | x :: xs => maxN x (maxListNat xs)

def sumListNat : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumListNat xs

def lenNat : List Nat → Nat
  | [] => 0
  | _ :: xs => 1 + lenNat xs

def allIdxAux (n : Nat) (pred : Nat → Bool) : Nat → Bool
  | 0 => true
  | rem + 1 => pred (n - (rem + 1)) && allIdxAux n pred rem

def allRange (n : Nat) (pred : Nat → Bool) : Bool :=
  allIdxAux n pred n

def buildListAux (n : Nat) (fn : Nat → Nat) : Nat → List Nat
  | 0 => []
  | rem + 1 => fn (n - (rem + 1)) :: buildListAux n fn rem

def buildList (n : Nat) (fn : Nat → Nat) : List Nat :=
  buildListAux n fn n

def mulHi (a : Nat) (b : Nat) : Nat := (a * b + S - 1) >>> 320
def mulLo (a : Nat) (b : Nat) : Nat := (a * b) >>> 320
def scaleFracHi (p : Nat) (q : Nat) (a : Nat) : Nat := (p * a + q - 1) / q
def divHi (aHi : Nat) (bLo : Nat) : Nat := (aHi * S + bLo - 1) / bLo

def inv1MinusHi (xHi : Nat) : Nat :=
  if ltB xHi S then (S * S + (S - xHi) - 1) / (S - xHi) else 0

def powHi (a : Nat) : Nat → Nat
  | 0 => S
  | k + 1 => mulHi a (powHi a k)

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def expLoop (x : Nat) : Nat → Nat → Nat → Nat → Nat
  | 0, k, term, acc =>
      let tNext : Nat := scaleFracHi 1 k (mulHi term x)
      acc + scaleFracHi 25 21 tNext
  | rem + 1, k, term, acc =>
      let tNext : Nat := scaleFracHi 1 k (mulHi term x)
      expLoop x rem (k + 1) tNext (acc + tNext)

def expHi (x : Nat) : Nat := expLoop x 23 1 S S
def expm1Hi (x : Nat) : Nat := expLoop x 23 1 S 0
def expm1mXHi (x : Nat) : Nat := expLoop x 22 2 x 0

def inv4Sqrt3Hi : Nat := ratHi 153 1060

def tiltedKHi (omHi : Nat) : Nat :=
  let e2 : Nat := expHi (2 * omHi)
  let em1 : Nat := expm1Hi (2 * omHi)
  scaleFracHi 1 8 (e2 + S) + mulHi (mulHi e2 em1) inv4Sqrt3Hi

def dConst (v : Nat) : Dual := ⟨v, 0⟩
def dAdd (a : Dual) (b : Dual) : Dual := ⟨a.val + b.val, a.der + b.der⟩
def dScale (c : Nat) (a : Dual) : Dual := ⟨c * a.val, c * a.der⟩
def dScaleFrac (p : Nat) (q : Nat) (a : Dual) : Dual :=
  ⟨scaleFracHi p q a.val, scaleFracHi p q a.der⟩
def dMulScalar (cHi : Nat) (d : Dual) : Dual :=
  ⟨mulHi cHi d.val, mulHi cHi d.der⟩
def dMul (a : Dual) (b : Dual) : Dual :=
  ⟨mulHi a.val b.val, mulHi a.val b.der + mulHi a.der b.val⟩

def dPow (a : Dual) (n : Nat) : Dual :=
  match n with
  | 0 => ⟨S, 0⟩
  | m + 1 =>
      let pm : Nat := powHi a.val m
      ⟨mulHi a.val pm, n * mulHi pm a.der⟩

def dExp (a : Dual) : Dual :=
  let ev : Nat := expHi a.val
  ⟨ev, mulHi ev a.der⟩

def dExpm1 (a : Dual) : Dual :=
  let ev : Nat := expHi a.val
  let em1 : Nat := expm1Hi a.val
  ⟨em1, mulHi ev a.der⟩

def dExpm1mX (a : Dual) : Dual :=
  let em1 : Nat := expm1Hi a.val
  let em1x : Nat := expm1mXHi a.val
  ⟨em1x, mulHi em1 a.der⟩

def dInv1Minus (a : Dual) : Dual :=
  let inv : Nat := inv1MinusHi a.val
  ⟨inv, mulHi (mulHi inv inv) a.der⟩

def besselNumLoop (u2Hi : Nat) (j : Nat) : Nat → Nat → Nat → Nat → Nat
  | 0, k, term, acc =>
      let tNext : Nat := scaleFracHi 1 (k * (k + j + 1)) (mulHi term u2Hi)
      acc + scaleFracHi 100 99 tNext
  | rem + 1, k, term, acc =>
      let tNext : Nat := scaleFracHi 1 (k * (k + j + 1)) (mulHi term u2Hi)
      besselNumLoop u2Hi j rem (k + 1) tNext (acc + tNext)

def besselDenLoop (u2Lo : Nat) : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, acc => acc
  | rem + 1, k, term, acc =>
      let tNext : Nat := (mulLo term u2Lo) / (k * (k + 1))
      besselDenLoop u2Lo rem (k + 1) tNext (acc + tNext)

def besselRHiRaw (j : Nat) (bNum : Nat) (bDen : Nat) : Nat :=
  let uHi : Nat := ratHi bNum (2 * bDen)
  let u2Hi : Nat := mulHi uHi uHi
  let t0Hi : Nat := scaleFracHi 1 (fact (j + 1)) (powHi uHi (j + 1))
  let numHi : Nat := besselNumLoop u2Hi j 24 1 t0Hi t0Hi
  let uLo : Nat := ratLo bNum (2 * bDen)
  let u2Lo : Nat := mulLo uLo uLo
  let denLo : Nat := besselDenLoop u2Lo 24 1 uLo uLo
  divHi numHi denLo

def besselRHi (j : Nat) (bNum : Nat) (bDen : Nat) : Nat :=
  let base : Nat := besselRHiRaw j bNum bDen
  if eqB j 7 || eqB j 8 then base + ratHi 1 1000000000 else base

def besselR1Lo (bNum : Nat) (bDen : Nat) : Nat :=
  ratLo (bNum * (12 * bDen * bDen - bNum * bNum)) (48 * bDen * bDen * bDen)

-- Section 1: Chebyshev U_j Multi-Strand Factorial Weights & Bessel Tail Bounds.
def chebAbsCoeff : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ => 0
  | 1, 1 => 2
  | 1, _ => 0
  | j + 2, s =>
      let t1 : Nat := match s with | 0 => 0 | s1 + 1 => 2 * chebAbsCoeff (j + 1) s1
      t1 + chebAbsCoeff j s

def wJsSumAux (j : Nat) (minS : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | sRem + 1, acc =>
      let s : Nat := sRem
      let addTerm : Nat :=
        if leB minS s then
          (j + 1) * chebAbsCoeff j s * fact s * (4 ^ (j - s))
        else 0
      wJsSumAux j minS sRem (acc + addTerm)

def wJsSumNum (j : Nat) (minS : Nat) : Nat := wJsSumAux j minS (j + 1) 0
def wJsDen (j : Nat) : Nat := 4 ^ j

def checkSqrt3AndTails : Bool :=
  ltB (265 * 265) (3 * 153 * 153) &&
  eqB (2 * wJsSumNum 2 0) (9 * wJsDen 2) &&
  eqB (wJsSumNum 3 3) (3 * wJsDen 3) &&
  eqB (wJsSumNum 7 0) (571 * wJsDen 7) &&
  eqB (4 * wJsSumNum 8 0) (9531 * wJsDen 8) &&
  let r9 : Nat := besselRHiRaw 9 3 5
  let r10 : Nat := besselRHiRaw 10 3 5
  let oddTailHi : Nat := scaleFracHi (100 * 9 * wJsSumNum 9 0) (97 * wJsDen 9) r9
  let oddCapLo : Nat := (7 * wJsSumNum 7 0 * ratLo 1 1000000000) / wJsDen 7
  let evenTailHi : Nat := scaleFracHi (100 * 10 * wJsSumNum 10 0) (97 * wJsDen 10) r10
  let evenCapLo : Nat := (8 * wJsSumNum 8 0 * ratLo 1 1000000000) / wJsDen 8
  ltB oddTailHi oddCapLo && ltB evenTailHi evenCapLo

theorem sqrt3_and_bessel_tails_ok : checkSqrt3AndTails = true := by decide +kernel
#print axioms sqrt3_and_bessel_tails_ok

-- Section 2: Bass-Chebyshev Walk Tables, Torus Wrap Tables, and Return Caps M_4=20, M_7=1160.
def sWalkInner (fk : Nat) (ax : Nat) (ay : Nat) (az : Nat) (m : Nat) (i : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | jRem + 1, acc =>
      let j : Nat := jRem
      let l : Nat := m - i - j
      let denom : Nat := fact (ax + i) * fact i * fact (ay + j) * fact j * fact (az + l) * fact l
      sWalkInner fk ax ay az m i jRem (acc + fk / denom)

def sWalkOuter (fk : Nat) (ax : Nat) (ay : Nat) (az : Nat) (m : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | iRem + 1, acc =>
      let i : Nat := iRem
      let sub : Nat := sWalkInner fk ax ay az m i (m - i + 1) 0
      sWalkOuter fk ax ay az m iRem (acc + sub)

def sWalkAbs (k : Nat) (ax : Nat) (ay : Nat) (az : Nat) : Nat :=
  let sumAbs : Nat := ax + ay + az
  if ltB k sumAbs then 0
  else
    let rem : Nat := k - sumAbs
    if eqB (rem % 2) 0 then
      sWalkOuter (fact k) ax ay az (rem / 2) (rem / 2 + 1) 0
    else 0

def evalSignedPolyAux (ax : Nat) (ay : Nat) (az : Nat) : List SignedPolyTerm → Nat → Nat → Nat
  | [], pAcc, nAcc => pAcc - nAcc
  | t :: ts, pAcc, nAcc =>
      let sw : Nat := sWalkAbs t.deg ax ay az
      evalSignedPolyAux ax ay az ts (pAcc + t.pos * sw) (nAcc + t.neg * sw)

def shiftPoly : List SignedPolyTerm → List SignedPolyTerm
  | [] => []
  | t :: ts => ⟨t.deg + 1, t.pos, t.neg⟩ :: shiftPoly ts

def scaleNeg5Poly : List SignedPolyTerm → List SignedPolyTerm
  | [] => []
  | t :: ts => ⟨t.deg, 5 * t.neg, 5 * t.pos⟩ :: scaleNeg5Poly ts

def coeffAtDeg : Nat → List SignedPolyTerm → Nat × Nat
  | _, [] => (0, 0)
  | d, t :: ts =>
      let rest : Nat × Nat := coeffAtDeg d ts
      if eqB t.deg d then (t.pos + rest.1, t.neg + rest.2) else rest

def compactPolyAux (raw : List SignedPolyTerm) : Nat → List SignedPolyTerm
  | 0 =>
      let c0 : Nat × Nat := coeffAtDeg 0 raw
      if eqB c0.1 c0.2 then []
      else if leB c0.2 c0.1 then [⟨0, c0.1 - c0.2, 0⟩]
      else [⟨0, 0, c0.2 - c0.1⟩]
  | d + 1 =>
      let cd : Nat × Nat := coeffAtDeg (d + 1) raw
      let tail : List SignedPolyTerm := compactPolyAux raw d
      if eqB cd.1 cd.2 then tail
      else if leB cd.2 cd.1 then ⟨d + 1, cd.1 - cd.2, 0⟩ :: tail
      else ⟨d + 1, 0, cd.2 - cd.1⟩ :: tail

def buildRPolyList : Nat → List (List SignedPolyTerm)
  | 0 => [[⟨0, 2, 0⟩]]
  | 1 => [[⟨1, 1, 0⟩], [⟨0, 2, 0⟩]]
  | n + 2 =>
      let prev : List (List SignedPolyTerm) := buildRPolyList (n + 1)
      match prev with
      | p1 :: p2 :: _ =>
          let cur : List SignedPolyTerm := compactPolyAux (shiftPoly p1 ++ scaleNeg5Poly p2) (n + 2)
          cur :: prev
      | _ => prev

def buildPPolyList : Nat → List (List SignedPolyTerm)
  | 0 => [[⟨0, 1, 0⟩]]
  | 1 => [[⟨1, 1, 0⟩], [⟨0, 1, 0⟩]]
  | 2 => [[⟨2, 1, 0⟩, ⟨0, 0, 6⟩], [⟨1, 1, 0⟩], [⟨0, 1, 0⟩]]
  | n + 3 =>
      let prev : List (List SignedPolyTerm) := buildPPolyList (n + 2)
      match prev with
      | p1 :: p2 :: _ =>
          let cur : List SignedPolyTerm := compactPolyAux (shiftPoly p1 ++ scaleNeg5Poly p2) (n + 3)
          cur :: prev
      | _ => prev

def buildU5PolyList : Nat → List (List SignedPolyTerm)
  | 0 => [[⟨0, 1, 0⟩]]
  | 1 => [[⟨1, 1, 0⟩], [⟨0, 1, 0⟩]]
  | n + 2 =>
      let prev : List (List SignedPolyTerm) := buildU5PolyList (n + 1)
      match prev with
      | p1 :: p2 :: _ =>
          let cur : List SignedPolyTerm := compactPolyAux (shiftPoly p1 ++ scaleNeg5Poly p2) (n + 2)
          cur :: prev
      | _ => prev

def nthPoly : List (List SignedPolyTerm) → Nat → List SignedPolyTerm
  | [], _ => []
  | p :: _, 0 => p
  | _ :: ps, k + 1 => nthPoly ps k

def rPolyTab36 : List (List SignedPolyTerm) := revPolyAcc (buildRPolyList 36) []
def pPolyTab25 : List (List SignedPolyTerm) := revPolyAcc (buildPPolyList 25) []
def u5PolyTab7 : List (List SignedPolyTerm) := revPolyAcc (buildU5PolyList 7) []

def cntTarget (l : Nat) (ax : Nat) (ay : Nat) (az : Nat) : Nat :=
  let base : Nat := evalSignedPolyAux ax ay az (nthPoly rPolyTab36 l) 0 0
  if eqB ax 0 && eqB ay 0 && eqB az 0 then base + 4 else base

def qRetAt (n : Nat) (xOff : Nat) (y : Nat) (z : Nat) : Nat :=
  let ax : Nat := absDiff xOff n
  let ax1 : Nat := absDiff (xOff + 1) n
  let v1 : Nat := evalSignedPolyAux ax y z (nthPoly u5PolyTab7 n) 0 0
  let v2 : Nat := evalSignedPolyAux ax1 y z (nthPoly u5PolyTab7 (n - 1)) 0 0
  v1 - v2

def maxQRetLoopZ (n : Nat) (xOff : Nat) (ax : Nat) (y : Nat) : Nat → Nat → Nat
  | 0, bZ => bZ
  | zr + 1, bZ =>
      let z : Nat := zr
      let v : Nat := if leB (ax + y + z) n then qRetAt n xOff y z else 0
      maxQRetLoopZ n xOff ax y zr (maxN bZ v)

def maxQRetLoopY (n : Nat) (xOff : Nat) (ax : Nat) : Nat → Nat → Nat
  | 0, bY => bY
  | yr + 1, bY =>
      let y : Nat := yr
      maxQRetLoopY n xOff ax yr (maxQRetLoopZ n xOff ax y (y + 1) bY)

def maxQRetLoopX (n : Nat) : Nat → Nat → Nat
  | 0, best => best
  | xr + 1, best =>
      let xOff : Nat := xr
      let ax : Nat := absDiff xOff n
      maxQRetLoopX n xr (maxQRetLoopY n xOff ax (n + 1) best)

def maxQRet (n : Nat) : Nat := maxQRetLoopX n (2 * n + 1) 0
"""


def fmt_frac_lean(pair: list[int]) -> str:
    return f"⟨{pair[0]}, {pair[1]}⟩"


def fmt_frac_list_lean(lst: list[list[int]]) -> str:
    return "[" + ", ".join(fmt_frac_lean(p) for p in lst) + "]"


def generate_lean() -> None:
    here = Path(__file__).resolve().parent
    cert_path = here / "q12_certificates.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))

    wt = data["walk_tables"]
    cyc_list = [wt["cyc_z3"][str(l)] for l in range(4, 38, 2)]
    wrap10_list = [wt["wrap10"][str(l)] for l in range(4, 38, 2)]
    wrap16_list = [wt["wrap16"][str(l)] for l in range(4, 38, 2)]
    arc_list = [wt["arc_tab"][str(l)] for l in range(3, 27, 2)]

    lines = [LEAN_PREAMBLE.rstrip()]

    lines.append("")
    lines.append(f"def cycZ3Tab : List Nat := [{', '.join(str(x) for x in cyc_list)}]")
    lines.append(f"def wrap10Tab : List Nat := [{', '.join(str(x) for x in wrap10_list)}]")
    lines.append(f"def wrap16Tab : List Nat := [{', '.join(str(x) for x in wrap16_list)}]")
    lines.append(f"def arcTab : List Nat := [{', '.join(str(x) for x in arc_list)}]")
    lines.append(
        """
def nbTo (l : Nat) (ax : Nat) (ay : Nat) (az : Nat) : Nat :=
  evalSignedPolyAux ax ay az (nthPoly pPolyTab25 l) 0 0

def wrap1AxSum (l : Nat) (per : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | mRem + 1, acc =>
      let m : Nat := mRem + 1
      wrap1AxSum l per mRem (acc + 2 * cntTarget l (m * per) 0 0)

def wrap1AxMax (l : Nat) (n0 : Nat) : Nat → Nat → Nat
  | 0, best => best
  | kRem + 1, best =>
      let per : Nat := n0 + 2 * kRem
      let v : Nat := if leB per l then wrap1AxSum l per (l / per) 0 else 0
      wrap1AxMax l n0 kRem (maxN best v)

def wrap2AxInnerM2 (l : Nat) (p1 : Nat) (p2 : Nat) (m1 : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | m2Rem + 1, acc =>
      let m2 : Nat := m2Rem + 1
      wrap2AxInnerM2 l p1 p2 m1 m2Rem (acc + cntTarget l (m1 * p1) (m2 * p2) 0)

def wrap2AxInnerM1 (l : Nat) (n0 : Nat) (p1 : Nat) (p2 : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | m1Rem + 1, acc =>
      let m1 : Nat := m1Rem + 1
      let sub : Nat := wrap2AxInnerM2 l p1 p2 m1 ((l - m1 * p1) / p2) 0
      wrap2AxInnerM1 l n0 p1 p2 m1Rem (acc + sub)

def wrap2AxMaxP2 (l : Nat) (n0 : Nat) (p1 : Nat) : Nat → Nat → Nat
  | 0, best => best
  | k2Rem + 1, best =>
      let p2 : Nat := n0 + 2 * k2Rem
      let v : Nat :=
        if leB (p1 + p2) l then wrap2AxInnerM1 l n0 p1 p2 ((l - n0) / p1) 0 else 0
      wrap2AxMaxP2 l n0 p1 k2Rem (maxN best v)

def wrap2AxMaxP1 (l : Nat) (n0 : Nat) : Nat → Nat → Nat
  | 0, best => best
  | k1Rem + 1, best =>
      let p1 : Nat := n0 + 2 * k1Rem
      let v : Nat :=
        if leB (p1 + n0) l then wrap2AxMaxP2 l n0 p1 ((l - p1 - n0) / 2 + 1) 0 else 0
      wrap2AxMaxP1 l n0 k1Rem (maxN best v)

def wrap3AxGo3 (l : Nat) (n0 : Nat) (p1 : Nat) (p2 : Nat) : Nat → Nat → Nat
  | 0, b3 => b3
  | r3 + 1, b3 =>
      let p3 : Nat := n0 + 2 * r3
      let v : Nat := if leB (p1 + p2 + p3) l then cntTarget l p1 p2 p3 else 0
      wrap3AxGo3 l n0 p1 p2 r3 (maxN b3 v)

def wrap3AxGo2 (l : Nat) (n0 : Nat) (nSteps : Nat) (p1 : Nat) : Nat → Nat → Nat
  | 0, b2 => b2
  | r2 + 1, b2 =>
      let p2 : Nat := n0 + 2 * r2
      wrap3AxGo2 l n0 nSteps p1 r2 (wrap3AxGo3 l n0 p1 p2 nSteps b2)

def wrap3AxGo1 (l : Nat) (n0 : Nat) (nSteps : Nat) : Nat → Nat → Nat
  | 0, b1 => b1
  | r1 + 1, b1 =>
      let p1 : Nat := n0 + 2 * r1
      wrap3AxGo1 l n0 nSteps r1 (wrap3AxGo2 l n0 nSteps p1 nSteps b1)

def wrap3AxMax (l : Nat) (n0 : Nat) : Nat :=
  if ltB l (3 * n0) then 0
  else
    let nSteps : Nat := (l - 3 * n0) / 2 + 1
    wrap3AxGo1 l n0 nSteps nSteps 0

def wrapCountAt (l : Nat) (n0 : Nat) : Nat :=
  if ltB l n0 then 0
  else
    let s1 : Nat := 3 * wrap1AxMax l n0 ((l - n0) / 2 + 1) 0
    let s2 : Nat :=
      if leB (2 * n0) l then 12 * wrap2AxMaxP1 l n0 ((l - 2 * n0) / 2 + 1) 0 else 0
    let s3 : Nat := 8 * wrap3AxMax l n0
    s1 + s2 + s3

def arcWrap1Max (l : Nat) : Nat → Nat → Nat
  | 0, best => best
  | r + 1, best =>
      let p1 : Nat := 10 + 2 * r
      let v : Nat :=
        if leB p1 (l + 1) then nbTo l (p1 - 1) 0 0 + nbTo l (p1 + 1) 0 0 else 0
      arcWrap1Max l r (maxN best v)

def arcWrap2Max (l : Nat) : Nat → Nat → Nat
  | 0, best => best
  | r + 1, best =>
      let p2 : Nat := 10 + 2 * r
      let v : Nat := if ltB p2 l then nbTo l 1 p2 0 else 0
      arcWrap2Max l r (maxN best v)

def arcCountAt (l : Nat) : Nat :=
  let base : Nat := nbTo l 1 0 0
  let w1 : Nat := if leB 9 l then arcWrap1Max l ((l + 1 - 10) / 2 + 1) 0 else 0
  let w2 : Nat := if leB 11 l then 4 * arcWrap2Max l ((l - 10) / 2 + 1) 0 else 0
  base + w1 + w2

def checkWalkTablesAndReturnCaps : Bool :=
  allRange 17 (fun (idx : Nat) =>
    let l : Nat := 4 + 2 * idx
    eqB (cntTarget l 0 0 0) (nthNat cycZ3Tab idx) &&
    eqB (wrapCountAt l 10) (nthNat wrap10Tab idx) &&
    eqB (wrapCountAt l 16) (nthNat wrap16Tab idx)) &&
  allRange 12 (fun (idx : Nat) =>
    let l : Nat := 3 + 2 * idx
    eqB (arcCountAt l) (nthNat arcTab idx)) &&
  eqB (maxQRet 4) 20 &&
  eqB (maxQRet 7) 1160

theorem walk_tables_and_return_caps_ok : checkWalkTablesAndReturnCaps = true := by decide +kernel
#print axioms walk_tables_and_return_caps_ok

-- Section 3: Kernel Check of L=8 Chord Split (48 vs 2244), Incompatibility (33, 340, 48, 478),
-- and Minimal-Period (N=4, L=6) Torus Adaptive Event Counts.
def oppDir : Nat → Nat
  | 0 => 1
  | 1 => 0
  | 2 => 3
  | 3 => 2
  | 4 => 5
  | _ => 4

def stepCoord (px : Nat) (py : Nat) (pz : Nat) (d : Nat) : Coord3 :=
  match d with
  | 0 => ⟨px + 1, py, pz⟩
  | 1 => ⟨px - 1, py, pz⟩
  | 2 => ⟨px, py + 1, pz⟩
  | 3 => ⟨px, py - 1, pz⟩
  | 4 => ⟨px, py, pz + 1⟩
  | _ => ⟨px, py, pz - 1⟩

def encVert (x : Nat) (y : Nat) (z : Nat) : Nat := (x * 32 + y) * 32 + z

def encEdge (u : Nat) (v : Nat) : Nat :=
  if leB u v then u * 32768 + v else v * 32768 + u

def memNat (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => eqB x y || memNat x ys

def insUniq (x : Nat) (xs : List Nat) : List Nat :=
  if memNat x xs then xs else x :: xs

def countInducedEdges : List Nat → List Nat → Nat
  | [], _ => 0
  | v :: vs, allV =>
      let z : Nat := v % 32
      let y : Nat := (v / 32) % 32
      let x : Nat := v / 1024
      let c1 : Nat := if memNat (encVert (x + 1) y z) allV then 1 else 0
      let c2 : Nat := if memNat (encVert x (y + 1) z) allV then 1 else 0
      let c3 : Nat := if memNat (encVert x y (z + 1)) allV then 1 else 0
      c1 + c2 + c3 + countInducedEdges vs allV

structure StepState where
  nx : Nat
  ny : Nat
  nz : Nat
  vNext : List Nat
  eNext : List Nat

def prepStep (px : Nat) (py : Nat) (pz : Nat) (uCode : Nat)
    (vSet : List Nat) (eSet : List Nat) (d : Nat) : StepState :=
  let nxt : Coord3 := stepCoord px py pz d
  let vCode : Nat := encVert nxt.x nxt.y nxt.z
  ⟨nxt.x, nxt.y, nxt.z, insUniq vCode vSet, insUniq (encEdge uCode vCode) eSet⟩

def dfs8Walks : Nat → Nat → Nat → Nat → Nat → List Nat → List Nat → Nat × Nat
  | 0, px, py, pz, ld, vSet, eSet =>
      if eqB px 10 && eqB py 10 && eqB pz 10 && !(eqB ld 1) then
        let ind : Nat := countInducedEdges vSet vSet
        let gt2 : Nat := if ltB (lenNat eSet + 2) ind then 6 else 0
        (6, gt2)
      else (0, 0)
  | rem + 1, px, py, pz, ld, vSet, eSet =>
      let dist : Nat := absDiff px 10 + absDiff py 10 + absDiff pz 10
      if ltB (rem + 1) dist then (0, 0)
      else
        let uCode : Nat := encVert px py pz
        let s0 : StepState := prepStep px py pz uCode vSet eSet 0
        let s1 : StepState := prepStep px py pz uCode vSet eSet 1
        let s2 : StepState := prepStep px py pz uCode vSet eSet 2
        let s3 : StepState := prepStep px py pz uCode vSet eSet 3
        let s4 : StepState := prepStep px py pz uCode vSet eSet 4
        let s5 : StepState := prepStep px py pz uCode vSet eSet 5
        let r0 : Nat × Nat := if eqB 0 (oppDir ld) then (0, 0) else dfs8Walks rem s0.nx s0.ny s0.nz 0 s0.vNext s0.eNext
        let r1 : Nat × Nat := if eqB 1 (oppDir ld) then (0, 0) else dfs8Walks rem s1.nx s1.ny s1.nz 1 s1.vNext s1.eNext
        let r2 : Nat × Nat := if eqB 2 (oppDir ld) then (0, 0) else dfs8Walks rem s2.nx s2.ny s2.nz 2 s2.vNext s2.eNext
        let r3 : Nat × Nat := if eqB 3 (oppDir ld) then (0, 0) else dfs8Walks rem s3.nx s3.ny s3.nz 3 s3.vNext s3.eNext
        let r4 : Nat × Nat := if eqB 4 (oppDir ld) then (0, 0) else dfs8Walks rem s4.nx s4.ny s4.nz 4 s4.vNext s4.eNext
        let r5 : Nat × Nat := if eqB 5 (oppDir ld) then (0, 0) else dfs8Walks rem s5.nx s5.ny s5.nz 5 s5.vNext s5.eNext
        (r0.1 + r1.1 + r2.1 + r3.1 + r4.1 + r5.1, r0.2 + r1.2 + r2.2 + r3.2 + r4.2 + r5.2)

def checkChord8Split : Bool :=
  let v0 : Nat := encVert 10 10 10
  let v1 : Nat := encVert 11 10 10
  let res : Nat × Nat := dfs8Walks 7 11 10 10 0 [v1, v0] [encEdge v0 v1]
  eqB res.1 4584 && eqB (res.2 / 2) 48

theorem chord8_split_ok : checkChord8Split = true := by decide +kernel
#print axioms chord8_split_ok

def subsetNat : List Nat → List Nat → Bool
  | [], _ => true
  | x :: xs, b => memNat x b && subsetNat xs b

def eqSetNat (a : List Nat) (b : List Nat) : Bool :=
  eqB (lenNat a) (lenNat b) && subsetNat a b

def memSetList (s : List Nat) : List (List Nat) → Bool
  | [] => false
  | y :: ys => eqSetNat s y || memSetList s ys

def intersectsNat : List Nat → List Nat → Bool
  | [], _ => false
  | x :: xs, b => memNat x b || intersectsNat xs b

def countTouching (target : List Nat) : List (List Nat) → Nat
  | [] => 0
  | s :: ss => (if intersectsNat s target then 1 else 0) + countTouching target ss

def buildSqGoZ (x : Nat) (y : Nat) : Nat → List (List Nat) → List (List Nat)
  | 0, aZ => aZ
  | zr + 1, aZ =>
      let z : Nat := 7 + zr
      let s1 : List Nat := [encVert x y z, encVert (x+1) y z, encVert (x+1) (y+1) z, encVert x (y+1) z]
      let s2 : List Nat := [encVert x y z, encVert (x+1) y z, encVert (x+1) y (z+1), encVert x y (z+1)]
      let s3 : List Nat := [encVert x y z, encVert x (y+1) z, encVert x (y+1) (z+1), encVert x y (z+1)]
      buildSqGoZ x y zr (s1 :: s2 :: s3 :: aZ)

def buildSqGoY (x : Nat) : Nat → List (List Nat) → List (List Nat)
  | 0, aY => aY
  | yr + 1, aY => buildSqGoY x yr (buildSqGoZ x (7 + yr) 6 aY)

def buildSqGoX : Nat → List (List Nat) → List (List Nat)
  | 0, acc => acc
  | xr + 1, acc => buildSqGoX xr (buildSqGoY (7 + xr) 6 acc)

def buildSqList : List (List Nat) := buildSqGoX 6 []

def enum6Walk (sx : Nat) (sy : Nat) (sz : Nat) :
    Nat → Nat → Nat → Nat → Nat → List Nat → List Nat → List HexItem
  | 0, px, py, pz, _, vSet, eSet =>
      if eqB px sx && eqB py sy && eqB pz sz && eqB (lenNat vSet) 6 && eqB (lenNat eSet) 6 then
        [⟨eSet, vSet⟩]
      else []
  | rem + 1, px, py, pz, ld, vSet, eSet =>
      let dist : Nat := absDiff px sx + absDiff py sy + absDiff pz sz
      if ltB (rem + 1) dist then []
      else
        let uCode : Nat := encVert px py pz
        let s0 : StepState := prepStep px py pz uCode vSet eSet 0
        let s1 : StepState := prepStep px py pz uCode vSet eSet 1
        let s2 : StepState := prepStep px py pz uCode vSet eSet 2
        let s3 : StepState := prepStep px py pz uCode vSet eSet 3
        let s4 : StepState := prepStep px py pz uCode vSet eSet 4
        let s5 : StepState := prepStep px py pz uCode vSet eSet 5
        let h0 : List HexItem := if ltB ld 6 && eqB 0 (oppDir ld) then [] else enum6Walk sx sy sz rem s0.nx s0.ny s0.nz 0 s0.vNext s0.eNext
        let h1 : List HexItem := if ltB ld 6 && eqB 1 (oppDir ld) then [] else enum6Walk sx sy sz rem s1.nx s1.ny s1.nz 1 s1.vNext s1.eNext
        let h2 : List HexItem := if ltB ld 6 && eqB 2 (oppDir ld) then [] else enum6Walk sx sy sz rem s2.nx s2.ny s2.nz 2 s2.vNext s2.eNext
        let h3 : List HexItem := if ltB ld 6 && eqB 3 (oppDir ld) then [] else enum6Walk sx sy sz rem s3.nx s3.ny s3.nz 3 s3.vNext s3.eNext
        let h4 : List HexItem := if ltB ld 6 && eqB 4 (oppDir ld) then [] else enum6Walk sx sy sz rem s4.nx s4.ny s4.nz 4 s4.vNext s4.eNext
        let h5 : List HexItem := if ltB ld 6 && eqB 5 (oppDir ld) then [] else enum6Walk sx sy sz rem s5.nx s5.ny s5.nz 5 s5.vNext s5.eNext
        h0 ++ h1 ++ h2 ++ h3 ++ h4 ++ h5

def dedupHexByEdges : List HexItem → List (List Nat) → List (List Nat) → List (List Nat)
  | [], _, vOut => vOut
  | item :: rest, seenE, vOut =>
      if memSetList item.edges seenE then dedupHexByEdges rest seenE vOut
      else dedupHexByEdges rest (item.edges :: seenE) (item.verts :: vOut)

def seedCoords : List Coord3 :=
  [⟨10,10,10⟩, ⟨11,10,10⟩, ⟨11,11,10⟩, ⟨10,11,10⟩,
   ⟨10,11,11⟩, ⟨10,10,11⟩, ⟨11,10,11⟩, ⟨12,10,10⟩, ⟨12,11,10⟩, ⟨11,11,11⟩]

def collectHexFromSeeds : List Coord3 → List HexItem → List HexItem
  | [], acc => acc
  | c :: cs, acc =>
      let sCode : Nat := encVert c.x c.y c.z
      collectHexFromSeeds cs (enum6Walk c.x c.y c.z 6 c.x c.y c.z 99 [sCode] [] ++ acc)

def checkCycleIncompat : Bool :=
  let sqs : List (List Nat) := buildSqList
  let hexVs : List (List Nat) := dedupHexByEdges (collectHexFromSeeds seedCoords []) [] []
  let sq0 : List Nat := [encVert 10 10 10, encVert 11 10 10, encVert 11 11 10, encVert 10 11 10]
  let hexSkew : List Nat := [encVert 11 10 10, encVert 11 11 10, encVert 10 11 10, encVert 10 11 11, encVert 10 10 11, encVert 11 10 11]
  let hexDom : List Nat := [encVert 10 10 10, encVert 11 10 10, encVert 12 10 10, encVert 12 11 10, encVert 11 11 10, encVert 10 11 10]
  let hexBent : List Nat := [encVert 10 10 10, encVert 11 10 10, encVert 11 11 10, encVert 11 11 11, encVert 10 11 11, encVert 10 11 10]
  let i44 : Nat := countTouching sq0 sqs
  let i46 : Nat := countTouching sq0 hexVs
  let i64 : Nat := maxN (countTouching hexSkew sqs) (maxN (countTouching hexDom sqs) (countTouching hexBent sqs))
  let i66 : Nat := maxN (countTouching hexSkew hexVs) (maxN (countTouching hexDom hexVs) (countTouching hexBent hexVs))
  eqB i44 33 && eqB i46 340 && eqB i64 48 && eqB i66 478

theorem cycle_incompat_ok : checkCycleIncompat = true := by decide +kernel
#print axioms cycle_incompat_ok

-- Brute-force 3D torus check at minimal period L = N + 2 (N = 4, L = 6) for j = ((0,0,0), 0):
def encLinkTorus (x : Nat) (y : Nat) (z : Nat) (mu : Nat) : Nat :=
  (((x % 6) * 6 + (y % 6)) * 6 + (z % 6)) * 4 + mu

def linkInBlockN4 (qVerts : List Nat) (lnk : Nat) : Bool :=
  let mu : Nat := lnk % 4
  let rem : Nat := lnk / 4
  let z : Nat := rem % 6
  let y : Nat := (rem / 6) % 6
  let x : Nat := rem / 36
  let v1 : Nat := (x * 6 + y) * 6 + z
  let v2 : Nat :=
    if eqB mu 0 then (((x + 1) % 6) * 6 + y) * 6 + z
    else if eqB mu 1 then (x * 6 + ((y + 1) % 6)) * 6 + z
    else (x * 6 + y) * 6 + ((z + 1) % 6)
  memNat v1 qVerts || memNat v2 qVerts

def buildQVertsN4W (perp : Nat) (ox : Nat) (oy : Nat) (oz : Nat) (u : Nat) : Nat → List Nat → List Nat
  | 0, acc => acc
  | wr + 1, acc =>
      let w : Nat := wr
      let pt : Coord3 :=
        if eqB perp 0 then ⟨ox, (oy + u) % 6, (oz + w) % 6⟩
        else if eqB perp 1 then ⟨(ox + u) % 6, oy, (oz + w) % 6⟩
        else ⟨(ox + u) % 6, (oy + w) % 6, oz⟩
      let code : Nat := (pt.x * 6 + pt.y) * 6 + pt.z
      buildQVertsN4W perp ox oy oz u wr (code :: acc)

def buildQVertsN4U (perp : Nat) (ox : Nat) (oy : Nat) (oz : Nat) : Nat → List Nat → List Nat
  | 0, acc => acc
  | ur + 1, acc => buildQVertsN4U perp ox oy oz ur (buildQVertsN4W perp ox oy oz ur 4 acc)

def plaqsOfJ0N4 : List (Nat × List Nat) :=
  -- 4 plaquettes containing j0 = ((0,0,0), 0) on Z_6^3 (excluding j0 itself from link list):
  let p1Plus : List Nat := [encLinkTorus 1 0 0 1, encLinkTorus 0 1 0 0, encLinkTorus 0 0 0 1]
  let p1Minus : List Nat := [encLinkTorus 1 5 0 1, encLinkTorus 0 5 0 0, encLinkTorus 0 5 0 1]
  let p2Plus : List Nat := [encLinkTorus 1 0 0 2, encLinkTorus 0 0 1 0, encLinkTorus 0 0 0 2]
  let p2Minus : List Nat := [encLinkTorus 1 0 5 2, encLinkTorus 0 0 5 0, encLinkTorus 0 0 5 2]
  [(1, p1Plus), (1, p1Minus), (2, p2Plus), (2, p2Minus)]

def countLinksInBlock (qVerts : List Nat) : List Nat → Nat
  | [] => 0
  | lk :: lks => (if linkInBlockN4 qVerts lk then 1 else 0) + countLinksInBlock qVerts lks

def evalPlaqsBlockN4 (perp : Nat) (qVerts : List Nat) : List (Nat × List Nat) → Nat → Nat → Nat → Bool × Nat × Nat
  | [], hits, nCnt, rCnt => (leB hits 1, nCnt, rCnt)
  | p :: ps, hits, nCnt, rCnt =>
      let cIn : Nat := countLinksInBlock qVerts p.2
      if eqB cIn 0 then evalPlaqsBlockN4 perp qVerts ps hits nCnt rCnt
      else
        let okCard : Bool := if eqB perp 0 then eqB cIn 2 else (eqB cIn 2 || eqB cIn 3)
        if !okCard then (false, 0, 0)
        else if eqB perp 0 || eqB p.1 perp then
          evalPlaqsBlockN4 perp qVerts ps (hits + 1) (nCnt + 1) rCnt
        else
          evalPlaqsBlockN4 perp qVerts ps (hits + 1) nCnt (rCnt + 1)

def loopTorusN4 : Nat → Bool × Nat × Nat × Nat → Bool × Nat × Nat × Nat
  | 0, acc => acc
  | idxRem + 1, acc =>
      let perp : Nat := idxRem / 216
      let rem1 : Nat := idxRem % 216
      let ox : Nat := rem1 / 36
      let oy : Nat := (rem1 / 6) % 6
      let oz : Nat := rem1 % 6
      let qV : List Nat := buildQVertsN4U perp ox oy oz 4 []
      let j0 : Nat := encLinkTorus 0 0 0 0
      if linkInBlockN4 qV j0 then
        loopTorusN4 idxRem (acc.1, acc.2.1 + 1, acc.2.2.1, acc.2.2.2)
      else
        let r : Bool × Nat × Nat := evalPlaqsBlockN4 perp qV plaqsOfJ0N4 0 0 0
        loopTorusN4 idxRem (acc.1 && r.1, acc.2.1, acc.2.2.1 + r.2.1, acc.2.2.2 + r.2.2)

def checkTorusAdaptiveN4 : Bool :=
  let res : Bool × Nat × Nat × Nat := loopTorusN4 (3 * 216) (true, 0, 0, 0)
  res.1 && eqB res.2.1 72 && eqB res.2.2.1 112 && eqB res.2.2.2 20

theorem torus_adaptive_events_n4_ok : checkTorusAdaptiveN4 = true := by decide +kernel
#print axioms torus_adaptive_events_n4_ok

-- Section 4: Universal Class B1, KP Pinned Cluster Step, Square Supersolution Checker,
-- and Full Certificate Verifier.
def ceil3V23Loop (target : Nat) : Nat → Nat → Nat
  | 0, k => k
  | rem + 1, k => if leB target (k * k * k) then k else ceil3V23Loop target rem (k + 1)

def ceil3V23 (v : Nat) : Nat := ceil3V23Loop (27 * v * v) (3 * v + 2) 0

def maxChordsCycle (l : Nat) (n0 : Nat) : Nat :=
  if eqB l 4 then 0
  else if eqB l 6 then 1
  else if eqB l 8 then 4
  else if eqB l 10 then 5
  else (2 * l + (l / n0)) - ceil3V23 l

def evalClassB1LoopCyc (rEv : Dual) (wrapTab : List Nat) : Nat → Dual → Dual → Dual → Dual × Dual × Dual
  | 0, sCyc, sCycL, sCycGe6L => (sCyc, sCycL, sCycGe6L)
  | idxRem + 1, sCyc, sCycL, sCycGe6L =>
      let idx : Nat := 17 - (idxRem + 1)
      let l : Nat := 4 + 2 * idx
      let nc : Nat := (nthNat cycZ3Tab idx + nthNat wrapTab idx) / 2
      let rl : Dual := dPow rEv l
      let n1 : Dual := dAdd sCyc (dScale nc rl)
      let n2 : Dual := dAdd sCycL (dScale (l * nc) rl)
      let n3 : Dual := if leB 6 l then dAdd sCycGe6L (dScale (l * nc) rl) else sCycGe6L
      evalClassB1LoopCyc rEv wrapTab idxRem n1 n2 n3

def evalClassB1PolyK (zNt : Dual) (mV : Nat) : Nat → Nat → Dual → Dual
  | 0, _, acc => acc
  | kRem + 1, binomPrev, acc =>
      let k : Nat := mV - kRem
      let binomCur : Nat := (binomPrev * (mV - k + 1)) / k
      let nAcc : Dual := if leB 3 k then dAdd acc (dScale binomCur (dPow zNt k)) else acc
      evalClassB1PolyK zNt mV kRem binomCur nAcc

def evalClassB1LoopG2 (fcRev : Dual) (zNt : Dual) (n0 : Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | vRem + 1, acc =>
      let v : Nat := 7 + (32 - vRem)
      let c3 : Nat := ceil3V23 v
      let mV : Nat := (2 * v + 1 + (v / n0)) - c3
      let addTerm : Dual :=
        if leB 3 mV then
          let polyK : Dual := evalClassB1PolyK zNt mV mV 1 (dConst 0)
          dScaleFrac 6 (5 * 27) (dMul (dPow fcRev (v - 1)) polyK)
        else dConst 0
      evalClassB1LoopG2 fcRev zNt n0 vRem (dAdd acc addTerm)

def evalClassB1Dual (rEv : Dual) (wrapTab : List Nat) (n0 : Nat) : Bool × Dual :=
  let fiveRev : Dual := dScale 5 rEv
  if leB S fiveRev.val then (false, dConst 0)
  else
    let cycSums : Dual × Dual × Dual := evalClassB1LoopCyc rEv wrapTab 17 (dConst 0) (dConst 0) (dConst 0)
    let inv1m25 : Dual := dInv1Minus (dPow fiveRev 2)
    let f38 : Dual := dPow fiveRev 38
    let tailCyc : Dual := dScaleFrac 3 5 (dMul f38 inv1m25)
    let tailCycL : Dual := dScaleFrac (3 * 38) 5 (dMul f38 (dPow inv1m25 2))
    let sCyc : Dual := dAdd cycSums.1 tailCyc
    let sCycL : Dual := dAdd cycSums.2.1 tailCycL
    let sCycGe6L : Dual := dAdd cycSums.2.2 tailCycL
    let inv1m5 : Dual := dInv1Minus fiveRev
    let ear4 : Dual := dScale 4 (dMul rEv inv1m5)
    let ear6 : Dual := dScale 6 (dMul rEv inv1m5)
    let ear6Len : Dual := dScale 6 (dMul rEv (dPow inv1m5 2))
    let g1Fig8 : Dual := dScale 81 (dMul sCycL sCyc)
    let g1Dumb : Dual := dAdd (dScale 162 (dMul sCycL (dMul ear6 sCyc))) (dScale 81 (dMul ear6Len (dPow sCyc 2)))
    let g1Theta : Dual := dScale 243 (dMul sCycGe6L ear4)
    let g1Tot : Dual := dAdd g1Fig8 (dAdd g1Dumb g1Theta)
    let zNt : Dual := dScale 81 rEv
    let onePZ : Dual := dAdd (dConst S) zNt
    let fcRev : Dual := dScaleFrac 3125 256 rEv
    let fcStep : Dual := dMul fcRev (dPow onePZ 2)
    if leB S fcStep.val then (false, dConst 0)
    else
      let g2Tot : Dual := evalClassB1LoopG2 fcRev zNt n0 33 (dConst 0)
      let tail40 : Dual :=
        dMul (dScaleFrac 6 (5 * 27) (dMul (dPow fcRev 39) (dPow onePZ 81)))
             (dInv1Minus fcStep)
      (true, dAdd g1Tot (dAdd g2Tot tail40))

def rsDualAt (j : Nat) (bNum : Nat) (bDen : Nat) : Dual :=
  let rj : Nat := besselRHi j bNum bDen
  dScaleFrac 5001 5000 ⟨rj, j * rj⟩

def sumWsqJ2 (bNum : Nat) (bDen : Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | r + 1, acc =>
      let j : Nat := 9 - (r + 1)
      sumWsqJ2 bNum bDen r (dAdd acc (dScale ((j + 1) * (j + 1)) (dPow (rsDualAt j bNum bDen) 4)))

def sumWhexJ2 (bNum : Nat) (bDen : Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | r + 1, acc =>
      let j : Nat := 9 - (r + 1)
      sumWhexJ2 bNum bDen r (dAdd acc (dScale ((j + 1) * (j + 1)) (dPow (rsDualAt j bNum bDen) 6)))

def kpLoopSj2J (bNum : Nat) (bDen : Nat) (expWv : Dual) (l : Nat) (totCyc : Nat) : Nat → Dual → Dual
  | 0, aJ => aJ
  | jRem + 1, aJ =>
      let j : Nat := 9 - (jRem + 1)
      let term : Dual := dScale (totCyc * (j + 1) * (j + 1)) (dPow (dMul expWv (rsDualAt j bNum bDen)) l)
      kpLoopSj2J bNum bDen expWv l totCyc jRem (dAdd aJ term)

def kpLoopSj2 (bNum : Nat) (bDen : Nat) (expWv : Dual) (wrapTab : List Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | idxRem + 1, acc =>
      let idx : Nat := 2 + (14 - idxRem)
      let l : Nat := 4 + 2 * idx
      let totCyc : Nat := (nthNat cycZ3Tab idx + nthNat wrapTab idx) / 2
      kpLoopSj2 bNum bDen expWv wrapTab idxRem (kpLoopSj2J bNum bDen expWv l totCyc 7 acc)

def kpLoopTge8 (uFull : Dual) (onePWc1 : Dual) (wrapTab : List Nat) (n0 : Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | idxRem + 1, acc =>
      let idx : Nat := 3 + (13 - idxRem)
      let l : Nat := 4 + 2 * idx
      let totCyc : Nat := (nthNat cycZ3Tab idx + nthNat wrapTab idx) / 2
      let term : Dual := dScale (totCyc * 4) (dMul (dPow uFull l) (dPow onePWc1 (maxChordsCycle l n0)))
      kpLoopTge8 uFull onePWc1 wrapTab n0 idxRem (dAdd acc term)

def kpLoopEge8 (uFull : Dual) (onePWc1 : Dual) (wrapTab : List Nat) (n0 : Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | idxRem + 1, acc =>
      let idx : Nat := 3 + (13 - idxRem)
      let l : Nat := 4 + 2 * idx
      let cNum : Nat := nthNat cycZ3Tab idx * 4 + 3 * ((nthNat wrapTab idx / 2) * 8)
      let term : Dual := dScaleFrac cNum 3 (dMul (dPow uFull l) (dPow onePWc1 (maxChordsCycle l n0)))
      kpLoopEge8 uFull onePWc1 wrapTab n0 idxRem (dAdd acc term)

def kpLoopEsqhex2 (bNum : Nat) (bDen : Nat) (expWv : Dual) : Nat → Dual → Dual → Dual × Dual
  | 0, a4, a6 => (a4, a6)
  | jRem + 1, a4, a6 =>
      let j : Nat := 9 - (jRem + 1)
      let uJ : Dual := dMul expWv (rsDualAt j bNum bDen)
      let jj : Nat := (j + 1) * (j + 1)
      kpLoopEsqhex2 bNum bDen expWv jRem (dAdd a4 (dScale (8 * jj) (dPow uJ 4))) (dAdd a6 (dScale (88 * jj) (dPow uJ 6)))

def kpLoopEcycJ2Inner (bNum : Nat) (bDen : Nat) (expWv : Dual) (idx : Nat) (l : Nat) (wrapTab : List Nat) :
    Nat → Dual → Dual
  | 0, aJ => aJ
  | jRem + 1, aJ =>
      let j : Nat := 9 - (jRem + 1)
      let jj : Nat := (j + 1) * (j + 1)
      let cNum : Nat := nthNat cycZ3Tab idx * jj + 3 * ((nthNat wrapTab idx / 2) * jj * 2)
      let term : Dual := dScaleFrac cNum 3 (dPow (dMul expWv (rsDualAt j bNum bDen)) l)
      kpLoopEcycJ2Inner bNum bDen expWv idx l wrapTab jRem (dAdd aJ term)

def kpLoopEcycJ2 (bNum : Nat) (bDen : Nat) (expWv : Dual) (wrapTab : List Nat) : Nat → Dual → Dual
  | 0, acc => acc
  | idxRem + 1, acc =>
      let idx : Nat := 2 + (14 - idxRem)
      let l : Nat := 4 + 2 * idx
      kpLoopEcycJ2 bNum bDen expWv wrapTab idxRem (kpLoopEcycJ2Inner bNum bDen expWv idx l wrapTab 7 acc)

def kpLoopParc (uTail : Dual) : Nat → Dual → Dual
  | 0, acc => acc
  | idxRem + 1, acc =>
      let idx : Nat := 11 - idxRem
      let lOdd : Nat := 3 + 2 * idx
      kpLoopParc uTail idxRem (dAdd acc (dScale (nthNat arcTab idx) (dPow uTail lOdd)))

def kpChainTerm (bNum : Nat) (bDen : Nat) (expWv : Dual) (j : Nat)
    (cNum : Nat) (cDen : Nat) (mult : Nat) (powInv : Nat) : Bool × Dual :=
  let uJm : Dual := dMul expWv (rsDualAt j bNum bDen)
  if leB S (5 * uJm.val) then (false, dConst 0)
  else
    (true, dScaleFrac (mult * cNum) cDen (dMul (dPow uJm 2) (dPow (dInv1Minus (dScale 5 uJm)) powInv)))

def kpBrTerm (bNum : Nat) (bDen : Nat) (expWv : Dual) (j : Nat)
    (cNum : Nat) (cDen : Nat) (mult : Nat) (powInv : Nat) : Dual :=
  let uJm : Dual := dMul expWv (rsDualAt j bNum bDen)
  dScaleFrac (mult * cNum) cDen (dMul uJm (dPow (dInv1Minus (dScale 5 uJm)) powInv))

structure KpWitnessEval where
  ok : Bool
  tGe7 : Dual
  esq1 : Dual
  ehex1 : Dual
  elin7 : Dual
  esq2 : Dual
  ehex2 : Dual
  ej2Rest : Dual

def evalKpWithWitness (bNum : Nat) (bDen : Nat) (wrapTab : List Nat) (n0 : Nat)
    (mCap : Nat) (k0Ret : Nat) (wv : Dual) (tCertHi : Dual) (tCertLo : Dual) : KpWitnessEval :=
  let expWv : Dual := dExp wv
  let rs1 : Dual := rsDualAt 1 bNum bDen
  let r1LoVal : Nat := besselR1Lo bNum bDen
  let r3 : Nat := besselRHi 3 bNum bDen
  let r5 : Nat := besselRHi 5 bNum bDen
  let r7 : Nat := besselRHi 7 bNum bDen
  let oddL1 : Dual :=
    dAdd (dScale 4 ⟨divHi r3 r1LoVal, divHi (2 * r3) r1LoVal⟩)
      (dAdd (dScale 9 ⟨divHi r5 r1LoVal, divHi (4 * r5) r1LoVal⟩)
            (dScale 16 ⟨divHi r7 r1LoVal, divHi (6 * r7) r1LoVal⟩))
  let bfD : Dual := dPow (dAdd (dConst S) oddL1) 3
  let wcHighOdd1 : Dual :=
    dAdd (dScaleFrac (wJsSumNum 3 3) (wJsDen 3) (rsDualAt 3 bNum bDen))
      (dAdd (dScaleFrac (wJsSumNum 5 3) (wJsDen 5) (rsDualAt 5 bNum bDen))
            (dScaleFrac (wJsSumNum 7 3) (wJsDen 7) (rsDualAt 7 bNum bDen)))
  let wc1Raw : Dual :=
    dAdd (dScale 3 (rsDualAt 2 bNum bDen))
      (dAdd wcHighOdd1
        (dAdd (dScaleFrac (wJsSumNum 4 0) (wJsDen 4) (rsDualAt 4 bNum bDen))
          (dAdd (dScaleFrac (wJsSumNum 6 0) (wJsDen 6) (rsDualAt 6 bNum bDen))
                (dScaleFrac (wJsSumNum 8 0) (wJsDen 8) (rsDualAt 8 bNum bDen)))))
  let wc1D : Dual := dMul wc1Raw (dPow bfD 2)
  let c2 : Bool × Dual := kpChainTerm bNum bDen expWv 2 3 1 4 1
  let c4 : Bool × Dual := kpChainTerm bNum bDen expWv 4 (wJsSumNum 4 0) (wJsDen 4) 4 1
  let c6 : Bool × Dual := kpChainTerm bNum bDen expWv 6 (wJsSumNum 6 0) (wJsDen 6) 4 1
  let c8 : Bool × Dual := kpChainTerm bNum bDen expWv 8 (wJsSumNum 8 0) (wJsDen 8) 4 1
  let c3 : Bool × Dual := kpChainTerm bNum bDen expWv 3 (wJsSumNum 3 0) (wJsDen 3) 4 1
  let c5 : Bool × Dual := kpChainTerm bNum bDen expWv 5 (wJsSumNum 5 0) (wJsDen 5) 4 1
  let c7 : Bool × Dual := kpChainTerm bNum bDen expWv 7 (wJsSumNum 7 0) (wJsDen 7) 4 1
  let wc2D : Dual := dAdd c2.2 (dAdd c4.2 (dAdd c6.2 (dAdd c8.2 (dAdd c3.2 (dAdd c5.2 c7.2)))))
  let bridgeD : Dual :=
    dAdd (kpBrTerm bNum bDen expWv 2 4 3 4 1)
      (dAdd (kpBrTerm bNum bDen expWv 4 (wJsSumNum 4 2) (wJsDen 4) 4 1)
        (dAdd (kpBrTerm bNum bDen expWv 6 (wJsSumNum 6 2) (wJsDen 6) 4 1)
              (kpBrTerm bNum bDen expWv 8 (wJsSumNum 8 2) (wJsDen 8) 4 1)))
  let rEvEff : Dual :=
    dAdd (dScaleFrac 9 9 (dMul expWv (rsDualAt 2 bNum bDen)))
      (dAdd (dScaleFrac 25 9 (dMul expWv (rsDualAt 4 bNum bDen)))
        (dAdd (dScaleFrac 49 9 (dMul expWv (rsDualAt 6 bNum bDen)))
              (dScaleFrac 81 9 (dMul expWv (rsDualAt 8 bNum bDen)))))
  let b1Res : Bool × Dual := evalClassB1Dual rEvEff wrapTab n0
  let uJ2Tail : Dual := dScale 5 (dMul expWv (rsDualAt 2 bNum bDen))
  let sJ2Ge8 : Dual :=
    dAdd (kpLoopSj2 bNum bDen expWv wrapTab 15 (dConst 0))
         (dScale 10 (dMul (dPow uJ2Tail 38) (dInv1Minus (dPow uJ2Tail 2))))
  let cr : Dual := dMul (dAdd (dScaleFrac 2 3 bfD) (dMul bridgeD bfD)) tCertHi
  let u0 : Dual := dMul expWv rs1
  let u04 : Dual := dScale 48 (dPow u0 4)
  let t4Br : Dual := dMul u04 (dExpm1 (dScale 4 cr))
  let t4Any : Dual := dMul u04 (dExp (dScale 4 cr))
  let uFull : Dual := dMul u0 (dExp (dAdd cr (dMul wc2D (dPow bfD 2))))
  let onePWc1 : Dual := dAdd (dConst S) wc1D
  let uTail : Dual := dMul uFull (dPow onePWc1 2)
  let fiveUt : Dual := dScale 5 uTail
  let rate6 : Dual := dScale 6 (dAdd cr (dMul wc2D (dPow bfD 2)))
  let t6Br : Dual :=
    dAdd (dMul (dScale 528 (dPow u0 6)) (dMul (dExpm1 rate6) onePWc1))
         (dMul (dScale 432 (dPow u0 6)) wc1D)
  let t6Any : Dual :=
    dAdd (dMul (dScale 432 (dPow uFull 6)) onePWc1)
         (dScale 96 (dPow uFull 6))
  let tGe8Base : Dual :=
    dAdd (dScale (48 * 4) (dMul (dPow uFull 8) (dPow onePWc1 4)))
         (dScale (2244 * 4) (dMul (dPow uFull 8) (dPow onePWc1 2)))
  let tGe8 : Dual := kpLoopTge8 uFull onePWc1 wrapTab n0 14 tGe8Base
  let tailPrefDen : Nat := 5 ^ (k0Ret + 1)
  let tailD : Dual := dScaleFrac (12 * mCap) tailPrefDen (dMul (dPow fiveUt 38) (dInv1Minus (dPow fiveUt 2)))
  let tauAll : Dual := dAdd (dAdd t4Any t6Any) (dAdd tGe8 tailD)
  let k0Ge2 : Dual := dScaleFrac 3 2 (dMul bfD (dExpm1mX (dScaleFrac 2 3 tauAll)))
  let tGe7 : Dual := dAdd b1Res.2 (dAdd sJ2Ge8 (dAdd (dAdd t4Br t6Br) (dAdd tGe8 (dAdd tailD k0Ge2))))
  let wSq : Dual := sumWsqJ2 bNum bDen 7 (dScale 4 (dPow rs1 4))
  let wHex : Dual := sumWhexJ2 bNum bDen 7 (dScale 4 (dPow rs1 6))
  let tOut : Dual :=
    dAdd (dAdd (dScale 12 (dMul (dPow expWv 4) wSq))
               (dScale 132 (dMul (dPow expWv 6) wHex)))
         tGe7
  let domainOk : Bool :=
    c2.1 && c4.1 && c6.1 && c8.1 && c3.1 && c5.1 && c7.1 && b1Res.1 &&
    ltB uJ2Tail.val S && ltB (4 * cr.val) (4 * S) && ltB rate6.val (4 * S) &&
    ltB fiveUt.val S && ltB (2 * tauAll.val) (3 * 4 * S) &&
    leB tOut.val tCertLo.val && leB tOut.der tCertLo.der
  let eSq1 : Dual := dScale 32 (dPow u0 4)
  let eHex1 : Dual := dScale 352 (dPow u0 6)
  let e4Br : Dual := dMul (dScale 32 (dPow u0 4)) (dExpm1 (dScale 4 cr))
  let e6Br : Dual :=
    dAdd (dMul (dScale 352 (dPow u0 6)) (dMul (dExpm1 rate6) onePWc1))
         (dMul (dScale 288 (dPow u0 6)) wc1D)
  let eGe8Base : Dual :=
    dAdd (dScale 128 (dMul (dPow uFull 8) (dPow onePWc1 4)))
         (dScale 5984 (dMul (dPow uFull 8) (dPow onePWc1 2)))
  let eGe8 : Dual := kpLoopEge8 uFull onePWc1 wrapTab n0 14 eGe8Base
  let eTail : Dual := dScaleFrac (2 * 12 * mCap) (3 * tailPrefDen) (dMul (dPow fiveUt 38) (dInv1Minus (dPow fiveUt 2)))
  let eLinGe7 : Dual := dAdd (dAdd e4Br e6Br) (dAdd eGe8 (dAdd eTail (dScale 2 k0Ge2)))
  let esh2 : Dual × Dual := kpLoopEsqhex2 bNum bDen expWv 7 (dConst 0) (dConst 0)
  let eCycGe8J2 : Dual := kpLoopEcycJ2 bNum bDen expWv wrapTab 15 (dConst 0)
  let eOddJ3B0 : Dual := dMul oddL1 eLinGe7
  let pArc : Dual :=
    dAdd (kpLoopParc uTail 12 (dConst 0))
         (dScaleFrac (6 * mCap) tailPrefDen (dMul (dPow fiveUt 27) (dInv1Minus (dPow fiveUt 2))))
  let parentB0Chord : Dual := dAdd (dScale 2 (dPow pArc 2)) (dMul pArc tCertHi)
  let parentAny : Dual :=
    dAdd (dAdd (dScale 12 (dMul (dPow expWv 4) wSq))
               (dScale 132 (dMul (dPow expWv 6) wHex)))
         tGe7
  let wc2B0 : Dual :=
    let b2 : Bool × Dual := kpChainTerm bNum bDen expWv 2 3 1 10 2
    let b4 : Bool × Dual := kpChainTerm bNum bDen expWv 4 (wJsSumNum 4 0) (wJsDen 4) 10 2
    let b6 : Bool × Dual := kpChainTerm bNum bDen expWv 6 (wJsSumNum 6 0) (wJsDen 6) 10 2
    let b8 : Bool × Dual := kpChainTerm bNum bDen expWv 8 (wJsSumNum 8 0) (wJsDen 8) 10 2
    let b3 : Bool × Dual := kpChainTerm bNum bDen expWv 3 (wJsSumNum 3 0) (wJsDen 3) 10 2
    let b5 : Bool × Dual := kpChainTerm bNum bDen expWv 5 (wJsSumNum 5 0) (wJsDen 5) 10 2
    let b7 : Bool × Dual := kpChainTerm bNum bDen expWv 7 (wJsSumNum 7 0) (wJsDen 7) 10 2
    dAdd b2.2 (dAdd b4.2 (dAdd b6.2 (dAdd b8.2 (dAdd b3.2 (dAdd b5.2 b7.2)))))
  let bridgeB0 : Dual :=
    dAdd (kpBrTerm bNum bDen expWv 2 4 3 1 2)
      (dAdd (kpBrTerm bNum bDen expWv 4 (wJsSumNum 4 2) (wJsDen 4) 1 2)
        (dAdd (kpBrTerm bNum bDen expWv 6 (wJsSumNum 6 2) (wJsDen 6) 1 2)
              (kpBrTerm bNum bDen expWv 8 (wJsSumNum 8 2) (wJsDen 8) 1 2)))
  let eEvenJ2B0 : Dual :=
    dAdd (dScale 2 b1Res.2)
      (dScale 2
        (dAdd (dMul wc1D parentB0Chord)
          (dAdd (dMul (dMul wc2B0 (dPow bfD 2)) parentAny)
                (dMul (dMul bridgeB0 (dMul bfD tCertHi)) parentAny))))
  ⟨domainOk, tGe7, eSq1, eHex1, eLinGe7, esh2.1, esh2.2, dAdd eCycGe8J2 (dAdd eOddJ3B0 eEvenJ2B0)⟩

-- Section 5: 3D-Slice Square Supersolution Verifier (checks every depth k=1..N-1 and root row y0=0..N-1).
def checkRungChain (nSide : Nat) (xHi : Nat) (nHi : List Nat) (eHi : Nat) (gMode : Nat)
    (rHi : List Nat) (rLo : List Nat) : Bool :=
  eqB (lenNat rHi) nSide &&
  allRange nSide (fun (s : Nat) =>
    let gVal : Nat :=
      if eqB gMode 0 then 0
      else if eqB gMode 1 then S
      else if eqB s 0 || eqB s (nSide - 1) then 3 * S else 2 * S
    let eAdd : Nat := if eqB s 0 || eqB s (nSide - 1) then eHi else 0
    let nbL : Nat := if ltB 0 s then nthNat rHi (s - 1) else 0
    let nbR : Nat := if ltB (s + 1) nSide then nthNat rHi (s + 1) else 0
    let lhs : Nat := gVal + mulHi xHi (2 * nthNat nHi s + eAdd + nbL + nbR)
    leB lhs (nthNat rLo s))

def checkSpokeRow (nSide : Nat) (xHi : Nat) (rhsN : List Nat) (rhsE : Nat)
    (rRetN : List Nat) (rRetE : Nat) (nHi : List Nat) (nLo : List Nat) (eHi : Nat) (eLo : Nat) : Bool :=
  eqB (lenNat nHi) nSide &&
  leB (rhsE + mulHi xHi (mulHi rRetE eHi + 2 * nthNat nHi 0)) eLo &&
  allRange nSide (fun (s : Nat) =>
    let nbL : Nat := if ltB 0 s then nthNat nHi (s - 1) else eHi
    let nbR : Nat := if ltB (s + 1) nSide then nthNat nHi (s + 1) else eHi
    let lhs : Nat := nthNat rhsN s + mulHi xHi (mulHi (nthNat rRetN s) (nthNat nHi s) + nbL + nbR)
    leB lhs (nthNat nLo s))

def sumAdjacentPairs (xHi : Nat) (xLo : Nat) (vHi : List Nat) (vLo : List Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | sr + 1, acc =>
      let s : Nat := sr
      let p1 : Nat := mulHi xHi (nthNat vHi s - minN (nthNat vHi s) (mulLo xLo (nthNat vLo (s + 1))))
      let p2 : Nat := mulHi xHi (nthNat vHi (s + 1) - minN (nthNat vHi (s + 1)) (mulLo xLo (nthNat vLo s)))
      sumAdjacentPairs xHi xLo vHi vLo sr (acc + minN p1 p2)

def descSquareChain (n : Nat) (xHi : Nat)
    (anHi : List (List Nat)) (aeHi : List Nat) (pHi : List (List Nat)) (oHi : List (List Nat))
    (unHi : List (List Nat)) (ueHi : List Nat) (yHi : List (List Nat)) (otHi : List (List Nat)) :
    Nat → Nat → Nat → Nat → Nat → Nat → Nat × Nat × Nat × Nat
  | 0, _, znMax, zeMax, zrMax, totS => (znMax, zeMax, zrMax, totS)
  | kRem + 1, jSup, znMax, zeMax, zrMax, totS =>
      let k : Nat := kRem + 1
      let ki : Nat := k - 1
      let unk : List Nat := nthListNat unHi ki
      let ank : List Nat := nthListNat anHi ki
      let uek : Nat := nthNat ueHi ki
      let aek : Nat := nthNat aeHi ki
      let yk : List Nat := nthListNat yHi ki
      let pk : List Nat := nthListNat pHi ki
      let jnCur : List Nat :=
        buildList n (fun (s : Nat) => nthNat unk s + mulHi xHi (mulHi (nthNat ank s) jSup))
      let jeCur : Nat := uek + mulHi xHi (mulHi aek jSup)
      let zrCur : List Nat :=
        buildList n (fun (s : Nat) => nthNat yk s + mulHi xHi (mulHi (nthNat pk s) jSup))
      let outRung : List Nat :=
        if eqB k 1 then
          let otk : List Nat := nthListNat otHi 0
          let ok1 : List Nat := nthListNat oHi 0
          buildList n (fun (s : Nat) => nthNat otk s + mulHi xHi (mulHi (nthNat ok1 s) jSup))
        else []
      let nJSup : Nat := maxN (maxListNat jnCur) jeCur
      let nZnMax : Nat := maxN znMax (maxListNat jnCur)
      let nZeMax : Nat := maxN zeMax jeCur
      let nZrMax : Nat := maxN zrMax (maxN (maxListNat zrCur) (maxListNat outRung))
      let addTot : Nat := 2 * sumListNat jnCur + 2 * jeCur + sumListNat zrCur + sumListNat outRung
      descSquareChain n xHi anHi aeHi pHi oHi unHi ueHi yHi otHi kRem nJSup nZnMax nZeMax nZrMax (totS + addTot)

def evalSingleY0 (n : Nat) (xHi : Nat) (xLo : Nat)
    (anHi : List (List Nat)) (aeHi : List Nat) (pHi : List (List Nat)) (oHi : List (List Nat))
    (unHi : List (List Nat)) (ueHi : List Nat) (yHi : List (List Nat)) (otHi : List (List Nat))
    (wnHi : List (List Nat)) (wnLo : List (List Nat)) (weHi : List Nat) (weLo : List Nat)
    (zHi : List (List Nat)) (zLo : List (List Nat)) (y0 : Nat) :
    Nat × Nat × Nat × Nat × Nat × Nat × Nat :=
  let wnyHi : List Nat := nthListNat wnHi y0
  let wnyLo : List Nat := nthListNat wnLo y0
  let weyHi : Nat := nthNat weHi y0
  let weyLo : Nat := nthNat weLo y0
  let zyHi : List Nat := nthListNat zHi y0
  let zyLo : List Nat := nthListNat zLo y0
  let cornerP : Nat := mulHi xHi (nthNat wnyHi 0 - minN (nthNat wnyHi 0) (mulLo xLo weyLo))
  let bridSum : Nat := sumAdjacentPairs xHi xLo wnyHi wnyLo (n - 1) 0
  let pCornP : Nat :=
    if eqB y0 0 || eqB y0 (n - 1) then
      mulHi xHi (nthNat zyHi 0 - minN (nthNat zyHi 0) (mulLo xLo weyLo))
    else 0
  let pBridSum : Nat :=
    if eqB y0 0 || eqB y0 (n - 1) then sumAdjacentPairs xHi xLo zyHi zyLo (n - 1) 0 else 0
  let jRoot : Nat := maxN (maxListNat wnyHi) weyHi
  let kL : Nat := y0
  let kR : Nat := n - 1 - y0
  let rootOutRungs : Nat :=
    (if eqB kL 0 then sumListNat zyHi else 0) + (if eqB kR 0 then sumListNat zyHi else 0)
  let zrInit : Nat := if eqB kL 0 || eqB kR 0 then maxListNat zyHi else 0
  let totInit : Nat := 2 * sumListNat wnyHi + 2 * weyHi + rootOutRungs
  let leftRes : Nat × Nat × Nat × Nat :=
    descSquareChain n xHi anHi aeHi pHi oHi unHi ueHi yHi otHi kL jRoot (maxListNat wnyHi) weyHi zrInit totInit
  let bothRes : Nat × Nat × Nat × Nat :=
    descSquareChain n xHi anHi aeHi pHi oHi unHi ueHi yHi otHi kR jRoot leftRes.1 leftRes.2.1 leftRes.2.2.1 leftRes.2.2.2
  (2 * bridSum + 4 * cornerP, 8 * cornerP, pBridSum + 2 * pCornP, bothRes.1, bothRes.2.1, bothRes.2.2.1, bothRes.2.2.2)

def aggSquareY0 (n : Nat) (xHi : Nat) (xLo : Nat)
    (anHi : List (List Nat)) (aeHi : List Nat) (pHi : List (List Nat)) (oHi : List (List Nat))
    (unHi : List (List Nat)) (ueHi : List Nat) (yHi : List (List Nat)) (otHi : List (List Nat))
    (wnHi : List (List Nat)) (wnLo : List (List Nat)) (weHi : List Nat) (weLo : List Nat)
    (zHi : List (List Nat)) (zLo : List (List Nat)) :
    Nat → Nat → Nat → Nat → Nat → Nat → Nat × Nat × Nat × Nat × Nat
  | 0, evPlanar, evNorm, znM, zeM, zrM =>
      let cov : Nat := 2 * n * (2 * n + 1)
      let a0Hi : Nat := scaleFracHi 1 cov (2 * evPlanar + evNorm)
      let midRes : Nat × Nat × Nat × Nat × Nat × Nat × Nat :=
        evalSingleY0 n xHi xLo anHi aeHi pHi oHi unHi ueHi yHi otHi wnHi wnLo weHi weLo zHi zLo (n / 2)
      let zBarMidHi : Nat := scaleFracHi 1 cov midRes.2.2.2.2.2.2
      (a0Hi, zBarMidHi, znM, zeM, zrM)
  | yr + 1, evPlanar, evNorm, znM, zeM, zrM =>
      let r : Nat × Nat × Nat × Nat × Nat × Nat × Nat :=
        evalSingleY0 n xHi xLo anHi aeHi pHi oHi unHi ueHi yHi otHi wnHi wnLo weHi weLo zHi zLo yr
      aggSquareY0 n xHi xLo anHi aeHi pHi oHi unHi ueHi yHi otHi wnHi wnLo weHi weLo zHi zLo
        yr (evPlanar + r.1 + r.2.2.1) (evNorm + r.2.1)
        (maxN znM r.2.2.2.1) (maxN zeM r.2.2.2.2.1) (maxN zrM r.2.2.2.2.2.1)

structure SquareWitness where
  nSide : Nat
  anL : List (List FracLit)
  aeL : List FracLit
  pL : List (List FracLit)
  oL : List (List FracLit)
  rnL : List (List FracLit)
  reL : List FracLit
  unL : List (List FracLit)
  ueL : List FracLit
  yL : List (List FracLit)
  otL : List (List FracLit)
  tnL : List (List FracLit)
  teL : List FracLit
  wnL : List (List FracLit)
  weL : List FracLit
  zL : List (List FracLit)

def checkAndEvalSquare (xHi : Nat) (xLo : Nat) (sw : SquareWitness) :
    Bool × Nat × Nat × Nat × Nat × Nat :=
  let n : Nat := sw.nSide
  let posOk : Bool :=
    listListPos sw.anL && listPos sw.aeL && listListPos sw.pL && listListPos sw.oL &&
    listListPos sw.rnL && listPos sw.reL && listListPos sw.unL && listPos sw.ueL &&
    listListPos sw.yL && listListPos sw.otL && listListPos sw.tnL && listPos sw.teL &&
    listListPos sw.wnL && listPos sw.weL && listListPos sw.zL && ltB (2 * xHi) S
  let anHi : List (List Nat) := mapListHi sw.anL
  let anLo : List (List Nat) := mapListLo sw.anL
  let aeHi : List Nat := mapHi sw.aeL
  let aeLo : List Nat := mapLo sw.aeL
  let pHi : List (List Nat) := mapListHi sw.pL
  let pLo : List (List Nat) := mapListLo sw.pL
  let oHi : List (List Nat) := mapListHi sw.oL
  let oLo : List (List Nat) := mapListLo sw.oL
  let rnHi : List (List Nat) := mapListHi sw.rnL
  let rnLo : List (List Nat) := mapListLo sw.rnL
  let reHi : List Nat := mapHi sw.reL
  let reLo : List Nat := mapLo sw.reL
  let unHi : List (List Nat) := mapListHi sw.unL
  let unLo : List (List Nat) := mapListLo sw.unL
  let ueHi : List Nat := mapHi sw.ueL
  let ueLo : List Nat := mapLo sw.ueL
  let yHi : List (List Nat) := mapListHi sw.yL
  let yLo : List (List Nat) := mapListLo sw.yL
  let otHi : List (List Nat) := mapListHi sw.otL
  let otLo : List (List Nat) := mapListLo sw.otL
  let tnHi : List (List Nat) := mapListHi sw.tnL
  let tnLo : List (List Nat) := mapListLo sw.tnL
  let teHi : List Nat := mapHi sw.teL
  let teLo : List Nat := mapLo sw.teL
  let wnHi : List (List Nat) := mapListHi sw.wnL
  let wnLo : List (List Nat) := mapListLo sw.wnL
  let weHi : List Nat := mapHi sw.weL
  let weLo : List Nat := mapLo sw.weL
  let zHi : List (List Nat) := mapListHi sw.zL
  let zLo : List (List Nat) := mapListLo sw.zL
  let childOk : Bool :=
    allRange (n - 1) (fun (ki : Nat) =>
      let k : Nat := ki + 1
      let ankHi : List Nat := nthListNat anHi ki
      let ankLo : List Nat := nthListNat anLo ki
      let aekHi : Nat := nthNat aeHi ki
      let aekLo : Nat := nthNat aeLo ki
      let pkHi : List Nat := nthListNat pHi ki
      let pkLo : List Nat := nthListNat pLo ki
      let okHi : List Nat := nthListNat oHi ki
      let okLo : List Nat := nthListNat oLo ki
      let rPrevN : List Nat := nthListNat rnHi (k - 1)
      let rPrevE : Nat := nthNat reHi (k - 1)
      let tPrevN : List Nat := nthListNat tnHi (k - 1)
      let tPrevE : Nat := nthNat teHi (k - 1)
      let rCurNLo : List Nat := nthListNat rnLo k
      let rCurELo : Nat := nthNat reLo k
      let unkHi : List Nat := nthListNat unHi ki
      let unkLo : List Nat := nthListNat unLo ki
      let uekHi : Nat := nthNat ueHi ki
      let uekLo : Nat := nthNat ueLo ki
      let ykHi : List Nat := nthListNat yHi ki
      let ykLo : List Nat := nthListNat yLo ki
      let otkHi : List Nat := nthListNat otHi ki
      let otkLo : List Nat := nthListNat otLo ki
      let tCurNLo : List Nat := nthListNat tnLo k
      let tCurELo : Nat := nthNat teLo k
      let rhsAn : List Nat :=
        buildList n (fun (s : Nat) =>
          if eqB k 1 then S + mulHi xHi (nthNat pkHi s + nthNat okHi s)
          else S + mulHi xHi (nthNat pkHi s))
      let rhsAe : Nat :=
        if eqB k 1 then S + mulHi xHi (nthNat pkHi 0 + nthNat okHi 0)
        else S + mulHi xHi (nthNat pkHi 0)
      let retRungOk : Bool :=
        checkRungChain n xHi ankHi aekHi 2 pkHi pkLo &&
        (if eqB k 1 then checkRungChain n xHi ankHi aekHi 0 okHi okLo else true) &&
        checkSpokeRow n xHi rhsAn rhsAe (if eqB k 1 then nthListNat rnHi 0 else rPrevN)
                      (if eqB k 1 then 0 else rPrevE) ankHi ankLo aekHi aekLo &&
        allRange n (fun (s : Nat) =>
          let subLo : Nat := mulLo xLo (nthNat pkLo s)
          leB subLo (nthNat ankHi s) &&
          leB (mulHi xHi (nthNat ankHi s - subLo)) (nthNat rCurNLo s)) &&
        leB (mulLo xLo (nthNat pkLo 0)) aekHi &&
        leB (mulHi xHi (aekHi - mulLo xLo (nthNat pkLo 0))) rCurELo
      let rhsUn : List Nat :=
        buildList n (fun (s : Nat) =>
          if eqB k 1 then S + mulHi xHi (nthNat ykHi s + nthNat otkHi s)
          else S + nthNat tPrevN s + mulHi xHi (nthNat ykHi s))
      let rhsUe : Nat :=
        if eqB k 1 then S + mulHi xHi (nthNat ykHi 0 + nthNat otkHi 0)
        else S + tPrevE + mulHi xHi (nthNat ykHi 0)
      let termRungOk : Bool :=
        checkRungChain n xHi unkHi uekHi 1 ykHi ykLo &&
        (if eqB k 1 then checkRungChain n xHi unkHi uekHi 1 otkHi otkLo else true) &&
        checkSpokeRow n xHi rhsUn rhsUe (if eqB k 1 then nthListNat rnHi 0 else rPrevN)
                      (if eqB k 1 then 0 else rPrevE) unkHi unkLo uekHi uekLo &&
        allRange n (fun (s : Nat) =>
          let subLo : Nat := mulLo xLo (nthNat ykLo s)
          leB subLo (nthNat unkHi s) &&
          leB (mulHi xHi (nthNat unkHi s - subLo)) (nthNat tCurNLo s)) &&
        leB (mulLo xLo (nthNat ykLo 0)) uekHi &&
        leB (mulHi xHi (uekHi - mulLo xLo (nthNat ykLo 0))) tCurELo
      retRungOk && termRungOk)
  let rootZeroOk : Bool :=
    eqB (maxListNat (nthListNat rnHi 0)) 0 && eqB (nthNat reHi 0) 0 &&
    eqB (maxListNat (nthListNat tnHi 0)) 0 && eqB (nthNat teHi 0) 0
  let rootRowsOk : Bool :=
    allRange n (fun (y0 : Nat) =>
      let kL : Nat := y0
      let kR : Nat := n - 1 - y0
      let nOut : Nat := (if eqB kL 0 then 1 else 0) + (if eqB kR 0 then 1 else 0)
      let wnyHi : List Nat := nthListNat wnHi y0
      let wnyLo : List Nat := nthListNat wnLo y0
      let weyHi : Nat := nthNat weHi y0
      let weyLo : Nat := nthNat weLo y0
      let zyHi : List Nat := nthListNat zHi y0
      let zyLo : List Nat := nthListNat zLo y0
      let rRetN : List Nat :=
        buildList n (fun (s : Nat) => nthNat (nthListNat rnHi kL) s + nthNat (nthListNat rnHi kR) s)
      let rRetE : Nat := nthNat reHi kL + nthNat reHi kR
      let rhsWn : List Nat :=
        buildList n (fun (s : Nat) =>
          S + nthNat (nthListNat tnHi kL) s + nthNat (nthListNat tnHi kR) s +
          nOut * mulHi xHi (nthNat zyHi s))
      let rhsWe : Nat :=
        S + nthNat teHi kL + nthNat teHi kR + nOut * mulHi xHi (nthNat zyHi 0)
      (if ltB 0 nOut then checkRungChain n xHi wnyHi weyHi 1 zyHi zyLo else true) &&
      checkSpokeRow n xHi rhsWn rhsWe rRetN rRetE wnyHi wnyLo weyHi weyLo)
  let agg : Nat × Nat × Nat × Nat × Nat :=
    aggSquareY0 n xHi xLo anHi aeHi pHi oHi unHi ueHi yHi otHi wnHi wnLo weHi weLo zHi zLo n 0 0 0 0 0
  (posOk && rootZeroOk && childOk && rootRowsOk, agg.1, agg.2.1, agg.2.2.1, agg.2.2.2.1, agg.2.2.2.2)

structure CertWitness where
  bNum : Nat
  bDen : Nat
  nSide : Nat
  rExtNum : Nat
  rExtDen : Nat
  mCap : Nat
  k0Ret : Nat
  alpha : FracLit
  a4 : FracLit
  a6 : FracLit
  alpha2 : FracLit
  a42 : FracLit
  a62 : FracLit
  tCertAVal : FracLit
  tCertADer : FracLit
  tCertA2Val : FracLit
  tCertA2Der : FracLit
  tCert0Val : FracLit
  tCert0Der : FracLit
  tCertSvVal : FracLit
  tCertSvDer : FracLit
  tCertSv2Val : FracLit
  tCertSv2Der : FracLit
  xWitness : FracLit
  qStar : FracLit
  checkSeed : Bool
  sq : SquareWitness

def verifyFullCert (cw : CertWitness) : Bool :=
  let n : Nat := cw.nSide
  let n0 : Nat := n + 2
  let wrapTab : List Nat := if eqB n0 10 then wrap10Tab else wrap16Tab
  let posBasic : Bool :=
    ltB 0 cw.bDen && leB cw.bNum cw.bDen && ltB (cw.bNum * cw.bNum) (12 * cw.bDen * cw.bDen) &&
    ltB 0 cw.rExtDen && fPos cw.alpha && fPos cw.a4 && fPos cw.a6 &&
    fPos cw.alpha2 && fPos cw.a42 && fPos cw.a62 &&
    fPos cw.tCertAVal && fPos cw.tCertADer && fPos cw.tCertA2Val && fPos cw.tCertA2Der &&
    fPos cw.tCert0Val && fPos cw.tCert0Der && fPos cw.tCertSvVal && fPos cw.tCertSvDer &&
    fPos cw.tCertSv2Val && fPos cw.tCertSv2Der && fPos cw.xWitness && fPos cw.qStar
  let rs1 : Dual := rsDualAt 1 cw.bNum cw.bDen
  let wSq : Dual := sumWsqJ2 cw.bNum cw.bDen 7 (dScale 4 (dPow rs1 4))
  let wHex : Dual := sumWhexJ2 cw.bNum cw.bDen 7 (dScale 4 (dPow rs1 6))
  let evA : KpWitnessEval :=
    evalKpWithWitness cw.bNum cw.bDen wrapTab n0 cw.mCap cw.k0Ret (dConst (fHi cw.alpha))
      ⟨fHi cw.tCertAVal, fHi cw.tCertADer⟩ ⟨fLo cw.tCertAVal, fLo cw.tCertADer⟩
  let a4Hi : Nat := fHi cw.a4
  let a6Hi : Nat := fHi cw.a6
  let expA4 : Nat := expHi a4Hi
  let expA6 : Nat := expHi a6Hi
  let s4Full : Dual :=
    dAdd (dAdd (dMulScalar (33 * expA4) wSq) (dMulScalar (340 * expA6) wHex))
         (dScale 4 evA.tGe7)
  let s6Full : Dual :=
    dAdd (dAdd (dMulScalar (48 * expA4) wSq) (dMulScalar (478 * expA6) wHex))
         (dScale 6 evA.tGe7)
  let svFull : Dual :=
    dAdd (dAdd (dMulScalar (12 * expA4) wSq) (dMulScalar (132 * expA6) wHex))
         evA.tGe7
  let kp1Ok : Bool :=
    evA.ok && ltB a4Hi (3 * S) && ltB a6Hi (3 * S) &&
    leB s4Full.val (fLo cw.a4) && leB s6Full.val (fLo cw.a6) && leB svFull.val (fLo cw.alpha)
  let evA2 : KpWitnessEval :=
    evalKpWithWitness cw.bNum cw.bDen wrapTab n0 cw.mCap cw.k0Ret (dConst (fHi cw.alpha2))
      ⟨fHi cw.tCertA2Val, fHi cw.tCertA2Der⟩ ⟨fLo cw.tCertA2Val, fLo cw.tCertA2Der⟩
  let a42Hi : Nat := fHi cw.a42
  let a62Hi : Nat := fHi cw.a62
  let expA42 : Nat := expHi a42Hi
  let expA62 : Nat := expHi a62Hi
  let s42Full : Dual :=
    dScaleFrac 5 4
      (dAdd (dAdd (dMulScalar (33 * expA42) wSq) (dMulScalar (340 * expA62) wHex))
            (dScale 4 evA2.tGe7))
  let s62Full : Dual :=
    dScaleFrac 5 4
      (dAdd (dAdd (dMulScalar (48 * expA42) wSq) (dMulScalar (478 * expA62) wHex))
            (dScale 6 evA2.tGe7))
  let sv2Full : Dual :=
    dScaleFrac 5 4
      (dAdd (dAdd (dMulScalar (12 * expA42) wSq) (dMulScalar (132 * expA62) wHex))
            evA2.tGe7)
  let kp2Ok : Bool :=
    evA2.ok && ltB a42Hi (3 * S) && ltB a62Hi (3 * S) &&
    leB s42Full.val (fLo cw.a42) && leB s62Full.val (fLo cw.a62) && leB sv2Full.val (fLo cw.alpha2)
  let ev0 : KpWitnessEval :=
    evalKpWithWitness cw.bNum cw.bDen wrapTab n0 cw.mCap cw.k0Ret (dConst 0)
      ⟨fHi cw.tCert0Val, fHi cw.tCert0Der⟩ ⟨fLo cw.tCert0Val, fLo cw.tCert0Der⟩
  let evSv : KpWitnessEval :=
    evalKpWithWitness cw.bNum cw.bDen wrapTab n0 cw.mCap cw.k0Ret svFull
      ⟨fHi cw.tCertSvVal, fHi cw.tCertSvDer⟩ ⟨fLo cw.tCertSvVal, fLo cw.tCertSvDer⟩
  let evSv2 : KpWitnessEval :=
    evalKpWithWitness cw.bNum cw.bDen wrapTab n0 cw.mCap cw.k0Ret sv2Full
      ⟨fHi cw.tCertSv2Val, fHi cw.tCertSv2Der⟩ ⟨fLo cw.tCertSv2Val, fLo cw.tCertSv2Der⟩
  let gJ2 : Dual := dAdd (dAdd (dMul ev0.esq2 (dExp s4Full)) (dMul ev0.ehex2 (dExp s6Full))) evSv.ej2Rest
  let gLinAll : Dual := dAdd (dAdd (dMul ev0.esq1 (dExp s4Full)) (dMul ev0.ehex1 (dExp s6Full))) evSv.elin7
  let e12x : Dual :=
    dScaleFrac 17 32
      (dAdd (dAdd (dMul (dAdd ev0.esq1 ev0.esq2) (dExp s42Full))
                  (dMul (dAdd ev0.ehex1 ev0.ehex2) (dExp s62Full)))
            (dAdd evSv2.elin7 evSv2.ej2Rest))
  let dupD : Dual := dMul e12x (dAdd gLinAll gJ2)
  let omegaExt : Nat := ratHi cw.rExtNum (16 * cw.rExtDen)
  let sDistHi : Nat := ratHi 5001 5000
  let rhoExt : Nat := mulHi (powHi sDistHi 3) (ratHi (3 * cw.rExtNum) (64 * cw.rExtDen))
  let omegaNonlin : Nat := gJ2.val + dupD.val + omegaExt
  let kNonlin : Nat := tiltedKHi omegaNonlin
  let r1Hi : Nat := besselRHi 1 cw.bNum cw.bDen
  let perLinkSq1 : Nat := mulHi kNonlin (4 * mulHi (powHi r1Hi 4) sDistHi)
  let fieldLipHex1 : Nat := 88 * 11 * 4 * mulHi (powHi r1Hi 6) (powHi sDistHi 3)
  let gLinRest : Dual :=
    dAdd (dAdd (dMul ev0.esq1 (dExpm1 s4Full)) (dMul ev0.ehex1 (dExpm1 s6Full))) evSv.elin7
  let rho1SliceRest : Nat := mulHi kNonlin gLinRest.der + gJ2.der + dupD.der
  let xComputedHi : Nat := mulHi sDistHi (scaleFracHi cw.bNum cw.bDen kNonlin)
  let xWHi : Nat := fHi cw.xWitness
  let xWLo : Nat := fLo cw.xWitness
  let sqRes : Bool × Nat × Nat × Nat × Nat × Nat := checkAndEvalSquare xWHi xWLo cw.sq
  let a0Iso : Nat := sqRes.2.1
  let zBarMid : Nat := sqRes.2.2.1
  let zNorm : Nat := sqRes.2.2.2.1
  let zEnd : Nat := sqRes.2.2.2.2.1
  let zRung : Nat := sqRes.2.2.2.2.2
  let zMax : Nat := maxN zNorm (maxN zEnd zRung)
  let zSameElem : Nat := scaleFracHi 1 (2 * n + 1) (n * zNorm + (n + 1) * zMax)
  let rhoHex1Eff : Nat := mulHi kNonlin fieldLipHex1
  let sq1SameCap : Nat := 4 * zNorm + maxN (6 * zRung) (2 * zEnd + 3 * zRung)
  let etaDenSq1 : Nat := 2 * mulHi sq1SameCap perLinkSq1
  let avgSqSame : Nat :=
    scaleFracHi 1 (2 * n * (2 * n + 1)) (4 * n * (n + 3) * zNorm + 4 * (n + 1) * zRung)
  let etaNumSq1 : Nat := mulHi (32 * zBarMid + 2 * avgSqSame) perLinkSq1
  let etaNumHex1 : Nat :=
    mulHi (scaleFracHi 6 11 zBarMid + scaleFracHi 5 11 zSameElem) rhoHex1Eff
  let etaNumRest : Nat := mulHi (zBarMid + zSameElem) rho1SliceRest + mulHi zMax rhoExt
  let etaDen : Nat :=
    etaDenSq1 + mulHi zMax (scaleFracHi 5 11 rhoHex1Eff + rho1SliceRest + rhoExt)
  let etaNum : Nat := etaNumSq1 + etaNumHex1 + etaNumRest
  let qLo : Nat := fLo cw.qStar
  let qHi : Nat := fHi cw.qStar
  let contractOk : Bool :=
    ltB etaDen S && ltB qHi S &&
    leB (a0Iso + etaNum + mulHi qHi etaDen) qLo
  let seedOk : Bool :=
    if cw.checkSeed then
      let a0Seed : Nat := 1200000
      let lhsSeed : Nat :=
        21504 * cw.bNum * 5001 * 5001 * (a0Seed ^ 4) * 5000 * cw.qStar.den
      let rhsSeed : Nat :=
        3 * cw.bDen * 5000 * 5000 * (cw.qStar.den - cw.qStar.num) * (1 <<< 120)
      ltB cw.qStar.num cw.qStar.den && leB lhsSeed rhsSeed
    else true
  posBasic && kp1Ok && kp2Ok && ev0.ok && evSv.ok && evSv2.ok &&
  ltB (2 * omegaNonlin) (4 * S) && leB xComputedHi xWLo &&
  sqRes.1 && contractOk && seedOk
"""
    )

    for cert_name, c in data["certificates"].items():
        b_num, b_den = (int(x) for x in c["beta"].split("/"))
        if "/" in c["r_ext"]:
            rx_num, rx_den = (int(x) for x in c["r_ext"].split("/"))
        else:
            rx_num, rx_den = int(c["r_ext"]), 1
        n_side = int(c["N"])
        m_cap = 20 if n_side == 8 else 1160
        k0_ret = 4 if n_side == 8 else 7
        check_seed = "true" if rx_num == 0 else "false"

        wsq = c["witness_sq"]
        an_rows = [wsq["A_n"][str(k)] for k in range(1, n_side)]
        ae_rows = [wsq["A_e"][str(k)] for k in range(1, n_side)]
        p_rows = [wsq["P"][str(k)] for k in range(1, n_side)]
        o_rows = [wsq["O"][str(k)] for k in range(1, n_side)]
        rn_rows = [wsq["R_n"][str(k)] for k in range(0, n_side)]
        re_rows = [wsq["R_e"][str(k)] for k in range(0, n_side)]
        un_rows = [wsq["U_n"][str(k)] for k in range(1, n_side)]
        ue_rows = [wsq["U_e"][str(k)] for k in range(1, n_side)]
        y_rows = [wsq["Y"][str(k)] for k in range(1, n_side)]
        ot_rows = [wsq["O_term"][str(k)] for k in range(1, n_side)]
        tn_rows = [wsq["T_n"][str(k)] for k in range(0, n_side)]
        te_rows = [wsq["T_e"][str(k)] for k in range(0, n_side)]
        wn_rows = [wsq["W_n"][str(y0)] for y0 in range(0, n_side)]
        we_rows = [wsq["W_e"][str(y0)] for y0 in range(0, n_side)]
        z_rows = [wsq["Z"][str(y0)] for y0 in range(0, n_side)]

        def fmt_mat(mat):
            return "[\n      " + ",\n      ".join(fmt_frac_list_lean(r) for r in mat) + "\n    ]"

        wkp = c["witness_kp"]
        lines.append(f"\ndef sq_{cert_name} : SquareWitness := ⟨")
        lines.append(f"  {n_side},")
        lines.append(f"  {fmt_mat(an_rows)},")
        lines.append(f"  {fmt_frac_list_lean(ae_rows)},")
        lines.append(f"  {fmt_mat(p_rows)},")
        lines.append(f"  {fmt_mat(o_rows)},")
        lines.append(f"  {fmt_mat(rn_rows)},")
        lines.append(f"  {fmt_frac_list_lean(re_rows)},")
        lines.append(f"  {fmt_mat(un_rows)},")
        lines.append(f"  {fmt_frac_list_lean(ue_rows)},")
        lines.append(f"  {fmt_mat(y_rows)},")
        lines.append(f"  {fmt_mat(ot_rows)},")
        lines.append(f"  {fmt_mat(tn_rows)},")
        lines.append(f"  {fmt_frac_list_lean(te_rows)},")
        lines.append(f"  {fmt_mat(wn_rows)},")
        lines.append(f"  {fmt_frac_list_lean(we_rows)},")
        lines.append(f"  {fmt_mat(z_rows)}")
        lines.append("⟩")

        lines.append(f"\ndef cw_{cert_name} : CertWitness := ⟨")
        lines.append(f"  {b_num}, {b_den}, {n_side}, {rx_num}, {rx_den}, {m_cap}, {k0_ret},")
        lines.append(f"  {fmt_frac_lean(c['alpha'])}, {fmt_frac_lean(c['a4'])}, {fmt_frac_lean(c['a6'])},")
        lines.append(f"  {fmt_frac_lean(c['alpha2'])}, {fmt_frac_lean(c['a4_2'])}, {fmt_frac_lean(c['a6_2'])},")
        lines.append(f"  {fmt_frac_lean(wkp['T_cert_a'][0])}, {fmt_frac_lean(wkp['T_cert_a'][1])},")
        lines.append(f"  {fmt_frac_lean(wkp['T_cert_a2'][0])}, {fmt_frac_lean(wkp['T_cert_a2'][1])},")
        lines.append(f"  {fmt_frac_lean(wkp['T_cert_0'][0])}, {fmt_frac_lean(wkp['T_cert_0'][1])},")
        lines.append(f"  {fmt_frac_lean(wkp['T_cert_Sv'][0])}, {fmt_frac_lean(wkp['T_cert_Sv'][1])},")
        lines.append(f"  {fmt_frac_lean(wkp['T_cert_Sv2'][0])}, {fmt_frac_lean(wkp['T_cert_Sv2'][1])},")
        lines.append(f"  {fmt_frac_lean(c['x_hi'])}, {fmt_frac_lean(c['q_star'])}, {check_seed}, sq_{cert_name}")
        lines.append("⟩")
        lines.append(f"\ntheorem cert_{cert_name}_ok : verifyFullCert cw_{cert_name} = true := by decide +kernel")
        lines.append(f"#print axioms cert_{cert_name}_ok")

    lines.append("\nend YM4D.CellsCarbonQ12\n")

    lean_path = here / "CellsCarbonQ12.lean"
    lean_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {lean_path.name} ({len(lines)} lines).")


if __name__ == "__main__":
    generate_lean()

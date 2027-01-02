import Init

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

def cycZ3Tab : List Nat := [24, 264, 4584, 88560, 1750800, 35734104, 746728584, 15897615744, 343671663144, 7524162919944, 166496558959104, 3717950399511504, 83677722981213504, 1896202044315951864, 43228246790680286664, 990740800773034771104, 22814520339698106823704]
def wrap10Tab : List Nat := [0, 0, 0, 6, 1296, 138600, 8806080, 416991240, 16412531046, 575138369256, 18681782665680, 576065416976400, 17107642690937400, 493951729935288102, 13955849144715333312, 387603071149887276720, 10617492593479889940840]
def wrap16Tab : List Nat := [0, 0, 0, 0, 0, 0, 6, 3240, 777240, 103212120, 9275772456, 632136552840, 35248864732200, 1694010695614200, 72768781756280286, 2867286889929875664, 105586399686572409456]
def arcTab : List Nat := [4, 80, 1320, 24197, 468225, 9414168, 195448340, 4170138720, 91111148888, 2031737330160, 46100262401692, 1061351364261580]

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


def sq_beta_27_50_n10 : SquareWitness := ⟨
  8,
  [
      [⟨68896247755, 28994070832⟩, ⟨16189457691, 7248517708⟩, ⟨127057960485, 57988141664⟩, ⟨75908847855, 34792884998⟩, ⟨75908847855, 34792884998⟩, ⟨127057960485, 57988141664⟩, ⟨16189457691, 7248517708⟩, ⟨68896247755, 28994070832⟩],
      [⟨108896196456, 47915542783⟩, ⟨77564337454, 35936657087⟩, ⟨76342533244, 35936657087⟩, ⟨101432776481, 47915542783⟩, ⟨101432776481, 47915542783⟩, ⟨76342533244, 35936657087⟩, ⟨77564337454, 35936657087⟩, ⟨108896196456, 47915542783⟩],
      [⟨153146271037, 67566795835⟩, ⟨88702278566, 41183570795⟩, ⟨9771025450, 4607951977⟩, ⟨84391711697, 39935583801⟩, ⟨84391711697, 39935583801⟩, ⟨9771025450, 4607951977⟩, ⟨88702278566, 41183570795⟩, ⟨153146271037, 67566795835⟩],
      [⟨30267473461, 13355852855⟩, ⟨115050300853, 53423411420⟩, ⟨113270619069, 53423411420⟩, ⟨131354481200, 62165424199⟩, ⟨131354481200, 62165424199⟩, ⟨113270619069, 53423411420⟩, ⟨115050300853, 53423411420⟩, ⟨30267473461, 13355852855⟩],
      [⟨37973391161, 16756329231⟩, ⟨16238439559, 7540348154⟩, ⟨79936354827, 37701740770⟩, ⟨99319696388, 47004767713⟩, ⟨99319696388, 47004767713⟩, ⟨79936354827, 37701740770⟩, ⟨16238439559, 7540348154⟩, ⟨37973391161, 16756329231⟩],
      [⟨72615243217, 32042584438⟩, ⟨138009898101, 64085168876⟩, ⟨133673553862, 63046751787⟩, ⟨112400910474, 53195696821⟩, ⟨112400910474, 53195696821⟩, ⟨133673553862, 63046751787⟩, ⟨138009898101, 64085168876⟩, ⟨72615243217, 32042584438⟩],
      [⟨139378820386, 61503033919⟩, ⟨132449166796, 61503033919⟩, ⟨130400515614, 61503033919⟩, ⟨129954061859, 61503033919⟩, ⟨129954061859, 61503033919⟩, ⟨130400515614, 61503033919⟩, ⟨132449166796, 61503033919⟩, ⟨139378820386, 61503033919⟩]
    ],
  [⟨4336830339, 1812129427⟩, ⟨20509719322, 8966651281⟩, ⟨154116587896, 67566795835⟩, ⟨30458960843, 13355852855⟩, ⟨85980612897, 37701740770⟩, ⟨146149189017, 64085168876⟩, ⟨140260506002, 61503033919⟩],
  [
      [⟨19473589678, 4360697661⟩, ⟨59021716983, 15989224757⟩, ⟨9624603203, 2693981142⟩, ⟨56826381587, 15989224757⟩, ⟨56826381587, 15989224757⟩, ⟨9624603203, 2693981142⟩, ⟨59021716983, 15989224757⟩, ⟨19473589678, 4360697661⟩],
      [⟨47213718077, 10683499864⟩, ⟨39115640407, 10683499864⟩, ⟨2783269813, 784630177⟩, ⟨150842136459, 42733999456⟩, ⟨150842136459, 42733999456⟩, ⟨2783269813, 784630177⟩, ⟨39115640407, 10683499864⟩, ⟨47213718077, 10683499864⟩],
      [⟨233184045893, 52797650767⟩, ⟨140519064959, 38398291467⟩, ⟨25534056524, 7201307727⟩, ⟨186291170196, 52797650767⟩, ⟨186291170196, 52797650767⟩, ⟨25534056524, 7201307727⟩, ⟨140519064959, 38398291467⟩, ⟨233184045893, 52797650767⟩],
      [⟨278970163841, 63166895770⟩, ⟨115576672048, 31583447885⟩, ⟨53459164779, 15077327002⟩, ⟨111436468618, 31583447885⟩, ⟨111436468618, 31583447885⟩, ⟨53459164779, 15077327002⟩, ⟨115576672048, 31583447885⟩, ⟨278970163841, 63166895770⟩],
      [⟨290381291672, 65750847947⟩, ⟨240608658037, 65750847947⟩, ⟨74194567468, 20925455189⟩, ⟨231989639605, 65750847947⟩, ⟨231989639605, 65750847947⟩, ⟨74194567468, 20925455189⟩, ⟨240608658037, 65750847947⟩, ⟨290381291672, 65750847947⟩],
      [⟨218933336912, 49572940197⟩, ⟨181407202561, 49572940197⟩, ⟨167817267582, 47330325209⟩, ⟨174908887361, 49572940197⟩, ⟨174908887361, 49572940197⟩, ⟨167817267582, 47330325209⟩, ⟨181407202561, 49572940197⟩, ⟨218933336912, 49572940197⟩],
      [⟨110943697792, 25120913131⟩, ⟨91927461455, 25120913131⟩, ⟨85040809831, 23984475871⟩, ⟨88634463245, 25120913131⟩, ⟨88634463245, 25120913131⟩, ⟨85040809831, 23984475871⟩, ⟨91927461455, 25120913131⟩, ⟨110943697792, 25120913131⟩]
    ],
  [
      [⟨17315553533, 15989224757⟩, ⟨13772675105, 15989224757⟩, ⟨2205880259, 2693981142⟩, ⟨12959723607, 15989224757⟩, ⟨12959723607, 15989224757⟩, ⟨2205880259, 2693981142⟩, ⟨13772675105, 15989224757⟩, ⟨17315553533, 15989224757⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨16067242551, 67032197978⟩, ⟨43237489996, 184338544439⟩, ⟨65448199866, 283332833509⟩, ⟨50892287491, 221206253325⟩, ⟨50892287491, 221206253325⟩, ⟨65448199866, 283332833509⟩, ⟨43237489996, 184338544439⟩, ⟨16067242551, 67032197978⟩],
      [⟨46111651900, 203549252579⟩, ⟨68680707119, 305323878867⟩, ⟨13300824496, 59797215561⟩, ⟨25791765968, 116313858617⟩, ⟨25791765968, 116313858617⟩, ⟨13300824496, 59797215561⟩, ⟨68680707119, 305323878867⟩, ⟨46111651900, 203549252579⟩],
      [⟨1742846203, 7719694725⟩, ⟨64493965142, 287453359945⟩, ⟨15617768420, 70371627137⟩, ⟨15459244433, 69867136097⟩, ⟨15459244433, 69867136097⟩, ⟨15617768420, 70371627137⟩, ⟨64493965142, 287453359945⟩, ⟨1742846203, 7719694725⟩],
      [⟨48460987607, 214694384584⟩, ⟨24081039625, 107347192292⟩, ⟨18952591459, 85409121408⟩, ⟨34544559222, 156141370609⟩, ⟨34544559222, 156141370609⟩, ⟨18952591459, 85409121408⟩, ⟨24081039625, 107347192292⟩, ⟨48460987607, 214694384584⟩],
      [⟨24721010677, 109521605752⟩, ⟨44223474309, 197138890355⟩, ⟨63644197594, 286812319619⟩, ⟨67970647720, 307229439513⟩, ⟨67970647720, 307229439513⟩, ⟨63644197594, 286812319619⟩, ⟨44223474309, 197138890355⟩, ⟨24721010677, 109521605752⟩],
      [⟨35641657288, 157903506763⟩, ⟨35421919333, 157903506763⟩, ⟨65823744328, 296634571331⟩, ⟨57996146927, 262144493650⟩, ⟨57996146927, 262144493650⟩, ⟨65823744328, 296634571331⟩, ⟨35421919333, 157903506763⟩, ⟨35641657288, 157903506763⟩],
      [⟨6933421675, 30717192328⟩, ⟨3445337903, 15358596164⟩, ⟨21692813375, 97758622384⟩, ⟨67957893461, 307171923280⟩, ⟨67957893461, 307171923280⟩, ⟨21692813375, 97758622384⟩, ⟨3445337903, 15358596164⟩, ⟨6933421675, 30717192328⟩]
    ],
  [⟨0, 1⟩, ⟨24332114497, 100548296967⟩, ⟨39792573684, 174130688923⟩, ⟨12304881481, 54037863075⟩, ⟨48877306957, 214694384584⟩, ⟨44880053949, 197138890355⟩, ⟨35947815953, 157903506763⟩, ⟨6992979127, 30717192328⟩],
  [
      [⟨27273313653, 12518446925⟩, ⟨136366568263, 62592234625⟩, ⟨7575920459, 3477346368⟩, ⟨136366568262, 62592234625⟩, ⟨136366568262, 62592234625⟩, ⟨7575920459, 3477346368⟩, ⟨136366568263, 62592234625⟩, ⟨27273313653, 12518446925⟩],
      [⟨134376566504, 60346502611⟩, ⟨134219744877, 60346502611⟩, ⟨134116977915, 60346502611⟩, ⟨98327326702, 44254101915⟩, ⟨98327326702, 44254101915⟩, ⟨134116977915, 60346502611⟩, ⟨134219744877, 60346502611⟩, ⟨134376566504, 60346502611⟩],
      [⟨103234094337, 46287396950⟩, ⟨147363080882, 66124852787⟩, ⟨147266726308, 66124852787⟩, ⟨20395727667, 9160152767⟩, ⟨20395727667, 9160152767⟩, ⟨147266726308, 66124852787⟩, ⟨147363080882, 66124852787⟩, ⟨103234094337, 46287396950⟩],
      [⟨42108982649, 18877384238⟩, ⟨8419709855, 3777116221⟩, ⟨86512250342, 38833476147⟩, ⟨62903780349, 28242528107⟩, ⟨62903780349, 28242528107⟩, ⟨86512250342, 38833476147⟩, ⟨8419709855, 3777116221⟩, ⟨42108982649, 18877384238⟩],
      [⟨116450996646, 52203419281⟩, ⟨5333787737, 2392656717⟩, ⟨131214290999, 58896165342⟩, ⟨133267382149, 59831025109⟩, ⟨133267382149, 59831025109⟩, ⟨131214290999, 58896165342⟩, ⟨5333787737, 2392656717⟩, ⟨116450996646, 52203419281⟩],
      [⟨39067885855, 17513521199⟩, ⟨117126042397, 52540563597⟩, ⟨106604427239, 47849441847⟩, ⟨62172119803, 27912174411⟩, ⟨62172119803, 27912174411⟩, ⟨106604427239, 47849441847⟩, ⟨117126042397, 52540563597⟩, ⟨39067885855, 17513521199⟩],
      [⟨69500639558, 31156015911⟩, ⟨69454647650, 31156015911⟩, ⟨46275363123, 20770677274⟩, ⟨138795313075, 62312031822⟩, ⟨138795313075, 62312031822⟩, ⟨46275363123, 20770677274⟩, ⟨69454647650, 31156015911⟩, ⟨69500639558, 31156015911⟩]
    ],
  [⟨27273313653, 12518446925⟩, ⟨89622477919, 40231001741⟩, ⟨51637163864, 23143698475⟩, ⟨28885387169, 12944492049⟩, ⟨77662263901, 34802279520⟩, ⟨131901993143, 59108134046⟩, ⟨139051727771, 62312031822⟩],
  [
      [⟨123141251113, 56521817417⟩, ⟨123141250683, 56521817417⟩, ⟨117570501476, 53964844311⟩, ⟨123141250615, 56521817417⟩, ⟨123141250615, 56521817417⟩, ⟨117570501476, 53964844311⟩, ⟨123141250683, 56521817417⟩, ⟨123141251113, 56521817417⟩],
      [⟨130881700694, 59473795033⟩, ⟨130613484575, 59473795033⟩, ⟨124641574977, 56783278319⟩, ⟨130529291539, 59473795033⟩, ⟨130529291539, 59473795033⟩, ⟨124641574977, 56783278319⟩, ⟨130613484575, 59473795033⟩, ⟨130881700694, 59473795033⟩],
      [⟨54687423658, 24831865293⟩, ⟨20790644679, 9459758207⟩, ⟨14880515197, 6773858337⟩, ⟨109084980137, 49663730586⟩, ⟨109084980137, 49663730586⟩, ⟨14880515197, 6773858337⟩, ⟨20790644679, 9459758207⟩, ⟨54687423658, 24831865293⟩],
      [⟨131546688459, 59726563394⟩, ⟨65639855246, 29863281697⟩, ⟨93962399786, 42768458827⟩, ⟨98402325869, 44794922545⟩, ⟨98402325869, 44794922545⟩, ⟨93962399786, 42768458827⟩, ⟨65639855246, 29863281697⟩, ⟨131546688459, 59726563394⟩],
      [⟨67309030846, 30560161601⟩, ⟨76768777079, 34925898972⟩, ⟨44071929465, 20059641149⟩, ⟨24615726355, 11205392587⟩, ⟨24615726355, 11205392587⟩, ⟨44071929465, 20059641149⟩, ⟨76768777079, 34925898972⟩, ⟨67309030846, 30560161601⟩],
      [⟨81765112521, 37123536155⟩, ⟨81599528651, 37123536155⟩, ⟨38936295161, 17722057963⟩, ⟨16310475057, 7424707231⟩, ⟨16310475057, 7424707231⟩, ⟨38936295161, 17722057963⟩, ⟨81599528651, 37123536155⟩, ⟨81765112521, 37123536155⟩],
      [⟨112113961223, 50902696620⟩, ⟨37295642713, 16967565540⟩, ⟨21355334081, 9719985038⟩, ⟨9318524434, 4241891385⟩, ⟨9318524434, 4241891385⟩, ⟨21355334081, 9719985038⟩, ⟨37295642713, 16967565540⟩, ⟨112113961223, 50902696620⟩]
    ],
  [
      [⟨123141251113, 56521817417⟩, ⟨123141250683, 56521817417⟩, ⟨117570501476, 53964844311⟩, ⟨123141250615, 56521817417⟩, ⟨123141250615, 56521817417⟩, ⟨117570501476, 53964844311⟩, ⟨123141250683, 56521817417⟩, ⟨123141251113, 56521817417⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨45881909283, 180063669031⟩, ⟨45881909308, 180063669031⟩, ⟨50701703396, 198978963093⟩, ⟨45881909311, 180063669031⟩, ⟨45881909311, 180063669031⟩, ⟨50701703396, 198978963093⟩, ⟨45881909308, 180063669031⟩, ⟨45881909283, 180063669031⟩],
      [⟨15514597146, 59462897371⟩, ⟨26569033787, 101936395493⟩, ⟨44356634690, 170318620959⟩, ⟨54496222425, 209309398747⟩, ⟨54496222425, 209309398747⟩, ⟨44356634690, 170318620959⟩, ⟨26569033787, 101936395493⟩, ⟨15514597146, 59462897371⟩],
      [⟨49925804620, 191022940091⟩, ⟨37125702588, 142130163763⟩, ⟨5903671386, 22616730169⟩, ⟨4904588058, 18794071241⟩, ⟨4904588058, 18794071241⟩, ⟨5903671386, 22616730169⟩, ⟨37125702588, 142130163763⟩, ⟨49925804620, 191022940091⟩],
      [⟨58597202511, 224160402466⟩, ⟨53572445025, 205035644851⟩, ⟨43110787536, 165100895221⟩, ⟨52529522919, 201220350889⟩, ⟨52529522919, 201220350889⟩, ⟨43110787536, 165100895221⟩, ⟨53572445025, 205035644851⟩, ⟨58597202511, 224160402466⟩],
      [⟨10364405728, 39647349999⟩, ⟨61741538350, 236289815013⟩, ⟨35049611106, 134221375631⟩, ⟨34798556011, 133291690522⟩, ⟨34798556011, 133291690522⟩, ⟨35049611106, 134221375631⟩, ⟨61741538350, 236289815013⟩, ⟨10364405728, 39647349999⟩],
      [⟨27033043997, 103409955784⟩, ⟨20265615247, 77557466838⟩, ⟨44025749741, 168593405869⟩, ⟨43027461347, 164809617031⟩, ⟨43027461347, 164809617031⟩, ⟨44025749741, 168593405869⟩, ⟨20265615247, 77557466838⟩, ⟨27033043997, 103409955784⟩],
      [⟨43960646687, 168163210599⟩, ⟨66957397815, 256248701866⟩, ⟨41926911199, 160555726857⟩, ⟨14634364820, 56054403533⟩, ⟨14634364820, 56054403533⟩, ⟨41926911199, 160555726857⟩, ⟨66957397815, 256248701866⟩, ⟨43960646687, 168163210599⟩]
    ],
  [⟨0, 1⟩, ⟨45881909283, 180063669031⟩, ⟨11826448425, 45305064664⟩, ⟨43704728693, 167145072579⟩, ⟨40198053089, 153709990263⟩, ⟨44240046721, 169162026660⟩, ⟨45637379449, 174504300384⟩, ⟨14659686866, 56054403533⟩],
  [
      [⟨123878596341, 55532765182⟩, ⟨148555955921, 66639318218⟩, ⟨61861242396, 27766382591⟩, ⟨123695060855, 55532765182⟩, ⟨123695060855, 55532765182⟩, ⟨61861242396, 27766382591⟩, ⟨148555955921, 66639318218⟩, ⟨123878596341, 55532765182⟩],
      [⟨40991966087, 18022563283⟩, ⟨136465733205, 60075210944⟩, ⟨81782486513, 36045126566⟩, ⟨149870227825, 66082732038⟩, ⟨149870227825, 66082732038⟩, ⟨81782486513, 36045126566⟩, ⟨136465733205, 60075210944⟩, ⟨40991966087, 18022563283⟩],
      [⟨126347411946, 55470915385⟩, ⟨44884623030, 19722992137⟩, ⟨134509996201, 59168976411⟩, ⟨147347620967, 64842713875⟩, ⟨147347620967, 64842713875⟩, ⟨134509996201, 59168976411⟩, ⟨44884623030, 19722992137⟩, ⟨126347411946, 55470915385⟩],
      [⟨88668558126, 38922836233⟩, ⟨132899499009, 58384254349⟩, ⟨6509568871, 2862672147⟩, ⟨103435365553, 45505333869⟩, ⟨103435365553, 45505333869⟩, ⟨6509568871, 2862672147⟩, ⟨132899499009, 58384254349⟩, ⟨88668558126, 38922836233⟩],
      [⟨88668558126, 38922836233⟩, ⟨132899499009, 58384254349⟩, ⟨6509568871, 2862672147⟩, ⟨103435365553, 45505333869⟩, ⟨103435365553, 45505333869⟩, ⟨6509568871, 2862672147⟩, ⟨132899499009, 58384254349⟩, ⟨88668558126, 38922836233⟩],
      [⟨126347411946, 55470915385⟩, ⟨44884623030, 19722992137⟩, ⟨134509996201, 59168976411⟩, ⟨147347620967, 64842713875⟩, ⟨147347620967, 64842713875⟩, ⟨134509996201, 59168976411⟩, ⟨44884623030, 19722992137⟩, ⟨126347411946, 55470915385⟩],
      [⟨40991966087, 18022563283⟩, ⟨136465733205, 60075210944⟩, ⟨81782486513, 36045126566⟩, ⟨149870227825, 66082732038⟩, ⟨149870227825, 66082732038⟩, ⟨81782486513, 36045126566⟩, ⟨136465733205, 60075210944⟩, ⟨40991966087, 18022563283⟩],
      [⟨123878596341, 55532765182⟩, ⟨148555955921, 66639318218⟩, ⟨61861242396, 27766382591⟩, ⟨123695060855, 55532765182⟩, ⟨123695060855, 55532765182⟩, ⟨61861242396, 27766382591⟩, ⟨148555955921, 66639318218⟩, ⟨123878596341, 55532765182⟩]
    ],
  [⟨61961776230, 27766382591⟩, ⟨136741098139, 60075210944⟩, ⟨71861041594, 31527414799⟩, ⟨82391111212, 36142633645⟩, ⟨82391111212, 36142633645⟩, ⟨71861041594, 31527414799⟩, ⟨136741098139, 60075210944⟩, ⟨61961776230, 27766382591⟩],
  [
      [⟨140933788121, 63987652179⟩, ⟨1420690871, 646339921⟩, ⟨86851151639, 39530722304⟩, ⟨96639916399, 43991510873⟩, ⟨96639916399, 43991510873⟩, ⟨86851151639, 39530722304⟩, ⟨1420690871, 646339921⟩, ⟨140933788121, 63987652179⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨140933788121, 63987652179⟩, ⟨1420690871, 646339921⟩, ⟨86851151639, 39530722304⟩, ⟨96639916399, 43991510873⟩, ⟨96639916399, 43991510873⟩, ⟨86851151639, 39530722304⟩, ⟨1420690871, 646339921⟩, ⟨140933788121, 63987652179⟩]
    ]
⟩

def cw_beta_27_50_n10 : CertWitness := ⟨
  27, 50, 8, 0, 1, 20, 4,
  ⟨1, 40⟩, ⟨4235928846, 57772888567⟩, ⟨2369838187, 22131169616⟩,
  ⟨4, 125⟩, ⟨603065231, 6340888582⟩, ⟨2588429059, 18627035674⟩,
  ⟨9991276631, 396648821617⟩, ⟨54397140545, 380568668908⟩,
  ⟨46451167043, 1773325508163⟩, ⟨4243542035, 28159958982⟩,
  ⟨26000364685, 1182651766883⟩, ⟨36247788395, 303075579609⟩,
  ⟨37806232329, 1504215842168⟩, ⟨21693659183, 133842206462⟩,
  ⟨37461050365, 1431641449181⟩, ⟨44170520476, 248739464823⟩,
  ⟨2814309539, 20808198740⟩, ⟨2347170188, 3549536175⟩, true, sq_beta_27_50_n10
⟩

theorem cert_beta_27_50_n10_ok : verifyFullCert cw_beta_27_50_n10 = true := by decide +kernel
#print axioms cert_beta_27_50_n10_ok

def sq_beta_557_1000_n10 : SquareWitness := ⟨
  8,
  [
      [⟨17098122556, 6910314371⟩, ⟨112489286754, 48372200597⟩, ⟨110267248171, 48372200597⟩, ⟨109757189039, 48372200597⟩, ⟨109757189039, 48372200597⟩, ⟨110267248171, 48372200597⟩, ⟨112489286754, 48372200597⟩, ⟨17098122556, 6910314371⟩],
      [⟨41975436372, 17786066939⟩, ⟨14858506265, 6627704711⟩, ⟨116927062435, 53021637687⟩, ⟨65522431254, 29824671199⟩, ⟨65522431254, 29824671199⟩, ⟨116927062435, 53021637687⟩, ⟨14858506265, 6627704711⟩, ⟨41975436372, 17786066939⟩],
      [⟨151135115791, 64246064000⟩, ⟨109459279817, 48949382095⟩, ⟨53011935253, 24092274000⟩, ⟨17605475641, 8030758000⟩, ⟨17605475641, 8030758000⟩, ⟨53011935253, 24092274000⟩, ⟨109459279817, 48949382095⟩, ⟨151135115791, 64246064000⟩],
      [⟨43759860356, 18605871607⟩, ⟨83197571285, 37211743214⟩, ⟨81867606361, 37211743214⟩, ⟨122349609770, 55817614821⟩, ⟨122349609770, 55817614821⟩, ⟨81867606361, 37211743214⟩, ⟨83197571285, 37211743214⟩, ⟨43759860356, 18605871607⟩],
      [⟨105869556768, 45014391241⟩, ⟨100641476469, 45014391241⟩, ⟨99032842983, 45014391241⟩, ⟨107918739432, 49234490419⟩, ⟨107918739432, 49234490419⟩, ⟨99032842983, 45014391241⟩, ⟨100641476469, 45014391241⟩, ⟨105869556768, 45014391241⟩],
      [⟨10572157146, 4495151255⟩, ⟨37687806389, 16856817206⟩, ⟨148341667257, 67427268824⟩, ⟨55423506454, 25285225809⟩, ⟨55423506454, 25285225809⟩, ⟨148341667257, 67427268824⟩, ⟨37687806389, 16856817206⟩, ⟨10572157146, 4495151255⟩],
      [⟨31351359304, 13330213421⟩, ⟨6208992363, 2777127796⟩, ⟨128304748225, 58319683717⟩, ⟨96250579693, 43911291270⟩, ⟨96250579693, 43911291270⟩, ⟨128304748225, 58319683717⟩, ⟨6208992363, 2777127796⟩, ⟨31351359304, 13330213421⟩]
    ],
  [⟨17224110423, 6910314371⟩, ⟨162258663752, 68298497047⟩, ⟨152120432353, 64246064000⟩, ⟨132133812298, 55817614821⟩, ⟨106558344397, 45014391241⟩, ⟨119710562623, 50570451618⟩, ⟨138054564459, 58319683717⟩],
  [
      [⟨186178636613, 40740438633⟩, ⟨51621208315, 13580146211⟩, ⟨64407163338, 17510251153⟩, ⟨130404883627, 35647883804⟩, ⟨130404883627, 35647883804⟩, ⟨64407163338, 17510251153⟩, ⟨51621208315, 13580146211⟩, ⟨186178636613, 40740438633⟩],
      [⟨243242940009, 53853201260⟩, ⟨50707263911, 13463300315⟩, ⟨128690573089, 35270278020⟩, ⟨130322554316, 35902134173⟩, ⟨130322554316, 35902134173⟩, ⟨128690573089, 35270278020⟩, ⟨50707263911, 13463300315⟩, ⟨243242940009, 53853201260⟩],
      [⟨187033620853, 41441265309⟩, ⟨51994554187, 13813755103⟩, ⟨197954581823, 54282565001⟩, ⟨50117789440, 13813755103⟩, ⟨50117789440, 13813755103⟩, ⟨197954581823, 54282565001⟩, ⟨51994554187, 13813755103⟩, ⟨187033620853, 41441265309⟩],
      [⟨92820306220, 20567390183⟩, ⟨206431381247, 54846373821⟩, ⟨147362720233, 40410832760⟩, ⟨74618254356, 20567390183⟩, ⟨74618254356, 20567390183⟩, ⟨147362720233, 40410832760⟩, ⟨206431381247, 54846373821⟩, ⟨92820306220, 20567390183⟩],
      [⟨180649827789, 40029048818⟩, ⟨13696486037, 3639004438⟩, ⟨143401172369, 39324561428⟩, ⟨145224616407, 40029048818⟩, ⟨145224616407, 40029048818⟩, ⟨143401172369, 39324561428⟩, ⟨13696486037, 3639004438⟩, ⟨180649827789, 40029048818⟩],
      [⟨6258767765, 1386840953⟩, ⟨78296871409, 20802614295⟩, ⟨223571549053, 61309502064⟩, ⟨226414417577, 62407842885⟩, ⟨226414417577, 62407842885⟩, ⟨223571549053, 61309502064⟩, ⟨78296871409, 20802614295⟩, ⟨6258767765, 1386840953⟩],
      [⟨227408547734, 50390029453⟩, ⟨137933069401, 36647294147⟩, ⟨14158322071, 3882603528⟩, ⟨132955655898, 36647294147⟩, ⟨132955655898, 36647294147⟩, ⟨14158322071, 3882603528⟩, ⟨137933069401, 36647294147⟩, ⟨227408547734, 50390029453⟩]
    ],
  [
      [⟨47663864497, 40740438633⟩, ⟨38181339677, 40740438633⟩, ⟨62373869828, 70041004613⟩, ⟨62816873034, 71295767609⟩, ⟨62816873034, 71295767609⟩, ⟨62373869828, 70041004613⟩, ⟨38181339677, 40740438633⟩, ⟨47663864497, 40740438633⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨42793061494, 166899737749⟩, ⟨55769004371, 222532983666⟩, ⟨8844509658, 35866775413⟩, ⟨35854080482, 146037270531⟩, ⟨35854080482, 146037270531⟩, ⟨8844509658, 35866775413⟩, ⟨55769004371, 222532983666⟩, ⟨42793061494, 166899737749⟩],
      [⟨27424047246, 113567375987⟩, ⟨40561085425, 169276554603⟩, ⟨17501599188, 73909950301⟩, ⟨37451804904, 158696769937⟩, ⟨37451804904, 158696769937⟩, ⟨17501599188, 73909950301⟩, ⟨40561085425, 169276554603⟩, ⟨27424047246, 113567375987⟩],
      [⟨48586762803, 202032692284⟩, ⟨38300220100, 160343406573⟩, ⟨23435189512, 99238518685⟩, ⟨63406033001, 269376923045⟩, ⟨63406033001, 269376923045⟩, ⟨23435189512, 99238518685⟩, ⟨38300220100, 160343406573⟩, ⟨48586762803, 202032692284⟩],
      [⟨54543006035, 226861790482⟩, ⟨20639070325, 86423539231⟩, ⟨42096868202, 178295326597⟩, ⟨40042315349, 170146342862⟩, ⟨40042315349, 170146342862⟩, ⟨42096868202, 178295326597⟩, ⟨20639070325, 86423539231⟩, ⟨54543006035, 226861790482⟩],
      [⟨32102483061, 133526914394⟩, ⟨46381844379, 194220966391⟩, ⟨35395987333, 149916480368⟩, ⟨8592482595, 36511265654⟩, ⟨8592482595, 36511265654⟩, ⟨35395987333, 149916480368⟩, ⟨46381844379, 194220966391⟩, ⟨32102483061, 133526914394⟩],
      [⟨8665289138, 36042405923⟩, ⟨13238715989, 55436317703⟩, ⟨36164280997, 153170638785⟩, ⟨58708143819, 249463429664⟩, ⟨58708143819, 249463429664⟩, ⟨36164280997, 153170638785⟩, ⟨13238715989, 55436317703⟩, ⟨8665289138, 36042405923⟩],
      [⟨18235757564, 75849820963⟩, ⟨11526869531, 48268067884⟩, ⟨31693824030, 134236417567⟩, ⟨37321660294, 158587705395⟩, ⟨37321660294, 158587705395⟩, ⟨31693824030, 134236417567⟩, ⟨11526869531, 48268067884⟩, ⟨18235757564, 75849820963⟩]
    ],
  [⟨0, 1⟩, ⟨43217969451, 166899737749⟩, ⟨19320917057, 79290677054⟩, ⟨24509717605, 101016346142⟩, ⟨20635431954, 85073171431⟩, ⟨16193894582, 66763457197⟩, ⟨13446408423, 55436317703⟩, ⟨52821875739, 217771946906⟩],
  [
      [⟨98051689033, 43284130959⟩, ⟨14730770183, 6502780238⟩, ⟨98051689030, 43284130959⟩, ⟨98051689030, 43284130959⟩, ⟨98051689030, 43284130959⟩, ⟨98051689030, 43284130959⟩, ⟨14730770183, 6502780238⟩, ⟨98051689033, 43284130959⟩],
      [⟨112223245017, 48277653046⟩, ⟨111360189205, 47973136069⟩, ⟨111258051463, 47973136069⟩, ⟨111223104720, 47973136069⟩, ⟨111223104720, 47973136069⟩, ⟨111258051463, 47973136069⟩, ⟨111360189205, 47973136069⟩, ⟨112223245017, 48277653046⟩],
      [⟨113117567341, 48560919208⟩, ⟨103217916066, 44353296239⟩, ⟨21956740445, 9442400957⟩, ⟨117068034721, 50359471771⟩, ⟨117068034721, 50359471771⟩, ⟨21956740445, 9442400957⟩, ⟨103217916066, 44353296239⟩, ⟨113117567341, 48560919208⟩],
      [⟨30348559847, 13025454559⟩, ⟨120041782957, 51564686088⟩, ⟨80801835911, 34734545490⟩, ⟨145402623973, 62522181882⟩, ⟨145402623973, 62522181882⟩, ⟨80801835911, 34734545490⟩, ⟨120041782957, 51564686088⟩, ⟨30348559847, 13025454559⟩],
      [⟨120196594001, 51585839234⟩, ⟨6158879976, 2645427653⟩, ⟨102866681647, 44216433628⟩, ⟨59989059068, 25792919617⟩, ⟨59989059068, 25792919617⟩, ⟨102866681647, 44216433628⟩, ⟨6158879976, 2645427653⟩, ⟨120196594001, 51585839234⟩],
      [⟨123427959467, 52972273902⟩, ⟨3322694767, 1427182952⟩, ⟨112890061483, 48524220368⟩, ⟨112859135733, 48524220368⟩, ⟨112859135733, 48524220368⟩, ⟨112890061483, 48524220368⟩, ⟨3322694767, 1427182952⟩, ⟨123427959467, 52972273902⟩],
      [⟨26431214695, 11343615291⟩, ⟨123245214522, 52936871359⟩, ⟨146137622859, 62815043525⟩, ⟨59637507065, 25641297064⟩, ⟨59637507065, 25641297064⟩, ⟨146137622859, 62815043525⟩, ⟨123245214522, 52936871359⟩, ⟨26431214695, 11343615291⟩]
    ],
  [⟨142620638593, 62958735940⟩, ⟨78107244159, 33584454293⟩, ⟨82003771336, 35187697317⟩, ⟨145736408879, 62522181882⟩, ⟨120248059877, 51585839234⟩, ⟨92610481768, 39729205427⟩, ⟨92548713249, 39702653519⟩],
  [
      [⟨106914614175, 47196599203⟩, ⟨80185960361, 35397449402⟩, ⟨19693683809, 8693618850⟩, ⟨80185960317, 35397449402⟩, ⟨80185960317, 35397449402⟩, ⟨19693683809, 8693618850⟩, ⟨80185960361, 35397449402⟩, ⟨106914614175, 47196599203⟩],
      [⟨111353759186, 48553525181⟩, ⟨3830391445, 1674259489⟩, ⟨109057965837, 47699012090⟩, ⟨110992102324, 48553525181⟩, ⟨110992102324, 48553525181⟩, ⟨109057965837, 47699012090⟩, ⟨3830391445, 1674259489⟩, ⟨111353759186, 48553525181⟩],
      [⟨19293289598, 8403855549⟩, ⟨95978887891, 41910136763⟩, ⟨129571530571, 56612247103⟩, ⟨131870792521, 57626438050⟩, ⟨131870792521, 57626438050⟩, ⟨129571530571, 56612247103⟩, ⟨95978887891, 41910136763⟩, ⟨19293289598, 8403855549⟩],
      [⟨80247980310, 34950737183⟩, ⟨71157341508, 31067321941⟩, ⟨157196083001, 68671250101⟩, ⟨111295081052, 48627112603⟩, ⟨111295081052, 48627112603⟩, ⟨157196083001, 68671250101⟩, ⟨71157341508, 31067321941⟩, ⟨80247980310, 34950737183⟩],
      [⟨69186933245, 30132717421⟩, ⟨100390271965, 43829407158⟩, ⟨98567360473, 43058035727⟩, ⟨50158678457, 21914703579⟩, ⟨50158678457, 21914703579⟩, ⟨98567360473, 43058035727⟩, ⟨100390271965, 43829407158⟩, ⟨69186933245, 30132717421⟩],
      [⟨146366819575, 63746342763⟩, ⟨48670074315, 21248780921⟩, ⟨143359069479, 62624445142⟩, ⟨48634792590, 21248780921⟩, ⟨48634792590, 21248780921⟩, ⟨143359069479, 62624445142⟩, ⟨48670074315, 21248780921⟩, ⟨146366819575, 63746342763⟩],
      [⟨112323386796, 48919554191⟩, ⟨112049746346, 48919554191⟩, ⟨74903996108, 32720748397⟩, ⟨111968551084, 48919554191⟩, ⟨111968551084, 48919554191⟩, ⟨74903996108, 32720748397⟩, ⟨112049746346, 48919554191⟩, ⟨112323386796, 48919554191⟩]
    ],
  [
      [⟨106914614175, 47196599203⟩, ⟨80185960361, 35397449402⟩, ⟨19693683809, 8693618850⟩, ⟨80185960317, 35397449402⟩, ⟨80185960317, 35397449402⟩, ⟨19693683809, 8693618850⟩, ⟨80185960361, 35397449402⟩, ⟨106914614175, 47196599203⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨41199951271, 151384555560⟩, ⟨12379328088, 45486439229⟩, ⟨51807816601, 190361955394⟩, ⟨61799926943, 227076833338⟩, ⟨61799926943, 227076833338⟩, ⟨51807816601, 190361955394⟩, ⟨12379328088, 45486439229⟩, ⟨41199951271, 151384555560⟩],
      [⟨11112171682, 39703703631⟩, ⟨53241391613, 190464051684⟩, ⟨12628045121, 45218732837⟩, ⟨48187323237, 172608046838⟩, ⟨48187323237, 172608046838⟩, ⟨12628045121, 45218732837⟩, ⟨53241391613, 190464051684⟩, ⟨11112171682, 39703703631⟩],
      [⟨49356374707, 175952291876⟩, ⟨22064201543, 78713476137⟩, ⟨37847331565, 135130582484⟩, ⟨11010358787, 39323940787⟩, ⟨11010358787, 39323940787⟩, ⟨37847331565, 135130582484⟩, ⟨22064201543, 78713476137⟩, ⟨49356374707, 175952291876⟩],
      [⟨9465641443, 33735829262⟩, ⟨48420608777, 172673485356⟩, ⟨39622465999, 141406288144⟩, ⟨63109936247, 225296668461⟩, ⟨63109936247, 225296668461⟩, ⟨39622465999, 141406288144⟩, ⟨48420608777, 172673485356⟩, ⟨9465641443, 33735829262⟩],
      [⟨64642393165, 230377974937⟩, ⟨56076874924, 199963590875⟩, ⟨18604945873, 66392825530⟩, ⟨46937279232, 167547618137⟩, ⟨46937279232, 167547618137⟩, ⟨18604945873, 66392825530⟩, ⟨56076874924, 199963590875⟩, ⟨64642393165, 230377974937⟩],
      [⟨46809586443, 166822564088⟩, ⟨40334260836, 143825470609⟩, ⟨63104248598, 225187676017⟩, ⟨42810632915, 152814562522⟩, ⟨42810632915, 152814562522⟩, ⟨63104248598, 225187676017⟩, ⟨40334260836, 143825470609⟩, ⟨46809586443, 166822564088⟩],
      [⟨46154803112, 164488724465⟩, ⟨53817350543, 191903511880⟩, ⟨54632912804, 194957085895⟩, ⟨26040721678, 92953263565⟩, ⟨26040721678, 92953263565⟩, ⟨54632912804, 194957085895⟩, ⟨53817350543, 191903511880⟩, ⟨46154803112, 164488724465⟩]
    ],
  [⟨0, 1⟩, ⟨47941761479, 176156573741⟩, ⟨67678394351, 241674717755⟩, ⟨47710903249, 169995573663⟩, ⟨45457980154, 161931980455⟩, ⟨64674488220, 230377974937⟩, ⟨52686848479, 187675384601⟩, ⟨40405428791, 143927633909⟩],
  [
      [⟨138827040923, 59581067714⟩, ⟨18241840507, 7835318494⟩, ⟨144640632133, 62171548919⟩, ⟨138576007603, 59581067714⟩, ⟨138576007603, 59581067714⟩, ⟨144640632133, 62171548919⟩, ⟨18241840507, 7835318494⟩, ⟨138827040923, 59581067714⟩],
      [⟨123252467019, 51709058942⟩, ⟨132575502534, 55705066009⟩, ⟨47956523937, 20178579901⟩, ⟨67667826011, 28487406919⟩, ⟨67667826011, 28487406919⟩, ⟨47956523937, 20178579901⟩, ⟨132575502534, 55705066009⟩, ⟨123252467019, 51709058942⟩],
      [⟨99143524174, 41517321001⟩, ⟨66025807599, 27678214000⟩, ⟨142873592075, 59969463667⟩, ⟨107101171117, 44977097750⟩, ⟨107101171117, 44977097750⟩, ⟨142873592075, 59969463667⟩, ⟨66025807599, 27678214000⟩, ⟨99143524174, 41517321001⟩],
      [⟨132463221422, 55458883405⟩, ⟨109001158024, 45679303519⟩, ⟨163301444297, 68518955279⟩, ⟨108814245196, 45679303519⟩, ⟨108814245196, 45679303519⟩, ⟨163301444297, 68518955279⟩, ⟨109001158024, 45679303519⟩, ⟨132463221422, 55458883405⟩],
      [⟨132463221422, 55458883405⟩, ⟨109001158024, 45679303519⟩, ⟨163301444297, 68518955279⟩, ⟨108814245196, 45679303519⟩, ⟨108814245196, 45679303519⟩, ⟨163301444297, 68518955279⟩, ⟨109001158024, 45679303519⟩, ⟨132463221422, 55458883405⟩],
      [⟨99143524174, 41517321001⟩, ⟨66025807599, 27678214000⟩, ⟨142873592075, 59969463667⟩, ⟨107101171117, 44977097750⟩, ⟨107101171117, 44977097750⟩, ⟨142873592075, 59969463667⟩, ⟨66025807599, 27678214000⟩, ⟨99143524174, 41517321001⟩],
      [⟨123252467019, 51709058942⟩, ⟨132575502534, 55705066009⟩, ⟨47956523937, 20178579901⟩, ⟨67667826011, 28487406919⟩, ⟨67667826011, 28487406919⟩, ⟨47956523937, 20178579901⟩, ⟨132575502534, 55705066009⟩, ⟨123252467019, 51709058942⟩],
      [⟨138827040923, 59581067714⟩, ⟨18241840507, 7835318494⟩, ⟨144640632133, 62171548919⟩, ⟨138576007603, 59581067714⟩, ⟨138576007603, 59581067714⟩, ⟨144640632133, 62171548919⟩, ⟨18241840507, 7835318494⟩, ⟨138827040923, 59581067714⟩]
    ],
  [⟨52082345211, 22342900393⟩, ⟨115919374877, 48590560296⟩, ⟨18260116136, 7640340323⟩, ⟨149139566151, 62391243830⟩, ⟨149139566151, 62391243830⟩, ⟨18260116136, 7640340323⟩, ⟨115919374877, 48590560296⟩, ⟨52082345211, 22342900393⟩],
  [
      [⟨3090084943, 1345806574⟩, ⟨17989609933, 7854043053⟩, ⟨105977824960, 46294899471⟩, ⟨35953149997, 15708086106⟩, ⟨35953149997, 15708086106⟩, ⟨105977824960, 46294899471⟩, ⟨17989609933, 7854043053⟩, ⟨3090084943, 1345806574⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨3090084943, 1345806574⟩, ⟨17989609933, 7854043053⟩, ⟨105977824960, 46294899471⟩, ⟨35953149997, 15708086106⟩, ⟨35953149997, 15708086106⟩, ⟨105977824960, 46294899471⟩, ⟨17989609933, 7854043053⟩, ⟨3090084943, 1345806574⟩]
    ]
⟩

def cw_beta_557_1000_n10 : CertWitness := ⟨
  557, 1000, 8, 0, 1, 20, 4,
  ⟨31, 1000⟩, ⟨2395067732, 25949028939⟩, ⟨2535934994, 18777067271⟩,
  ⟨1, 25⟩, ⟨380777161, 3120302884⟩, ⟨3391688520, 18982463923⟩,
  ⟨36756817387, 1177750953639⟩, ⟨39705442553, 203017823753⟩,
  ⟨57920788802, 1755759567973⟩, ⟨809498756, 3791533759⟩,
  ⟨57487917607, 2207578179945⟩, ⟨27577755673, 183205909095⟩,
  ⟨58258247648, 1873625161983⟩, ⟨22232304761, 96393806583⟩,
  ⟨64103985375, 1943670527291⟩, ⟨48675680173, 182122577539⟩,
  ⟨1419152507, 10162973128⟩, ⟨203770294, 208226439⟩, true, sq_beta_557_1000_n10
⟩

theorem cert_beta_557_1000_n10_ok : verifyFullCert cw_beta_557_1000_n10 = true := by decide +kernel
#print axioms cert_beta_557_1000_n10_ok

def sq_beta_27_50_n16 : SquareWitness := ⟨
  14,
  [
      [⟨102644059899, 43196812657⟩, ⟨96477815511, 43196812657⟩, ⟨94643521528, 43196812657⟩, ⟨23037800791, 10561971385⟩, ⟨94132256655, 43196812657⟩, ⟨94114408977, 43196812657⟩, ⟨94111018581, 43196812657⟩, ⟨94111018581, 43196812657⟩, ⟨94114408977, 43196812657⟩, ⟨94132256655, 43196812657⟩, ⟨23037800791, 10561971385⟩, ⟨94643521528, 43196812657⟩, ⟨96477815511, 43196812657⟩, ⟨102644059899, 43196812657⟩],
      [⟨44888206923, 19751484722⟩, ⟨21315134693, 9875742361⟩, ⟨41957567993, 19751484722⟩, ⟨125412289351, 59254454166⟩, ⟨20886232415, 9875742361⟩, ⟨62649402503, 29627227083⟩, ⟨41765125357, 19751484722⟩, ⟨41765125357, 19751484722⟩, ⟨62649402503, 29627227083⟩, ⟨20886232415, 9875742361⟩, ⟨125412289351, 59254454166⟩, ⟨41957567993, 19751484722⟩, ⟨21315134693, 9875742361⟩, ⟨44888206923, 19751484722⟩],
      [⟨4232287660, 1867264239⟩, ⟨132716409194, 61619719887⟩, ⟨26801540554, 12639942541⟩, ⟨11835517402, 5601792717⟩, ⟨59926876847, 28384432373⟩, ⟨14452956059, 6846635543⟩, ⟨43357737218, 20539906629⟩, ⟨43357737218, 20539906629⟩, ⟨14452956059, 6846635543⟩, ⟨59926876847, 28384432373⟩, ⟨11835517402, 5601792717⟩, ⟨26801540554, 12639942541⟩, ⟨132716409194, 61619719887⟩, ⟨4232287660, 1867264239⟩],
      [⟨94320866438, 41620465331⟩, ⟨77309576242, 35899053655⟩, ⟨25211988049, 11891561523⟩, ⟨41870141644, 19819269205⟩, ⟨87862968071, 41620465331⟩, ⟨87850485497, 41620465331⟩, ⟨87848206597, 41620465331⟩, ⟨87848206597, 41620465331⟩, ⟨87850485497, 41620465331⟩, ⟨87862968071, 41620465331⟩, ⟨41870141644, 19819269205⟩, ⟨25211988049, 11891561523⟩, ⟨77309576242, 35899053655⟩, ⟨94320866438, 41620465331⟩],
      [⟨135951609033, 59991199760⟩, ⟨107239199764, 49797382613⟩, ⟨100628702280, 47463130303⟩, ⟨100269923410, 47463130303⟩, ⟨100196581426, 47463130303⟩, ⟨100182351899, 47463130303⟩, ⟨94286827746, 44671181461⟩, ⟨94286827746, 44671181461⟩, ⟨100182351899, 47463130303⟩, ⟨100196581426, 47463130303⟩, ⟨100269923410, 47463130303⟩, ⟨100628702280, 47463130303⟩, ⟨107239199764, 49797382613⟩, ⟨135951609033, 59991199760⟩],
      [⟨104221921463, 45989904764⟩, ⟨91302233937, 42396943454⟩, ⟨89887620525, 42396943454⟩, ⟨89567140813, 42396943454⟩, ⟨9005125777, 4265730297⟩, ⟨48536362427, 22994952382⟩, ⟨45680097965, 21642308124⟩, ⟨45680097965, 21642308124⟩, ⟨48536362427, 22994952382⟩, ⟨9005125777, 4265730297⟩, ⟨89567140813, 42396943454⟩, ⟨89887620525, 42396943454⟩, ⟨91302233937, 42396943454⟩, ⟨104221921463, 45989904764⟩],
      [⟨55357558375, 24427576126⟩, ⟨52605023615, 24427576126⟩, ⟨143332255453, 67604967441⟩, ⟨103210652983, 48855152252⟩, ⟨137513548633, 65140203003⟩, ⟨103120515099, 48855152252⟩, ⟨51558920819, 24427576126⟩, ⟨51558920819, 24427576126⟩, ⟨103120515099, 48855152252⟩, ⟨137513548633, 65140203003⟩, ⟨103210652983, 48855152252⟩, ⟨143332255453, 67604967441⟩, ⟨52605023615, 24427576126⟩, ⟨55357558375, 24427576126⟩],
      [⟨94181893289, 41559552841⟩, ⟨106279946779, 49351968998⟩, ⟨52316636532, 24675984499⟩, ⟨139013627181, 65802625331⟩, ⟨116978482748, 55412737121⟩, ⟨40365551780, 19123887987⟩, ⟨104166465235, 49351968998⟩, ⟨104166465235, 49351968998⟩, ⟨40365551780, 19123887987⟩, ⟨116978482748, 55412737121⟩, ⟨139013627181, 65802625331⟩, ⟨52316636532, 24675984499⟩, ⟨106279946779, 49351968998⟩, ⟨94181893289, 41559552841⟩],
      [⟨121178956727, 53472520885⟩, ⟨115153595461, 53472520885⟩, ⟨113369435756, 53472520885⟩, ⟨112965235731, 53472520885⟩, ⟨112882609422, 53472520885⟩, ⟨112866578801, 53472520885⟩, ⟨112863652668, 53472520885⟩, ⟨112863652668, 53472520885⟩, ⟨112866578801, 53472520885⟩, ⟨112882609422, 53472520885⟩, ⟨112965235731, 53472520885⟩, ⟨113369435756, 53472520885⟩, ⟨115153595461, 53472520885⟩, ⟨121178956727, 53472520885⟩],
      [⟨30825285043, 13602243680⟩, ⟨36615705603, 17002804600⟩, ⟨4506048929, 2125350575⟩, ⟨143679467353, 68011218400⟩, ⟨82042500396, 38863553371⟩, ⟨143553986489, 68011218400⟩, ⟨143550264767, 68011218400⟩, ⟨143550264767, 68011218400⟩, ⟨143553986489, 68011218400⟩, ⟨82042500396, 38863553371⟩, ⟨143679467353, 68011218400⟩, ⟨4506048929, 2125350575⟩, ⟨36615705603, 17002804600⟩, ⟨30825285043, 13602243680⟩],
      [⟨84164892750, 37139360719⟩, ⟨79979975679, 37139360719⟩, ⟨86886385483, 40981363551⟩, ⟨38041236148, 18006962773⟩, ⟨78402661419, 37139360719⟩, ⟨144534378541, 68475696326⟩, ⟨72265315701, 34237848163⟩, ⟨72265315701, 34237848163⟩, ⟨144534378541, 68475696326⟩, ⟨78402661419, 37139360719⟩, ⟨38041236148, 18006962773⟩, ⟨86886385483, 40981363551⟩, ⟨79979975679, 37139360719⟩, ⟨84164892750, 37139360719⟩],
      [⟨103392243109, 45623794993⟩, ⟨98251287671, 45623794993⟩, ⟨96729007904, 45623794993⟩, ⟨96384136580, 45623794993⟩, ⟨96313638205, 45623794993⟩, ⟨110057097791, 52141479991⟩, ⟨110054244496, 52141479991⟩, ⟨110054244496, 52141479991⟩, ⟨110057097791, 52141479991⟩, ⟨96313638205, 45623794993⟩, ⟨96384136580, 45623794993⟩, ⟨96729007904, 45623794993⟩, ⟨98251287671, 45623794993⟩, ⟨103392243109, 45623794993⟩],
      [⟨110959089092, 48962809791⟩, ⟨135181908486, 62772833065⟩, ⟨103808199560, 48962809791⟩, ⟨103438088546, 48962809791⟩, ⟨92287884545, 43716794456⟩, ⟨34449250681, 16320936597⟩, ⟨34448357564, 16320936597⟩, ⟨34448357564, 16320936597⟩, ⟨34449250681, 16320936597⟩, ⟨92287884545, 43716794456⟩, ⟨103438088546, 48962809791⟩, ⟨103808199560, 48962809791⟩, ⟨135181908486, 62772833065⟩, ⟨110959089092, 48962809791⟩]
    ],
  [⟨103378682126, 43196812657⟩, ⟨67766789855, 29627227083⟩, ⟨15616719469, 6846635543⟩, ⟨45198876367, 19819269205⟩, ⟨10324036006, 4527034783⟩, ⟨104881268793, 45989904764⟩, ⟨27853885552, 12213788063⟩, ⟨150064728628, 65802625331⟩, ⟨102691015032, 45029491271⟩, ⟨95447068867, 41853057476⟩, ⟨84697351494, 37139360719⟩, ⟨104046341298, 45623794993⟩, ⟨37220352664, 16320936597⟩],
  [
      [⟨188672544597, 42249452635⟩, ⟨155955366399, 42249452635⟩, ⟨150887781096, 42236046539⟩, ⟨171573225811, 48285088726⟩, ⟨37835219214, 10657459909⟩, ⟨19037357137, 5363307497⟩, ⟨171385911631, 48285088726⟩, ⟨171385911631, 48285088726⟩, ⟨19037357137, 5363307497⟩, ⟨37835219214, 10657459909⟩, ⟨171573225811, 48285088726⟩, ⟨150887781096, 42236046539⟩, ⟨155955366399, 42249452635⟩, ⟨188672544597, 42249452635⟩],
      [⟨173582706124, 39278420037⟩, ⟨143809079342, 39278420037⟩, ⟨69640430927, 19632978337⟩, ⟨46206838124, 13092806679⟩, ⟨40761178523, 11559350181⟩, ⟨69221170703, 19632978337⟩, ⟨138483057443, 39278420037⟩, ⟨138483057443, 39278420037⟩, ⟨69221170703, 19632978337⟩, ⟨40761178523, 11559350181⟩, ⟨46206838124, 13092806679⟩, ⟨69640430927, 19632978337⟩, ⟨143809079342, 39278420037⟩, ⟨173582706124, 39278420037⟩],
      [⟨154651355131, 35016414661⟩, ⟨128141707461, 35016414661⟩, ⟨124115940071, 35005303667⟩, ⟨123530702961, 35016414661⟩, ⟨36324319041, 10305073340⟩, ⟨123373129251, 35005303667⟩, ⟨123409474209, 35016414661⟩, ⟨123409474209, 35016414661⟩, ⟨123373129251, 35005303667⟩, ⟨36324319041, 10305073340⟩, ⟨123530702961, 35016414661⟩, ⟨124115940071, 35005303667⟩, ⟨128141707461, 35016414661⟩, ⟨154651355131, 35016414661⟩],
      [⟨281973405327, 63847236503⟩, ⟨233640560171, 63847236503⟩, ⟨226301477739, 63826977253⟩, ⟨225234848462, 63847236503⟩, ⟨198691683451, 56369316597⟩, ⟨224947730796, 63826977253⟩, ⟨225014010096, 63847236503⟩, ⟨225014010096, 63847236503⟩, ⟨224947730796, 63826977253⟩, ⟨198691683451, 56369316597⟩, ⟨225234848462, 63847236503⟩, ⟨226301477739, 63826977253⟩, ⟨233640560171, 63847236503⟩, ⟨281973405327, 63847236503⟩],
      [⟨199468808319, 45165819652⟩, ⟨165278087243, 45165819652⟩, ⟨160086445797, 45151488169⟩, ⟨159331930215, 45165819652⟩, ⟨140555208151, 39875905784⟩, ⟨159128832565, 45151488169⟩, ⟨159175719481, 45165819652⟩, ⟨159175719481, 45165819652⟩, ⟨159128832565, 45151488169⟩, ⟨140555208151, 39875905784⟩, ⟨159331930215, 45165819652⟩, ⟨160086445797, 45151488169⟩, ⟨165278087243, 45165819652⟩, ⟨199468808319, 45165819652⟩],
      [⟨82115940995, 18593555012⟩, ⟨136081085935, 37187110024⟩, ⟨131806570183, 37175310251⟩, ⟨65592671913, 18593555012⟩, ⟨115725600943, 32831679069⟩, ⟨131018124772, 37175310251⟩, ⟨131056728985, 37187110024⟩, ⟨131056728985, 37187110024⟩, ⟨131018124772, 37175310251⟩, ⟨115725600943, 32831679069⟩, ⟨65592671913, 18593555012⟩, ⟨131806570183, 37175310251⟩, ⟨136081085935, 37187110024⟩, ⟨82115940995, 18593555012⟩],
      [⟨249412329512, 56474563267⟩, ⟨95257736587, 26031244006⟩, ⟨184531089999, 52045968160⟩, ⟨45915341073, 13015622003⟩, ⟨175747799213, 49860146043⟩, ⟨183427255279, 52045968160⟩, ⟨45870325434, 13015622003⟩, ⟨45870325434, 13015622003⟩, ⟨183427255279, 52045968160⟩, ⟨175747799213, 49860146043⟩, ⟨45915341073, 13015622003⟩, ⟨184531089999, 52045968160⟩, ⟨95257736587, 26031244006⟩, ⟨249412329512, 56474563267⟩],
      [⟨200268091526, 45346807965⟩, ⟨55313456983, 15115602655⟩, ⟨160727929433, 45332419052⟩, ⟨13058807509, 3701780242⟩, ⟨70559214965, 20017848186⟩, ⟨79883240663, 22666209526⟩, ⟨10654237079, 3023120531⟩, ⟨10654237079, 3023120531⟩, ⟨79883240663, 22666209526⟩, ⟨70559214965, 20017848186⟩, ⟨13058807509, 3701780242⟩, ⟨160727929433, 45332419052⟩, ⟨55313456983, 15115602655⟩, ⟨200268091526, 45346807965⟩],
      [⟨82060826718, 18581075609⟩, ⟨67994875880, 18581075609⟩, ⟨185954971937, 52447566161⟩, ⟨224738221369, 63706544945⟩, ⟨163267664619, 46319496691⟩, ⟨224451752615, 63686330339⟩, ⟨46224270823, 13116053371⟩, ⟨46224270823, 13116053371⟩, ⟨224451752615, 63686330339⟩, ⟨163267664619, 46319496691⟩, ⟨224738221369, 63706544945⟩, ⟨185954971937, 52447566161⟩, ⟨67994875880, 18581075609⟩, ⟨82060826718, 18581075609⟩],
      [⟨263341820563, 59628625187⟩, ⟨156909810677, 42879011370⟩, ⟨105674311944, 29804852269⟩, ⟨75632360519, 21439505685⟩, ⟨46390795421, 13161199433⟩, ⟨210084371091, 59609704538⟩, ⟨210146272012, 59628625187⟩, ⟨210146272012, 59628625187⟩, ⟨210084371091, 59609704538⟩, ⟨46390795421, 13161199433⟩, ⟨75632360519, 21439505685⟩, ⟨105674311944, 29804852269⟩, ⟨156909810677, 42879011370⟩, ⟨263341820563, 59628625187⟩],
      [⟨20065153217, 4543363063⟩, ⟨215201478229, 58808474703⟩, ⟨4997658570, 1409561819⟩, ⟨144249009458, 40890267567⟩, ⟨5532598192, 1569613703⟩, ⟨144065138491, 40877292751⟩, ⟨144107586983, 40890267567⟩, ⟨144107586983, 40890267567⟩, ⟨144065138491, 40877292751⟩, ⟨5532598192, 1569613703⟩, ⟨144249009458, 40890267567⟩, ⟨4997658570, 1409561819⟩, ⟨215201478229, 58808474703⟩, ⟨20065153217, 4543363063⟩],
      [⟨76007111140, 17210329647⟩, ⟨41985880431, 11473553098⟩, ⟨40667039543, 11469912446⟩, ⟨20237684513, 5736776549⟩, ⟨214232913612, 60778481497⟩, ⟨121271327951, 34409737338⟩, ⟨40435686765, 11473553098⟩, ⟨40435686765, 11473553098⟩, ⟨121271327951, 34409737338⟩, ⟨214232913612, 60778481497⟩, ⟨20237684513, 5736776549⟩, ⟨40667039543, 11469912446⟩, ⟨41985880431, 11473553098⟩, ⟨76007111140, 17210329647⟩],
      [⟨9352545891, 2117701823⟩, ⟨147239300732, 40236334637⟩, ⟨162987758297, 45969791222⟩, ⟨141942123663, 40236334637⟩, ⟨125214731199, 35523772211⟩, ⟨47253731077, 13407855773⟩, ⟨141802962871, 40236334637⟩, ⟨141802962871, 40236334637⟩, ⟨47253731077, 13407855773⟩, ⟨125214731199, 35523772211⟩, ⟨141942123663, 40236334637⟩, ⟨162987758297, 45969791222⟩, ⟨147239300732, 40236334637⟩, ⟨9352545891, 2117701823⟩]
    ],
  [
      [⟨9150644965, 8449890527⟩, ⟨36391117336, 42249452635⟩, ⟨34579199393, 42236046539⟩, ⟨2793851041, 3448934909⟩, ⟨17228579721, 21314919818⟩, ⟨38998403689, 48269767473⟩, ⟨39007397783, 48285088726⟩, ⟨39007397783, 48285088726⟩, ⟨38998403689, 48269767473⟩, ⟨17228579721, 21314919818⟩, ⟨2793851041, 3448934909⟩, ⟨34579199393, 42236046539⟩, ⟨36391117336, 42249452635⟩, ⟨9150644965, 8449890527⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨49581294612, 206855342587⟩, ⟨48517796497, 206855342587⟩, ⟨59705242939, 258487132124⟩, ⟨60777789950, 264243255399⟩, ⟨59951045803, 260897169441⟩, ⟨60328080591, 262590102475⟩, ⟨67888020633, 295507632269⟩, ⟨67888020633, 295507632269⟩, ⟨60328080591, 262590102475⟩, ⟨59951045803, 260897169441⟩, ⟨60777789950, 264243255399⟩, ⟨59705242939, 258487132124⟩, ⟨48517796497, 206855342587⟩, ⟨49581294612, 206855342587⟩],
      [⟨44265988960, 195404785723⟩, ⟨43954227256, 195404785723⟩, ⟨48879434529, 219760629965⟩, ⟨43320941620, 195404785723⟩, ⟨5459852750, 24645510651⟩, ⟨30246156542, 136550294347⟩, ⟨43281305469, 195404785723⟩, ⟨43281305469, 195404785723⟩, ⟨30246156542, 136550294347⟩, ⟨5459852750, 24645510651⟩, ⟨43320941620, 195404785723⟩, ⟨48879434529, 219760629965⟩, ⟨43954227256, 195404785723⟩, ⟨44265988960, 195404785723⟩],
      [⟨44616242443, 197624207393⟩, ⟨44338760051, 197624207393⟩, ⟨55647275123, 250751134135⟩, ⟨43719219592, 197624207393⟩, ⟨42641956245, 192891256429⟩, ⟨8733619353, 39512299924⟩, ⟨43680776283, 197624207393⟩, ⟨43680776283, 197624207393⟩, ⟨8733619353, 39512299924⟩, ⟨42641956245, 192891256429⟩, ⟨43719219592, 197624207393⟩, ⟨55647275123, 250751134135⟩, ⟨44338760051, 197624207393⟩, ⟨44616242443, 197624207393⟩],
      [⟨42490173569, 188244807575⟩, ⟨29138376263, 129893991212⟩, ⟨31814853806, 143379105491⟩, ⟨63450158029, 286849230588⟩, ⟨35623137277, 161160909387⟩, ⟨13863537316, 62728358653⟩, ⟨8320539066, 37648961515⟩, ⟨8320539066, 37648961515⟩, ⟨13863537316, 62728358653⟩, ⟨35623137277, 161160909387⟩, ⟨63450158029, 286849230588⟩, ⟨31814853806, 143379105491⟩, ⟨29138376263, 129893991212⟩, ⟨42490173569, 188244807575⟩],
      [⟨34659456277, 153554094135⟩, ⟨15262070578, 68036374069⟩, ⟨4812216071, 21687244533⟩, ⟨67180960343, 303717795596⟩, ⟨14368665951, 65005028248⟩, ⟨33551320477, 151810711731⟩, ⟨63173776459, 285852042909⟩, ⟨63173776459, 285852042909⟩, ⟨33551320477, 151810711731⟩, ⟨14368665951, 65005028248⟩, ⟨67180960343, 303717795596⟩, ⟨4812216071, 21687244533⟩, ⟨15262070578, 68036374069⟩, ⟨34659456277, 153554094135⟩],
      [⟨27345693973, 121151531571⟩, ⟨50107530925, 223373136332⟩, ⟨24774429829, 111651129108⟩, ⟨49409076395, 223373136332⟩, ⟨49285843869, 222973303442⟩, ⟨26766902491, 121113089203⟩, ⟨33599597927, 152033294519⟩, ⟨33599597927, 152033294519⟩, ⟨26766902491, 121113089203⟩, ⟨49285843869, 222973303442⟩, ⟨49409076395, 223373136332⟩, ⟨24774429829, 111651129108⟩, ⟨50107530925, 223373136332⟩, ⟨27345693973, 121151531571⟩],
      [⟨22058056703, 97725348150⟩, ⟨10104650935, 45045277663⟩, ⟨38137630785, 171875182561⟩, ⟨39855204617, 180181110652⟩, ⟨60274297463, 272685997820⟩, ⟨63693987887, 288198300347⟩, ⟨9955077210, 45045277663⟩, ⟨9955077210, 45045277663⟩, ⟨63693987887, 288198300347⟩, ⟨60274297463, 272685997820⟩, ⟨39855204617, 180181110652⟩, ⟨38137630785, 171875182561⟩, ⟨10104650935, 45045277663⟩, ⟨22058056703, 97725348150⟩],
      [⟨32142548121, 142403374673⟩, ⟨37933764695, 169104007422⟩, ⟨11722132635, 52828234168⟩, ⟨61069391057, 276088175381⟩, ⟨7057805703, 31930107425⟩, ⟨16086156707, 72785567077⟩, ⟨37372251559, 169104007422⟩, ⟨37372251559, 169104007422⟩, ⟨16086156707, 72785567077⟩, ⟨7057805703, 31930107425⟩, ⟨61069391057, 276088175381⟩, ⟨11722132635, 52828234168⟩, ⟨37933764695, 169104007422⟩, ⟨32142548121, 142403374673⟩],
      [⟨7262521629, 32175656543⟩, ⟨50523974083, 225229595801⟩, ⟨4408293532, 19866893701⟩, ⟨17081045205, 77221575703⟩, ⟨62052282580, 280729752597⟩, ⟨42652831393, 192992681669⟩, ⟨35136066949, 158985597035⟩, ⟨35136066949, 158985597035⟩, ⟨42652831393, 192992681669⟩, ⟨62052282580, 280729752597⟩, ⟨17081045205, 77221575703⟩, ⟨4408293532, 19866893701⟩, ⟨50523974083, 225229595801⟩, ⟨7262521629, 32175656543⟩],
      [⟨20750058284, 91930431703⟩, ⟨63271776444, 282057714047⟩, ⟨40784205363, 183802522855⟩, ⟨62389824607, 282057714047⟩, ⟨46074562421, 208445200913⟩, ⟨40621737306, 183802522855⟩, ⟨20316769966, 91930431703⟩, ⟨20316769966, 91930431703⟩, ⟨40621737306, 183802522855⟩, ⟨46074562421, 208445200913⟩, ⟨62389824607, 282057714047⟩, ⟨40784205363, 183802522855⟩, ⟨63271776444, 282057714047⟩, ⟨20750058284, 91930431703⟩],
      [⟨43168388920, 191251926861⟩, ⟨44874035837, 200042873448⟩, ⟨1955009429, 8810657509⟩, ⟨20511038275, 92728206964⟩, ⟨9736418155, 44048375761⟩, ⟨43822744984, 198286228525⟩, ⟨19482434517, 88155185038⟩, ⟨19482434517, 88155185038⟩, ⟨43822744984, 198286228525⟩, ⟨9736418155, 44048375761⟩, ⟨20511038275, 92728206964⟩, ⟨1955009429, 8810657509⟩, ⟨44874035837, 200042873448⟩, ⟨43168388920, 191251926861⟩],
      [⟨38262669494, 169517775643⟩, ⟨38026582043, 169517775643⟩, ⟨65804562110, 296561975973⟩, ⟨37496525582, 169517775643⟩, ⟨43419472297, 196433349581⟩, ⟨37452813086, 169463986267⟩, ⟨37463694983, 169517775640⟩, ⟨37463694983, 169517775640⟩, ⟨37452813086, 169463986267⟩, ⟨43419472297, 196433349581⟩, ⟨37496525582, 169517775643⟩, ⟨65804562110, 296561975973⟩, ⟨38026582043, 169517775643⟩, ⟨38262669494, 169517775643⟩],
      [⟨15719594367, 69643616252⟩, ⟨4939838920, 22021187831⟩, ⟨3494285117, 15747724256⟩, ⟨11553627467, 52232712189⟩, ⟨48634076141, 220024656553⟩, ⟨50843597053, 230053710869⟩, ⟨7695674353, 34821808126⟩, ⟨7695674353, 34821808126⟩, ⟨50843597053, 230053710869⟩, ⟨48634076141, 220024656553⟩, ⟨11553627467, 52232712189⟩, ⟨3494285117, 15747724256⟩, ⟨4939838920, 22021187831⟩, ⟨15719594367, 69643616252⟩]
    ],
  [⟨0, 1⟩, ⟨50057082756, 206855342587⟩, ⟨44653557006, 195404785723⟩, ⟨45000117229, 197624207393⟩, ⟨5441934014, 23904102549⟩, ⟨52758566621, 231748899173⟩, ⟨55161222721, 242303063142⟩, ⟨4449509951, 19545069630⟩, ⟨51329566384, 225472009897⟩, ⟨3174884203, 13946105003⟩, ⟨13415586394, 58929763911⟩, ⟨43539233444, 191251926861⟩, ⟨38591370700, 169517775643⟩, ⟨1132473993, 4974544018⟩],
  [
      [⟨93238413301, 42796750433⟩, ⟨93238413300, 42796750433⟩, ⟨93238413300, 42796750433⟩, ⟨93238413299, 42796750433⟩, ⟨139857619949, 64195125650⟩, ⟨93238413299, 42796750433⟩, ⟨93238413299, 42796750433⟩, ⟨93238413299, 42796750433⟩, ⟨93238413299, 42796750433⟩, ⟨139857619949, 64195125650⟩, ⟨93238413299, 42796750433⟩, ⟨93238413300, 42796750433⟩, ⟨93238413300, 42796750433⟩, ⟨93238413301, 42796750433⟩],
      [⟨93093348787, 41807196463⟩, ⟨92984617198, 41807196463⟩, ⟨134130050651, 60353246022⟩, ⟨92887465449, 41807196463⟩, ⟨92880258550, 41807196463⟩, ⟨79610106566, 35834739825⟩, ⟨92878056598, 41807196463⟩, ⟨92878056598, 41807196463⟩, ⟨79610106566, 35834739825⟩, ⟨92880258550, 41807196463⟩, ⟨92887465449, 41807196463⟩, ⟨134130050651, 60353246022⟩, ⟨92984617198, 41807196463⟩, ⟨93093348787, 41807196463⟩],
      [⟨127443875968, 57142924019⟩, ⟨127345055520, 57142924019⟩, ⟨127261172486, 57142924019⟩, ⟨127228298232, 57142924019⟩, ⟨37105384217, 16666686172⟩, ⟨18552317979, 8333343086⟩, ⟨127215305281, 57142924019⟩, ⟨127215305281, 57142924019⟩, ⟨18552317979, 8333343086⟩, ⟨37105384217, 16666686172⟩, ⟨127228298232, 57142924019⟩, ⟨127261172486, 57142924019⟩, ⟨127345055520, 57142924019⟩, ⟨127443875968, 57142924019⟩],
      [⟨54999272101, 24656299414⟩, ⟨2389640057, 1072013018⟩, ⟨65913454072, 29587559297⟩, ⟨109828774121, 49312598828⟩, ⟨109820608033, 49312598828⟩, ⟨142118004707, 63816304365⟩, ⟨109817960211, 49312598828⟩, ⟨109817960211, 49312598828⟩, ⟨142118004707, 63816304365⟩, ⟨109820608033, 49312598828⟩, ⟨109828774121, 49312598828⟩, ⟨65913454072, 29587559297⟩, ⟨2389640057, 1072013018⟩, ⟨54999272101, 24656299414⟩],
      [⟨121925038645, 54657847938⟩, ⟨27876683094, 12505184509⟩, ⟨127359041763, 57166557755⟩, ⟨111412197635, 50020738036⟩, ⟨27851008668, 12505184509⟩, ⟨55700942351, 25010369018⟩, ⟨3494945455, 1569278056⟩, ⟨3494945455, 1569278056⟩, ⟨55700942351, 25010369018⟩, ⟨27851008668, 12505184509⟩, ⟨111412197635, 50020738036⟩, ⟨127359041763, 57166557755⟩, ⟨27876683094, 12505184509⟩, ⟨121925038645, 54657847938⟩],
      [⟨1907752889, 855223385⟩, ⟨119952323489, 53808918211⟩, ⟨20550834743, 9224385979⟩, ⟨86292695865, 38742421112⟩, ⟨44940832890, 20178344329⟩, ⟨49219966663, 22100091408⟩, ⟨2392626619, 1074309999⟩, ⟨2392626619, 1074309999⟩, ⟨49219966663, 22100091408⟩, ⟨44940832890, 20178344329⟩, ⟨86292695865, 38742421112⟩, ⟨20550834743, 9224385979⟩, ⟨119952323489, 53808918211⟩, ⟨1907752889, 855223385⟩],
      [⟨127322817380, 57077276369⟩, ⟨96112231562, 43114524679⟩, ⟨128072284352, 57486032905⟩, ⟨96031072724, 43114524679⟩, ⟨128032096611, 57486032905⟩, ⟨128029640199, 57486032905⟩, ⟨146947652732, 65980620803⟩, ⟨146947652732, 65980620803⟩, ⟨128029640199, 57486032905⟩, ⟨128032096611, 57486032905⟩, ⟨96031072724, 43114524679⟩, ⟨128072284352, 57486032905⟩, ⟨96112231562, 43114524679⟩, ⟨127322817380, 57077276369⟩],
      [⟨56017297773, 25111870523⟩, ⟨947581083, 425070725⟩, ⟨90912877469, 40806789600⟩, ⟨90890979073, 40806789600⟩, ⟨90884355037, 40806789600⟩, ⟨45441305951, 20403394800⟩, ⟨90882208183, 40806789600⟩, ⟨90882208183, 40806789600⟩, ⟨45441305951, 20403394800⟩, ⟨90884355037, 40806789600⟩, ⟨90890979073, 40806789600⟩, ⟨90912877469, 40806789600⟩, ⟨947581083, 425070725⟩, ⟨56017297773, 25111870523⟩],
      [⟨134264399578, 60189088075⟩, ⟨46122801852, 20689999025⟩, ⟨91833338411, 41219941082⟩, ⟨105200355132, 47231182489⟩, ⟨10625524105, 4770826514⟩, ⟨117695855923, 52846078310⟩, ⟨87430818911, 39257086744⟩, ⟨87430818911, 39257086744⟩, ⟨117695855923, 52846078310⟩, ⟨10625524105, 4770826514⟩, ⟨105200355132, 47231182489⟩, ⟨91833338411, 41219941082⟩, ⟨46122801852, 20689999025⟩, ⟨134264399578, 60189088075⟩],
      [⟨97833794334, 43857692947⟩, ⟨15712868708, 7048557795⟩, ⟨5839696277, 2621182430⟩, ⟨109467932079, 49147170562⟩, ⟨5957004336, 2674675949⟩, ⟨83396461307, 37445463286⟩, ⟨83396090893, 37445463286⟩, ⟨83396090893, 37445463286⟩, ⟨83396461307, 37445463286⟩, ⟨5957004336, 2674675949⟩, ⟨109467932079, 49147170562⟩, ⟨5839696277, 2621182430⟩, ⟨15712868708, 7048557795⟩, ⟨97833794334, 43857692947⟩],
      [⟨147396061863, 66075850934⟩, ⟨94744689217, 42501049847⟩, ⟨126250006049, 56668066463⟩, ⟨148675844493, 66750115097⟩, ⟨126210398996, 56668066463⟩, ⟨49422150896, 22190813637⟩, ⟨643099752, 288756557⟩, ⟨643099752, 288756557⟩, ⟨49422150896, 22190813637⟩, ⟨126210398996, 56668066463⟩, ⟨148675844493, 66750115097⟩, ⟨126250006049, 56668066463⟩, ⟨94744689217, 42501049847⟩, ⟨147396061863, 66075850934⟩],
      [⟨27275755492, 12227387425⟩, ⟨105136766227, 47162780067⟩, ⟨81723684971, 36682162275⟩, ⟨30639000300, 13755810853⟩, ⟨90149568760, 40476868717⟩, ⟨97535593352, 43794010063⟩, ⟨43348960063, 19464004472⟩, ⟨43348960063, 19464004472⟩, ⟨97535593352, 43794010063⟩, ⟨90149568760, 40476868717⟩, ⟨30639000300, 13755810853⟩, ⟨81723684971, 36682162275⟩, ⟨105136766227, 47162780067⟩, ⟨27275755492, 12227387425⟩],
      [⟨115488462524, 51772064561⟩, ⟨17870234249, 8016319674⟩, ⟨86506703107, 38829048421⟩, ⟨86485866886, 38829048421⟩, ⟨98833787773, 44376055338⟩, ⟨89180340373, 40042456184⟩, ⟨97287211934, 43682679473⟩, ⟨97287211934, 43682679473⟩, ⟨89180340373, 40042456184⟩, ⟨98833787773, 44376055338⟩, ⟨86485866886, 38829048421⟩, ⟨86506703107, 38829048421⟩, ⟨17870234249, 8016319674⟩, ⟨115488462524, 51772064561⟩]
    ],
  [⟨93238413302, 42796750433⟩, ⟨53218831069, 23889826550⟩, ⟨86058156763, 38571473712⟩, ⟨66023494365, 29587559297⟩, ⟨118187683198, 52963134391⟩, ⟨120232093918, 53879073255⟩, ⟨88517483139, 39666912193⟩, ⟨102443802923, 45907638300⟩, ⟨46170143852, 20689999025⟩, ⟨146803970816, 65786539421⟩, ⟨73724787730, 33037925467⟩, ⟨2480514384, 1111580675⟩, ⟨86647793811, 38829048421⟩],
  [
      [⟨110853984966, 50882359309⟩, ⟨110853984578, 50882359309⟩, ⟨110818809651, 50866213921⟩, ⟨110853984517, 50882359309⟩, ⟨97870537419, 44922912536⟩, ⟨110818809642, 50866213921⟩, ⟨110853984516, 50882359309⟩, ⟨110853984516, 50882359309⟩, ⟨110818809642, 50866213921⟩, ⟨97870537419, 44922912536⟩, ⟨110853984517, 50882359309⟩, ⟨110818809651, 50866213921⟩, ⟨110853984578, 50882359309⟩, ⟨110853984966, 50882359309⟩],
      [⟨95336143659, 43321945963⟩, ⟨95140714001, 43321945963⟩, ⟨95062106523, 43308199556⟩, ⟨95078016916, 43321945963⟩, ⟨83938666370, 38247990381⟩, ⟨47521329121, 21654099778⟩, ⟨95072565226, 43321945963⟩, ⟨95072565226, 43321945963⟩, ⟨47521329121, 21654099778⟩, ⟨83938666370, 38247990381⟩, ⟨95078016916, 43321945963⟩, ⟨95062106523, 43308199556⟩, ⟨95140714001, 43321945963⟩, ⟨95336143659, 43321945963⟩],
      [⟨3132691987, 1422470470⟩, ⟨18132396635, 8250328726⟩, ⟨90589951989, 41238554147⟩, ⟨45302960246, 20625821815⟩, ⟨79990620354, 36420166123⟩, ⟨90572331257, 41238554147⟩, ⟨45300411398, 20625821815⟩, ⟨45300411398, 20625821815⟩, ⟨90572331257, 41238554147⟩, ⟨79990620354, 36420166123⟩, ⟨45302960246, 20625821815⟩, ⟨90589951989, 41238554147⟩, ⟨18132396635, 8250328726⟩, ⟨3132691987, 1422470470⟩],
      [⟨89323704844, 40556271317⟩, ⟨89142363667, 40556271317⟩, ⟨150017474943, 68283625232⟩, ⟨89089086623, 40556271317⟩, ⟨409643886, 186490819⟩, ⟨89056240629, 40543402481⟩, ⟨89084262375, 40556271317⟩, ⟨89084262375, 40556271317⟩, ⟨89056240629, 40543402481⟩, ⟨409643886, 186490819⟩, ⟨89089086623, 40556271317⟩, ⟨150017474943, 68283625232⟩, ⟨89142363667, 40556271317⟩, ⟨89323704844, 40556271317⟩],
      [⟨87085498537, 39539560323⟩, ⟨86909031713, 39539560323⟩, ⟨48753167749, 22190604406⟩, ⟨86857517954, 39539560323⟩, ⟨76681542827, 34908605541⟩, ⟨43412776723, 19763507049⟩, ⟨86852876542, 39539560323⟩, ⟨86852876542, 39539560323⟩, ⟨43412776723, 19763507049⟩, ⟨76681542827, 34908605541⟩, ⟨86857517954, 39539560323⟩, ⟨48753167749, 22190604406⟩, ⟨86909031713, 39539560323⟩, ⟨87085498537, 39539560323⟩],
      [⟨103604641409, 47039662234⟩, ⟨51697383115, 23519831117⟩, ⟨103314588734, 47024736165⟩, ⟨51666792763, 23519831117⟩, ⟨30409111442, 13843426687⟩, ⟨103295576083, 47024736165⟩, ⟨103328083371, 47039662234⟩, ⟨103328083371, 47039662234⟩, ⟨103295576083, 47024736165⟩, ⟨30409111442, 13843426687⟩, ⟨51666792763, 23519831117⟩, ⟨103314588734, 47024736165⟩, ⟨51697383115, 23519831117⟩, ⟨103604641409, 47039662234⟩],
      [⟨58174689376, 26413067997⟩, ⟨58056848710, 26413067997⟩, ⟨11602367155, 5280937383⟩, ⟨38681671205, 17608711998⟩, ⟨142538480785, 64889085344⟩, ⟨3866744449, 1760312461⟩, ⟨19339806665, 8804355999⟩, ⟨19339806665, 8804355999⟩, ⟨3866744449, 1760312461⟩, ⟨142538480785, 64889085344⟩, ⟨38681671205, 17608711998⟩, ⟨11602367155, 5280937383⟩, ⟨58056848710, 26413067997⟩, ⟨58174689376, 26413067997⟩],
      [⟨111467916585, 50609799589⟩, ⟨111242124876, 50609799589⟩, ⟨5293137077, 2409225747⟩, ⟨111176326908, 50609799589⟩, ⟨98151247559, 44682275572⟩, ⟨37045146167, 16864580229⟩, ⟨111170413484, 50609799589⟩, ⟨111170413484, 50609799589⟩, ⟨37045146167, 16864580229⟩, ⟨98151247559, 44682275572⟩, ⟨111176326908, 50609799589⟩, ⟨5293137077, 2409225747⟩, ⟨111242124876, 50609799589⟩, ⟨111467916585, 50609799589⟩],
      [⟨41859039058, 19005267161⟩, ⟨41774248606, 19005267161⟩, ⟨83483722231, 37998473269⟩, ⟨83499080183, 38010534322⟩, ⟨147433165500, 67117324433⟩, ⟨83468371088, 37998473269⟩, ⟨41747319549, 19005267161⟩, ⟨41747319549, 19005267161⟩, ⟨83468371088, 37998473269⟩, ⟨147433165500, 67117324433⟩, ⟨83499080183, 38010534322⟩, ⟨83483722231, 37998473269⟩, ⟨41774248606, 19005267161⟩, ⟨41859039058, 19005267161⟩],
      [⟨85741818193, 38929373236⟩, ⟨42784068991, 19464686618⟩, ⟨85501797243, 38917020628⟩, ⟨116059500246, 52832720821⟩, ⟨14942422161, 6802373038⟩, ⟨101514714183, 46213961996⟩, ⟨50773330747, 23114315359⟩, ⟨50773330747, 23114315359⟩, ⟨101514714183, 46213961996⟩, ⟨14942422161, 6802373038⟩, ⟨116059500246, 52832720821⟩, ⟨85501797243, 38917020628⟩, ⟨42784068991, 19464686618⟩, ⟨85741818193, 38929373236⟩],
      [⟨132805767377, 60297826553⟩, ⟨109180057841, 49671657210⟩, ⟨132433998206, 60278693561⟩, ⟨109115480503, 49671657210⟩, ⟨116939943947, 53235620855⟩, ⟨109075350329, 49655895988⟩, ⟨3636989234, 1655721907⟩, ⟨3636989234, 1655721907⟩, ⟨109075350329, 49655895988⟩, ⟨116939943947, 53235620855⟩, ⟨109115480503, 49671657210⟩, ⟨132433998206, 60278693561⟩, ⟨109180057841, 49671657210⟩, ⟨132805767377, 60297826553⟩],
      [⟨90385066929, 41037548258⟩, ⟨90201981269, 41037548258⟩, ⟨90132047939, 41024526709⟩, ⟨6439187786, 2931253447⟩, ⟨39793545377, 18115573021⟩, ⟨90115474405, 41024526709⟩, ⟨90143834307, 41037548258⟩, ⟨90143834307, 41037548258⟩, ⟨90115474405, 41024526709⟩, ⟨39793545377, 18115573021⟩, ⟨6439187786, 2931253447⟩, ⟨90132047939, 41024526709⟩, ⟨90201981269, 41037548258⟩, ⟨90385066929, 41037548258⟩],
      [⟨114525490543, 51998029148⟩, ⟨114293505595, 51998029148⟩, ⟨38068298059, 17327176583⟩, ⟨114225903783, 51998029148⟩, ⟨100843545502, 45907912825⟩, ⟨114183894116, 51981529749⟩, ⟨114219828499, 51998029148⟩, ⟨114219828499, 51998029148⟩, ⟨114183894116, 51981529749⟩, ⟨100843545502, 45907912825⟩, ⟨114225903783, 51998029148⟩, ⟨38068298059, 17327176583⟩, ⟨114293505595, 51998029148⟩, ⟨114525490543, 51998029148⟩]
    ],
  [
      [⟨110853984966, 50882359309⟩, ⟨110853984578, 50882359309⟩, ⟨110818809651, 50866213921⟩, ⟨110853984517, 50882359309⟩, ⟨97870537419, 44922912536⟩, ⟨110818809642, 50866213921⟩, ⟨110853984516, 50882359309⟩, ⟨110853984516, 50882359309⟩, ⟨110818809642, 50866213921⟩, ⟨97870537419, 44922912536⟩, ⟨110853984517, 50882359309⟩, ⟨110818809651, 50866213921⟩, ⟨110853984578, 50882359309⟩, ⟨110853984966, 50882359309⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨19653124506, 77129765111⟩, ⟨39306249033, 154259530222⟩, ⟨13097925614, 51403527471⟩, ⟨39306249035, 154259530222⟩, ⟨66629030692, 261489285443⟩, ⟨13097925614, 51403527471⟩, ⟨19653124518, 77129765111⟩, ⟨19653124518, 77129765111⟩, ⟨13097925614, 51403527471⟩, ⟨66629030692, 261489285443⟩, ⟨39306249035, 154259530222⟩, ⟨13097925614, 51403527471⟩, ⟨39306249033, 154259530222⟩, ⟨19653124506, 77129765111⟩],
      [⟨60349371841, 231304771813⟩, ⟨60287096365, 231304771813⟩, ⟨64294103727, 246878612954⟩, ⟨60220522403, 231304771813⟩, ⟨26212294161, 100688788205⟩, ⟨24422045481, 93813872921⟩, ⟨60214014332, 231304771813⟩, ⟨60214014332, 231304771813⟩, ⟨24422045481, 93813872921⟩, ⟨26212294161, 100688788205⟩, ⟨60220522403, 231304771813⟩, ⟨64294103727, 246878612954⟩, ⟨60287096365, 231304771813⟩, ⟨60349371841, 231304771813⟩],
      [⟨38525906568, 147407524897⟩, ⟨34893880539, 133588069438⟩, ⟨43573571483, 166932101067⟩, ⟨17430142385, 66794034719⟩, ⟨21759979676, 83393304673⟩, ⟨50816484589, 194754117910⟩, ⟨17428239291, 66794034719⟩, ⟨17428239291, 66794034719⟩, ⟨50816484589, 194754117910⟩, ⟨21759979676, 83393304673⟩, ⟨17430142385, 66794034719⟩, ⟨43573571483, 166932101067⟩, ⟨34893880539, 133588069438⟩, ⟨38525906568, 147407524897⟩],
      [⟨37034077063, 141673910174⟩, ⟨51501193363, 197111527199⟩, ⟨37370352257, 143119787003⟩, ⟨18491551014, 70836955087⟩, ⟨21765977061, 83387179916⟩, ⟨24741748997, 94789575703⟩, ⟨36979208363, 141673910174⟩, ⟨36979208363, 141673910174⟩, ⟨24741748997, 94789575703⟩, ⟨21765977061, 83387179916⟩, ⟨18491551014, 70836955087⟩, ⟨37370352257, 143119787003⟩, ⟨51501193363, 197111527199⟩, ⟨37034077063, 141673910174⟩],
      [⟨4446719409, 17010450838⟩, ⟨8135214481, 31134606917⟩, ⟨37545480045, 143782200523⟩, ⟨24383994601, 93403820751⟩, ⟨11480747903, 43980892156⟩, ⟨12891950517, 49387997597⟩, ⟨48954156717, 187540220485⟩, ⟨48954156717, 187540220485⟩, ⟨12891950517, 49387997597⟩, ⟨11480747903, 43980892156⟩, ⟨24383994601, 93403820751⟩, ⟨37545480045, 143782200523⟩, ⟨8135214481, 31134606917⟩, ⟨4446719409, 17010450838⟩],
      [⟨38142921437, 145910885478⟩, ⟨46851314726, 179305010403⟩, ⟨44264799587, 169512330371⟩, ⟨33703128430, 129099607491⟩, ⟨60107927853, 230261000872⟩, ⟨62822699091, 240665654230⟩, ⟨19935490583, 76370652579⟩, ⟨19935490583, 76370652579⟩, ⟨62822699091, 240665654230⟩, ⟨60107927853, 230261000872⟩, ⟨33703128430, 129099607491⟩, ⟨44264799587, 169512330371⟩, ⟨46851314726, 179305010403⟩, ⟨38142921437, 145910885478⟩],
      [⟨49631828742, 189860024933⟩, ⟨37473475090, 143414774693⟩, ⟨15973603003, 61170887686⟩, ⟨37440373565, 143414774693⟩, ⟨55183639060, 211396575869⟩, ⟨47903753521, 183512663058⟩, ⟨57291230481, 219475824841⟩, ⟨57291230481, 219475824841⟩, ⟨47903753521, 183512663058⟩, ⟨55183639060, 211396575869⟩, ⟨37440373565, 143414774693⟩, ⟨15973603003, 61170887686⟩, ⟨37473475090, 143414774693⟩, ⟨49631828742, 189860024933⟩],
      [⟨47070031699, 180060166124⟩, ⟨65240898972, 249683430359⟩, ⟨16553491336, 63391543815⟩, ⟨65183277389, 249683430359⟩, ⟨41850464004, 160319994535⟩, ⟨57916603179, 221870403352⟩, ⟨5925141158, 22698493669⟩, ⟨5925141158, 22698493669⟩, ⟨57916603179, 221870403352⟩, ⟨41850464004, 160319994535⟩, ⟨65183277389, 249683430359⟩, ⟨16553491336, 63391543815⟩, ⟨65240898972, 249683430359⟩, ⟨47070031699, 180060166124⟩],
      [⟨54229118187, 207446292487⟩, ⟨37265643230, 142619326079⟩, ⟨57947644992, 221910309799⟩, ⟨7378035787, 28261437582⟩, ⟨23685079576, 90732362821⟩, ⟨59412333965, 227600317741⟩, ⟨55185846926, 211410234379⟩, ⟨55185846926, 211410234379⟩, ⟨59412333965, 227600317741⟩, ⟨23685079576, 90732362821⟩, ⟨7378035787, 28261437582⟩, ⟨57947644992, 221910309799⟩, ⟨37265643230, 142619326079⟩, ⟨54229118187, 207446292487⟩],
      [⟨63234491289, 241895149411⟩, ⟨43341167357, 165870959594⟩, ⟨48306890790, 184991071487⟩, ⟨9603996165, 36787939418⟩, ⟨15660134868, 59990552653⟩, ⟨46545471697, 178309169963⟩, ⟨46560026372, 178365766877⟩, ⟨46560026372, 178365766877⟩, ⟨46545471697, 178309169963⟩, ⟨15660134868, 59990552653⟩, ⟨9603996165, 36787939418⟩, ⟨48306890790, 184991071487⟩, ⟨43341167357, 165870959594⟩, ⟨63234491289, 241895149411⟩],
      [⟨18445280823, 70559972266⟩, ⟨13893766469, 53172826470⟩, ⟨15796996547, 60494543555⟩, ⟨65404838680, 250532090361⟩, ⟨22314507999, 85482000866⟩, ⟨8952153023, 34294441779⟩, ⟨9053049398, 34681124957⟩, ⟨9053049398, 34681124957⟩, ⟨8952153023, 34294441779⟩, ⟨22314507999, 85482000866⟩, ⟨65404838680, 250532090361⟩, ⟨15796996547, 60494543555⟩, ⟨13893766469, 53172826470⟩, ⟨18445280823, 70559972266⟩],
      [⟨34600564358, 132359863961⟩, ⟨47766537216, 182807289787⟩, ⟨17276143735, 66158932548⟩, ⟨15908116852, 60935763263⟩, ⟨18079413073, 69258278201⟩, ⟨33222783983, 127271822469⟩, ⟨1130740591, 4331728899⟩, ⟨1130740591, 4331728899⟩, ⟨33222783983, 127271822469⟩, ⟨18079413073, 69258278201⟩, ⟨15908116852, 60935763263⟩, ⟨17276143735, 66158932548⟩, ⟨47766537216, 182807289787⟩, ⟨34600564358, 132359863961⟩],
      [⟨49852071291, 190702478302⟩, ⟨55516622645, 212467637691⟩, ⟨49782514541, 190641966850⟩, ⟨37339123366, 143026858727⟩, ⟨64294164317, 246296884771⟩, ⟨51319950753, 196599528314⟩, ⟨42002180509, 160905216066⟩, ⟨42002180509, 160905216066⟩, ⟨51319950753, 196599528314⟩, ⟨64294164317, 246296884771⟩, ⟨37339123366, 143026858727⟩, ⟨49782514541, 190641966850⟩, ⟨55516622645, 212467637691⟩, ⟨49852071291, 190702478302⟩]
    ],
  [⟨0, 1⟩, ⟨19653124506, 77129765111⟩, ⟨3768711719, 14437484658⟩, ⟨8672229653, 33166693101⟩, ⟨44459829581, 170008692210⟩, ⟨51727877769, 197796326296⟩, ⟨66778098645, 255344049586⟩, ⟨17253507328, 65973373443⟩, ⟨65297793728, 249683430359⟩, ⟨37298140718, 142619326079⟩, ⟨2259320981, 8639112479⟩, ⟨18453009663, 70559972266⟩, ⟨34615062494, 132359863961⟩, ⟨37404720021, 143026858727⟩],
  [
      [⟨13882412797, 6223315783⟩, ⟨93644188201, 42007381535⟩, ⟨41594519002, 18669947349⟩, ⟨41584500442, 18669947349⟩, ⟨136974254140, 61501003031⟩, ⟨118245037613, 53092662774⟩, ⟨50676219608, 22753998331⟩, ⟨50676219608, 22753998331⟩, ⟨118245037613, 53092662774⟩, ⟨136974254140, 61501003031⟩, ⟨41584500442, 18669947349⟩, ⟨41594519002, 18669947349⟩, ⟨93644188201, 42007381535⟩, ⟨13882412797, 6223315783⟩],
      [⟨94396257317, 41502734110⟩, ⟨47137896372, 20751367055⟩, ⟨57946718795, 25540144067⟩, ⟨57919872656, 25540144067⟩, ⟨91772012538, 40472939395⟩, ⟨154573192799, 68171607294⟩, ⟨4391250358, 1936693389⟩, ⟨4391250358, 1936693389⟩, ⟨154573192799, 68171607294⟩, ⟨91772012538, 40472939395⟩, ⟨57919872656, 25540144067⟩, ⟨57946718795, 25540144067⟩, ⟨47137896372, 20751367055⟩, ⟨94396257317, 41502734110⟩],
      [⟨131068203437, 57544004725⟩, ⟨42092531388, 18496287233⟩, ⟨149501252192, 65764576829⟩, ⟨37358650329, 16441144207⟩, ⟨130737659451, 57544004725⟩, ⟨137104961388, 60348670501⟩, ⟨2155721321, 948878467⟩, ⟨2155721321, 948878467⟩, ⟨137104961388, 60348670501⟩, ⟨130737659451, 57544004725⟩, ⟨37358650329, 16441144207⟩, ⟨149501252192, 65764576829⟩, ⟨42092531388, 18496287233⟩, ⟨131068203437, 57544004725⟩],
      [⟨65320236165, 28673737988⟩, ⟨155536031385, 68328907546⟩, ⟨42788849518, 18817140555⟩, ⟨87322673998, 38418328633⟩, ⟨87311148136, 38418328633⟩, ⟨61564977916, 27090525461⟩, ⟨137120921981, 60337988528⟩, ⟨137120921981, 60337988528⟩, ⟨61564977916, 27090525461⟩, ⟨87311148136, 38418328633⟩, ⟨87322673998, 38418328633⟩, ⟨42788849518, 18817140555⟩, ⟨155536031385, 68328907546⟩, ⟨65320236165, 28673737988⟩],
      [⟨86989171649, 38184868066⟩, ⟨104226338547, 45786071311⟩, ⟨134676292149, 59223287891⟩, ⟨115387149187, 50762818192⟩, ⟨76914690034, 33841878795⟩, ⟨153824129387, 67683757590⟩, ⟨20682074962, 9100337155⟩, ⟨20682074962, 9100337155⟩, ⟨153824129387, 67683757590⟩, ⟨76914690034, 33841878795⟩, ⟨115387149187, 50762818192⟩, ⟨134676292149, 59223287891⟩, ⟨104226338547, 45786071311⟩, ⟨86989171649, 38184868066⟩],
      [⟨91856164648, 40321101245⟩, ⟨96750253579, 42501551423⟩, ⟨21087544928, 9273065765⟩, ⟨42694388145, 18782555303⟩, ⟨82790414822, 36426773921⟩, ⟨150844302341, 66371915472⟩, ⟨82786953134, 36426773921⟩, ⟨82786953134, 36426773921⟩, ⟨150844302341, 66371915472⟩, ⟨82790414822, 36426773921⟩, ⟨42694388145, 18782555303⟩, ⟨21087544928, 9273065765⟩, ⟨96750253579, 42501551423⟩, ⟨91856164648, 40321101245⟩],
      [⟨65687592181, 28834141238⟩, ⟨114866396153, 50459747166⟩, ⟨89017321862, 39144531135⟩, ⟨12744403115, 5606638574⟩, ⟨141832215947, 62404324998⟩, ⟨114680740525, 50459747166⟩, ⟨118125760177, 51975965530⟩, ⟨118125760177, 51975965530⟩, ⟨114680740525, 50459747166⟩, ⟨141832215947, 62404324998⟩, ⟨12744403115, 5606638574⟩, ⟨89017321862, 39144531135⟩, ⟨114866396153, 50459747166⟩, ⟨65687592181, 28834141238⟩],
      [⟨65687592181, 28834141238⟩, ⟨114866396153, 50459747166⟩, ⟨89017321862, 39144531135⟩, ⟨12744403115, 5606638574⟩, ⟨141832215947, 62404324998⟩, ⟨114680740525, 50459747166⟩, ⟨118125760177, 51975965530⟩, ⟨118125760177, 51975965530⟩, ⟨114680740525, 50459747166⟩, ⟨141832215947, 62404324998⟩, ⟨12744403115, 5606638574⟩, ⟨89017321862, 39144531135⟩, ⟨114866396153, 50459747166⟩, ⟨65687592181, 28834141238⟩],
      [⟨91856164648, 40321101245⟩, ⟨96750253579, 42501551423⟩, ⟨21087544928, 9273065765⟩, ⟨42694388145, 18782555303⟩, ⟨82790414822, 36426773921⟩, ⟨150844302341, 66371915472⟩, ⟨82786953134, 36426773921⟩, ⟨82786953134, 36426773921⟩, ⟨150844302341, 66371915472⟩, ⟨82790414822, 36426773921⟩, ⟨42694388145, 18782555303⟩, ⟨21087544928, 9273065765⟩, ⟨96750253579, 42501551423⟩, ⟨91856164648, 40321101245⟩],
      [⟨86989171649, 38184868066⟩, ⟨104226338547, 45786071311⟩, ⟨134676292149, 59223287891⟩, ⟨115387149187, 50762818192⟩, ⟨76914690034, 33841878795⟩, ⟨153824129387, 67683757590⟩, ⟨20682074962, 9100337155⟩, ⟨20682074962, 9100337155⟩, ⟨153824129387, 67683757590⟩, ⟨76914690034, 33841878795⟩, ⟨115387149187, 50762818192⟩, ⟨134676292149, 59223287891⟩, ⟨104226338547, 45786071311⟩, ⟨86989171649, 38184868066⟩],
      [⟨65320236165, 28673737988⟩, ⟨155536031385, 68328907546⟩, ⟨42788849518, 18817140555⟩, ⟨87322673998, 38418328633⟩, ⟨87311148136, 38418328633⟩, ⟨61564977916, 27090525461⟩, ⟨137120921981, 60337988528⟩, ⟨137120921981, 60337988528⟩, ⟨61564977916, 27090525461⟩, ⟨87311148136, 38418328633⟩, ⟨87322673998, 38418328633⟩, ⟨42788849518, 18817140555⟩, ⟨155536031385, 68328907546⟩, ⟨65320236165, 28673737988⟩],
      [⟨131068203437, 57544004725⟩, ⟨42092531388, 18496287233⟩, ⟨149501252192, 65764576829⟩, ⟨37358650329, 16441144207⟩, ⟨130737659451, 57544004725⟩, ⟨137104961388, 60348670501⟩, ⟨2155721321, 948878467⟩, ⟨2155721321, 948878467⟩, ⟨137104961388, 60348670501⟩, ⟨130737659451, 57544004725⟩, ⟨37358650329, 16441144207⟩, ⟨149501252192, 65764576829⟩, ⟨42092531388, 18496287233⟩, ⟨131068203437, 57544004725⟩],
      [⟨94396257317, 41502734110⟩, ⟨47137896372, 20751367055⟩, ⟨57946718795, 25540144067⟩, ⟨57919872656, 25540144067⟩, ⟨91772012538, 40472939395⟩, ⟨154573192799, 68171607294⟩, ⟨4391250358, 1936693389⟩, ⟨4391250358, 1936693389⟩, ⟨154573192799, 68171607294⟩, ⟨91772012538, 40472939395⟩, ⟨57919872656, 25540144067⟩, ⟨57946718795, 25540144067⟩, ⟨47137896372, 20751367055⟩, ⟨94396257317, 41502734110⟩],
      [⟨13882412797, 6223315783⟩, ⟨93644188201, 42007381535⟩, ⟨41594519002, 18669947349⟩, ⟨41584500442, 18669947349⟩, ⟨136974254140, 61501003031⟩, ⟨118245037613, 53092662774⟩, ⟨50676219608, 22753998331⟩, ⟨50676219608, 22753998331⟩, ⟨118245037613, 53092662774⟩, ⟨136974254140, 61501003031⟩, ⟨41584500442, 18669947349⟩, ⟨41594519002, 18669947349⟩, ⟨93644188201, 42007381535⟩, ⟨13882412797, 6223315783⟩]
    ],
  [⟨27774905887, 12446631566⟩, ⟨94466200191, 41502734110⟩, ⟨110666275885, 48552753987⟩, ⟨14298510911, 6272380185⟩, ⟨73446619473, 32218482431⟩, ⟨78992057398, 34650946383⟩, ⟨39439093010, 17300484743⟩, ⟨39439093010, 17300484743⟩, ⟨78992057398, 34650946383⟩, ⟨73446619473, 32218482431⟩, ⟨14298510911, 6272380185⟩, ⟨110666275885, 48552753987⟩, ⟨94466200191, 41502734110⟩, ⟨27774905887, 12446631566⟩],
  [
      [⟨65105960263, 29560070893⟩, ⟨129948160857, 59120141786⟩, ⟨129847412431, 59101382482⟩, ⟨64935649850, 29560070893⟩, ⟨114655974581, 52195868954⟩, ⟨6832817685, 3110599078⟩, ⟨129864392291, 59120141786⟩, ⟨129864392291, 59120141786⟩, ⟨6832817685, 3110599078⟩, ⟨114655974581, 52195868954⟩, ⟨64935649850, 29560070893⟩, ⟨129847412431, 59101382482⟩, ⟨129948160857, 59120141786⟩, ⟨65105960263, 29560070893⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨65105960263, 29560070893⟩, ⟨129948160857, 59120141786⟩, ⟨129847412431, 59101382482⟩, ⟨64935649850, 29560070893⟩, ⟨114655974581, 52195868954⟩, ⟨6832817685, 3110599078⟩, ⟨129864392291, 59120141786⟩, ⟨129864392291, 59120141786⟩, ⟨6832817685, 3110599078⟩, ⟨114655974581, 52195868954⟩, ⟨64935649850, 29560070893⟩, ⟨129847412431, 59101382482⟩, ⟨129948160857, 59120141786⟩, ⟨65105960263, 29560070893⟩]
    ]
⟩

def cw_beta_27_50_n16 : CertWitness := ⟨
  27, 50, 14, 0, 1, 1160, 7,
  ⟨1, 40⟩, ⟨1230827371, 16817218691⟩, ⟨2871921307, 26869479266⟩,
  ⟨4, 125⟩, ⟨1150203489, 12118522517⟩, ⟨3994100018, 28802934839⟩,
  ⟨38852971731, 1544348036011⟩, ⟨12531109777, 88146406871⟩,
  ⟨37065077879, 1416949814365⟩, ⟨15401873619, 102849209603⟩,
  ⟨47104727324, 2144479050941⟩, ⟨26430373718, 221765615405⟩,
  ⟨37074172373, 1477175584183⟩, ⟨62723379259, 389393016808⟩,
  ⟨7434618275, 284597684893⟩, ⟨43253356154, 245403025947⟩,
  ⟨2687826240, 19873148467⟩, ⟨3868665065, 6401915838⟩, true, sq_beta_27_50_n16
⟩

theorem cert_beta_27_50_n16_ok : verifyFullCert cw_beta_27_50_n16 = true := by decide +kernel
#print axioms cert_beta_27_50_n16_ok

def sq_beta_14_25_n16 : SquareWitness := ⟨
  14,
  [
      [⟨94759051951, 38017055277⟩, ⟨29686525978, 12672351759⟩, ⟨107426466019, 46790221879⟩, ⟨28951511776, 12672351759⟩, ⟨52055773681, 22810233166⟩, ⟨134175188471, 58807632381⟩, ⟨3717235843, 1629302369⟩, ⟨3717235843, 1629302369⟩, ⟨134175188471, 58807632381⟩, ⟨52055773681, 22810233166⟩, ⟨28951511776, 12672351759⟩, ⟨107426466019, 46790221879⟩, ⟨29686525978, 12672351759⟩, ⟨94759051951, 38017055277⟩],
      [⟨112746021712, 47446219573⟩, ⟨140577844508, 62273163189⟩, ⟨51848620453, 23352436196⟩, ⟨137707480501, 62273163189⟩, ⟨146759320375, 66424707403⟩, ⟨146732739616, 66424707403⟩, ⟨138096547543, 62517371673⟩, ⟨138096547543, 62517371673⟩, ⟨146732739616, 66424707403⟩, ⟨146759320375, 66424707403⟩, ⟨137707480501, 62273163189⟩, ⟨51848620453, 23352436196⟩, ⟨140577844508, 62273163189⟩, ⟨112746021712, 47446219573⟩],
      [⟨140342563944, 59255912681⟩, ⟨19059232518, 8465130383⟩, ⟨131261865846, 59255912681⟩, ⟨114405348521, 51848923597⟩, ⟨114308706308, 51848923597⟩, ⟨114288929137, 51848923597⟩, ⟨97958682789, 44441934511⟩, ⟨97958682789, 44441934511⟩, ⟨114288929137, 51848923597⟩, ⟨114308706308, 51848923597⟩, ⟨114405348521, 51848923597⟩, ⟨131261865846, 59255912681⟩, ⟨19059232518, 8465130383⟩, ⟨140342563944, 59255912681⟩],
      [⟨51417785431, 21714694778⟩, ⟨97763451847, 43429389556⟩, ⟨119632058293, 54014204339⟩, ⟨143720529952, 65144084335⟩, ⟨23933267328, 10857347389⟩, ⟨94244034923, 42761245102⟩, ⟨78534104211, 35634370918⟩, ⟨78534104211, 35634370918⟩, ⟨94244034923, 42761245102⟩, ⟨23933267328, 10857347389⟩, ⟨143720529952, 65144084335⟩, ⟨119632058293, 54014204339⟩, ⟨97763451847, 43429389556⟩, ⟨51417785431, 21714694778⟩],
      [⟨119162983072, 50325535707⟩, ⟨96121355989, 42700454540⟩, ⟨140874491161, 63605885407⟩, ⟨140325622606, 63605885407⟩, ⟨140207597040, 63605885407⟩, ⟨10783345189, 4892760416⟩, ⟨35044716361, 15901471352⟩, ⟨35044716361, 15901471352⟩, ⟨10783345189, 4892760416⟩, ⟨140207597040, 63605885407⟩, ⟨140325622606, 63605885407⟩, ⟨140874491161, 63605885407⟩, ⟨96121355989, 42700454540⟩, ⟨119162983072, 50325535707⟩],
      [⟨78682557515, 33229665012⟩, ⟨49867974091, 22153110008⟩, ⟨147194204641, 66459330024⟩, ⟨150153753311, 68060759664⟩, ⟨97283434687, 44133148845⟩, ⟨97266707084, 44133148845⟩, ⟨12968466713, 5884419846⟩, ⟨12968466713, 5884419846⟩, ⟨97266707084, 44133148845⟩, ⟨97283434687, 44133148845⟩, ⟨150153753311, 68060759664⟩, ⟨147194204641, 66459330024⟩, ⟨49867974091, 22153110008⟩, ⟨78682557515, 33229665012⟩],
      [⟨49718274173, 20997305707⟩, ⟨94532373631, 41994611414⟩, ⟨93009711817, 41994611414⟩, ⟨46323669386, 20997305707⟩, ⟨4872074597, 2210242706⟩, ⟨92553500377, 41994611414⟩, ⟨46275224526, 20997305707⟩, ⟨46275224526, 20997305707⟩, ⟨92553500377, 41994611414⟩, ⟨4872074597, 2210242706⟩, ⟨46323669386, 20997305707⟩, ⟨93009711817, 41994611414⟩, ⟨94532373631, 41994611414⟩, ⟨49718274173, 20997305707⟩],
      [⟨41938553597, 17711729736⟩, ⟨141760566367, 62975039062⟩, ⟨121614454637, 54909876414⟩, ⟨121140635347, 54909876414⟩, ⟨67360695393, 30558539917⟩, ⟨121017937381, 54909876414⟩, ⟨40337982545, 18303292138⟩, ⟨40337982545, 18303292138⟩, ⟨121017937381, 54909876414⟩, ⟨67360695393, 30558539917⟩, ⟨121140635347, 54909876414⟩, ⟨121614454637, 54909876414⟩, ⟨141760566367, 62975039062⟩, ⟨41938553597, 17711729736⟩],
      [⟨44804810129, 18922223588⟩, ⟨63892579633, 28383335382⟩, ⟨41908961593, 18922223588⟩, ⟨4258059467, 1930066806⟩, ⟨53180977616, 24125835075⟩, ⟨93050708360, 42220211381⟩, ⟨93047640645, 42220211381⟩, ⟨93047640645, 42220211381⟩, ⟨93050708360, 42220211381⟩, ⟨53180977616, 24125835075⟩, ⟨4258059467, 1930066806⟩, ⟨41908961593, 18922223588⟩, ⟨63892579633, 28383335382⟩, ⟨44804810129, 18922223588⟩],
      [⟨16651574357, 7032388089⟩, ⟨35178499397, 15627529087⟩, ⟨136284232579, 61533395780⟩, ⟨25857763563, 11720646815⟩, ⟨103344063155, 46882587261⟩, ⟨147482139289, 66917567911⟩, ⟨79005684143, 35848697095⟩, ⟨79005684143, 35848697095⟩, ⟨147482139289, 66917567911⟩, ⟨103344063155, 46882587261⟩, ⟨25857763563, 11720646815⟩, ⟨136284232579, 61533395780⟩, ⟨35178499397, 15627529087⟩, ⟨16651574357, 7032388089⟩],
      [⟨41427650396, 17495962181⟩, ⟨57692070781, 25628850851⟩, ⟨132446549719, 59800651986⟩, ⟨65965263878, 29900325993⟩, ⟨125228588710, 56810619387⟩, ⟨106202413683, 48187578943⟩, ⟨27741756703, 12587775724⟩, ⟨27741756703, 12587775724⟩, ⟨106202413683, 48187578943⟩, ⟨125228588710, 56810619387⟩, ⟨65965263878, 29900325993⟩, ⟨132446549719, 59800651986⟩, ⟨57692070781, 25628850851⟩, ⟨41427650396, 17495962181⟩],
      [⟨93452937957, 39467579083⟩, ⟨97172985917, 43167664622⟩, ⟨133019535349, 60059359474⟩, ⟨47617647855, 21583832311⟩, ⟨77313598122, 35073727505⟩, ⟨77300304343, 35073727505⟩, ⟨77297755889, 35073727505⟩, ⟨77297755889, 35073727505⟩, ⟨77300304343, 35073727505⟩, ⟨77313598122, 35073727505⟩, ⟨47617647855, 21583832311⟩, ⟨133019535349, 60059359474⟩, ⟨97172985917, 43167664622⟩, ⟨93452937957, 39467579083⟩],
      [⟨9637136749, 4070010693⟩, ⟨26722023557, 11870864521⟩, ⟨59156108513, 26709445173⟩, ⟨78567509008, 35612593563⟩, ⟨89715919421, 40700106930⟩, ⟨110806491489, 50276602678⟩, ⟨147737117862, 67035470237⟩, ⟨147737117862, 67035470237⟩, ⟨110806491489, 50276602678⟩, ⟨89715919421, 40700106930⟩, ⟨78567509008, 35612593563⟩, ⟨59156108513, 26709445173⟩, ⟨26722023557, 11870864521⟩, ⟨9637136749, 4070010693⟩]
    ],
  [⟨95460832105, 38017055277⟩, ⟨158900991615, 66424707403⟩, ⟨141262111733, 59255912681⟩, ⟨51754007939, 21714694778⟩, ⟨3781957183, 1586841216⟩, ⟨79196978111, 33229665012⟩, ⟨50043328212, 20997305707⟩, ⟨75044879002, 31487519531⟩, ⟨90195480641, 37844447176⟩, ⟨16760440991, 7032388089⟩, ⟨83397001985, 34991924362⟩, ⟨102882418667, 43167664622⟩, ⟨47030999091, 19733385178⟩],
  [
      [⟨91268977799, 19887634869⟩, ⟨173718431334, 45457451129⟩, ⟨4668234057, 1262474663⟩, ⟨167128405539, 45457451129⟩, ⟨248857411159, 67756329444⟩, ⟨4635976753, 1262474663⟩, ⟨24342513634, 6629211623⟩, ⟨24342513634, 6629211623⟩, ⟨4635976753, 1262474663⟩, ⟨248857411159, 67756329444⟩, ⟨167128405539, 45457451129⟩, ⟨4668234057, 1262474663⟩, ⟨173718431334, 45457451129⟩, ⟨91268977799, 19887634869⟩],
      [⟨260843354563, 57519437636⟩, ⟨217754040005, 57519437636⟩, ⟨57257397073, 15612694135⟩, ⟨52454246181, 14379859409⟩, ⟨178543739363, 48991571793⟩, ⟨206223121288, 56596016239⟩, ⟨104790871499, 28759718818⟩, ⟨104790871499, 28759718818⟩, ⟨206223121288, 56596016239⟩, ⟨178543739363, 48991571793⟩, ⟨52454246181, 14379859409⟩, ⟨57257397073, 15612694135⟩, ⟨217754040005, 57519437636⟩, ⟨260843354563, 57519437636⟩],
      [⟨170849931985, 37705622219⟩, ⟨249638398363, 65984838883⟩, ⟨67992124539, 18550146656⟩, ⟨137469104479, 37705622219⟩, ⟨233961214776, 64230728737⟩, ⟨166297060044, 45661899461⟩, ⟨137317018884, 37705622219⟩, ⟨137317018884, 37705622219⟩, ⟨166297060044, 45661899461⟩, ⟨233961214776, 64230728737⟩, ⟨137469104479, 37705622219⟩, ⟨67992124539, 18550146656⟩, ⟨249638398363, 65984838883⟩, ⟨170849931985, 37705622219⟩],
      [⟨196111907801, 43283225145⟩, ⟨187136832407, 49466543023⟩, ⟨156093839473, 42588352979⟩, ⟨180341441442, 49466543023⟩, ⟨67140229877, 18433014293⟩, ⟨155098297687, 42588352979⟩, ⟨157624417562, 43283225145⟩, ⟨157624417562, 43283225145⟩, ⟨155098297687, 42588352979⟩, ⟨67140229877, 18433014293⟩, ⟨180341441442, 49466543023⟩, ⟨156093839473, 42588352979⟩, ⟨187136832407, 49466543023⟩, ⟨196111907801, 43283225145⟩],
      [⟨278098027094, 61378351463⟩, ⟨232199670561, 61378351463⟩, ⟨221350377741, 60392978773⟩, ⟨26417068974, 7246055381⟩, ⟨202318879027, 55545758322⟩, ⟨28761217455, 7897543378⟩, ⟨79163656958, 21738166143⟩, ⟨79163656958, 21738166143⟩, ⟨28761217455, 7897543378⟩, ⟨202318879027, 55545758322⟩, ⟨26417068974, 7246055381⟩, ⟨221350377741, 60392978773⟩, ⟨232199670561, 61378351463⟩, ⟨278098027094, 61378351463⟩],
      [⟨92096621164, 20326430645⟩, ⟨76896648382, 20326430645⟩, ⟨6108644477, 1666675716⟩, ⟨222313221673, 60979291935⟩, ⟨141884786042, 38953849535⟩, ⟨3034843471, 833337858⟩, ⟨222067631548, 60979291935⟩, ⟨222067631548, 60979291935⟩, ⟨3034843471, 833337858⟩, ⟨141884786042, 38953849535⟩, ⟨222313221673, 60979291935⟩, ⟨6108644477, 1666675716⟩, ⟨76896648382, 20326430645⟩, ⟨92096621164, 20326430645⟩],
      [⟨217112883430, 47918479421⟩, ⟨50885545858, 13450801241⟩, ⟨172809652456, 47149192533⟩, ⟨49037809933, 13450801241⟩, ⟨148660371302, 40814057321⟩, ⟨171707569054, 47149192533⟩, ⟨146950913261, 40352403723⟩, ⟨146950913261, 40352403723⟩, ⟨171707569054, 47149192533⟩, ⟨148660371302, 40814057321⟩, ⟨49037809933, 13450801241⟩, ⟨172809652456, 47149192533⟩, ⟨50885545858, 13450801241⟩, ⟨217112883430, 47918479421⟩],
      [⟨212032507233, 46797201466⟩, ⟨88518932674, 23398600733⟩, ⟨168765958619, 46045915659⟩, ⟨85304668036, 23398600733⟩, ⟨145181763395, 39859020699⟩, ⟨55896554555, 15348638553⟩, ⟨170420863565, 46797201466⟩, ⟨170420863565, 46797201466⟩, ⟨55896554555, 15348638553⟩, ⟨145181763395, 39859020699⟩, ⟨85304668036, 23398600733⟩, ⟨168765958619, 46045915659⟩, ⟨88518932674, 23398600733⟩, ⟨212032507233, 46797201466⟩],
      [⟨288101792851, 63586276556⟩, ⟨21868399107, 5780570596⟩, ⟨45862566911, 12513091534⟩, ⟨231817546481, 63586276556⟩, ⟨197267517470, 54158937587⟩, ⟨113925202736, 31282728835⟩, ⟨57890364283, 15896569139⟩, ⟨57890364283, 15896569139⟩, ⟨113925202736, 31282728835⟩, ⟨197267517470, 54158937587⟩, ⟨231817546481, 63586276556⟩, ⟨45862566911, 12513091534⟩, ⟨21868399107, 5780570596⟩, ⟨288101792851, 63586276556⟩],
      [⟨205394537489, 45332150608⟩, ⟨171495451081, 45332150608⟩, ⟨163482507789, 44604384838⟩, ⟨165268175773, 45332150608⟩, ⟨140636648289, 38611179148⟩, ⟨6247688759, 1715553263⟩, ⟨165085603659, 45332150608⟩, ⟨165085603659, 45332150608⟩, ⟨6247688759, 1715553263⟩, ⟨140636648289, 38611179148⟩, ⟨165268175773, 45332150608⟩, ⟨163482507789, 44604384838⟩, ⟨171495451081, 45332150608⟩, ⟨205394537489, 45332150608⟩],
      [⟨236453369847, 52187073253⟩, ⟨225632248021, 59642369432⟩, ⟨188203592707, 51349258037⟩, ⟨108719589327, 29821184716⟩, ⟨242854628597, 66674680361⟩, ⟨213718097590, 58684866329⟩, ⟨27149871640, 7455296179⟩, ⟨27149871640, 7455296179⟩, ⟨213718097590, 58684866329⟩, ⟨242854628597, 66674680361⟩, ⟨108719589327, 29821184716⟩, ⟨188203592707, 51349258037⟩, ⟨225632248021, 59642369432⟩, ⟨236453369847, 52187073253⟩],
      [⟨182963363571, 40381418389⟩, ⟨152766402411, 40381418389⟩, ⟨145628554079, 39733132048⟩, ⟨147219208946, 40381418389⟩, ⟨125277694953, 34394445416⟩, ⟨72349908281, 19866566024⟩, ⟨6393764155, 1755713843⟩, ⟨6393764155, 1755713843⟩, ⟨72349908281, 19866566024⟩, ⟨125277694953, 34394445416⟩, ⟨147219208946, 40381418389⟩, ⟨145628554079, 39733132048⟩, ⟨152766402411, 40381418389⟩, ⟨182963363571, 40381418389⟩],
      [⟨102846924781, 22699105540⟩, ⟨85872681783, 22699105540⟩, ⟨1249776667, 340987670⟩, ⟨33101802707, 9079642216⟩, ⟨28168318330, 7733489091⟩, ⟨162676623989, 44669384770⟩, ⟨82663087683, 22699105540⟩, ⟨82663087683, 22699105540⟩, ⟨162676623989, 44669384770⟩, ⟨28168318330, 7733489091⟩, ⟨33101802707, 9079642216⟩, ⟨1249776667, 340987670⟩, ⟨85872681783, 22699105540⟩, ⟨102846924781, 22699105540⟩]
    ],
  [
      [⟨23590744927, 19887634869⟩, ⟨43248082729, 45457451129⟩, ⟨35375023653, 39136714553⟩, ⟨40626729611, 45457451129⟩, ⟨20135785083, 22585443148⟩, ⟨34873486526, 39136714553⟩, ⟨17719339703, 19887634869⟩, ⟨17719339703, 19887634869⟩, ⟨34873486526, 39136714553⟩, ⟨20135785083, 22585443148⟩, ⟨40626729611, 45457451129⟩, ⟨35375023653, 39136714553⟩, ⟨43248082729, 45457451129⟩, ⟨23590744927, 19887634869⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨25814636435, 99472983683⟩, ⟨10982867997, 43307965685⟩, ⟨17450412863, 69946150431⟩, ⟨56458182485, 227366819846⟩, ⟨43230716457, 174291552595⟩, ⟨29066394649, 117214447402⟩, ⟨50740886567, 204630137861⟩, ⟨50740886567, 204630137861⟩, ⟨29066394649, 117214447402⟩, ⟨43230716457, 174291552595⟩, ⟨56458182485, 227366819846⟩, ⟨17450412863, 69946150431⟩, ⟨10982867997, 43307965685⟩, ⟨25814636435, 99472983683⟩],
      [⟨54436508302, 222861108077⟩, ⟨21413742850, 88360947147⟩, ⟨13783675890, 57561860741⟩, ⟨42164502425, 176721894294⟩, ⟨51032554444, 214074313571⟩, ⟨13262138763, 55643132050⟩, ⟨46658210330, 195768189057⟩, ⟨46658210330, 195768189057⟩, ⟨13262138763, 55643132050⟩, ⟨51032554444, 214074313571⟩, ⟨42164502425, 176721894294⟩, ⟨13783675890, 57561860741⟩, ⟨21413742850, 88360947147⟩, ⟨54436508302, 222861108077⟩],
      [⟨9192673726, 37794256453⟩, ⟨39941713804, 165349871981⟩, ⟨22199372129, 92968761513⟩, ⟨39345246266, 165349871985⟩, ⟨2343901637, 9858450152⟩, ⟨41649897921, 175210358240⟩, ⟨29478421238, 124012403987⟩, ⟨29478421238, 124012403987⟩, ⟨41649897921, 175210358240⟩, ⟨2343901637, 9858450152⟩, ⟨39345246266, 165349871985⟩, ⟨22199372129, 92968761513⟩, ⟨39941713804, 165349871981⟩, ⟨9192673726, 37794256453⟩],
      [⟨41236419265, 169586028114⟩, ⟨43881231968, 181699315837⟩, ⟨20321503079, 85120642237⟩, ⟨66020849933, 277504409647⟩, ⟨64380358231, 270830818665⟩, ⟨64064357491, 269548700419⟩, ⟨45169356100, 190055135949⟩, ⟨45169356100, 190055135949⟩, ⟨64064357491, 269548700419⟩, ⟨64380358231, 270830818665⟩, ⟨66020849933, 277504409647⟩, ⟨20321503079, 85120642237⟩, ⟨43881231968, 181699315837⟩, ⟨41236419265, 169586028114⟩],
      [⟨19599969122, 80607050533⟩, ⟨39641238287, 164145266543⟩, ⟨67868019431, 284282294980⟩, ⟨12983479955, 54573900347⟩, ⟨6905929174, 29051713503⟩, ⟨21748852759, 91508620397⟩, ⟨10808443669, 45478250290⟩, ⟨10808443669, 45478250290⟩, ⟨21748852759, 91508620397⟩, ⟨6905929174, 29051713503⟩, ⟨12983479955, 54573900347⟩, ⟨67868019431, 284282294980⟩, ⟨39641238287, 164145266543⟩, ⟨19599969122, 80607050533⟩],
      [⟨12964735013, 53318984419⟩, ⟨12876572032, 53318984419⟩, ⟨55665430091, 233168877403⟩, ⟨51962312861, 218415116900⟩, ⟨17205165389, 72378371656⟩, ⟨19626926315, 82580644082⟩, ⟨41032746304, 172651949551⟩, ⟨41032746304, 172651949551⟩, ⟨19626926315, 82580644082⟩, ⟨17205165389, 72378371656⟩, ⟨51962312861, 218415116900⟩, ⟨55665430091, 233168877403⟩, ⟨12876572032, 53318984419⟩, ⟨12964735013, 53318984419⟩],
      [⟨13794789673, 56732686170⟩, ⟨23075338799, 95549787234⟩, ⟨10661284357, 44657516273⟩, ⟨22731886657, 95549787234⟩, ⟨58037372561, 244150557799⟩, ⟨10613743075, 44657516273⟩, ⟨1227487487, 5164853364⟩, ⟨1227487487, 5164853364⟩, ⟨10613743075, 44657516273⟩, ⟨58037372561, 244150557799⟩, ⟨22731886657, 95549787234⟩, ⟨10661284357, 44657516273⟩, ⟨23075338799, 95549787234⟩, ⟨13794789673, 56732686170⟩],
      [⟨39773827367, 163574518594⟩, ⟨6583892939, 27262419766⟩, ⟨52943032521, 221765433364⟩, ⟨2462151751, 10349254345⟩, ⟨57140500045, 240377611667⟩, ⟨52706946595, 221765433364⟩, ⟨60260706780, 253556731453⟩, ⟨60260706780, 253556731453⟩, ⟨52706946595, 221765433364⟩, ⟨57140500045, 240377611667⟩, ⟨2462151751, 10349254345⟩, ⟨52943032521, 221765433364⟩, ⟨6583892939, 27262419766⟩, ⟨39773827367, 163574518594⟩],
      [⟨62985510031, 259035279426⟩, ⟨3475399798, 14390848857⟩, ⟨38247208621, 160208216134⟩, ⟨67049195062, 281830384019⟩, ⟨39229906897, 165031655663⟩, ⟨7433871935, 31278150947⟩, ⟨68680940096, 288986233611⟩, ⟨68680940096, 288986233611⟩, ⟨7433871935, 31278150947⟩, ⟨39229906897, 165031655663⟩, ⟨67049195062, 281830384019⟩, ⟨38247208621, 160208216134⟩, ⟨3475399798, 14390848857⟩, ⟨62985510031, 259035279426⟩],
      [⟨30595367447, 125827028344⟩, ⟨50645521705, 209711713911⟩, ⟨38793542814, 162496676645⟩, ⟨59870059767, 251654056688⟩, ⟨42459947431, 178619731177⟩, ⟨16153788963, 67967359943⟩, ⟨15244162254, 64142293747⟩, ⟨15244162254, 64142293747⟩, ⟨16153788963, 67967359943⟩, ⟨42459947431, 178619731177⟩, ⟨59870059767, 251654056688⟩, ⟨38793542814, 162496676645⟩, ⟨50645521705, 209711713911⟩, ⟨30595367447, 125827028344⟩],
      [⟨32860832465, 135144018297⟩, ⟨54638458326, 226245566345⟩, ⟨52608649043, 220364782703⟩, ⟨41864061897, 175968773825⟩, ⟨30653589936, 128952962153⟩, ⟨64965858801, 273345028772⟩, ⟨52818858599, 222243944081⟩, ⟨52818858599, 222243944081⟩, ⟨64965858801, 273345028772⟩, ⟨30653589936, 128952962153⟩, ⟨41864061897, 175968773825⟩, ⟨52608649043, 220364782703⟩, ⟨54638458326, 226245566345⟩, ⟨32860832465, 135144018297⟩],
      [⟨11471754421, 47178932276⟩, ⟨17802725421, 73717081681⟩, ⟨2007683369, 8409695314⟩, ⟨15345531783, 64502446471⟩, ⟨33955200364, 142842116581⟩, ⟨44821534111, 188587417415⟩, ⟨55453728723, 233330588971⟩, ⟨55453728723, 233330588971⟩, ⟨44821534111, 188587417415⟩, ⟨33955200364, 142842116581⟩, ⟨15345531783, 64502446471⟩, ⟨2007683369, 8409695314⟩, ⟨17802725421, 73717081681⟩, ⟨11471754421, 47178932276⟩],
      [⟨64851904732, 266711046023⟩, ⟨54984913969, 227680161235⟩, ⟨43939311780, 184051046143⟩, ⟨47395706273, 199220141080⟩, ⟨18000166009, 75722769532⟩, ⟨63202744963, 265926695343⟩, ⟨42821169342, 180177039361⟩, ⟨42821169342, 180177039361⟩, ⟨63202744963, 265926695343⟩, ⟨18000166009, 75722769532⟩, ⟨47395706273, 199220141080⟩, ⟨43939311780, 184051046143⟩, ⟨54984913969, 227680161235⟩, ⟨64851904732, 266711046023⟩]
    ],
  [⟨0, 1⟩, ⟨26072481715, 99472983683⟩, ⟨17424467132, 70688757719⟩, ⟨46375152998, 188971282265⟩, ⟨41605137449, 169586028114⟩, ⟨39906703156, 162666480357⟩, ⟨26161281903, 106637968838⟩, ⟨6959058139, 28366343085⟩, ⟨26752939187, 109049679064⟩, ⟨2888572994, 11774330883⟩, ⟨7717223161, 31456757086⟩, ⟨33154611112, 135144018297⟩, ⟨63297023589, 258009785884⟩, ⟨26023966141, 106078256940⟩],
  [
      [⟨115513331117, 50631432839⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨22470678393, 9849275689⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨22470678393, 9849275689⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨8885640855, 3894725603⟩, ⟨115513331117, 50631432839⟩],
      [⟨115877474525, 49458250644⟩, ⟨29794060292, 12734855553⟩, ⟨29765646254, 12734855553⟩, ⟨158694046180, 67919229617⟩, ⟨112837335863, 48298118839⟩, ⟨57863719467, 24768266071⟩, ⟨112833534671, 48298118839⟩, ⟨112833534671, 48298118839⟩, ⟨57863719467, 24768266071⟩, ⟨112837335863, 48298118839⟩, ⟨158694046180, 67919229617⟩, ⟨29765646254, 12734855553⟩, ⟨29794060292, 12734855553⟩, ⟨115877474525, 49458250644⟩],
      [⟨128943720543, 54914631973⟩, ⟨147218344021, 62759579398⟩, ⟨128709664550, 54914631973⟩, ⟨154801831549, 66069166593⟩, ⟨90057047708, 38440242381⟩, ⟨6196407381, 2644970806⟩, ⟨145171966917, 61967887456⟩, ⟨145171966917, 61967887456⟩, ⟨6196407381, 2644970806⟩, ⟨90057047708, 38440242381⟩, ⟨154801831549, 66069166593⟩, ⟨128709664550, 54914631973⟩, ⟨147218344021, 62759579398⟩, ⟨128943720543, 54914631973⟩],
      [⟨5891505791, 2508451550⟩, ⟨120997979989, 51562887378⟩, ⟨48826944069, 20823473749⟩, ⟨152440260033, 65032684619⟩, ⟨158620992253, 67676289684⟩, ⟨8267397327, 3527417224⟩, ⟨145539652559, 62097240715⟩, ⟨145539652559, 62097240715⟩, ⟨8267397327, 3527417224⟩, ⟨158620992253, 67676289684⟩, ⟨152440260033, 65032684619⟩, ⟨48826944069, 20823473749⟩, ⟨120997979989, 51562887378⟩, ⟨5891505791, 2508451550⟩],
      [⟨15486300757, 6593400994⟩, ⟨156983308549, 66893698472⟩, ⟨16340060990, 6968093591⟩, ⟨110260867015, 47034631739⟩, ⟨20671858198, 8818993451⟩, ⟨85137859425, 36322370212⟩, ⟨40763278441, 17390956273⟩, ⟨40763278441, 17390956273⟩, ⟨85137859425, 36322370212⟩, ⟨20671858198, 8818993451⟩, ⟨110260867015, 47034631739⟩, ⟨16340060990, 6968093591⟩, ⟨156983308549, 66893698472⟩, ⟨15486300757, 6593400994⟩],
      [⟨121715681747, 51820883646⟩, ⟨60806272718, 25910441823⟩, ⟨60760463671, 25910441823⟩, ⟨40494343279, 17273627882⟩, ⟨60735508537, 25910441823⟩, ⟨108336050283, 46218625954⟩, ⟨74748852543, 31889774551⟩, ⟨74748852543, 31889774551⟩, ⟨108336050283, 46218625954⟩, ⟨60735508537, 25910441823⟩, ⟨40494343279, 17273627882⟩, ⟨60760463671, 25910441823⟩, ⟨60806272718, 25910441823⟩, ⟨121715681747, 51820883646⟩],
      [⟨113056405739, 48134082016⟩, ⟨75307126423, 32089388011⟩, ⟨5356367941, 2284140466⟩, ⟨115661501754, 49337434067⟩, ⟨109410274529, 46675473470⟩, ⟨75217508485, 32089388011⟩, ⟨127868916139, 54551959619⟩, ⟨127868916139, 54551959619⟩, ⟨75217508485, 32089388011⟩, ⟨109410274529, 46675473470⟩, ⟨115661501754, 49337434067⟩, ⟨5356367941, 2284140466⟩, ⟨75307126423, 32089388011⟩, ⟨113056405739, 48134082016⟩],
      [⟨126244608343, 53748975675⟩, ⟨96970757719, 41320533852⟩, ⟨84785550731, 36155467121⟩, ⟨2734165851, 1166305391⟩, ⟨81065957104, 34583490289⟩, ⟨92987892132, 39670581979⟩, ⟨104610685045, 44629404727⟩, ⟨104610685045, 44629404727⟩, ⟨92987892132, 39670581979⟩, ⟨81065957104, 34583490289⟩, ⟨2734165851, 1166305391⟩, ⟨84785550731, 36155467121⟩, ⟨96970757719, 41320533852⟩, ⟨126244608343, 53748975675⟩],
      [⟨147961129087, 62994836478⟩, ⟨63523231784, 27068093799⟩, ⟨48677439115, 20757727041⟩, ⟨63455651534, 27068093799⟩, ⟨138435026575, 59057659198⟩, ⟨55643932255, 23738863011⟩, ⟨28952748423, 12351928721⟩, ⟨28952748423, 12351928721⟩, ⟨55643932255, 23738863011⟩, ⟨138435026575, 59057659198⟩, ⟨63455651534, 27068093799⟩, ⟨48677439115, 20757727041⟩, ⟨63523231784, 27068093799⟩, ⟨147961129087, 62994836478⟩],
      [⟨150908034427, 64249487928⟩, ⟨103661453789, 44171522949⟩, ⟨140073054658, 59731945807⟩, ⟨139041912993, 59310705004⟩, ⟨146103237990, 62328986929⟩, ⟨22970682580, 9799772359⟩, ⟨120009301194, 51198810691⟩, ⟨120009301194, 51198810691⟩, ⟨22970682580, 9799772359⟩, ⟨146103237990, 62328986929⟩, ⟨139041912993, 59310705004⟩, ⟨140073054658, 59731945807⟩, ⟨103661453789, 44171522949⟩, ⟨150908034427, 64249487928⟩],
      [⟨160516393496, 68340271503⟩, ⟨82696206915, 35237952494⟩, ⟨132558656335, 56527548792⟩, ⟨118616945521, 50598085632⟩, ⟨83225833123, 35504906679⟩, ⟨90640259255, 38669025098⟩, ⟨17264696839, 7365528590⟩, ⟨17264696839, 7365528590⟩, ⟨90640259255, 38669025098⟩, ⟨83225833123, 35504906679⟩, ⟨118616945521, 50598085632⟩, ⟨132558656335, 56527548792⟩, ⟨82696206915, 35237952494⟩, ⟨160516393496, 68340271503⟩],
      [⟨97734865291, 41610872746⟩, ⟨30308501582, 12914855199⟩, ⟨68142803885, 29058424198⟩, ⟨86048311237, 36705377934⟩, ⟨99617975282, 42497945389⟩, ⟨83012712450, 35414954491⟩, ⟨55341441442, 23609969661⟩, ⟨55341441442, 23609969661⟩, ⟨83012712450, 35414954491⟩, ⟨99617975282, 42497945389⟩, ⟨86048311237, 36705377934⟩, ⟨68142803885, 29058424198⟩, ⟨30308501582, 12914855199⟩, ⟨97734865291, 41610872746⟩],
      [⟨43843427999, 18666453342⟩, ⟨117729474841, 50166093357⟩, ⟨88230651435, 37624570018⟩, ⟨39201409157, 16722031119⟩, ⟨20905354276, 8918416597⟩, ⟨107790289397, 45985585578⟩, ⟨125427868927, 53510499582⟩, ⟨125427868927, 53510499582⟩, ⟨107790289397, 45985585578⟩, ⟨20905354276, 8918416597⟩, ⟨39201409157, 16722031119⟩, ⟨88230651435, 37624570018⟩, ⟨117729474841, 50166093357⟩, ⟨43843427999, 18666453342⟩]
    ],
  [⟨115513331117, 50631432839⟩, ⟨101444771595, 43275969313⟩, ⟨129004880697, 54914631973⟩, ⟨100053098338, 42580965061⟩, ⟨1226517565, 521968247⟩, ⟨84990157281, 36168961937⟩, ⟨56553036031, 24067041008⟩, ⟨84200041157, 35832650450⟩, ⟨21146588587, 8999262354⟩, ⟨133282016515, 56720251061⟩, ⟨49830601388, 21206193339⟩, ⟨149722247861, 63716648893⟩, ⟨6204261487, 2640320703⟩],
  [
      [⟨109914072167, 48177184713⟩, ⟨5234003419, 2294151653⟩, ⟨108149502937, 47403744551⟩, ⟨36638023913, 16059061571⟩, ⟨93618146455, 41034406814⟩, ⟨108149502928, 47403744551⟩, ⟨109914071738, 48177184713⟩, ⟨109914071738, 48177184713⟩, ⟨108149502928, 47403744551⟩, ⟨93618146455, 41034406814⟩, ⟨36638023913, 16059061571⟩, ⟨108149502937, 47403744551⟩, ⟨5234003419, 2294151653⟩, ⟨109914072167, 48177184713⟩],
      [⟨123045832183, 53247505458⟩, ⟨140268723701, 60854291952⟩, ⟨120685565781, 52392665984⟩, ⟨5839523403, 2535595498⟩, ⟨104442495137, 45352998806⟩, ⟨6350103621, 2757508736⟩, ⟨122620015603, 53247505458⟩, ⟨122620015603, 53247505458⟩, ⟨6350103621, 2757508736⟩, ⟨104442495137, 45352998806⟩, ⟨5839523403, 2535595498⟩, ⟨120685565781, 52392665984⟩, ⟨140268723701, 60854291952⟩, ⟨123045832183, 53247505458⟩],
      [⟨132307925539, 57193855803⟩, ⟨17744003927, 7689930192⟩, ⟨64885851041, 28137830661⟩, ⟨131863812431, 57193855803⟩, ⟨112306944101, 48714260915⟩, ⟨21622823059, 9379276887⟩, ⟨131853149485, 57193855803⟩, ⟨131853149485, 57193855803⟩, ⟨21622823059, 9379276887⟩, ⟨112306944101, 48714260915⟩, ⟨131863812431, 57193855803⟩, ⟨64885851041, 28137830661⟩, ⟨17744003927, 7689930192⟩, ⟨132307925539, 57193855803⟩],
      [⟨54679468801, 23633836417⟩, ⟨124666108251, 54020197525⟩, ⟨107267111067, 46508834045⟩, ⟨124568331316, 54020197525⟩, ⟨10609371714, 4601113109⟩, ⟨11141772125, 4832086654⟩, ⟨17794092077, 7717171075⟩, ⟨17794092077, 7717171075⟩, ⟨11141772125, 4832086654⟩, ⟨10609371714, 4601113109⟩, ⟨124568331316, 54020197525⟩, ⟨107267111067, 46508834045⟩, ⟨124666108251, 54020197525⟩, ⟨54679468801, 23633836417⟩],
      [⟨65126721272, 28148841337⟩, ⟨129925265421, 56297682674⟩, ⟨63881616829, 27696937712⟩, ⟨129824310735, 56297682674⟩, ⟨18428379899, 7991825824⟩, ⟨63865425789, 27696937712⟩, ⟨129814364617, 56297682674⟩, ⟨129814364617, 56297682674⟩, ⟨63865425789, 27696937712⟩, ⟨18428379899, 7991825824⟩, ⟨129824310735, 56297682674⟩, ⟨63881616829, 27696937712⟩, ⟨129925265421, 56297682674⟩, ⟨65126721272, 28148841337⟩],
      [⟨119861139071, 51805753570⟩, ⟨59779627826, 25902876785⟩, ⟨39189947541, 16991353363⟩, ⟨119466546829, 51805753570⟩, ⟨58142103846, 25214286803⟩, ⟨5840504147, 2532872551⟩, ⟨136522781101, 59206575508⟩, ⟨136522781101, 59206575508⟩, ⟨5840504147, 2532872551⟩, ⟨58142103846, 25214286803⟩, ⟨119466546829, 51805753570⟩, ⟨39189947541, 16991353363⟩, ⟨59779627826, 25902876785⟩, ⟨119861139071, 51805753570⟩],
      [⟨78185020588, 33792691343⟩, ⟨77988114656, 33792691343⟩, ⟨153380885683, 66500361848⟩, ⟨77927666825, 33792691343⟩, ⟨132740721623, 57565133876⟩, ⟨153342174683, 66500361848⟩, ⟨77921728791, 33792691343⟩, ⟨77921728791, 33792691343⟩, ⟨153342174683, 66500361848⟩, ⟨132740721623, 57565133876⟩, ⟨77927666825, 33792691343⟩, ⟨153380885683, 66500361848⟩, ⟨77988114656, 33792691343⟩, ⟨78185020588, 33792691343⟩],
      [⟨109532352653, 47341450702⟩, ⟨31216143467, 13526128772⟩, ⟨107438548879, 46581427477⟩, ⟨62383900451, 27052257544⟩, ⟨92980758435, 40322579221⟩, ⟨122755929051, 53235917116⟩, ⟨124758296251, 54104515088⟩, ⟨124758296251, 54104515088⟩, ⟨122755929051, 53235917116⟩, ⟨92980758435, 40322579221⟩, ⟨62383900451, 27052257544⟩, ⟨107438548879, 46581427477⟩, ⟨31216143467, 13526128772⟩, ⟨109532352653, 47341450702⟩],
      [⟨155330477977, 67136053301⟩, ⟨154939288162, 67136053301⟩, ⟨152361205859, 66058246031⟩, ⟨154819208657, 67136053301⟩, ⟨131858264533, 57182422332⟩, ⟨152322760672, 66058246031⟩, ⟨154807415476, 67136053301⟩, ⟨154807415476, 67136053301⟩, ⟨152322760672, 66058246031⟩, ⟨131858264533, 57182422332⟩, ⟨154819208657, 67136053301⟩, ⟨152361205859, 66058246031⟩, ⟨154939288162, 67136053301⟩, ⟨155330477977, 67136053301⟩],
      [⟨26260813955, 11350299134⟩, ⟨79831398991, 34591387837⟩, ⟨22896725831, 9927182733⟩, ⟨53179686044, 23060925225⟩, ⟨26420745973, 11457774307⟩, ⟨128793028174, 55854039113⟩, ⟨28633034338, 12417421275⟩, ⟨28633034338, 12417421275⟩, ⟨128793028174, 55854039113⟩, ⟨26420745973, 11457774307⟩, ⟨53179686044, 23060925225⟩, ⟨22896725831, 9927182733⟩, ⟨79831398991, 34591387837⟩, ⟨26260813955, 11350299134⟩],
      [⟨69413592929, 30001546926⟩, ⟨158260066941, 68574964403⟩, ⟨136173388275, 59039799652⟩, ⟨90364236743, 39185693944⟩, ⟨88386606973, 38330249752⟩, ⟨155587460689, 67474056745⟩, ⟨46119899167, 20001031284⟩, ⟨46119899167, 20001031284⟩, ⟨155587460689, 67474056745⟩, ⟨88386606973, 38330249752⟩, ⟨90364236743, 39185693944⟩, ⟨136173388275, 59039799652⟩, ⟨158260066941, 68574964403⟩, ⟨69413592929, 30001546926⟩],
      [⟨84923230483, 36705033926⟩, ⟨145216040265, 62922915301⟩, ⟨15618722254, 6771706601⟩, ⟨81620716978, 35394139857⟩, ⟨81101653290, 35171014373⟩, ⟨142763714158, 61912746067⟩, ⟨96728295970, 41948610201⟩, ⟨96728295970, 41948610201⟩, ⟨142763714158, 61912746067⟩, ⟨81101653290, 35171014373⟩, ⟨81620716978, 35394139857⟩, ⟨15618722254, 6771706601⟩, ⟨145216040265, 62922915301⟩, ⟨84923230483, 36705033926⟩],
      [⟨129750865467, 56080178431⟩, ⟨73956626461, 32045816246⟩, ⟨42423523111, 18393287670⟩, ⟨86215861171, 37386785620⟩, ⟨146858699738, 63687597345⟩, ⟨118018277652, 51181322213⟩, ⟨119943365418, 52016397385⟩, ⟨119943365418, 52016397385⟩, ⟨118018277652, 51181322213⟩, ⟨146858699738, 63687597345⟩, ⟨86215861171, 37386785620⟩, ⟨42423523111, 18393287670⟩, ⟨73956626461, 32045816246⟩, ⟨129750865467, 56080178431⟩]
    ],
  [
      [⟨109914072167, 48177184713⟩, ⟨5234003419, 2294151653⟩, ⟨108149502937, 47403744551⟩, ⟨36638023913, 16059061571⟩, ⟨93618146455, 41034406814⟩, ⟨108149502928, 47403744551⟩, ⟨109914071738, 48177184713⟩, ⟨109914071738, 48177184713⟩, ⟨108149502928, 47403744551⟩, ⟨93618146455, 41034406814⟩, ⟨36638023913, 16059061571⟩, ⟨108149502937, 47403744551⟩, ⟨5234003419, 2294151653⟩, ⟨109914072167, 48177184713⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨33141003967, 120347323506⟩, ⟨46615917693, 169279751744⟩, ⟨39315036200, 142767532993⟩, ⟨40788927985, 148119782776⟩, ⟨23961005069, 87011329821⟩, ⟨60201149182, 218612784895⟩, ⟨40788927985, 148119782776⟩, ⟨40788927985, 148119782776⟩, ⟨60201149182, 218612784895⟩, ⟨23961005069, 87011329821⟩, ⟨40788927985, 148119782776⟩, ⟨39315036200, 142767532993⟩, ⟨46615917693, 169279751744⟩, ⟨33141003967, 120347323506⟩],
      [⟨8927659423, 31498426946⟩, ⟨58844921253, 207878120158⟩, ⟨66428186743, 234902358440⟩, ⟨65879716163, 233050861274⟩, ⟨45819986050, 162107192243⟩, ⟨45716040748, 161744134047⟩, ⟨17931286183, 63441623347⟩, ⟨17931286183, 63441623347⟩, ⟨45716040748, 161744134047⟩, ⟨45819986050, 162107192243⟩, ⟨65879716163, 233050861274⟩, ⟨66428186743, 234902358440⟩, ⟨58844921253, 207878120158⟩, ⟨8927659423, 31498426946⟩],
      [⟨55245924908, 194456315107⟩, ⟨12017421109, 42330626418⟩, ⟨57664126789, 203292904908⟩, ⟨46989207287, 165718304998⟩, ⟨41909818753, 147821300337⟩, ⟨44416103386, 156666091853⟩, ⟨66098539417, 233146877804⟩, ⟨66098539417, 233146877804⟩, ⟨44416103386, 156666091853⟩, ⟨41909818753, 147821300337⟩, ⟨46989207287, 165718304998⟩, ⟨57664126789, 203292904908⟩, ⟨12017421109, 42330626418⟩, ⟨55245924908, 194456315107⟩],
      [⟨37141439641, 130696287566⟩, ⟨49958468764, 175904992829⟩, ⟨32543130925, 114676564527⟩, ⟨53946430625, 190162917056⟩, ⟨6972430123, 24580699263⟩, ⟨45797795771, 161460976289⟩, ⟨41203140241, 145263477953⟩, ⟨41203140241, 145263477953⟩, ⟨45797795771, 161460976289⟩, ⟨6972430123, 24580699263⟩, ⟨53946430625, 190162917056⟩, ⟨32543130925, 114676564527⟩, ⟨49958468764, 175904992829⟩, ⟨37141439641, 130696287566⟩],
      [⟨62455485107, 219763748609⟩, ⟨15077990321, 53086303180⟩, ⟨32428213651, 114261988007⟩, ⟨63539278721, 223957841545⟩, ⟨47349010176, 166909504561⟩, ⟨10559882965, 37225625052⟩, ⟨46980324632, 165615882821⟩, ⟨46980324632, 165615882821⟩, ⟨10559882965, 37225625052⟩, ⟨47349010176, 166909504561⟩, ⟨63539278721, 223957841545⟩, ⟨32428213651, 114261988007⟩, ⟨15077990321, 53086303180⟩, ⟨62455485107, 219763748609⟩],
      [⟨34415801431, 121098717557⟩, ⟨34395872111, 121098717557⟩, ⟨28181102671, 99295491332⟩, ⟨68715290604, 242197435115⟩, ⟨41800949980, 147349357241⟩, ⟨41597406591, 146636136326⟩, ⟨51771831903, 182503561778⟩, ⟨51771831903, 182503561778⟩, ⟨41597406591, 146636136326⟩, ⟨41800949980, 147349357241⟩, ⟨68715290604, 242197435115⟩, ⟨28181102671, 99295491332⟩, ⟨34395872111, 121098717557⟩, ⟨34415801431, 121098717557⟩],
      [⟨34210600680, 120376450867⟩, ⟨45587757886, 160501934491⟩, ⟨51046124433, 179859283240⟩, ⟨1750333731, 6169293107⟩, ⟨45127769997, 159075866477⟩, ⟨44800043834, 157925224313⟩, ⟨19350539833, 68213322159⟩, ⟨19350539833, 68213322159⟩, ⟨44800043834, 157925224313⟩, ⟨45127769997, 159075866477⟩, ⟨1750333731, 6169293107⟩, ⟨51046124433, 179859283240⟩, ⟨45587757886, 160501934491⟩, ⟨34210600680, 120376450867⟩],
      [⟨7611401284, 26782139865⟩, ⟨38558405887, 135753446301⟩, ⟨17686954210, 62319338373⟩, ⟨42398219714, 149438269519⟩, ⟨58553532956, 206401657527⟩, ⟨16890299619, 59540169086⟩, ⟨50692639139, 178698399437⟩, ⟨50692639139, 178698399437⟩, ⟨16890299619, 59540169086⟩, ⟨58553532956, 206401657527⟩, ⟨42398219714, 149438269519⟩, ⟨17686954210, 62319338373⟩, ⟨38558405887, 135753446301⟩, ⟨7611401284, 26782139865⟩],
      [⟨22590489294, 79488857069⟩, ⟨50931507893, 179315683426⟩, ⟨38400944910, 135304310033⟩, ⟨25437483253, 89657841713⟩, ⟨47266514153, 166614800889⟩, ⟨60130699, 211967310⟩, ⟨28940111595, 102017784472⟩, ⟨28940111595, 102017784472⟩, ⟨60130699, 211967310⟩, ⟨47266514153, 166614800889⟩, ⟨25437483253, 89657841713⟩, ⟨38400944910, 135304310033⟩, ⟨50931507893, 179315683426⟩, ⟨22590489294, 79488857069⟩],
      [⟨48927987791, 172162262630⟩, ⟨42823624779, 150770076718⟩, ⟨59249655207, 208763963936⟩, ⟨65350541599, 230336793217⟩, ⟨21808394762, 76874745029⟩, ⟨45964654774, 162030444365⟩, ⟨34710515751, 122359230562⟩, ⟨34710515751, 122359230562⟩, ⟨45964654774, 162030444365⟩, ⟨21808394762, 76874745029⟩, ⟨65350541599, 230336793217⟩, ⟨59249655207, 208763963936⟩, ⟨42823624779, 150770076718⟩, ⟨48927987791, 172162262630⟩],
      [⟨58409563957, 205524958214⟩, ⟨26866134907, 94588190998⟩, ⟨33986577008, 119750443575⟩, ⟨55507581061, 195643950607⟩, ⟨5757068469, 20293706725⟩, ⟨63739811059, 224689816192⟩, ⟨8617659178, 30378405953⟩, ⟨8617659178, 30378405953⟩, ⟨63739811059, 224689816192⟩, ⟨5757068469, 20293706725⟩, ⟨55507581061, 195643950607⟩, ⟨33986577008, 119750443575⟩, ⟨26866134907, 94588190998⟩, ⟨58409563957, 205524958214⟩],
      [⟨26699747779, 93948048394⟩, ⟨45551369738, 160373707311⟩, ⟨48093217453, 169454667771⟩, ⟨48494275339, 170924609109⟩, ⟨26082436081, 91940769949⟩, ⟨52608042819, 185449113454⟩, ⟨24642775057, 86869091462⟩, ⟨24642775057, 86869091462⟩, ⟨52608042819, 185449113454⟩, ⟨26082436081, 91940769949⟩, ⟨48494275339, 170924609109⟩, ⟨48093217453, 169454667771⟩, ⟨45551369738, 160373707311⟩, ⟨26699747779, 93948048394⟩],
      [⟨58711798421, 206588426372⟩, ⟨45056213212, 158630398821⟩, ⟨228268677, 804296216⟩, ⟨21856666921, 77036768207⟩, ⟨67838485993, 239131138409⟩, ⟨21960597255, 77413510792⟩, ⟨62330181592, 219722260633⟩, ⟨62330181592, 219722260633⟩, ⟨21960597255, 77413510792⟩, ⟨67838485993, 239131138409⟩, ⟨21856666921, 77036768207⟩, ⟨228268677, 804296216⟩, ⟨45056213212, 158630398821⟩, ⟨58711798421, 206588426372⟩]
    ],
  [⟨0, 1⟩, ⟨33141003967, 120347323506⟩, ⟨64484893048, 227379269515⟩, ⟨52024786953, 183017708336⟩, ⟨42351316928, 148951808445⟩, ⟨39574677712, 139181219185⟩, ⟨63087006899, 221870765591⟩, ⟨68456084235, 240752901734⟩, ⟨117158174, 412032921⟩, ⟨67806014644, 238466571207⟩, ⟨54189135457, 190577446055⟩, ⟨31734331592, 111606280339⟩, ⟨40904829451, 143857949105⟩, ⟨33235450709, 116885557027⟩],
  [
      [⟨43640782892, 18580176661⟩, ⟨145346142145, 61933922202⟩, ⟨101225614240, 43166066989⟩, ⟨139141868142, 59353342111⟩, ⟨99560124739, 42473265800⟩, ⟨119439719965, 50955475621⟩, ⟨132709920227, 56617195134⟩, ⟨132709920227, 56617195134⟩, ⟨119439719965, 50955475621⟩, ⟨99560124739, 42473265800⟩, ⟨139141868142, 59353342111⟩, ⟨101225614240, 43166066989⟩, ⟨145346142145, 61933922202⟩, ⟨43640782892, 18580176661⟩],
      [⟨118182041435, 49155078094⟩, ⟨102341256605, 42633406548⟩, ⟨125267111454, 52260304801⟩, ⟨83462017876, 34840203201⟩, ⟨49450028887, 20646046341⟩, ⟨21140373142, 8826811715⟩, ⟨45643475339, 19057888930⟩, ⟨45643475339, 19057888930⟩, ⟨21140373142, 8826811715⟩, ⟨49450028887, 20646046341⟩, ⟨83462017876, 34840203201⟩, ⟨125267111454, 52260304801⟩, ⟨102341256605, 42633406548⟩, ⟨118182041435, 49155078094⟩],
      [⟨108321447418, 44966166033⟩, ⟨51396230463, 21358928866⟩, ⟨133175449146, 55417761383⟩, ⟨33396734797, 13905199938⟩, ⟨4878067363, 2031419865⟩, ⟨93599433138, 38980421317⟩, ⟨45684902673, 19026158024⟩, ⟨45684902673, 19026158024⟩, ⟨93599433138, 38980421317⟩, ⟨4878067363, 2031419865⟩, ⟨33396734797, 13905199938⟩, ⟨133175449146, 55417761383⟩, ⟨51396230463, 21358928866⟩, ⟨108321447418, 44966166033⟩],
      [⟨150880789177, 62619204227⟩, ⟨150585437088, 62558052661⟩, ⟨51697872975, 21504330602⟩, ⟨45889397863, 19098839075⟩, ⟨49022992917, 20406637499⟩, ⟨104270628515, 43406493839⟩, ⟨104269419697, 43406493839⟩, ⟨104269419697, 43406493839⟩, ⟨104270628515, 43406493839⟩, ⟨49022992917, 20406637499⟩, ⟨45889397863, 19098839075⟩, ⟨51697872975, 21504330602⟩, ⟨150585437088, 62558052661⟩, ⟨150880789177, 62619204227⟩],
      [⟨136749967412, 56752465211⟩, ⟨95573567427, 39701998763⟩, ⟨69149338066, 28761391149⟩, ⟨35635497302, 14830092311⟩, ⟨155473014969, 64713130085⟩, ⟨48773498791, 20302158458⟩, ⟨100343081243, 41768678150⟩, ⟨100343081243, 41768678150⟩, ⟨48773498791, 20302158458⟩, ⟨155473014969, 64713130085⟩, ⟨35635497302, 14830092311⟩, ⟨69149338066, 28761391149⟩, ⟨95573567427, 39701998763⟩, ⟨136749967412, 56752465211⟩],
      [⟨126395122807, 52454720799⟩, ⟨124794524390, 51840017039⟩, ⟨145032970310, 60322928919⟩, ⟨132873862557, 55296018176⟩, ⟨30193309781, 12567276858⟩, ⟨16912754060, 7039886387⟩, ⟨4667287110, 1942767437⟩, ⟨4667287110, 1942767437⟩, ⟨16912754060, 7039886387⟩, ⟨30193309781, 12567276858⟩, ⟨132873862557, 55296018176⟩, ⟨145032970310, 60322928919⟩, ⟨124794524390, 51840017039⟩, ⟨126395122807, 52454720799⟩],
      [⟨6006962965, 2492921198⟩, ⟨68726051779, 28548942853⟩, ⟨159399682387, 66298228617⟩, ⟨159312169381, 66298228617⟩, ⟨2188021719, 910711277⟩, ⟨76500584764, 31843051643⟩, ⟨132081527323, 54979018853⟩, ⟨132081527323, 54979018853⟩, ⟨76500584764, 31843051643⟩, ⟨2188021719, 910711277⟩, ⟨159312169381, 66298228617⟩, ⟨159399682387, 66298228617⟩, ⟨68726051779, 28548942853⟩, ⟨6006962965, 2492921198⟩],
      [⟨6006962965, 2492921198⟩, ⟨68726051779, 28548942853⟩, ⟨159399682387, 66298228617⟩, ⟨159312169381, 66298228617⟩, ⟨2188021719, 910711277⟩, ⟨76500584764, 31843051643⟩, ⟨132081527323, 54979018853⟩, ⟨132081527323, 54979018853⟩, ⟨76500584764, 31843051643⟩, ⟨2188021719, 910711277⟩, ⟨159312169381, 66298228617⟩, ⟨159399682387, 66298228617⟩, ⟨68726051779, 28548942853⟩, ⟨6006962965, 2492921198⟩],
      [⟨126395122807, 52454720799⟩, ⟨124794524390, 51840017039⟩, ⟨145032970310, 60322928919⟩, ⟨132873862557, 55296018176⟩, ⟨30193309781, 12567276858⟩, ⟨16912754060, 7039886387⟩, ⟨4667287110, 1942767437⟩, ⟨4667287110, 1942767437⟩, ⟨16912754060, 7039886387⟩, ⟨30193309781, 12567276858⟩, ⟨132873862557, 55296018176⟩, ⟨145032970310, 60322928919⟩, ⟨124794524390, 51840017039⟩, ⟨126395122807, 52454720799⟩],
      [⟨136749967412, 56752465211⟩, ⟨95573567427, 39701998763⟩, ⟨69149338066, 28761391149⟩, ⟨35635497302, 14830092311⟩, ⟨155473014969, 64713130085⟩, ⟨48773498791, 20302158458⟩, ⟨100343081243, 41768678150⟩, ⟨100343081243, 41768678150⟩, ⟨48773498791, 20302158458⟩, ⟨155473014969, 64713130085⟩, ⟨35635497302, 14830092311⟩, ⟨69149338066, 28761391149⟩, ⟨95573567427, 39701998763⟩, ⟨136749967412, 56752465211⟩],
      [⟨150880789177, 62619204227⟩, ⟨150585437088, 62558052661⟩, ⟨51697872975, 21504330602⟩, ⟨45889397863, 19098839075⟩, ⟨49022992917, 20406637499⟩, ⟨104270628515, 43406493839⟩, ⟨104269419697, 43406493839⟩, ⟨104269419697, 43406493839⟩, ⟨104270628515, 43406493839⟩, ⟨49022992917, 20406637499⟩, ⟨45889397863, 19098839075⟩, ⟨51697872975, 21504330602⟩, ⟨150585437088, 62558052661⟩, ⟨150880789177, 62619204227⟩],
      [⟨108321447418, 44966166033⟩, ⟨51396230463, 21358928866⟩, ⟨133175449146, 55417761383⟩, ⟨33396734797, 13905199938⟩, ⟨4878067363, 2031419865⟩, ⟨93599433138, 38980421317⟩, ⟨45684902673, 19026158024⟩, ⟨45684902673, 19026158024⟩, ⟨93599433138, 38980421317⟩, ⟨4878067363, 2031419865⟩, ⟨33396734797, 13905199938⟩, ⟨133175449146, 55417761383⟩, ⟨51396230463, 21358928866⟩, ⟨108321447418, 44966166033⟩],
      [⟨118182041435, 49155078094⟩, ⟨102341256605, 42633406548⟩, ⟨125267111454, 52260304801⟩, ⟨83462017876, 34840203201⟩, ⟨49450028887, 20646046341⟩, ⟨21140373142, 8826811715⟩, ⟨45643475339, 19057888930⟩, ⟨45643475339, 19057888930⟩, ⟨21140373142, 8826811715⟩, ⟨49450028887, 20646046341⟩, ⟨83462017876, 34840203201⟩, ⟨125267111454, 52260304801⟩, ⟨102341256605, 42633406548⟩, ⟨118182041435, 49155078094⟩],
      [⟨43640782892, 18580176661⟩, ⟨145346142145, 61933922202⟩, ⟨101225614240, 43166066989⟩, ⟨139141868142, 59353342111⟩, ⟨99560124739, 42473265800⟩, ⟨119439719965, 50955475621⟩, ⟨132709920227, 56617195134⟩, ⟨132709920227, 56617195134⟩, ⟨119439719965, 50955475621⟩, ⟨99560124739, 42473265800⟩, ⟨139141868142, 59353342111⟩, ⟨101225614240, 43166066989⟩, ⟨145346142145, 61933922202⟩, ⟨43640782892, 18580176661⟩]
    ],
  [⟨43659951744, 18580176661⟩, ⟨59143523118, 24577539047⟩, ⟨100633522729, 41739586181⟩, ⟨54910501573, 22770619719⟩, ⟨122319148346, 50722515783⟩, ⟨40946140367, 16979179421⟩, ⟨96188988219, 39886739168⟩, ⟨96188988219, 39886739168⟩, ⟨40946140367, 16979179421⟩, ⟨122319148346, 50722515783⟩, ⟨54910501573, 22770619719⟩, ⟨100633522729, 41739586181⟩, ⟨59143523118, 24577539047⟩, ⟨43659951744, 18580176661⟩],
  [
      [⟨94208828472, 40718402081⟩, ⟨107396079581, 46535316664⟩, ⟨46203974027, 20032352889⟩, ⟨107312846893, 46535316664⟩, ⟨79972796349, 34681467706⟩, ⟨15397438513, 6677450963⟩, ⟨13413084076, 5816914583⟩, ⟨13413084076, 5816914583⟩, ⟨15397438513, 6677450963⟩, ⟨79972796349, 34681467706⟩, ⟨107312846893, 46535316664⟩, ⟨46203974027, 20032352889⟩, ⟨107396079581, 46535316664⟩, ⟨94208828472, 40718402081⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨94208828472, 40718402081⟩, ⟨107396079581, 46535316664⟩, ⟨46203974027, 20032352889⟩, ⟨107312846893, 46535316664⟩, ⟨79972796349, 34681467706⟩, ⟨15397438513, 6677450963⟩, ⟨13413084076, 5816914583⟩, ⟨13413084076, 5816914583⟩, ⟨15397438513, 6677450963⟩, ⟨79972796349, 34681467706⟩, ⟨107312846893, 46535316664⟩, ⟨46203974027, 20032352889⟩, ⟨107396079581, 46535316664⟩, ⟨94208828472, 40718402081⟩]
    ]
⟩

def cw_beta_14_25_n16 : CertWitness := ⟨
  14, 25, 14, 0, 1, 1160, 7,
  ⟨4, 125⟩, ⟨382823004, 3990493963⟩, ⟨3979280249, 28340139438⟩,
  ⟨21, 500⟩, ⟨3252547923, 25487234576⟩, ⟨2735160788, 14633174867⟩,
  ⟨13354638848, 412789234651⟩, ⟨36707195282, 179546458299⟩,
  ⟨56005556705, 1626699401909⟩, ⟨6671401309, 29580701579⟩,
  ⟨2519533322, 94010067179⟩, ⟨48258616691, 309512148715⟩,
  ⟨41149603143, 1275832658549⟩, ⟨5144010569, 21164164300⟩,
  ⟨36363687241, 1058622514010⟩, ⟨47569666049, 167212499626⟩,
  ⟨2852293125, 20312469296⟩, ⟨1231106846, 1240309701⟩, true, sq_beta_14_25_n16
⟩

theorem cert_beta_14_25_n16_ok : verifyFullCert cw_beta_14_25_n16 = true := by decide +kernel
#print axioms cert_beta_14_25_n16_ok

def sq_ball_27_50_n10_r_1_50 : SquareWitness := ⟨
  8,
  [
      [⟨87419657644, 36667605319⟩, ⟨53532827017, 23889190407⟩, ⟨131596948599, 59865478072⟩, ⟨104574919579, 47778380814⟩, ⟨104574919579, 47778380814⟩, ⟨131596948599, 59865478072⟩, ⟨53532827017, 23889190407⟩, ⟨87419657644, 36667605319⟩],
      [⟨136805783325, 60010553833⟩, ⟨109412446575, 50535203227⟩, ⟨3836230874, 1800316615⟩, ⟨127422657456, 60010553833⟩, ⟨127422657456, 60010553833⟩, ⟨3836230874, 1800316615⟩, ⟨109412446575, 50535203227⟩, ⟨136805783325, 60010553833⟩],
      [⟨97738695027, 42990347080⟩, ⟨132683561097, 61414781543⟩, ⟨130622812684, 61414781543⟩, ⟨112644568105, 53145410957⟩, ⟨112644568105, 53145410957⟩, ⟨130622812684, 61414781543⟩, ⟨132683561097, 61414781543⟩, ⟨97738695027, 42990347080⟩],
      [⟨87575200888, 38526174409⟩, ⟨83223122213, 38526174409⟩, ⟨81932124719, 38526174409⟩, ⟨81649858831, 38526174409⟩, ⟨81649858831, 38526174409⟩, ⟨81932124719, 38526174409⟩, ⟨83223122213, 38526174409⟩, ⟨87575200888, 38526174409⟩],
      [⟨19496891260, 8577175707⟩, ⟨18528022010, 8577175707⟩, ⟨36481258541, 17154351414⟩, ⟨67118019139, 31669571841⟩, ⟨67118019139, 31669571841⟩, ⟨36481258541, 17154351414⟩, ⟨18528022010, 8577175707⟩, ⟨19496891260, 8577175707⟩],
      [⟨30869222823, 13580159893⟩, ⟨93506031694, 43286759659⟩, ⟨122740858481, 57715679545⟩, ⟨91738548223, 43286759659⟩, ⟨91738548223, 43286759659⟩, ⟨122740858481, 57715679545⟩, ⟨93506031694, 43286759659⟩, ⟨30869222823, 13580159893⟩],
      [⟨122222171429, 53768658096⟩, ⟨81987201003, 37954346891⟩, ⟨113001677743, 53136085648⟩, ⟨80437451048, 37954346891⟩, ⟨80437451048, 37954346891⟩, ⟨113001677743, 53136085648⟩, ⟨81987201003, 37954346891⟩, ⟨122222171429, 53768658096⟩]
    ],
  [⟨142770405513, 59457540569⟩, ⟨66759193307, 29096026101⟩, ⟨24589869913, 10747586770⟩, ⟨88130591269, 38526174409⟩, ⟨48296677027, 21113047894⟩, ⟨99019590491, 43286759659⟩, ⟨115762072179, 50605795855⟩],
  [
      [⟨6352028801, 1419734160⟩, ⟨182115271777, 49217450880⟩, ⟨203887806790, 56933517639⟩, ⟨175334372287, 49217450880⟩, ⟨175334372287, 49217450880⟩, ⟨203887806790, 56933517639⟩, ⟨182115271777, 49217450880⟩, ⟨6352028801, 1419734160⟩],
      [⟨184345193892, 41639493887⟩, ⟨152808785796, 41639493887⟩, ⟨228341954541, 64223368400⟩, ⟨147315621803, 41639493887⟩, ⟨147315621803, 41639493887⟩, ⟨228341954541, 64223368400⟩, ⟨152808785796, 41639493887⟩, ⟨184345193892, 41639493887⟩],
      [⟨230889923018, 52186049109⟩, ⟨191416481036, 52186049109⟩, ⟨7361700817, 2071434438⟩, ⟨184553693599, 52186049109⟩, ⟨184553693599, 52186049109⟩, ⟨7361700817, 2071434438⟩, ⟨191416481036, 52186049109⟩, ⟨230889923018, 52186049109⟩],
      [⟨163712746440, 37003979419⟩, ⟨135725121992, 37003979419⟩, ⟨202829946320, 57073705289⟩, ⟨130859897247, 37003979419⟩, ⟨130859897247, 37003979419⟩, ⟨202829946320, 57073705289⟩, ⟨135725121992, 37003979419⟩, ⟨163712746440, 37003979419⟩],
      [⟨35833645706, 8099494569⟩, ⟨29707694149, 8099494569⟩, ⟨147985669286, 41641302123⟩, ⟨95475999713, 26998315230⟩, ⟨95475999713, 26998315230⟩, ⟨147985669286, 41641302123⟩, ⟨29707694149, 8099494569⟩, ⟨35833645706, 8099494569⟩],
      [⟨301322456470, 68108055523⟩, ⟨249809793304, 68108055523⟩, ⟨74484550637, 20959015593⟩, ⟨240855183539, 68108055523⟩, ⟨240855183539, 68108055523⟩, ⟨74484550637, 20959015593⟩, ⟨249809793304, 68108055523⟩, ⟨301322456470, 68108055523⟩],
      [⟨21899149290, 4949874979⟩, ⟨108932245495, 29699249874⟩, ⟨2260975938, 636210191⟩, ⟨7501963703, 2121374991⟩, ⟨7501963703, 2121374991⟩, ⟨2260975938, 636210191⟩, ⟨108932245495, 29699249874⟩, ⟨21899149290, 4949874979⟩]
    ],
  [
      [⟨4023255727, 3691308816⟩, ⟨42692721091, 49217450880⟩, ⟨46944329953, 56933517639⟩, ⟨40169537081, 49217450880⟩, ⟨40169537081, 49217450880⟩, ⟨46944329953, 56933517639⟩, ⟨42692721091, 49217450880⟩, ⟨4023255727, 3691308816⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨48986338426, 203231455161⟩, ⟨15035486494, 63751351907⟩, ⟨727195611, 3131105968⟩, ⟨44238951994, 191254055721⟩, ⟨44238951994, 191254055721⟩, ⟨727195611, 3131105968⟩, ⟨15035486494, 63751351907⟩, ⟨48986338426, 203231455161⟩],
      [⟨57855153839, 254040640727⟩, ⟨3721121527, 16456073893⟩, ⟨57414355613, 256785660255⟩, ⟨42467463253, 190530480545⟩, ⟨42467463253, 190530480545⟩, ⟨57414355613, 256785660255⟩, ⟨3721121527, 16456073893⟩, ⟨57855153839, 254040640727⟩],
      [⟨8873851237, 39100174753⟩, ⟨19434298760, 86171184029⟩, ⟨17311025440, 77600670963⟩, ⟨68410225788, 307594716619⟩, ⟨68410225788, 307594716619⟩, ⟨17311025440, 77600670963⟩, ⟨19434298760, 86171184029⟩, ⟨8873851237, 39100174753⟩],
      [⟨5059468504, 22297752103⟩, ⟨24511707659, 108701541502⟩, ⟨37395735534, 167657636869⟩, ⟨5860016047, 26351888849⟩, ⟨5860016047, 26351888849⟩, ⟨37395735534, 167657636869⟩, ⟨24511707659, 108701541502⟩, ⟨5059468504, 22297752103⟩],
      [⟨68375345444, 301342968901⟩, ⟨67950833476, 301342968901⟩, ⟨43194926537, 193658899079⟩, ⟨61856138951, 278162740522⟩, ⟨61856138951, 278162740522⟩, ⟨43194926537, 193658899079⟩, ⟨67950833476, 301342968901⟩, ⟨68375345444, 301342968901⟩],
      [⟨64007799005, 282094579946⟩, ⟨18432563033, 81743315780⟩, ⟨65832619337, 295152222815⟩, ⟨9088786863, 40871657890⟩, ⟨9088786863, 40871657890⟩, ⟨65832619337, 295152222815⟩, ⟨18432563033, 81743315780⟩, ⟨64007799005, 282094579946⟩],
      [⟨49115850631, 216462932268⟩, ⟨38761613527, 171897034447⟩, ⟨65414507721, 293277680428⟩, ⟨43686171363, 196453753654⟩, ⟨43686171363, 196453753654⟩, ⟨65414507721, 293277680428⟩, ⟨38761613527, 171897034447⟩, ⟨49115850631, 216462932268⟩]
    ],
  [⟨0, 1⟩, ⟨40098571829, 164772724930⟩, ⟨18864892369, 82114146498⟩, ⟨62652949139, 273701223271⟩, ⟨66339795806, 289870777339⟩, ⟨47744592812, 208622055391⟩, ⟨37415010919, 163486631560⟩, ⟨49733260453, 217311806512⟩],
  [
      [⟨42397904145, 19398598034⟩, ⟨127193712433, 58195794103⟩, ⟨127193712433, 58195794103⟩, ⟨111294498378, 50921319839⟩, ⟨111294498378, 50921319839⟩, ⟨127193712433, 58195794103⟩, ⟨127193712433, 58195794103⟩, ⟨42397904145, 19398598034⟩],
      [⟨93724406271, 41943185224⟩, ⟨85934175145, 38502533311⟩, ⟨85867376303, 38502533311⟩, ⟨85845058369, 38502533311⟩, ⟨85845058369, 38502533311⟩, ⟨85867376303, 38502533311⟩, ⟨85934175145, 38502533311⟩, ⟨93724406271, 41943185224⟩],
      [⟨96318162581, 43034028646⟩, ⟨126489845848, 56559009079⟩, ⟨11521363337, 5155118015⟩, ⟨46074280443, 20620472060⟩, ⟨46074280443, 20620472060⟩, ⟨11521363337, 5155118015⟩, ⟨126489845848, 56559009079⟩, ⟨96318162581, 43034028646⟩],
      [⟨143995039740, 64324545277⟩, ⟨107921359531, 48243408957⟩, ⟨47186290231, 21106491419⟩, ⟨47175434445, 21106491419⟩, ⟨47175434445, 21106491419⟩, ⟨47186290231, 21106491419⟩, ⟨107921359531, 48243408957⟩, ⟨143995039740, 64324545277⟩],
      [⟨21499925021, 9604050948⟩, ⟨147328287983, 65856349357⟩, ⟨16104190549, 7203038211⟩, ⟨39632102151, 17730555596⟩, ⟨39632102151, 17730555596⟩, ⟨16104190549, 7203038211⟩, ⟨147328287983, 65856349357⟩, ⟨21499925021, 9604050948⟩],
      [⟨101582841319, 45376982574⟩, ⟨2636737447, 1178622924⟩, ⟨19324304363, 8643234776⟩, ⟨33809896895, 15125660858⟩, ⟨33809896895, 15125660858⟩, ⟨19324304363, 8643234776⟩, ⟨2636737447, 1178622924⟩, ⟨101582841319, 45376982574⟩],
      [⟨40536182461, 18107464399⟩, ⟨88383028068, 39507195053⟩, ⟨132838927636, 59415117559⟩, ⟨88309331779, 39507195053⟩, ⟨88309331779, 39507195053⟩, ⟨132838927636, 59415117559⟩, ⟨88383028068, 39507195053⟩, ⟨40536182461, 18107464399⟩]
    ],
  [⟨42397904145, 19398598034⟩, ⟨86073156075, 38502533311⟩, ⟨92341381957, 41240944120⟩, ⟨36012227711, 16081136319⟩, ⟨7563203353, 3377248685⟩, ⟨135493637595, 60502643432⟩, ⟨121653282049, 54322393198⟩],
  [
      [⟨11357584241, 5196511979⟩, ⟨34072752604, 15589535937⟩, ⟨15765803598, 7213434287⟩, ⟨102218257756, 46768607811⟩, ⟨102218257756, 46768607811⟩, ⟨15765803598, 7213434287⟩, ⟨34072752604, 15589535937⟩, ⟨11357584241, 5196511979⟩],
      [⟨99680137136, 45143311085⟩, ⟨19894560870, 9028662217⟩, ⟨76672234661, 34813769669⟩, ⟨99407488637, 45143311085⟩, ⟨99407488637, 45143311085⟩, ⟨76672234661, 34813769669⟩, ⟨19894560870, 9028662217⟩, ⟨99680137136, 45143311085⟩],
      [⟨144368965153, 65331891239⟩, ⟨144068740098, 65331891239⟩, ⟨111049719341, 50382866452⟩, ⟨143980071500, 65331891239⟩, ⟨143980071500, 65331891239⟩, ⟨111049719341, 50382866452⟩, ⟨144068740098, 65331891239⟩, ⟨144368965153, 65331891239⟩],
      [⟨18117331543, 8198044091⟩, ⟨3571355727, 1619366734⟩, ⟨148655572642, 67436747397⟩, ⟨78300017447, 35524857727⟩, ⟨78300017447, 35524857727⟩, ⟨148655572642, 67436747397⟩, ⟨3571355727, 1619366734⟩, ⟨18117331543, 8198044091⟩],
      [⟨76102895843, 34435922187⟩, ⟨67507847209, 30609708611⟩, ⟨39027555121, 17704273118⟩, ⟨75901526950, 34435922187⟩, ⟨75901526950, 34435922187⟩, ⟨39027555121, 17704273118⟩, ⟨67507847209, 30609708611⟩, ⟨76102895843, 34435922187⟩],
      [⟨32106829094, 14528035853⟩, ⟨96122387711, 43584107559⟩, ⟨74093595070, 33611337877⟩, ⟨96065779399, 43584107559⟩, ⟨96065779399, 43584107559⟩, ⟨74093595070, 33611337877⟩, ⟨96122387711, 43584107559⟩, ⟨32106829094, 14528035853⟩],
      [⟨138081458869, 62480520484⟩, ⟨68898742171, 31240260242⟩, ⟨53108919445, 24091968407⟩, ⟨68858179413, 31240260242⟩, ⟨68858179413, 31240260242⟩, ⟨53108919445, 24091968407⟩, ⟨68898742171, 31240260242⟩, ⟨138081458869, 62480520484⟩]
    ],
  [
      [⟨11357584241, 5196511979⟩, ⟨34072752604, 15589535937⟩, ⟨15765803598, 7213434287⟩, ⟨102218257756, 46768607811⟩, ⟨102218257756, 46768607811⟩, ⟨15765803598, 7213434287⟩, ⟨34072752604, 15589535937⟩, ⟨11357584241, 5196511979⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨6301658096, 24595952225⟩, ⟨51559020812, 201239609117⟩, ⟨43737603979, 170711898501⟩, ⟨9304792038, 36317460707⟩, ⟨9304792038, 36317460707⟩, ⟨43737603979, 170711898501⟩, ⟨51559020812, 201239609117⟩, ⟨6301658096, 24595952225⟩],
      [⟨60620727655, 230996918507⟩, ⟨35936799333, 137081504669⟩, ⟨38940744653, 148661681309⟩, ⟨40384595543, 154216692753⟩, ⟨40384595543, 154216692753⟩, ⟨38940744653, 148661681309⟩, ⟨35936799333, 137081504669⟩, ⟨60620727655, 230996918507⟩],
      [⟨56356749225, 214372276939⟩, ⟨65800268761, 250441263224⟩, ⟨48403990485, 184357216162⟩, ⟨7190056183, 27392013165⟩, ⟨7190056183, 27392013165⟩, ⟨48403990485, 184357216162⟩, ⟨65800268761, 250441263224⟩, ⟨56356749225, 214372276939⟩],
      [⟨2643116909, 10052136306⟩, ⟨1043690665, 3971214343⟩, ⟨57008898173, 217057122959⟩, ⟨60048411597, 228686100958⟩, ⟨60048411597, 228686100958⟩, ⟨57008898173, 217057122959⟩, ⟨1043690665, 3971214343⟩, ⟨2643116909, 10052136306⟩],
      [⟨47152602599, 179322598470⟩, ⟨42734852656, 162597114079⟩, ⟨54485155605, 207435902113⟩, ⟨48900635787, 186219621485⟩, ⟨48900635787, 186219621485⟩, ⟨54485155605, 207435902113⟩, ⟨42734852656, 162597114079⟩, ⟨47152602599, 179322598470⟩],
      [⟨51267603396, 194970960773⟩, ⟨43923442526, 167117966377⟩, ⟨67703302457, 257757184800⟩, ⟨38399488819, 146228220580⟩, ⟨38399488819, 146228220580⟩, ⟨67703302457, 257757184800⟩, ⟨43923442526, 167117966377⟩, ⟨51267603396, 194970960773⟩],
      [⟨15122235301, 57509872589⟩, ⟨49468209489, 188214128477⟩, ⟨28668213344, 109144192355⟩, ⟨32950060219, 125476085651⟩, ⟨32950060219, 125476085651⟩, ⟨28668213344, 109144192355⟩, ⟨49468209489, 188214128477⟩, ⟨15122235301, 57509872589⟩]
    ],
  [⟨0, 1⟩, ⟨6301658096, 24595952225⟩, ⟨40491365948, 154216692753⟩, ⟨21613277336, 82176039495⟩, ⟨18803616698, 71481858175⟩, ⟨29858760188, 113505293097⟩, ⟨51289388711, 194970960773⟩, ⟨68078961031, 258794426656⟩],
  [
      [⟨85263890317, 38087269742⟩, ⟨42603242966, 19043634871⟩, ⟨42577328621, 19043634871⟩, ⟨113513929606, 50783026323⟩, ⟨113513929606, 50783026323⟩, ⟨42577328621, 19043634871⟩, ⟨42603242966, 19043634871⟩, ⟨85263890317, 38087269742⟩],
      [⟨143449360727, 62829994816⟩, ⟨71631907837, 31414997408⟩, ⟨2235808016, 981718669⟩, ⟨143029278313, 62829994816⟩, ⟨143029278313, 62829994816⟩, ⟨2235808016, 981718669⟩, ⟨71631907837, 31414997408⟩, ⟨143449360727, 62829994816⟩],
      [⟨11426121691, 4997290814⟩, ⟨83211401669, 36425136642⟩, ⟨56021501903, 24549590694⟩, ⟨98733452145, 43284804644⟩, ⟨98733452145, 43284804644⟩, ⟨56021501903, 24549590694⟩, ⟨83211401669, 36425136642⟩, ⟨11426121691, 4997290814⟩],
      [⟨102184032948, 44684087059⟩, ⟨76577473493, 33513065295⟩, ⟨118996177735, 52131434903⟩, ⟨94112492685, 41246849594⟩, ⟨94112492685, 41246849594⟩, ⟨118996177735, 52131434903⟩, ⟨76577473493, 33513065295⟩, ⟨102184032948, 44684087059⟩],
      [⟨102184032948, 44684087059⟩, ⟨76577473493, 33513065295⟩, ⟨118996177735, 52131434903⟩, ⟨94112492685, 41246849594⟩, ⟨94112492685, 41246849594⟩, ⟨118996177735, 52131434903⟩, ⟨76577473493, 33513065295⟩, ⟨102184032948, 44684087059⟩],
      [⟨11426121691, 4997290814⟩, ⟨83211401669, 36425136642⟩, ⟨56021501903, 24549590694⟩, ⟨98733452145, 43284804644⟩, ⟨98733452145, 43284804644⟩, ⟨56021501903, 24549590694⟩, ⟨83211401669, 36425136642⟩, ⟨11426121691, 4997290814⟩],
      [⟨143449360727, 62829994816⟩, ⟨71631907837, 31414997408⟩, ⟨2235808016, 981718669⟩, ⟨143029278313, 62829994816⟩, ⟨143029278313, 62829994816⟩, ⟨2235808016, 981718669⟩, ⟨71631907837, 31414997408⟩, ⟨143449360727, 62829994816⟩],
      [⟨85263890317, 38087269742⟩, ⟨42603242966, 19043634871⟩, ⟨42577328621, 19043634871⟩, ⟨113513929606, 50783026323⟩, ⟨113513929606, 50783026323⟩, ⟨42577328621, 19043634871⟩, ⟨42603242966, 19043634871⟩, ⟨85263890317, 38087269742⟩]
    ],
  [⟨19191431811, 8569635692⟩, ⟨23491144660, 10281271879⟩, ⟨18925624726, 8271377899⟩, ⟨76690850522, 33513065295⟩, ⟨76690850522, 33513065295⟩, ⟨18925624726, 8271377899⟩, ⟨23491144660, 10281271879⟩, ⟨19191431811, 8569635692⟩],
  [
      [⟨3506109494, 1586480367⟩, ⟨79308376779, 35960221652⟩, ⟨11462425213, 5199735757⟩, ⟨39630844179, 17980110826⟩, ⟨39630844179, 17980110826⟩, ⟨11462425213, 5199735757⟩, ⟨79308376779, 35960221652⟩, ⟨3506109494, 1586480367⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨3506109494, 1586480367⟩, ⟨79308376779, 35960221652⟩, ⟨11462425213, 5199735757⟩, ⟨39630844179, 17980110826⟩, ⟨39630844179, 17980110826⟩, ⟨11462425213, 5199735757⟩, ⟨79308376779, 35960221652⟩, ⟨3506109494, 1586480367⟩]
    ]
⟩

def cw_ball_27_50_n10_r_1_50 : CertWitness := ⟨
  27, 50, 8, 1, 50, 20, 4,
  ⟨1, 40⟩, ⟨4235928846, 57772888567⟩, ⟨2369838187, 22131169616⟩,
  ⟨4, 125⟩, ⟨603065231, 6340888582⟩, ⟨2588429059, 18627035674⟩,
  ⟨9991276631, 396648821617⟩, ⟨54397140545, 380568668908⟩,
  ⟨46451167043, 1773325508163⟩, ⟨4243542035, 28159958982⟩,
  ⟨26000364685, 1182651766883⟩, ⟨36247788395, 303075579609⟩,
  ⟨37806232329, 1504215842168⟩, ⟨21693659183, 133842206462⟩,
  ⟨37461050365, 1431641449181⟩, ⟨44170520476, 248739464823⟩,
  ⟨3495149321, 25772431740⟩, ⟨309351743, 458916061⟩, false, sq_ball_27_50_n10_r_1_50
⟩

theorem cert_ball_27_50_n10_r_1_50_ok : verifyFullCert cw_ball_27_50_n10_r_1_50 = true := by decide +kernel
#print axioms cert_ball_27_50_n10_r_1_50_ok

def sq_ball_27_50_n16_r_1_40 : SquareWitness := ⟨
  14,
  [
      [⟨50749088879, 21268856854⟩, ⟨3407125687, 1519204061⟩, ⟨93577838437, 42537713708⟩, ⟨23289099384, 10634428427⟩, ⟨46533736535, 21268856854⟩, ⟨93049507039, 42537713708⟩, ⟨106338376101, 48614529953⟩, ⟨106338376101, 48614529953⟩, ⟨93049507039, 42537713708⟩, ⟨46533736535, 21268856854⟩, ⟨23289099384, 10634428427⟩, ⟨93577838437, 42537713708⟩, ⟨3407125687, 1519204061⟩, ⟨50749088879, 21268856854⟩],
      [⟨19595153073, 8588924599⟩, ⟨124066040477, 57259497327⟩, ⟨91575529513, 42944622995⟩, ⟨68428303495, 32208467247⟩, ⟨136751692267, 64416934494⟩, ⟨18230805726, 8588924599⟩, ⟨6214873495, 2928042477⟩, ⟨6214873495, 2928042477⟩, ⟨18230805726, 8588924599⟩, ⟨136751692267, 64416934494⟩, ⟨68428303495, 32208467247⟩, ⟨91575529513, 42944622995⟩, ⟨124066040477, 57259497327⟩, ⟨19595153073, 8588924599⟩],
      [⟨78507793779, 34505523152⟩, ⟨48084591881, 22239887969⟩, ⟨76639145729, 36007437665⟩, ⟨101568907423, 47892705175⟩, ⟨108259665447, 51085552186⟩, ⟨108243953633, 51085552186⟩, ⟨54120534288, 25542776093⟩, ⟨54120534288, 25542776093⟩, ⟨108243953633, 51085552186⟩, ⟨108259665447, 51085552186⟩, ⟨101568907423, 47892705175⟩, ⟨76639145729, 36007437665⟩, ⟨48084591881, 22239887969⟩, ⟨78507793779, 34505523152⟩],
      [⟨120724535787, 53069153137⟩, ⟨131699919537, 60921221714⟩, ⟨84705936241, 39801864852⟩, ⟨126602191652, 59702797279⟩, ⟨134583405166, 63513614127⟩, ⟨112937605500, 53306068999⟩, ⟨112934612285, 53306068999⟩, ⟨112934612285, 53306068999⟩, ⟨112937605500, 53306068999⟩, ⟨134583405166, 63513614127⟩, ⟨126602191652, 59702797279⟩, ⟨84705936241, 39801864852⟩, ⟨131699919537, 60921221714⟩, ⟨120724535787, 53069153137⟩],
      [⟨133595535773, 58727672473⟩, ⟨4087627365, 1890853091⟩, ⟨132794264003, 62398152003⟩, ⟨47532798671, 22415552352⟩, ⟨33342184322, 15735186157⟩, ⟨131786781458, 62203157777⟩, ⟨131783290605, 62203157777⟩, ⟨131783290605, 62203157777⟩, ⟨131786781458, 62203157777⟩, ⟨33342184322, 15735186157⟩, ⟨47532798671, 22415552352⟩, ⟨132794264003, 62398152003⟩, ⟨4087627365, 1890853091⟩, ⟨133595535773, 58727672473⟩],
      [⟨91433980673, 40193768219⟩, ⟨47282097727, 21871744798⟩, ⟨116065020955, 54537337679⟩, ⟨82452664091, 38883101864⟩, ⟨25792152089, 12172101453⟩, ⟨134803137061, 63626893959⟩, ⟨46337350979, 21871744798⟩, ⟨46337350979, 21871744798⟩, ⟨134803137061, 63626893959⟩, ⟨25792152089, 12172101453⟩, ⟨82452664091, 38883101864⟩, ⟨116065020955, 54537337679⟩, ⟨47282097727, 21871744798⟩, ⟨91433980673, 40193768219⟩],
      [⟨52826565082, 23222206571⟩, ⟨106678208215, 49347188963⟩, ⟨105019471686, 49347188963⟩, ⟨128790203466, 60735001801⟩, ⟨104564539106, 49347188963⟩, ⟨104549434016, 49347188963⟩, ⟨101852891801, 48075698142⟩, ⟨101852891801, 48075698142⟩, ⟨104549434016, 49347188963⟩, ⟨104564539106, 49347188963⟩, ⟨128790203466, 60735001801⟩, ⟨105019471686, 49347188963⟩, ⟨106678208215, 49347188963⟩, ⟨52826565082, 23222206571⟩],
      [⟨73464639370, 32294566797⟩, ⟨89449235921, 41377413709⟩, ⟨44029196119, 20688706854⟩, ⟨102658043605, 48411574039⟩, ⟨102582011813, 48411574039⟩, ⟨87664267620, 41377413709⟩, ⟨87661945636, 41377413709⟩, ⟨87661945636, 41377413709⟩, ⟨87664267620, 41377413709⟩, ⟨102582011813, 48411574039⟩, ⟨102658043605, 48411574039⟩, ⟨44029196119, 20688706854⟩, ⟨89449235921, 41377413709⟩, ⟨73464639370, 32294566797⟩],
      [⟨96778465018, 42543169479⟩, ⟨113193050903, 52360823974⟩, ⟨47155898403, 22157900770⟩, ⟨125297130611, 59087735387⟩, ⟨93903248697, 44315801540⟩, ⟨125186244944, 59087735387⟩, ⟨125182929107, 59087735387⟩, ⟨125182929107, 59087735387⟩, ⟨125186244944, 59087735387⟩, ⟨93903248697, 44315801540⟩, ⟨125297130611, 59087735387⟩, ⟨47155898403, 22157900770⟩, ⟨113193050903, 52360823974⟩, ⟨96778465018, 42543169479⟩],
      [⟨84767735610, 37263332723⟩, ⟨9022211641, 4173493265⟩, ⟨130800231337, 61461209411⟩, ⟨107933868368, 50899552307⟩, ⟨130233619429, 61461209411⟩, ⟨130214806263, 61461209411⟩, ⟨135636830449, 64022093136⟩, ⟨135636830449, 64022093136⟩, ⟨130214806263, 61461209411⟩, ⟨130233619429, 61461209411⟩, ⟨107933868368, 50899552307⟩, ⟨130800231337, 61461209411⟩, ⟨9022211641, 4173493265⟩, ⟨84767735610, 37263332723⟩],
      [⟨32964572462, 14491006783⟩, ⟨125305993601, 57964027132⟩, ⟨92518210645, 43473020349⟩, ⟨107549992430, 50718523741⟩, ⟨28035740219, 13230919237⟩, ⟨107454812657, 50718523741⟩, ⟨80588974857, 38038892806⟩, ⟨80588974857, 38038892806⟩, ⟨107454812657, 50718523741⟩, ⟨28035740219, 13230919237⟩, ⟨107549992430, 50718523741⟩, ⟨92518210645, 43473020349⟩, ⟨125305993601, 57964027132⟩, ⟨32964572462, 14491006783⟩],
      [⟨41420219619, 18208053029⟩, ⟨104965247778, 48554808077⟩, ⟨77499859545, 36416106058⟩, ⟨16045990944, 7566983077⟩, ⟨102885518479, 48554808077⟩, ⟨38576495977, 18208053029⟩, ⟨38575474192, 18208053029⟩, ⟨38575474192, 18208053029⟩, ⟨38576495977, 18208053029⟩, ⟨102885518479, 48554808077⟩, ⟨16045990944, 7566983077⟩, ⟨77499859545, 36416106058⟩, ⟨104965247778, 48554808077⟩, ⟨41420219619, 18208053029⟩],
      [⟨132072767295, 58058309992⟩, ⟨55510031224, 25677821655⟩, ⟨145981354669, 68594608111⟩, ⟨114457738762, 53976085071⟩, ⟨121997832259, 57574490742⟩, ⟨60990104405, 28787245371⟩, ⟨60988488946, 28787245371⟩, ⟨60988488946, 28787245371⟩, ⟨60990104405, 28787245371⟩, ⟨121997832259, 57574490742⟩, ⟨114457738762, 53976085071⟩, ⟨145981354669, 68594608111⟩, ⟨55510031224, 25677821655⟩, ⟨132072767295, 58058309992⟩]
    ],
  [⟨25556728053, 10634428427⟩, ⟨98610094799, 42944622995⟩, ⟨101844684527, 44479775938⟩, ⟨136677024022, 59702797279⟩, ⟨142845986671, 62398152003⟩, ⟨23660789533, 10335540399⟩, ⟨112968781805, 49347188963⟩, ⟨94723855777, 41377413709⟩, ⟨80164092966, 35017396753⟩, ⟨80862633247, 35322534144⟩, ⟨33173751411, 14491006783⟩, ⟨83366108911, 36416106058⟩, ⟨123565550350, 53976085071⟩],
  [
      [⟨180866397724, 40406374043⟩, ⟨149600795462, 40406374043⟩, ⟨72598270312, 20260994411⟩, ⟨144001806528, 40406374043⟩, ⟨150991323794, 42406471115⟩, ⟨72129167393, 20260994411⟩, ⟨143842729217, 40406374043⟩, ⟨143842729217, 40406374043⟩, ⟨72129167393, 20260994411⟩, ⟨150991323794, 42406471115⟩, ⟨144001806528, 40406374043⟩, ⟨72598270312, 20260994411⟩, ⟨149600795462, 40406374043⟩, ⟨180866397724, 40406374043⟩],
      [⟨212781118278, 48041316895⟩, ⟨235203962488, 64055089193⟩, ⟨171389800623, 48178777540⟩, ⟨226709651416, 64055089193⟩, ⟨237732452908, 67225786871⟩, ⟨78077934737, 22081939706⟩, ⟨226482376635, 64055089193⟩, ⟨226482376635, 64055089193⟩, ⟨78077934737, 22081939706⟩, ⟨237732452908, 67225786871⟩, ⟨226709651416, 64055089193⟩, ⟨171389800623, 48178777540⟩, ⟨235203962488, 64055089193⟩, ⟨212781118278, 48041316895⟩],
      [⟨152359752069, 34421455531⟩, ⟨126328462688, 34421455531⟩, ⟨168777942397, 47464925283⟩, ⟨139175519304, 39338806321⟩, ⟨145943502426, 41286059279⟩, ⟨191727994674, 54245628895⟩, ⟨139037470402, 39338806321⟩, ⟨139037470402, 39338806321⟩, ⟨191727994674, 54245628895⟩, ⟨145943502426, 41286059279⟩, ⟨139175519304, 39338806321⟩, ⟨168777942397, 47464925283⟩, ⟨126328462688, 34421455531⟩, ⟨152359752069, 34421455531⟩],
      [⟨207472380711, 46874417243⟩, ⟨138687813002, 37790227855⟩, ⟨62246285128, 17505784069⟩, ⟨4491273806, 1269515467⟩, ⟨141290510416, 39970677095⟩, ⟨61871777334, 17505784069⟩, ⟨44868230491, 12695154670⟩, ⟨44868230491, 12695154670⟩, ⟨61871777334, 17505784069⟩, ⟨141290510416, 39970677095⟩, ⟨4491273806, 1269515467⟩, ⟨62246285128, 17505784069⟩, ⟨138687813002, 37790227855⟩, ⟨207472380711, 46874417243⟩],
      [⟨74013104266, 16721884029⟩, ⟨163648465397, 44591690744⟩, ⟨122984748155, 34587568877⟩, ⟨2319935835, 655760158⟩, ⟨124070456243, 35099219312⟩, ⟨162993107241, 46116758503⟩, ⟨203091902, 57463519⟩, ⟨203091902, 57463519⟩, ⟨162993107241, 46116758503⟩, ⟨124070456243, 35099219312⟩, ⟨2319935835, 655760158⟩, ⟨122984748155, 34587568877⟩, ⟨163648465397, 44591690744⟩, ⟨74013104266, 16721884029⟩],
      [⟨99603604598, 22503584609⟩, ⟨49498794981, 13487662066⟩, ⟨240738200893, 67703922383⟩, ⟨154400481028, 43643315605⟩, ⟨182147578905, 51529094783⟩, ⟨239289842243, 67703922383⟩, ⟨86764210705, 24549365028⟩, ⟨86764210705, 24549365028⟩, ⟨239289842243, 67703922383⟩, ⟨182147578905, 51529094783⟩, ⟨154400481028, 43643315605⟩, ⟨240738200893, 67703922383⟩, ⟨49498794981, 13487662066⟩, ⟨99603604598, 22503584609⟩],
      [⟨245111590688, 55378412131⟩, ⟨135489982729, 36918941420⟩, ⟨135764196137, 38181595658⟩, ⟨65305559501, 18459470710⟩, ⟨205444084562, 58119618255⟩, ⟨79968826719, 22626130760⟩, ⟨195722544877, 55378412131⟩, ⟨195722544877, 55378412131⟩, ⟨79968826719, 22626130760⟩, ⟨205444084562, 58119618255⟩, ⟨65305559501, 18459470710⟩, ⟨135764196137, 38181595658⟩, ⟨135489982729, 36918941420⟩, ⟨245111590688, 55378412131⟩],
      [⟨31451815958, 7105953751⟩, ⟨243398053319, 66322235009⟩, ⟨243890658093, 68590502945⟩, ⟨1933792780, 546611827⟩, ⟨184532794411, 52203866527⟩, ⟨48484666701, 13718100589⟩, ⟨175800769405, 49741676257⟩, ⟨175800769405, 49741676257⟩, ⟨48484666701, 13718100589⟩, ⟨184532794411, 52203866527⟩, ⟨1933792780, 546611827⟩, ⟨243890658093, 68590502945⟩, ⟨243398053319, 66322235009⟩, ⟨31451815958, 7105953751⟩],
      [⟨242349265564, 54754316095⟩, ⟨200944584366, 54754316095⟩, ⟨134234179371, 37751301946⟩, ⟨193708763527, 54754316095⟩, ⟨101564399467, 28732314875⟩, ⟨66713291702, 18875650973⟩, ⟨193516817728, 54754316095⟩, ⟨193516817728, 54754316095⟩, ⟨66713291702, 18875650973⟩, ⟨101564399467, 28732314875⟩, ⟨193708763527, 54754316095⟩, ⟨134234179371, 37751301946⟩, ⟨200944584366, 54754316095⟩, ⟨242349265564, 54754316095⟩],
      [⟨67090737186, 15157906183⟩, ⟨90939520306, 24779623975⟩, ⟨55741060501, 15676317430⟩, ⟨180985550070, 51157933367⟩, ⟨139613320118, 39496259471⟩, ⟨124662834823, 35271714218⟩, ⟨53572210871, 15157906183⟩, ⟨53572210871, 15157906183⟩, ⟨124662834823, 35271714218⟩, ⟨139613320118, 39496259471⟩, ⟨180985550070, 51157933367⟩, ⟨55741060501, 15676317430⟩, ⟨90939520306, 24779623975⟩, ⟨67090737186, 15157906183⟩],
      [⟨167824701009, 37916874665⟩, ⟨174622530799, 47581960364⟩, ⟨185911939659, 52284878578⟩, ⟨126250906307, 35686470273⟩, ⟨70332439151, 19896871327⟩, ⟨173923231696, 49209297485⟩, ⟨42041934808, 11895490091⟩, ⟨42041934808, 11895490091⟩, ⟨173923231696, 49209297485⟩, ⟨70332439151, 19896871327⟩, ⟨126250906307, 35686470273⟩, ⟨185911939659, 52284878578⟩, ⟨174622530799, 47581960364⟩, ⟨167824701009, 37916874665⟩],
      [⟨15847936452, 3580546943⟩, ⟨210245786947, 57288751088⟩, ⟨49741833781, 13989127026⟩, ⟨101337519383, 28644375544⟩, ⟨56453574269, 15970575125⟩, ⟨148327712765, 41967381078⟩, ⟨215128846313, 60869298031⟩, ⟨215128846313, 60869298031⟩, ⟨148327712765, 41967381078⟩, ⟨56453574269, 15970575125⟩, ⟨101337519383, 28644375544⟩, ⟨49741833781, 13989127026⟩, ⟨210245786947, 57288751088⟩, ⟨15847936452, 3580546943⟩],
      [⟨214132422303, 48379244351⟩, ⟨236731344457, 64505659134⟩, ⟨237210456713, 66711798874⟩, ⟨228206876873, 64505659134⟩, ⟨89739206871, 25386997432⟩, ⟨88418745887, 25016924578⟩, ⟨9864551550, 2791110251⟩, ⟨9864551550, 2791110251⟩, ⟨88418745887, 25016924578⟩, ⟨89739206871, 25386997432⟩, ⟨228206876873, 64505659134⟩, ⟨237210456713, 66711798874⟩, ⟨236731344457, 64505659134⟩, ⟨214132422303, 48379244351⟩]
    ],
  [
      [⟨44110118217, 40406374043⟩, ⟨35110044006, 40406374043⟩, ⟨13386553438, 16208795529⟩, ⟨66032631857, 80812748086⟩, ⟨34573918128, 42406471115⟩, ⟨66045033688, 81043977645⟩, ⟨32925387368, 40406374043⟩, ⟨32925387368, 40406374043⟩, ⟨66045033688, 81043977645⟩, ⟨34573918128, 42406471115⟩, ⟨66032631857, 80812748086⟩, ⟨13386553438, 16208795529⟩, ⟨35110044006, 40406374043⟩, ⟨44110118217, 40406374043⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨10520693272, 43587135235⟩, ⟨10293769719, 43587135235⟩, ⟨50825920485, 218559255638⟩, ⟨67287219609, 290580901567⟩, ⟨1763743346, 7624113089⟩, ⟨25275363474, 109279627819⟩, ⟨11288511045, 48808510811⟩, ⟨11288511045, 48808510811⟩, ⟨25275363474, 109279627819⟩, ⟨1763743346, 7624113089⟩, ⟨67287219609, 290580901567⟩, ⟨50825920485, 218559255638⟩, ⟨10293769719, 43587135235⟩, ⟨10520693272, 43587135235⟩],
      [⟨59852525143, 262466116566⟩, ⟨55024871031, 243024182006⟩, ⟨39284028135, 175478074001⟩, ⟨3588550425, 16082482633⟩, ⟨40406737979, 181222414173⟩, ⟨50428021828, 226202204769⟩, ⟨66489487425, 298256950649⟩, ⟨66489487425, 298256950649⟩, ⟨50428021828, 226202204769⟩, ⟨40406737979, 181222414173⟩, ⟨3588550425, 16082482633⟩, ⟨39284028135, 175478074001⟩, ⟨55024871031, 243024182006⟩, ⟨59852525143, 262466116566⟩],
      [⟨274838569, 1209426853⟩, ⟨51545049759, 228256239704⟩, ⟨45528511939, 203838325429⟩, ⟨53364991303, 239684579327⟩, ⟨31092407161, 139749364780⟩, ⟨65353956556, 293786030929⟩, ⟨13329345911, 59921144831⟩, ⟨13329345911, 59921144831⟩, ⟨65353956556, 293786030929⟩, ⟨31092407161, 139749364780⟩, ⟨53364991303, 239684579327⟩, ⟨45528511939, 203838325429⟩, ⟨51545049759, 228256239704⟩, ⟨274838569, 1209426853⟩],
      [⟨47303347259, 208201569110⟩, ⟨46136579023, 204338622372⟩, ⟨14442907866, 64671939607⟩, ⟨40248047123, 180793784426⟩, ⟨29936241399, 134569499458⟩, ⟨55011530485, 247324155204⟩, ⟨17951913269, 80711510904⟩, ⟨17951913269, 80711510904⟩, ⟨55011530485, 247324155204⟩, ⟨29936241399, 134569499458⟩, ⟨40248047123, 180793784426⟩, ⟨14442907866, 64671939607⟩, ⟨46136579023, 204338622372⟩, ⟨47303347259, 208201569110⟩],
      [⟨62612691781, 275587737804⟩, ⟨46875032743, 207611225092⟩, ⟨65931603655, 295228556803⟩, ⟨2601849433, 11687564925⟩, ⟨36633440959, 164675948872⟩, ⟨29842553127, 134168896976⟩, ⟨19038269029, 85596351781⟩, ⟨19038269029, 85596351781⟩, ⟨29842553127, 134168896976⟩, ⟨36633440959, 164675948872⟩, ⟨2601849433, 11687564925⟩, ⟨65931603655, 295228556803⟩, ⟨46875032743, 207611225092⟩, ⟨62612691781, 275587737804⟩],
      [⟨41941290043, 184603368731⟩, ⟨39411384892, 174554557913⟩, ⟨6806060575, 30476194743⟩, ⟨15018831592, 67464950939⟩, ⟨17402627056, 78228941211⟩, ⟨23807735554, 107037052023⟩, ⟨35608735796, 160097490995⟩, ⟨35608735796, 160097490995⟩, ⟨23807735554, 107037052023⟩, ⟨17402627056, 78228941211⟩, ⟨15018831592, 67464950939⟩, ⟨6806060575, 30476194743⟩, ⟨39411384892, 174554557913⟩, ⟨41941290043, 184603368731⟩],
      [⟨36315342697, 159840932161⟩, ⟨41313249071, 182977994718⟩, ⟨62731025483, 280897147700⟩, ⟨50134122975, 225203685809⟩, ⟨12682418947, 57010486202⟩, ⟨19746322067, 88777370136⟩, ⟨29427115933, 132304824412⟩, ⟨29427115933, 132304824412⟩, ⟨19746322067, 88777370136⟩, ⟨12682418947, 57010486202⟩, ⟨50134122975, 225203685809⟩, ⟨62731025483, 280897147700⟩, ⟨41313249071, 182977994718⟩, ⟨36315342697, 159840932161⟩],
      [⟨41455632585, 182465770148⟩, ⟨46186369168, 204561234503⟩, ⟨10079104466, 45132240047⟩, ⟨47332925461, 212620639530⟩, ⟨35291201706, 158642336221⟩, ⟨66923642441, 300881600321⟩, ⟨34123739527, 153420925878⟩, ⟨34123739527, 153420925878⟩, ⟨66923642441, 300881600321⟩, ⟨35291201706, 158642336221⟩, ⟨47332925461, 212620639530⟩, ⟨10079104466, 45132240047⟩, ⟨46186369168, 204561234503⟩, ⟨41455632585, 182465770148⟩],
      [⟨42080404645, 185215686368⟩, ⟨17156299831, 75985922612⟩, ⟨19804501055, 88680646058⟩, ⟨42950127707, 192933006631⟩, ⟨34593727205, 155507022641⟩, ⟨36984015317, 166276211359⟩, ⟨42911979747, 192933006631⟩, ⟨42911979747, 192933006631⟩, ⟨36984015317, 166276211359⟩, ⟨34593727205, 155507022641⟩, ⟨42950127707, 192933006631⟩, ⟨19804501055, 88680646058⟩, ⟨17156299831, 75985922612⟩, ⟨42080404645, 185215686368⟩],
      [⟨5624713032, 24757012049⟩, ⟨6541562068, 28972834117⟩, ⟨51325244549, 229824312827⟩, ⟨38409017689, 172534231214⟩, ⟨40253649459, 180949717877⟩, ⟨35942844988, 161595219959⟩, ⟨21452636806, 96451427867⟩, ⟨21452636806, 96451427867⟩, ⟨35942844988, 161595219959⟩, ⟨40253649459, 180949717877⟩, ⟨38409017689, 172534231214⟩, ⟨51325244549, 229824312827⟩, ⟨6541562068, 28972834117⟩, ⟨5624713032, 24757012049⟩],
      [⟨13234317092, 58250464661⟩, ⟨23209309180, 102794937637⟩, ⟨50451089932, 225910021011⟩, ⟨58360406479, 262156349499⟩, ⟨1992049404, 8954735347⟩, ⟨21441572054, 96399034453⟩, ⟨60016830155, 269836711302⟩, ⟨60016830155, 269836711302⟩, ⟨21441572054, 96399034453⟩, ⟨1992049404, 8954735347⟩, ⟨58360406479, 262156349499⟩, ⟨50451089932, 225910021011⟩, ⟨23209309180, 102794937637⟩, ⟨13234317092, 58250464661⟩],
      [⟨3941151397, 17346864110⟩, ⟨22030988801, 97576110618⟩, ⟨33921887419, 151895515244⟩, ⟨57549409602, 258513332029⟩, ⟨24785746441, 111417818908⟩, ⟨25339039856, 113921636433⟩, ⟨18375309505, 82615710846⟩, ⟨18375309505, 82615710846⟩, ⟨25339039856, 113921636433⟩, ⟨24785746441, 111417818908⟩, ⟨57549409602, 258513332029⟩, ⟨33921887419, 151895515244⟩, ⟨22030988801, 97576110618⟩, ⟨3941151397, 17346864110⟩],
      [⟨42283792335, 186110891413⟩, ⟨18189491144, 80561967325⟩, ⟨38088909015, 170554615327⟩, ⟨39760788895, 178606419984⟩, ⟨16158400800, 72635850547⟩, ⟨63682123652, 286308075567⟩, ⟨49830562560, 224039075183⟩, ⟨49830562560, 224039075183⟩, ⟨63682123652, 286308075567⟩, ⟨16158400800, 72635850547⟩, ⟨39760788895, 178606419984⟩, ⟨38088909015, 170554615327⟩, ⟨18189491144, 80561967325⟩, ⟨42283792335, 186110891413⟩]
    ],
  [⟨0, 1⟩, ⟨53110135728, 217935676175⟩, ⟨10063106648, 43744352761⟩, ⟨65654568591, 286439202766⟩, ⟨21246416621, 92714761244⟩, ⟨49062065739, 214099075876⟩, ⟨38884892998, 169687643389⟩, ⟨41350098663, 180445427321⟩, ⟨13393249504, 58446067001⟩, ⟨17467568395, 76225763781⟩, ⟨36299682622, 158406194283⟩, ⟨53393704441, 233001858644⟩, ⟨44720244217, 195152221237⟩, ⟨59474487427, 259537454042⟩],
  [
      [⟨110363408943, 50455208542⟩, ⟨76774545351, 35099275507⟩, ⟨110363408941, 50455208542⟩, ⟨41529980708, 18986400089⟩, ⟨110363408941, 50455208542⟩, ⟨29441561708, 13459897171⟩, ⟨147207808542, 67299485855⟩, ⟨147207808542, 67299485855⟩, ⟨29441561708, 13459897171⟩, ⟨110363408941, 50455208542⟩, ⟨41529980708, 18986400089⟩, ⟨110363408941, 50455208542⟩, ⟨76774545351, 35099275507⟩, ⟨110363408943, 50455208542⟩],
      [⟨146009286772, 65284621229⟩, ⟨148487123236, 66471614341⟩, ⟨117460034471, 52623361353⟩, ⟨111246651303, 49853710756⟩, ⟨109251401006, 48963465921⟩, ⟨1707019016, 765054155⟩, ⟨118794734095, 53241827021⟩, ⟨118794734095, 53241827021⟩, ⟨1707019016, 765054155⟩, ⟨109251401006, 48963465921⟩, ⟨111246651303, 49853710756⟩, ⟨117460034471, 52623361353⟩, ⟨148487123236, 66471614341⟩, ⟨146009286772, 65284621229⟩],
      [⟨114217631317, 50986437426⟩, ⟨89419545975, 39948296951⟩, ⟨119145940262, 53264395935⟩, ⟨90532291957, 40483318786⟩, ⟨128746806005, 57576275606⟩, ⟨128744126329, 57576275606⟩, ⟨54784471536, 24500542811⟩, ⟨54784471536, 24500542811⟩, ⟨128744126329, 57576275606⟩, ⟨128746806005, 57576275606⟩, ⟨90532291957, 40483318786⟩, ⟨119145940262, 53264395935⟩, ⟨89419545975, 39948296951⟩, ⟨114217631317, 50986437426⟩],
      [⟨113938757397, 50853148517⟩, ⟨113859241164, 50853148517⟩, ⟨150713764534, 67355848799⟩, ⟨89585319648, 40046854457⟩, ⟨110250431323, 49288436255⟩, ⟨141332847239, 63185383443⟩, ⟨42655354581, 19069930694⟩, ⟨42655354581, 19069930694⟩, ⟨141332847239, 63185383443⟩, ⟨110250431323, 49288436255⟩, ⟨89585319648, 40046854457⟩, ⟨150713764534, 67355848799⟩, ⟨113859241164, 50853148517⟩, ⟨113938757397, 50853148517⟩],
      [⟨110446550632, 49293170251⟩, ⟨1783779563, 796657297⟩, ⟨110303156297, 49293170251⟩, ⟨134781595576, 60247208085⟩, ⟨84997903309, 37996818735⟩, ⟨133565473745, 59709286584⟩, ⟨66782427299, 29854643292⟩, ⟨66782427299, 29854643292⟩, ⟨133565473745, 59709286584⟩, ⟨84997903309, 37996818735⟩, ⟨134781595576, 60247208085⟩, ⟨110303156297, 49293170251⟩, ⟨1783779563, 796657297⟩, ⟨110446550632, 49293170251⟩],
      [⟨124789598647, 55694294743⟩, ⟨48066918865, 21467085924⟩, ⟨114088618901, 50984329069⟩, ⟨104919803197, 46898503580⟩, ⟨80386592201, 35935003577⟩, ⟨138846816029, 62069551633⟩, ⟨7307693456, 3266818507⟩, ⟨7307693456, 3266818507⟩, ⟨138846816029, 62069551633⟩, ⟨80386592201, 35935003577⟩, ⟨104919803197, 46898503580⟩, ⟨114088618901, 50984329069⟩, ⟨48066918865, 21467085924⟩, ⟨124789598647, 55694294743⟩],
      [⟨114907983604, 51284019503⟩, ⟨114830149552, 51284019503⟩, ⟨132335241623, 59138328797⟩, ⟨132302626839, 59138328797⟩, ⟨58796764282, 26283701687⟩, ⟨85520873175, 38230838818⟩, ⟨120346690201, 53799451892⟩, ⟨120346690201, 53799451892⟩, ⟨85520873175, 38230838818⟩, ⟨58796764282, 26283701687⟩, ⟨132302626839, 59138328797⟩, ⟨132335241623, 59138328797⟩, ⟨114830149552, 51284019503⟩, ⟨114907983604, 51284019503⟩],
      [⟨45017066908, 20091342189⟩, ⟨44986577977, 20091342189⟩, ⟨122615155519, 54794569606⟩, ⟨136950364130, 61215808233⟩, ⟨96841625695, 43290737314⟩, ⟨14981185782, 6697114063⟩, ⟨14981116826, 6697114063⟩, ⟨14981116826, 6697114063⟩, ⟨14981185782, 6697114063⟩, ⟨96841625695, 43290737314⟩, ⟨136950364130, 61215808233⟩, ⟨122615155519, 54794569606⟩, ⟨44986577977, 20091342189⟩, ⟨45017066908, 20091342189⟩],
      [⟨102518220299, 45754392499⟩, ⟨140867084570, 62912289687⟩, ⟨46926795954, 20970763229⟩, ⟨111874786104, 50007204623⟩, ⟨27576120583, 12327245434⟩, ⟨41363362342, 18490868151⟩, ⟨41363171975, 18490868151⟩, ⟨41363171975, 18490868151⟩, ⟨41363362342, 18490868151⟩, ⟨27576120583, 12327245434⟩, ⟨111874786104, 50007204623⟩, ⟨46926795954, 20970763229⟩, ⟨140867084570, 62912289687⟩, ⟨102518220299, 45754392499⟩],
      [⟨119647681303, 53399355773⟩, ⟨41874095818, 18701283003⟩, ⟨75850088143, 33896075443⟩, ⟨86664455209, 38738371934⟩, ⟨22510761086, 10062897397⟩, ⟨43328126348, 19369185967⟩, ⟨151647744303, 67792150886⟩, ⟨151647744303, 67792150886⟩, ⟨43328126348, 19369185967⟩, ⟨22510761086, 10062897397⟩, ⟨86664455209, 38738371934⟩, ⟨75850088143, 33896075443⟩, ⟨41874095818, 18701283003⟩, ⟨119647681303, 53399355773⟩],
      [⟨57383480849, 25610533108⟩, ⟨45995161926, 20541781763⟩, ⟨137900562961, 61625345290⟩, ⟨137866583629, 61625345290⟩, ⟨62795735427, 28071331663⟩, ⟨125588985653, 56142663326⟩, ⟨141286958631, 63160496242⟩, ⟨141286958631, 63160496242⟩, ⟨125588985653, 56142663326⟩, ⟨62795735427, 28071331663⟩, ⟨137866583629, 61625345290⟩, ⟨137900562961, 61625345290⟩, ⟨45995161926, 20541781763⟩, ⟨57383480849, 25610533108⟩],
      [⟨71154834555, 31756756796⟩, ⟨82957751834, 37049549595⟩, ⟨145086717481, 64836711792⟩, ⟨33154506847, 14819819838⟩, ⟨112179459256, 50147144277⟩, ⟨29913930521, 13372571807⟩, ⟨49856321421, 22287619678⟩, ⟨49856321421, 22287619678⟩, ⟨29913930521, 13372571807⟩, ⟨112179459256, 50147144277⟩, ⟨33154506847, 14819819838⟩, ⟨145086717481, 64836711792⟩, ⟨82957751834, 37049549595⟩, ⟨71154834555, 31756756796⟩],
      [⟨60639522980, 27063720903⟩, ⟨139502691956, 62302940829⟩, ⟨83650101237, 37381764497⟩, ⟨83629489474, 37381764497⟩, ⟨11946175567, 5340252071⟩, ⟨30970953421, 13845097962⟩, ⟨89084579634, 39824102003⟩, ⟨89084579634, 39824102003⟩, ⟨30970953421, 13845097962⟩, ⟨11946175567, 5340252071⟩, ⟨83629489474, 37381764497⟩, ⟨83650101237, 37381764497⟩, ⟨139502691956, 62302940829⟩, ⟨60639522980, 27063720903⟩]
    ],
  [⟨110363408943, 50455208542⟩, ⟨109554333814, 48963465921⟩, ⟨78555773692, 35053175731⟩, ⟨133441814221, 59535393385⟩, ⟨94703544013, 42251288787⟩, ⟨7105603649, 3170099366⟩, ⟨15923867141, 7104279758⟩, ⟨18932620208, 8446604309⟩, ⟨148568954523, 66282590920⟩, ⟨151952555399, 67792150886⟩, ⟨153079116371, 68294754954⟩, ⟨142362214325, 63513513592⟩, ⟨43246073463, 19293813934⟩],
  [
      [⟨320614668, 146576483⟩, ⟨67649694713, 30927637913⟩, ⟨93284483583, 42647180372⟩, ⟨19328484193, 8836467975⟩, ⟨70998323683, 32458541873⟩, ⟨93284483575, 42647180372⟩, ⟨135299389349, 61855275826⟩, ⟨135299389349, 61855275826⟩, ⟨93284483575, 42647180372⟩, ⟨70998323683, 32458541873⟩, ⟨19328484193, 8836467975⟩, ⟨93284483583, 42647180372⟩, ⟨67649694713, 30927637913⟩, ⟨320614668, 146576483⟩],
      [⟨90168937607, 40801663852⟩, ⟨22495157936, 10200415963⟩, ⟨124012773628, 56262813303⟩, ⟨59946622146, 27201109235⟩, ⟨47183369214, 21410663795⟩, ⟨123986697143, 56262813303⟩, ⟨44957307093, 20400831926⟩, ⟨44957307093, 20400831926⟩, ⟨123986697143, 56262813303⟩, ⟨47183369214, 21410663795⟩, ⟨59946622146, 27201109235⟩, ⟨124012773628, 56262813303⟩, ⟨22495157936, 10200415963⟩, ⟨90168937607, 40801663852⟩],
      [⟨69677922357, 31505078713⟩, ⟨92709883867, 42006771617⟩, ⟨15972296223, 7240572215⟩, ⟨69488361846, 31505078713⟩, ⟨80468806389, 36485038046⟩, ⟨31938199951, 14481144430⟩, ⟨69484324388, 31505078713⟩, ⟨69484324388, 31505078713⟩, ⟨31938199951, 14481144430⟩, ⟨80468806389, 36485038046⟩, ⟨69488361846, 31505078713⟩, ⟨15972296223, 7240572215⟩, ⟨92709883867, 42006771617⟩, ⟨69677922357, 31505078713⟩],
      [⟨1587548125, 717755663⟩, ⟨76541605710, 34677450071⟩, ⟨103467128409, 46898349452⟩, ⟨87422564089, 39631371510⟩, ⟨2800390775, 1269557024⟩, ⟨125252309237, 56783785856⟩, ⟨76490466277, 34677450071⟩, ⟨76490466277, 34677450071⟩, ⟨125252309237, 56783785856⟩, ⟨2800390775, 1269557024⟩, ⟨87422564089, 39631371510⟩, ⟨103467128409, 46898349452⟩, ⟨76541605710, 34677450071⟩, ⟨1587548125, 717755663⟩],
      [⟨77508242511, 35042258320⟩, ⟨116022170917, 52563387480⟩, ⟨71071910790, 32213981023⟩, ⟨19325288241, 8760564580⟩, ⟨5692926627, 2580830464⟩, ⟨79940722966, 36240728651⟩, ⟨14493166529, 6570423435⟩, ⟨14493166529, 6570423435⟩, ⟨79940722966, 36240728651⟩, ⟨5692926627, 2580830464⟩, ⟨19325288241, 8760564580⟩, ⟨71071910790, 32213981023⟩, ⟨116022170917, 52563387480⟩, ⟨77508242511, 35042258320⟩],
      [⟨66712226764, 30161197167⟩, ⟨44382963899, 20107464778⟩, ⟨29659386824, 13443332185⟩, ⟨44356064115, 20107464778⟩, ⟨93099540750, 42205550213⟩, ⟨17474544989, 7921963609⟩, ⟨88707251605, 40214929556⟩, ⟨88707251605, 40214929556⟩, ⟨17474544989, 7921963609⟩, ⟨93099540750, 42205550213⟩, ⟨44356064115, 20107464778⟩, ⟨29659386824, 13443332185⟩, ⟨44382963899, 20107464778⟩, ⟨66712226764, 30161197167⟩],
      [⟨144469672589, 65316004452⟩, ⟨107290279868, 48607259127⟩, ⟨49677387128, 22516619527⟩, ⟨149182991563, 67627490959⟩, ⟨151209891440, 68549116859⟩, ⟨147848903201, 67026216267⟩, ⟨144076050077, 65316004452⟩, ⟨144076050077, 65316004452⟩, ⟨147848903201, 67026216267⟩, ⟨151209891440, 68549116859⟩, ⟨149182991563, 67627490959⟩, ⟨49677387128, 22516619527⟩, ⟨107290279868, 48607259127⟩, ⟨144469672589, 65316004452⟩],
      [⟨83557572725, 37777106614⟩, ⟨4839308657, 2192421366⟩, ⟨140069155181, 63487304913⟩, ⟨16927318886, 7673474781⟩, ⟨106586937534, 48319849681⟩, ⟨46680888494, 21162434971⟩, ⟨11284259591, 5115649854⟩, ⟨11284259591, 5115649854⟩, ⟨46680888494, 21162434971⟩, ⟨106586937534, 48319849681⟩, ⟨16927318886, 7673474781⟩, ⟨140069155181, 63487304913⟩, ⟨4839308657, 2192421366⟩, ⟨83557572725, 37777106614⟩],
      [⟨100415894651, 45398899850⟩, ⟨108559227011, 49182141505⟩, ⟨128250730143, 58130521105⟩, ⟨108493458628, 49182141505⟩, ⟨85394397026, 38712476295⟩, ⟨74798777796, 33909470645⟩, ⟨27121875349, 12295535376⟩, ⟨27121875349, 12295535376⟩, ⟨74798777796, 33909470645⟩, ⟨85394397026, 38712476295⟩, ⟨108493458628, 49182141505⟩, ⟨128250730143, 58130521105⟩, ⟨108559227011, 49182141505⟩, ⟨100415894651, 45398899850⟩],
      [⟨136453908229, 61691999137⟩, ⟨7120110101, 3225725445⟩, ⟨125122896112, 56712808613⟩, ⟨32529355604, 14746173463⟩, ⟨57487361228, 26061172301⟩, ⟨125099233845, 56712808613⟩, ⟨45360712123, 20563999712⟩, ⟨45360712123, 20563999712⟩, ⟨125099233845, 56712808613⟩, ⟨57487361228, 26061172301⟩, ⟨32529355604, 14746173463⟩, ⟨125122896112, 56712808613⟩, ⟨7120110101, 3225725445⟩, ⟨136453908229, 61691999137⟩],
      [⟨97379910235, 44026304637⟩, ⟨13882686103, 6289472091⟩, ⟨133940352667, 60709381049⟩, ⟨135123379615, 61253989061⟩, ⟨101923168366, 46205586621⟩, ⟨133915022938, 60709381049⟩, ⟨97114596434, 44026304637⟩, ⟨97114596434, 44026304637⟩, ⟨133915022938, 60709381049⟩, ⟨101923168366, 46205586621⟩, ⟨135123379615, 61253989061⟩, ⟨133940352667, 60709381049⟩, ⟨13882686103, 6289472091⟩, ⟨97379910235, 44026304637⟩],
      [⟨147224733649, 66561582947⟩, ⟨92185529324, 41764130477⟩, ⟨50624745646, 22946012251⟩, ⟨78968297803, 35797826123⟩, ⟨91493016347, 41477208360⟩, ⟨95275617697, 43192493649⟩, ⟨138186933172, 62646195715⟩, ⟨138186933172, 62646195715⟩, ⟨95275617697, 43192493649⟩, ⟨91493016347, 41477208360⟩, ⟨78968297803, 35797826123⟩, ⟨50624745646, 22946012251⟩, ⟨92185529324, 41764130477⟩, ⟨147224733649, 66561582947⟩],
      [⟨39313150708, 17773817461⟩, ⟨104618564759, 47396846563⟩, ⟨104868716728, 47532463185⟩, ⟨104555183929, 47396846563⟩, ⟨8440472845, 3826382218⟩, ⟨144167216601, 65357136880⟩, ⟨104549443014, 47396846563⟩, ⟨104549443014, 47396846563⟩, ⟨144167216601, 65357136880⟩, ⟨8440472845, 3826382218⟩, ⟨104555183929, 47396846563⟩, ⟨104868716728, 47532463185⟩, ⟨104618564759, 47396846563⟩, ⟨39313150708, 17773817461⟩]
    ],
  [
      [⟨320614668, 146576483⟩, ⟨67649694713, 30927637913⟩, ⟨93284483583, 42647180372⟩, ⟨19328484193, 8836467975⟩, ⟨70998323683, 32458541873⟩, ⟨93284483575, 42647180372⟩, ⟨135299389349, 61855275826⟩, ⟨135299389349, 61855275826⟩, ⟨93284483575, 42647180372⟩, ⟨70998323683, 32458541873⟩, ⟨19328484193, 8836467975⟩, ⟨93284483583, 42647180372⟩, ⟨67649694713, 30927637913⟩, ⟨320614668, 146576483⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨64367999329, 250893021696⟩, ⟨50374956023, 196351060455⟩, ⟨36578515496, 142575415921⟩, ⟨67830004033, 264387193020⟩, ⟨62639355045, 244155127058⟩, ⟨43911100987, 171156303143⟩, ⟨38635653775, 150593711406⟩, ⟨38635653775, 150593711406⟩, ⟨43911100987, 171156303143⟩, ⟨62639355045, 244155127058⟩, ⟨67830004033, 264387193020⟩, ⟨36578515496, 142575415921⟩, ⟨50374956023, 196351060455⟩, ⟨64367999329, 250893021696⟩],
      [⟨49113621820, 186879070221⟩, ⟨17692062370, 67389725321⟩, ⟨38595403906, 147132837957⟩, ⟨37700556329, 143764747354⟩, ⟨43713968393, 166710074064⟩, ⟨43075823498, 164279898017⟩, ⟨12986534861, 49527473250⟩, ⟨12986534861, 49527473250⟩, ⟨43075823498, 164279898017⟩, ⟨43713968393, 166710074064⟩, ⟨37700556329, 143764747354⟩, ⟨38595403906, 147132837957⟩, ⟨17692062370, 67389725321⟩, ⟨49113621820, 186879070221⟩],
      [⟨31279824885, 118810914046⟩, ⟨65826266633, 250177594206⟩, ⟨7371705018, 28036344913⟩, ⟨66642296370, 253528186993⟩, ⟨5487628525, 20878435381⟩, ⟨17424211810, 66294273909⟩, ⟨60491175113, 230153247763⟩, ⟨60491175113, 230153247763⟩, ⟨17424211810, 66294273909⟩, ⟨5487628525, 20878435381⟩, ⟨66642296370, 253528186993⟩, ⟨7371705018, 28036344913⟩, ⟨65826266633, 250177594206⟩, ⟨31279824885, 118810914046⟩],
      [⟨22926329562, 87065338751⟩, ⟨46129935572, 175268786505⟩, ⟨41289298072, 156979323719⟩, ⟨46846564007, 178155566518⟩, ⟨62792948531, 238818548517⟩, ⟨40104197134, 152530381975⟩, ⟨51842794883, 197177384819⟩, ⟨51842794883, 197177384819⟩, ⟨40104197134, 152530381975⟩, ⟨62792948531, 238818548517⟩, ⟨46846564007, 178155566518⟩, ⟨41289298072, 156979323719⟩, ⟨46129935572, 175268786505⟩, ⟨22926329562, 87065338751⟩],
      [⟨45385819043, 172352743047⟩, ⟨51036692557, 193902405279⟩, ⟨41513719676, 157823157031⟩, ⟨35314623303, 134291512292⟩, ⟨67031843864, 254923661843⟩, ⟨56550985708, 215069279839⟩, ⟨21872236933, 83182800582⟩, ⟨21872236933, 83182800582⟩, ⟨56550985708, 215069279839⟩, ⟨67031843864, 254923661843⟩, ⟨35314623303, 134291512292⟩, ⟨41513719676, 157823157031⟩, ⟨51036692557, 193902405279⟩, ⟨45385819043, 172352743047⟩],
      [⟨68074246601, 258510629840⟩, ⟨60224323033, 228806689151⟩, ⟨43005126964, 163491228867⟩, ⟨52580642988, 199946865043⟩, ⟨19818614281, 75369709404⟩, ⟨46300048569, 176081681881⟩, ⟨20600050866, 78343532089⟩, ⟨20600050866, 78343532089⟩, ⟨46300048569, 176081681881⟩, ⟨19818614281, 75369709404⟩, ⟨52580642988, 199946865043⟩, ⟨43005126964, 163491228867⟩, ⟨60224323033, 228806689151⟩, ⟨68074246601, 258510629840⟩],
      [⟨32875885306, 124845390495⟩, ⟨6593302331, 25049498241⟩, ⟨52219148431, 198519454767⟩, ⟨4355449479, 16562300443⟩, ⟨17657806297, 67152044377⟩, ⟨21147746870, 80425868153⟩, ⟨25628079043, 97465256319⟩, ⟨25628079043, 97465256319⟩, ⟨21147746870, 80425868153⟩, ⟨17657806297, 67152044377⟩, ⟨4355449479, 16562300443⟩, ⟨52219148431, 198519454767⟩, ⟨6593302331, 25049498241⟩, ⟨32875885306, 124845390495⟩],
      [⟨17657521664, 67054001151⟩, ⟨36874542343, 140094966691⟩, ⟨34105321711, 129656787468⟩, ⟨24554876548, 93373842547⟩, ⟨18222862567, 69300900868⟩, ⟨66153714345, 251585539027⟩, ⟨42976966874, 163444127807⟩, ⟨42976966874, 163444127807⟩, ⟨66153714345, 251585539027⟩, ⟨18222862567, 69300900868⟩, ⟨24554876548, 93373842547⟩, ⟨34105321711, 129656787468⟩, ⟨36874542343, 140094966691⟩, ⟨17657521664, 67054001151⟩],
      [⟨43950152542, 166899607219⟩, ⟨8126179756, 30873245699⟩, ⟨67989786812, 258473932289⟩, ⟨39813622039, 151397647178⟩, ⟨59865356283, 227665807670⟩, ⟨52436834867, 199419612510⟩, ⟨9506721866, 36154662011⟩, ⟨9506721866, 36154662011⟩, ⟨52436834867, 199419612510⟩, ⟨59865356283, 227665807670⟩, ⟨39813622039, 151397647178⟩, ⟨67989786812, 258473932289⟩, ⟨8126179756, 30873245699⟩, ⟨43950152542, 166899607219⟩],
      [⟨40524595043, 153891136507⟩, ⟨4456021851, 16929462520⟩, ⟨37692795713, 143295124553⟩, ⟨44791345281, 170326230580⟩, ⟨36427361206, 138531948501⟩, ⟨38277137176, 145569650337⟩, ⟨27324632782, 103917297419⟩, ⟨27324632782, 103917297419⟩, ⟨38277137176, 145569650337⟩, ⟨36427361206, 138531948501⟩, ⟨44791345281, 170326230580⟩, ⟨37692795713, 143295124553⟩, ⟨4456021851, 16929462520⟩, ⟨40524595043, 153891136507⟩],
      [⟨44265642024, 168097668529⟩, ⟨4055806919, 15408952948⟩, ⟨58685787497, 223103302447⟩, ⟨57511737557, 218697549182⟩, ⟨50847090986, 193369663095⟩, ⟨3340321532, 12703390887⟩, ⟨27251794517, 103640288516⟩, ⟨27251794517, 103640288516⟩, ⟨3340321532, 12703390887⟩, ⟨50847090986, 193369663095⟩, ⟨57511737557, 218697549182⟩, ⟨58685787497, 223103302447⟩, ⟨4055806919, 15408952948⟩, ⟨44265642024, 168097668529⟩],
      [⟨42830583217, 162648068530⟩, ⟨6476644805, 24606278603⟩, ⟨1338325485, 5087855987⟩, ⟨18488022693, 70303653151⟩, ⟨300171608, 1141541857⟩, ⟨2507118149, 9534681472⟩, ⟨43787052067, 166524912808⟩, ⟨43787052067, 166524912808⟩, ⟨2507118149, 9534681472⟩, ⟨300171608, 1141541857⟩, ⟨18488022693, 70303653151⟩, ⟨1338325485, 5087855987⟩, ⟨6476644805, 24606278603⟩, ⟨42830583217, 162648068530⟩],
      [⟨67144679511, 254980241056⟩, ⟨38625287025, 146746440818⟩, ⟨55743967981, 211919510138⟩, ⟨15848923282, 60268056977⟩, ⟨4660644781, 17724264905⟩, ⟨18918523037, 71947981838⟩, ⟨49328908958, 187600943067⟩, ⟨49328908958, 187600943067⟩, ⟨18918523037, 71947981838⟩, ⟨4660644781, 17724264905⟩, ⟨15848923282, 60268056977⟩, ⟨55743967981, 211919510138⟩, ⟨38625287025, 146746440818⟩, ⟨67144679511, 254980241056⟩]
    ],
  [⟨0, 1⟩, ⟨64367999329, 250893021696⟩, ⟨17403097115, 66186337369⟩, ⟨21514730851, 81682503408⟩, ⟨42963553441, 163088244293⟩, ⟨7297269779, 27699547990⟩, ⟨60084429652, 228072157245⟩, ⟨36449416735, 138356796392⟩, ⟨19356118885, 73473056409⟩, ⟨60511204263, 229691858999⟩, ⟨7352739169, 27909943843⟩, ⟨52485350570, 199226866403⟩, ⟨21424421952, 81324034265⟩, ⟨53874075202, 204498265911⟩],
  [
      [⟨100072693950, 44662941361⟩, ⟨100004918995, 44662941361⟩, ⟨88487411683, 39543473775⟩, ⟨130050491193, 58131609616⟩, ⟨114741843187, 51292596720⟩, ⟨38246524227, 17097532240⟩, ⟨127156690156, 56843743551⟩, ⟨127156690156, 56843743551⟩, ⟨38246524227, 17097532240⟩, ⟨114741843187, 51292596720⟩, ⟨130050491193, 58131609616⟩, ⟨88487411683, 39543473775⟩, ⟨100004918995, 44662941361⟩, ⟨100072693950, 44662941361⟩],
      [⟨59883426929, 26203799980⟩, ⟨109565698149, 48006180431⟩, ⟨18902012971, 8291976620⟩, ⟨119324614061, 52370378654⟩, ⟨41498453000, 18215783879⟩, ⟨55329318899, 24287711839⟩, ⟨32962743119, 14469650950⟩, ⟨32962743119, 14469650950⟩, ⟨55329318899, 24287711839⟩, ⟨41498453000, 18215783879⟩, ⟨119324614061, 52370378654⟩, ⟨18902012971, 8291976620⟩, ⟨109565698149, 48006180431⟩, ⟨59883426929, 26203799980⟩],
      [⟨150359181871, 65697835553⟩, ⟨52176721703, 22818266098⟩, ⟨26059757380, 11409133049⟩, ⟨56979738026, 24957478545⟩, ⟨24371294383, 10676254711⟩, ⟨99697161590, 43675587453⟩, ⟨81893894395, 35876580696⟩, ⟨81893894395, 35876580696⟩, ⟨99697161590, 43675587453⟩, ⟨24371294383, 10676254711⟩, ⟨56979738026, 24957478545⟩, ⟨26059757380, 11409133049⟩, ⟨52176721703, 22818266098⟩, ⟨150359181871, 65697835553⟩],
      [⟨54774757315, 23929470084⟩, ⟨35119304549, 15354743304⟩, ⟨90629272307, 39666420202⟩, ⟨105200232805, 46064229912⟩, ⟨52592989571, 23032114956⟩, ⟨128106586649, 56103869764⟩, ⟨140241862513, 61418973217⟩, ⟨140241862513, 61418973217⟩, ⟨128106586649, 56103869764⟩, ⟨52592989571, 23032114956⟩, ⟨105200232805, 46064229912⟩, ⟨90629272307, 39666420202⟩, ⟨35119304549, 15354743304⟩, ⟨54774757315, 23929470084⟩],
      [⟨1780125785, 777664796⟩, ⟨150546932364, 65818867187⟩, ⟨130713673867, 57207525224⟩, ⟨16332023283, 7150940653⟩, ⟨116350020843, 50950452152⟩, ⟨22394403873, 9807004324⟩, ⟨89576893909, 39228017296⟩, ⟨89576893909, 39228017296⟩, ⟨22394403873, 9807004324⟩, ⟨116350020843, 50950452152⟩, ⟨16332023283, 7150940653⟩, ⟨130713673867, 57207525224⟩, ⟨150546932364, 65818867187⟩, ⟨1780125785, 777664796⟩],
      [⟨13937182211, 6088560401⟩, ⟨77465709451, 33867617231⟩, ⟨44032862473, 19271026992⟩, ⟨22095863359, 9674523672⟩, ⟨19499431057, 8538838971⟩, ⟨116379952962, 50964798047⟩, ⟨100841191928, 44160460133⟩, ⟨100841191928, 44160460133⟩, ⟨116379952962, 50964798047⟩, ⟨19499431057, 8538838971⟩, ⟨22095863359, 9674523672⟩, ⟨44032862473, 19271026992⟩, ⟨77465709451, 33867617231⟩, ⟨13937182211, 6088560401⟩],
      [⟨104176287203, 45510132417⟩, ⟨132185256911, 57790644340⟩, ⟨61622193952, 26968967359⟩, ⟨83410106935, 36520476632⟩, ⟨62549191955, 27390357474⟩, ⟨50466364955, 22100050076⟩, ⟨149295131069, 65379314808⟩, ⟨149295131069, 65379314808⟩, ⟨50466364955, 22100050076⟩, ⟨62549191955, 27390357474⟩, ⟨83410106935, 36520476632⟩, ⟨61622193952, 26968967359⟩, ⟨132185256911, 57790644340⟩, ⟨104176287203, 45510132417⟩],
      [⟨104176287203, 45510132417⟩, ⟨132185256911, 57790644340⟩, ⟨61622193952, 26968967359⟩, ⟨83410106935, 36520476632⟩, ⟨62549191955, 27390357474⟩, ⟨50466364955, 22100050076⟩, ⟨149295131069, 65379314808⟩, ⟨149295131069, 65379314808⟩, ⟨50466364955, 22100050076⟩, ⟨62549191955, 27390357474⟩, ⟨83410106935, 36520476632⟩, ⟨61622193952, 26968967359⟩, ⟨132185256911, 57790644340⟩, ⟨104176287203, 45510132417⟩],
      [⟨13937182211, 6088560401⟩, ⟨77465709451, 33867617231⟩, ⟨44032862473, 19271026992⟩, ⟨22095863359, 9674523672⟩, ⟨19499431057, 8538838971⟩, ⟨116379952962, 50964798047⟩, ⟨100841191928, 44160460133⟩, ⟨100841191928, 44160460133⟩, ⟨116379952962, 50964798047⟩, ⟨19499431057, 8538838971⟩, ⟨22095863359, 9674523672⟩, ⟨44032862473, 19271026992⟩, ⟨77465709451, 33867617231⟩, ⟨13937182211, 6088560401⟩],
      [⟨1780125785, 777664796⟩, ⟨150546932364, 65818867187⟩, ⟨130713673867, 57207525224⟩, ⟨16332023283, 7150940653⟩, ⟨116350020843, 50950452152⟩, ⟨22394403873, 9807004324⟩, ⟨89576893909, 39228017296⟩, ⟨89576893909, 39228017296⟩, ⟨22394403873, 9807004324⟩, ⟨116350020843, 50950452152⟩, ⟨16332023283, 7150940653⟩, ⟨130713673867, 57207525224⟩, ⟨150546932364, 65818867187⟩, ⟨1780125785, 777664796⟩],
      [⟨54774757315, 23929470084⟩, ⟨35119304549, 15354743304⟩, ⟨90629272307, 39666420202⟩, ⟨105200232805, 46064229912⟩, ⟨52592989571, 23032114956⟩, ⟨128106586649, 56103869764⟩, ⟨140241862513, 61418973217⟩, ⟨140241862513, 61418973217⟩, ⟨128106586649, 56103869764⟩, ⟨52592989571, 23032114956⟩, ⟨105200232805, 46064229912⟩, ⟨90629272307, 39666420202⟩, ⟨35119304549, 15354743304⟩, ⟨54774757315, 23929470084⟩],
      [⟨150359181871, 65697835553⟩, ⟨52176721703, 22818266098⟩, ⟨26059757380, 11409133049⟩, ⟨56979738026, 24957478545⟩, ⟨24371294383, 10676254711⟩, ⟨99697161590, 43675587453⟩, ⟨81893894395, 35876580696⟩, ⟨81893894395, 35876580696⟩, ⟨99697161590, 43675587453⟩, ⟨24371294383, 10676254711⟩, ⟨56979738026, 24957478545⟩, ⟨26059757380, 11409133049⟩, ⟨52176721703, 22818266098⟩, ⟨150359181871, 65697835553⟩],
      [⟨59883426929, 26203799980⟩, ⟨109565698149, 48006180431⟩, ⟨18902012971, 8291976620⟩, ⟨119324614061, 52370378654⟩, ⟨41498453000, 18215783879⟩, ⟨55329318899, 24287711839⟩, ⟨32962743119, 14469650950⟩, ⟨32962743119, 14469650950⟩, ⟨55329318899, 24287711839⟩, ⟨41498453000, 18215783879⟩, ⟨119324614061, 52370378654⟩, ⟨18902012971, 8291976620⟩, ⟨109565698149, 48006180431⟩, ⟨59883426929, 26203799980⟩],
      [⟨100072693950, 44662941361⟩, ⟨100004918995, 44662941361⟩, ⟨88487411683, 39543473775⟩, ⟨130050491193, 58131609616⟩, ⟨114741843187, 51292596720⟩, ⟨38246524227, 17097532240⟩, ⟨127156690156, 56843743551⟩, ⟨127156690156, 56843743551⟩, ⟨38246524227, 17097532240⟩, ⟨114741843187, 51292596720⟩, ⟨130050491193, 58131609616⟩, ⟨88487411683, 39543473775⟩, ⟨100004918995, 44662941361⟩, ⟨100072693950, 44662941361⟩]
    ],
  [⟨100109643941, 44662941361⟩, ⟨125475337710, 54864206207⟩, ⟨100310843917, 43798557035⟩, ⟨35434398149, 15469556418⟩, ⟨50895598961, 22218994172⟩, ⟨127512879201, 55666837952⟩, ⟨110565603467, 48268322261⟩, ⟨110565603467, 48268322261⟩, ⟨127512879201, 55666837952⟩, ⟨50895598961, 22218994172⟩, ⟨35434398149, 15469556418⟩, ⟨100310843917, 43798557035⟩, ⟨125475337710, 54864206207⟩, ⟨100109643941, 44662941361⟩],
  [
      [⟨91153417939, 41211253288⟩, ⟨57076184647, 25858041279⟩, ⟨6268808893, 2841380511⟩, ⟨24446402704, 11082017691⟩, ⟨89794050992, 40707003779⟩, ⟨78652528771, 35656539746⟩, ⟨85557711405, 38787061918⟩, ⟨85557711405, 38787061918⟩, ⟨78652528771, 35656539746⟩, ⟨89794050992, 40707003779⟩, ⟨24446402704, 11082017691⟩, ⟨6268808893, 2841380511⟩, ⟨57076184647, 25858041279⟩, ⟨91153417939, 41211253288⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨91153417939, 41211253288⟩, ⟨57076184647, 25858041279⟩, ⟨6268808893, 2841380511⟩, ⟨24446402704, 11082017691⟩, ⟨89794050992, 40707003779⟩, ⟨78652528771, 35656539746⟩, ⟨85557711405, 38787061918⟩, ⟨85557711405, 38787061918⟩, ⟨78652528771, 35656539746⟩, ⟨89794050992, 40707003779⟩, ⟨24446402704, 11082017691⟩, ⟨6268808893, 2841380511⟩, ⟨57076184647, 25858041279⟩, ⟨91153417939, 41211253288⟩]
    ]
⟩

def cw_ball_27_50_n16_r_1_40 : CertWitness := ⟨
  27, 50, 14, 1, 40, 1160, 7,
  ⟨1, 40⟩, ⟨1230827371, 16817218691⟩, ⟨2871921307, 26869479266⟩,
  ⟨4, 125⟩, ⟨1150203489, 12118522517⟩, ⟨3994100018, 28802934839⟩,
  ⟨38852971731, 1544348036011⟩, ⟨12531109777, 88146406871⟩,
  ⟨37065077879, 1416949814365⟩, ⟨15401873619, 102849209603⟩,
  ⟨47104727324, 2144479050941⟩, ⟨26430373718, 221765615405⟩,
  ⟨37074172373, 1477175584183⟩, ⟨62723379259, 389393016808⟩,
  ⟨7434618275, 284597684893⟩, ⟨43253356154, 245403025947⟩,
  ⟨3912427199, 28830031077⟩, ⟨3452558244, 5572474507⟩, false, sq_ball_27_50_n16_r_1_40
⟩

theorem cert_ball_27_50_n16_r_1_40_ok : verifyFullCert cw_ball_27_50_n16_r_1_40 = true := by decide +kernel
#print axioms cert_ball_27_50_n16_r_1_40_ok

def sq_ball_14_25_n16_r_1_250 : SquareWitness := ⟨
  14,
  [
      [⟨154303354681, 61861717483⟩, ⟨145022471707, 61861717483⟩, ⟨142129228770, 61861717483⟩, ⟨141428925423, 61861717483⟩, ⟨141274043623, 61861717483⟩, ⟨141241207328, 61861717483⟩, ⟨93185748101, 40815978546⟩, ⟨93185748101, 40815978546⟩, ⟨141241207328, 61861717483⟩, ⟨141274043623, 61861717483⟩, ⟨141428925423, 61861717483⟩, ⟨142129228770, 61861717483⟩, ⟨145022471707, 61861717483⟩, ⟨154303354681, 61861717483⟩],
      [⟨58163170224, 24460052593⟩, ⟨132610496245, 58704126224⟩, ⟨56706742501, 25523533141⟩, ⟨108250647175, 48920105186⟩, ⟨96138336500, 43484537943⟩, ⟨54067991250, 24460052593⟩, ⟨144176223282, 65226806915⟩, ⟨144176223282, 65226806915⟩, ⟨54067991250, 24460052593⟩, ⟨96138336500, 43484537943⟩, ⟨108250647175, 48920105186⟩, ⟨56706742501, 25523533141⟩, ⟨132610496245, 58704126224⟩, ⟨58163170224, 24460052593⟩],
      [⟨24706904913, 10424951572⟩, ⟨19377124853, 8600585047⟩, ⟨142982129869, 64504387853⟩, ⟨111116846406, 50325709075⟩, ⟨25946832601, 11761483825⟩, ⟨33112408012, 15012184321⟩, ⟨99333910156, 45036552963⟩, ⟨99333910156, 45036552963⟩, ⟨33112408012, 15012184321⟩, ⟨25946832601, 11761483825⟩, ⟨111116846406, 50325709075⟩, ⟨142982129869, 64504387853⟩, ⟨19377124853, 8600585047⟩, ⟨24706904913, 10424951572⟩],
      [⟨158666245370, 66963606681⟩, ⟨150841485370, 66963606681⟩, ⟨148410178282, 66963606681⟩, ⟨17323954535, 7847297658⟩, ⟨34618697287, 15694595316⟩, ⟨86531810903, 39236488290⟩, ⟨68502081855, 31062219896⟩, ⟨68502081855, 31062219896⟩, ⟨86531810903, 39236488290⟩, ⟨34618697287, 15694595316⟩, ⟨17323954535, 7847297658⟩, ⟨148410178282, 66963606681⟩, ⟨150841485370, 66963606681⟩, ⟨158666245370, 66963606681⟩],
      [⟨104643846367, 44164641950⟩, ⟨49741769369, 22082320975⟩, ⟨7529248713, 3397280150⟩, ⟨97498389317, 44164641950⟩, ⟨115681759893, 52445512316⟩, ⟨115661812285, 52445512316⟩, ⟨57828992709, 26222756158⟩, ⟨57828992709, 26222756158⟩, ⟨115661812285, 52445512316⟩, ⟨115681759893, 52445512316⟩, ⟨97498389317, 44164641950⟩, ⟨7529248713, 3397280150⟩, ⟨49741769369, 22082320975⟩, ⟨104643846367, 44164641950⟩],
      [⟨127535710657, 53826146057⟩, ⟨121246559411, 53826146057⟩, ⟨81654781669, 36843565216⟩, ⟨118827164821, 53826146057⟩, ⟨41296355474, 18722137759⟩, ⟨89029912783, 40369609543⟩, ⟨118702623092, 53826146057⟩, ⟨118702623092, 53826146057⟩, ⟨89029912783, 40369609543⟩, ⟨41296355474, 18722137759⟩, ⟨118827164821, 53826146057⟩, ⟨81654781669, 36843565216⟩, ⟨121246559411, 53826146057⟩, ⟨127535710657, 53826146057⟩],
      [⟨16323279357, 6889202074⟩, ⟨116387489264, 51669015555⟩, ⟨22902354629, 10333803111⟩, ⟨38021685347, 17223005185⟩, ⟨41443246102, 18788732929⟩, ⟨75966183789, 34446010370⟩, ⟨15192734109, 6889202074⟩, ⟨15192734109, 6889202074⟩, ⟨75966183789, 34446010370⟩, ⟨41443246102, 18788732929⟩, ⟨38021685347, 17223005185⟩, ⟨22902354629, 10333803111⟩, ⟨116387489264, 51669015555⟩, ⟨16323279357, 6889202074⟩],
      [⟨119465202850, 50420011157⟩, ⟨62110799361, 27573443602⟩, ⟨33861714883, 15278791260⟩, ⟨81161894210, 36764591469⟩, ⟨66349222669, 30080120293⟩, ⟨45607225404, 20680082701⟩, ⟨136817149644, 62040248105⟩, ⟨136817149644, 62040248105⟩, ⟨45607225404, 20680082701⟩, ⟨66349222669, 30080120293⟩, ⟨81161894210, 36764591469⟩, ⟨33861714883, 15278791260⟩, ⟨62110799361, 27573443602⟩, ⟨119465202850, 50420011157⟩],
      [⟨100439438110, 42390231391⟩, ⟨127315310777, 56520308520⟩, ⟨963565235, 434771604⟩, ⟨90745323973, 41105678924⟩, ⟨79335241673, 35967469059⟩, ⟨79321562296, 35967469059⟩, ⟨26439646015, 11989156353⟩, ⟨26439646015, 11989156353⟩, ⟨79321562296, 35967469059⟩, ⟨79335241673, 35967469059⟩, ⟨90745323973, 41105678924⟩, ⟨963565235, 434771604⟩, ⟨127315310777, 56520308520⟩, ⟨100439438110, 42390231391⟩],
      [⟨99624722591, 42046382601⟩, ⟨149207738698, 66239224281⟩, ⟨10353950380, 4671820289⟩, ⟨92822031184, 42046382601⟩, ⟨96123133590, 43578437027⟩, ⟨30909271109, 14015460867⟩, ⟨146077137601, 66239224281⟩, ⟨146077137601, 66239224281⟩, ⟨30909271109, 14015460867⟩, ⟨96123133590, 43578437027⟩, ⟨92822031184, 42046382601⟩, ⟨10353950380, 4671820289⟩, ⟨149207738698, 66239224281⟩, ⟨99624722591, 42046382601⟩],
      [⟨102388081648, 43212651867⟩, ⟨146008550180, 64818977801⟩, ⟨17238654871, 7778277336⟩, ⟨143095049004, 64818977801⟩, ⟨10590700334, 4801405763⟩, ⟨142949802142, 64818977801⟩, ⟨31765571741, 14404217289⟩, ⟨31765571741, 14404217289⟩, ⟨142949802142, 64818977801⟩, ⟨10590700334, 4801405763⟩, ⟨143095049004, 64818977801⟩, ⟨17238654871, 7778277336⟩, ⟨146008550180, 64818977801⟩, ⟨102388081648, 43212651867⟩],
      [⟨37697916011, 15910317827⟩, ⟨35838924303, 15910317827⟩, ⟨141045358015, 63641271308⟩, ⟨105371348935, 47730953481⟩, ⟨140376728517, 63641271308⟩, ⟨124158002056, 56298047695⟩, ⟨100875039241, 45742163752⟩, ⟨100875039241, 45742163752⟩, ⟨124158002056, 56298047695⟩, ⟨140376728517, 63641271308⟩, ⟨105371348935, 47730953481⟩, ⟨141045358015, 63641271308⟩, ⟨35838924303, 15910317827⟩, ⟨37697916011, 15910317827⟩],
      [⟨158637809357, 66952718700⟩, ⟨10054328449, 4463514580⟩, ⟨23275980175, 10502387247⟩, ⟨6928383637, 3138408689⟩, ⟨98453968871, 44635145800⟩, ⟨98436992949, 44635145800⟩, ⟨12304217036, 5579393225⟩, ⟨12304217036, 5579393225⟩, ⟨98436992949, 44635145800⟩, ⟨98453968871, 44635145800⟩, ⟨6928383637, 3138408689⟩, ⟨23275980175, 10502387247⟩, ⟨10054328449, 4463514580⟩, ⟨158637809357, 66952718700⟩]
    ],
  [⟨155446657606, 61861717483⟩, ⟨44611580245, 18636230547⟩, ⟨66316973220, 27799870859⟩, ⟨86795787341, 36393264501⟩, ⟨4213132941, 1766585678⟩, ⟨46679968773, 19573144021⟩, ⟨41075122158, 17223005185⟩, ⟨131519737243, 55146887204⟩, ⟨154051666111, 64594638309⟩, ⟨100276361366, 42046382601⟩, ⟨22901732305, 9602811526⟩, ⟨151777982427, 63641271308⟩, ⟨7603592803, 3188224700⟩],
  [
      [⟨237199170085, 51664693913⟩, ⟨197542675714, 51664693913⟩, ⟨17337343059, 4686273742⟩, ⟨217196935453, 59045364473⟩, ⟨222606042854, 60577915673⟩, ⟨17217414371, 4686273742⟩, ⟨189809981619, 51664693913⟩, ⟨189809981619, 51664693913⟩, ⟨17217414371, 4686273742⟩, ⟨222606042854, 60577915673⟩, ⟨217196935453, 59045364473⟩, ⟨17337343059, 4686273742⟩, ⟨197542675714, 51664693913⟩, ⟨237199170085, 51664693913⟩],
      [⟨142726901769, 31460901688⟩, ⟨158883739405, 41947868917⟩, ⟨167531417175, 45658847096⟩, ⟨233282576343, 63920562160⟩, ⟨89668246494, 24592369309⟩, ⟨83226438919, 22829423548⟩, ⟨203892986511, 55930491890⟩, ⟨203892986511, 55930491890⟩, ⟨83226438919, 22829423548⟩, ⟨89668246494, 24592369309⟩, ⟨233282576343, 63920562160⟩, ⟨167531417175, 45658847096⟩, ⟨158883739405, 41947868917⟩, ⟨142726901769, 31460901688⟩],
      [⟨124343286158, 27431246655⟩, ⟨48153785777, 12721737579⟩, ⟨202141875237, 55122445102⟩, ⟨100059722707, 27431246655⟩, ⟨117214450738, 32163700601⟩, ⟨163191073272, 44786986645⟩, ⟨199897661341, 54862493310⟩, ⟨199897661341, 54862493310⟩, ⟨163191073272, 44786986645⟩, ⟨117214450738, 32163700601⟩, ⟨100059722707, 27431246655⟩, ⟨202141875237, 55122445102⟩, ⟨48153785777, 12721737579⟩, ⟨124343286158, 27431246655⟩],
      [⟨196652932384, 43385851745⟩, ⟨35188901887, 9296968231⟩, ⟨146112819016, 39845286391⟩, ⟨133524374789, 36606812409⟩, ⟨156416613781, 42922240068⟩, ⟨217770107383, 59767929586⟩, ⟨177835458664, 48809083213⟩, ⟨177835458664, 48809083213⟩, ⟨217770107383, 59767929586⟩, ⟨156416613781, 42922240068⟩, ⟨133524374789, 36606812409⟩, ⟨146112819016, 39845286391⟩, ⟨35188901887, 9296968231⟩, ⟨196652932384, 43385851745⟩],
      [⟨206227499547, 45498382099⟩, ⟨158582092979, 41897790710⟩, ⟨68100847471, 18571298063⟩, ⟨30564602701, 8379558142⟩, ⟨1068180313, 293119716⟩, ⟨135332268309, 37142596126⟩, ⟨165772588226, 45498382099⟩, ⟨165772588226, 45498382099⟩, ⟨135332268309, 37142596126⟩, ⟨1068180313, 293119716⟩, ⟨30564602701, 8379558142⟩, ⟨68100847471, 18571298063⟩, ⟨158582092979, 41897790710⟩, ⟨206227499547, 45498382099⟩],
      [⟨187662545590, 41402550481⟩, ⟨156707587887, 41402550481⟩, ⟨152542271498, 41598725801⟩, ⟨151016591856, 41402550481⟩, ⟨1156260275, 317289814⟩, ⟨123149439847, 33798964714⟩, ⟨150849473335, 41402550481⟩, ⟨150849473335, 41402550481⟩, ⟨123149439847, 33798964714⟩, ⟨1156260275, 317289814⟩, ⟨151016591856, 41402550481⟩, ⟨152542271498, 41598725801⟩, ⟨156707587887, 41402550481⟩, ⟨187662545590, 41402550481⟩],
      [⟨144058814769, 31782593803⟩, ⟨240592595471, 63565187606⟩, ⟨38057110141, 10378285917⟩, ⟨115927615367, 31782593803⟩, ⟨135802971804, 37265744581⟩, ⟨63023630857, 17297143195⟩, ⟨115799327244, 31782593803⟩, ⟨115799327244, 31782593803⟩, ⟨63023630857, 17297143195⟩, ⟨135802971804, 37265744581⟩, ⟨115927615367, 31782593803⟩, ⟨38057110141, 10378285917⟩, ⟨240592595471, 63565187606⟩, ⟨144058814769, 31782593803⟩],
      [⟨199223097271, 43953067326⟩, ⟨115729548473, 30576046836⟩, ⟨43858564359, 11960359562⟩, ⟨160319648905, 43953067326⟩, ⟨5691086473, 1561693181⟩, ⟨21789300031, 5980179781⟩, ⟨26690372594, 7325511221⟩, ⟨26690372594, 7325511221⟩, ⟨21789300031, 5980179781⟩, ⟨5691086473, 1561693181⟩, ⟨160319648905, 43953067326⟩, ⟨43858564359, 11960359562⟩, ⟨115729548473, 30576046836⟩, ⟨199223097271, 43953067326⟩],
      [⟨165339287463, 36477541679⟩, ⟨207099831300, 54716312519⟩, ⟨45977825367, 12538288276⟩, ⟨133052526943, 36477541679⟩, ⟨155863885483, 42770667480⟩, ⟨217000582217, 59556869311⟩, ⟨177207050687, 48636722239⟩, ⟨177207050687, 48636722239⟩, ⟨217000582217, 59556869311⟩, ⟨155863885483, 42770667480⟩, ⟨133052526943, 36477541679⟩, ⟨45977825367, 12538288276⟩, ⟨207099831300, 54716312519⟩, ⟨165339287463, 36477541679⟩],
      [⟨194139572819, 42831528234⟩, ⟨243174344081, 64247292351⟩, ⟨8013644376, 2185344403⟩, ⟨138870056649, 38072469541⟩, ⟨244018213376, 66961129777⟩, ⟨3107313377, 852817328⟩, ⟨234083891102, 64247292351⟩, ⟨234083891102, 64247292351⟩, ⟨3107313377, 852817328⟩, ⟨244018213376, 66961129777⟩, ⟨138870056649, 38072469541⟩, ⟨8013644376, 2185344403⟩, ⟨243174344081, 64247292351⟩, ⟨194139572819, 42831528234⟩],
      [⟨228105037318, 50325068735⟩, ⟨253972115815, 67100091646⟩, ⟨200867461600, 54777147869⟩, ⟨17482061448, 4792863689⟩, ⟨71677534441, 19669059204⟩, ⟨68607431587, 18829644580⟩, ⟨168078635769, 46131313007⟩, ⟨168078635769, 46131313007⟩, ⟨68607431587, 18829644580⟩, ⟨71677534441, 19669059204⟩, ⟨17482061448, 4792863689⟩, ⟨200867461600, 54777147869⟩, ⟨253972115815, 67100091646⟩, ⟨228105037318, 50325068735⟩],
      [⟨132712694188, 29279386091⟩, ⟨221643441995, 58558772182⟩, ⟨58432865659, 15934814415⟩, ⟨106797117552, 29279386091⟩, ⟨250214168532, 68661364163⟩, ⟨174179605759, 47804443245⟩, ⟨213357866907, 58558772182⟩, ⟨213357866907, 58558772182⟩, ⟨174179605759, 47804443245⟩, ⟨250214168532, 68661364163⟩, ⟨106797117552, 29279386091⟩, ⟨58432865659, 15934814415⟩, ⟨221643441995, 58558772182⟩, ⟨132712694188, 29279386091⟩],
      [⟨162658497550, 35886099517⟩, ⟨135827960873, 35886099517⟩, ⟨222682322846, 60726124725⟩, ⟨130895230408, 35886099517⟩, ⟨175241975449, 48088216441⟩, ⟨23720240303, 6510135767⟩, ⟨130750378793, 35886099517⟩, ⟨130750378793, 35886099517⟩, ⟨23720240303, 6510135767⟩, ⟨175241975449, 48088216441⟩, ⟨130895230408, 35886099517⟩, ⟨222682322846, 60726124725⟩, ⟨135827960873, 35886099517⟩, ⟨162658497550, 35886099517⟩]
    ],
  [
      [⟨61367049131, 51664693913⟩, ⟨7032245356, 7380670559⟩, ⟨19089141460, 21088231839⟩, ⟨52847222618, 59045364473⟩, ⟨54085657783, 60577915673⟩, ⟨12545477797, 14058821226⟩, ⟨46098352817, 51664693913⟩, ⟨46098352817, 51664693913⟩, ⟨12545477797, 14058821226⟩, ⟨54085657783, 60577915673⟩, ⟨52847222618, 59045364473⟩, ⟨19089141460, 21088231839⟩, ⟨7032245356, 7380670559⟩, ⟨61367049131, 51664693913⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨14882229473, 57279230608⟩, ⟨43628240759, 171837691824⟩, ⟨31144319318, 124693039225⟩, ⟨24410223493, 98192966758⟩, ⟨50031723655, 201483226094⟩, ⟨30955825409, 124693039225⟩, ⟨42888008971, 172765632233⟩, ⟨42888008971, 172765632233⟩, ⟨30955825409, 124693039225⟩, ⟨50031723655, 201483226094⟩, ⟨24410223493, 98192966758⟩, ⟨31144319318, 124693039225⟩, ⟨43628240759, 171837691824⟩, ⟨14882229473, 57279230608⟩],
      [⟨40469831536, 165497386505⟩, ⟨21414155417, 88265272803⟩, ⟨20026796164, 83542422885⟩, ⟨64250852950, 268998926637⟩, ⟨36589812269, 153322736013⟩, ⟨57308302261, 240184465790⟩, ⟨59902347697, 251065664863⟩, ⟨59902347697, 251065664863⟩, ⟨57308302261, 240184465790⟩, ⟨36589812269, 153322736013⟩, ⟨64250852950, 268998926637⟩, ⟨20026796164, 83542422885⟩, ⟨21414155417, 88265272803⟩, ⟨40469831536, 165497386505⟩],
      [⟨42596528139, 174936178495⟩, ⟨60696379463, 250995386537⟩, ⟨45697673244, 191170258849⟩, ⟨32186352288, 135118705001⟩, ⟨49571095297, 208271900265⟩, ⟨18351775346, 77118228913⟩, ⟨59945334721, 251912360249⟩, ⟨59945334721, 251912360249⟩, ⟨18351775346, 77118228913⟩, ⟨49571095297, 208271900265⟩, ⟨32186352288, 135118705001⟩, ⟨45697673244, 191170258849⟩, ⟨60696379463, 250995386537⟩, ⟨42596528139, 174936178495⟩],
      [⟨40558980832, 166616606459⟩, ⟨21579964196, 89258896317⟩, ⟨45713841842, 191274520807⟩, ⟨46502709667, 195253835692⟩, ⟨61290696917, 257556528158⟩, ⟨63997846555, 268979794886⟩, ⟨19393957618, 81514662851⟩, ⟨19393957618, 81514662851⟩, ⟨63997846555, 268979794886⟩, ⟨61290696917, 257556528158⟩, ⟨46502709667, 195253835692⟩, ⟨45713841842, 191274520807⟩, ⟨21579964196, 89258896317⟩, ⟨40558980832, 166616606459⟩],
      [⟨5178810762, 21275015099⟩, ⟨49259598935, 203750360431⟩, ⟨22137567117, 92628558871⟩, ⟨48525713340, 203750360431⟩, ⟨61822541165, 259794427378⟩, ⟨22946641609, 96444697229⟩, ⟨56215728493, 236282766614⟩, ⟨56215728493, 236282766614⟩, ⟨22946641609, 96444697229⟩, ⟨61822541165, 259794427378⟩, ⟨48525713340, 203750360431⟩, ⟨22137567117, 92628558871⟩, ⟨49259598935, 203750360431⟩, ⟨5178810762, 21275015099⟩],
      [⟨29166381744, 119818251409⟩, ⟨28967765960, 119818251409⟩, ⟨19693770725, 82403237188⟩, ⟨57072405047, 239636502818⟩, ⟨19456773475, 81762493642⟩, ⟨17454242266, 73360206155⟩, ⟨28506798924, 119818251409⟩, ⟨28506798924, 119818251409⟩, ⟨17454242266, 73360206155⟩, ⟨19456773475, 81762493642⟩, ⟨57072405047, 239636502818⟩, ⟨19693770725, 82403237188⟩, ⟨28967765960, 119818251409⟩, ⟨29166381744, 119818251409⟩],
      [⟨22925054821, 94178299515⟩, ⟨45537882739, 188356599030⟩, ⟨19599294979, 82007933911⟩, ⟨7476576276, 31392766505⟩, ⟨35833279475, 150580898429⟩, ⟨39023507479, 164015867822⟩, ⟨22406617408, 94178299515⟩, ⟨22406617408, 94178299515⟩, ⟨39023507479, 164015867822⟩, ⟨35833279475, 150580898429⟩, ⟨7476576276, 31392766505⟩, ⟨19599294979, 82007933911⟩, ⟨45537882739, 188356599030⟩, ⟨22925054821, 94178299515⟩],
      [⟨19335837998, 79433456889⟩, ⟨58447462266, 241753999237⟩, ⟨40074592351, 167681262908⟩, ⟨18392560097, 77226971976⟩, ⟨19232889164, 80821676987⟩, ⟨16874785679, 70924752925⟩, ⟨37206557314, 156384618255⟩, ⟨37206557314, 156384618255⟩, ⟨16874785679, 70924752925⟩, ⟨19232889164, 80821676987⟩, ⟨18392560097, 77226971976⟩, ⟨40074592351, 167681262908⟩, ⟨58447462266, 241753999237⟩, ⟨19335837998, 79433456889⟩],
      [⟨40474684963, 166273845743⟩, ⟨21439500434, 88679384395⟩, ⟨15939475941, 66694414084⟩, ⟨19200085442, 80617622177⟩, ⟨27992561081, 117632130615⟩, ⟨36536210957, 153561756863⟩, ⟨39781366756, 167206920075⟩, ⟨39781366756, 167206920075⟩, ⟨36536210957, 153561756863⟩, ⟨27992561081, 117632130615⟩, ⟨19200085442, 80617622177⟩, ⟨15939475941, 66694414084⟩, ⟨21439500434, 88679384395⟩, ⟨40474684963, 166273845743⟩],
      [⟨41901716413, 172136226329⟩, ⟨65561800177, 271180762705⟩, ⟨67168113818, 281046755433⟩, ⟨54661833047, 229514968437⟩, ⟨37334788047, 156890634313⟩, ⟨3261858737, 13709597826⟩, ⟨64518510199, 271180762705⟩, ⟨64518510199, 271180762705⟩, ⟨3261858737, 13709597826⟩, ⟨37334788047, 156890634313⟩, ⟨54661833047, 229514968437⟩, ⟨67168113818, 281046755433⟩, ⟨65561800177, 271180762705⟩, ⟨41901716413, 172136226329⟩],
      [⟨30358908346, 124717275697⟩, ⟨14133830811, 58461222983⟩, ⟨58398102582, 244351021943⟩, ⟨63649209106, 267251305065⟩, ⟨51553716576, 216642325241⟩, ⟨49961711732, 209989159485⟩, ⟨45332770014, 190540282315⟩, ⟨45332770014, 190540282315⟩, ⟨49961711732, 209989159485⟩, ⟨51553716576, 216642325241⟩, ⟨63649209106, 267251305065⟩, ⟨58398102582, 244351021943⟩, ⟨14133830811, 58461222983⟩, ⟨30358908346, 124717275697⟩],
      [⟨48774512869, 200370326208⟩, ⟨24221185819, 100185163104⟩, ⟨7413110629, 31018150898⟩, ⟨47720675447, 200370326208⟩, ⟨55907560450, 234938326447⟩, ⟨1152081386, 4842200027⟩, ⟨68527787641, 288032343920⟩, ⟨68527787641, 288032343920⟩, ⟨1152081386, 4842200027⟩, ⟨55907560450, 234938326447⟩, ⟨47720675447, 200370326208⟩, ⟨7413110629, 31018150898⟩, ⟨24221185819, 100185163104⟩, ⟨48774512869, 200370326208⟩],
      [⟨53666752021, 220468108782⟩, ⟨53301295967, 220468108782⟩, ⟨9324127757, 39014283778⟩, ⟨23074458111, 96885399365⟩, ⟨17575790576, 73858111331⟩, ⟨38063611376, 159981423423⟩, ⟨26226554168, 110234054391⟩, ⟨26226554168, 110234054391⟩, ⟨38063611376, 159981423423⟩, ⟨17575790576, 73858111331⟩, ⟨23074458111, 96885399365⟩, ⟨9324127757, 39014283778⟩, ⟨53301295967, 220468108782⟩, ⟨53666752021, 220468108782⟩]
    ],
  [⟨0, 1⟩, ⟨3757740209, 14319807652⟩, ⟨41488375213, 168124329147⟩, ⟨57304488619, 233248237997⟩, ⟨44480266444, 181105007023⟩, ⟨67926771472, 276575196287⟩, ⟨42803313347, 174281092961⟩, ⟨23130121546, 94178299515⟩, ⟨42675497459, 173760686948⟩, ⟨41484936861, 168913113133⟩, ⟨42276531099, 172136226329⟩, ⟨40840628744, 166289700929⟩, ⟨12302701337, 50092581552⟩, ⟨61882064032, 251963552893⟩],
  [
      [⟨125164803260, 54823846969⟩, ⟨93873602444, 41117885227⟩, ⟨125164803256, 54823846969⟩, ⟨125164803257, 54823846969⟩, ⟨125164803256, 54823846969⟩, ⟨93873602444, 41117885227⟩, ⟨125164803257, 54823846969⟩, ⟨125164803257, 54823846969⟩, ⟨93873602444, 41117885227⟩, ⟨125164803256, 54823846969⟩, ⟨125164803257, 54823846969⟩, ⟨125164803256, 54823846969⟩, ⟨93873602444, 41117885227⟩, ⟨125164803260, 54823846969⟩],
      [⟨43167506416, 18410368389⟩, ⟨75434240219, 32218144681⟩, ⟨114837447949, 49094315705⟩, ⟨133929531403, 57276701656⟩, ⟨100436632528, 42957526241⟩, ⟨66955916453, 28638350828⟩, ⟨133910975605, 57276701656⟩, ⟨133910975605, 57276701656⟩, ⟨66955916453, 28638350828⟩, ⟨100436632528, 42957526241⟩, ⟨133929531403, 57276701656⟩, ⟨114837447949, 49094315705⟩, ⟨75434240219, 32218144681⟩, ⟨43167506416, 18410368389⟩],
      [⟨13579560997, 5778762800⟩, ⟨76745182274, 32691286697⟩, ⟨61443937247, 26195093151⟩, ⟨20474410476, 8731697717⟩, ⟨22964799609, 9794805827⟩, ⟨84919456554, 36220375715⟩, ⟨104515525675, 44578923957⟩, ⟨104515525675, 44578923957⟩, ⟨84919456554, 36220375715⟩, ⟨22964799609, 9794805827⟩, ⟨20474410476, 8731697717⟩, ⟨61443937247, 26195093151⟩, ⟨76745182274, 32691286697⟩, ⟨13579560997, 5778762800⟩],
      [⟨139413542156, 59312329521⟩, ⟨72148523366, 30721933181⟩, ⟨60077322785, 25601610984⟩, ⟨101431478110, 43238276329⟩, ⟨131652499499, 56126608697⟩, ⟨147816195743, 63019350116⟩, ⟨117020355955, 49890318841⟩, ⟨117020355955, 49890318841⟩, ⟨147816195743, 63019350116⟩, ⟨131652499499, 56126608697⟩, ⟨101431478110, 43238276329⟩, ⟨60077322785, 25601610984⟩, ⟨72148523366, 30721933181⟩, ⟨139413542156, 59312329521⟩],
      [⟨30185140984, 12841492563⟩, ⟨144729527200, 61624115679⟩, ⟨48206571321, 20541371893⟩, ⟨108430685169, 46218086758⟩, ⟨8046817339, 3430261712⟩, ⟨140175338158, 59756718233⟩, ⟨93449596917, 39837812156⟩, ⟨93449596917, 39837812156⟩, ⟨140175338158, 59756718233⟩, ⟨8046817339, 3430261712⟩, ⟨108430685169, 46218086758⟩, ⟨48206571321, 20541371893⟩, ⟨144729527200, 61624115679⟩, ⟨30185140984, 12841492563⟩],
      [⟨137739983765, 58597458047⟩, ⟨118300801852, 50370459861⟩, ⟨22963360948, 9784802169⟩, ⟨94559702683, 40304976122⟩, ⟨131548258007, 56076488517⟩, ⟨43848213055, 18692162839⟩, ⟨87695839785, 37384325678⟩, ⟨87695839785, 37384325678⟩, ⟨43848213055, 18692162839⟩, ⟨131548258007, 56076488517⟩, ⟨94559702683, 40304976122⟩, ⟨22963360948, 9784802169⟩, ⟨118300801852, 50370459861⟩, ⟨137739983765, 58597458047⟩],
      [⟨123346891692, 52474244461⟩, ⟨148275638528, 63133075367⟩, ⟨200526013, 85444866⟩, ⟨24946075390, 10632939009⟩, ⟨107711003320, 45914963903⟩, ⟨148098561874, 63133075367⟩, ⟨148097573611, 63133075367⟩, ⟨148097573611, 63133075367⟩, ⟨148098561874, 63133075367⟩, ⟨107711003320, 45914963903⟩, ⟨24946075390, 10632939009⟩, ⟨200526013, 85444866⟩, ⟨148275638528, 63133075367⟩, ⟨123346891692, 52474244461⟩],
      [⟨62096620462, 26417138991⟩, ⟨62043867883, 26417138991⟩, ⟨123994036847, 52834277982⟩, ⟨104383384119, 44492023564⟩, ⟨152545201557, 65026803671⟩, ⟨114405760244, 48770102753⟩, ⟨114404997239, 48770102753⟩, ⟨114404997239, 48770102753⟩, ⟨114405760244, 48770102753⟩, ⟨152545201557, 65026803671⟩, ⟨104383384119, 44492023564⟩, ⟨123994036847, 52834277982⟩, ⟨62043867883, 26417138991⟩, ⟨62096620462, 26417138991⟩],
      [⟨4754939734, 2022845885⟩, ⟨90267107834, 38434071815⟩, ⟨18039789804, 7686814363⟩, ⟨14573050273, 6211567162⟩, ⟨67299784843, 28688475140⟩, ⟨135997915225, 57974626846⟩, ⟨67998504176, 28987313423⟩, ⟨67998504176, 28987313423⟩, ⟨135997915225, 57974626846⟩, ⟨67299784843, 28688475140⟩, ⟨14573050273, 6211567162⟩, ⟨18039789804, 7686814363⟩, ⟨90267107834, 38434071815⟩, ⟨4754939734, 2022845885⟩],
      [⟨94284002811, 40110288295⟩, ⟨152818506326, 65067303613⟩, ⟨64783140519, 27604310624⟩, ⟨59365979241, 25303951405⟩, ⟨121894521644, 51961055291⟩, ⟨125700274908, 53584838269⟩, ⟨83799624491, 35723225513⟩, ⟨83799624491, 35723225513⟩, ⟨125700274908, 53584838269⟩, ⟨121894521644, 51961055291⟩, ⟨59365979241, 25303951405⟩, ⟨64783140519, 27604310624⟩, ⟨152818506326, 65067303613⟩, ⟨94284002811, 40110288295⟩],
      [⟨121357303627, 51627808221⟩, ⟨41633770180, 17726891963⟩, ⟨156008751033, 66475844863⟩, ⟨152972236898, 65202361245⟩, ⟨138617343222, 59089639879⟩, ⟨138613538233, 59089639879⟩, ⟨125832727571, 53641658897⟩, ⟨125832727571, 53641658897⟩, ⟨138613538233, 59089639879⟩, ⟨138617343222, 59089639879⟩, ⟨152972236898, 65202361245⟩, ⟨156008751033, 66475844863⟩, ⟨41633770180, 17726891963⟩, ⟨121357303627, 51627808221⟩],
      [⟨90039209955, 38304468878⟩, ⟨104019397453, 44289542140⟩, ⟨121264331001, 51671132497⟩, ⟨50039406163, 21328624716⟩, ⟨159093897201, 67818361402⟩, ⟨121211070586, 51671132497⟩, ⟨121210262359, 51671132497⟩, ⟨121210262359, 51671132497⟩, ⟨121211070586, 51671132497⟩, ⟨159093897201, 67818361402⟩, ⟨50039406163, 21328624716⟩, ⟨121264331001, 51671132497⟩, ⟨104019397453, 44289542140⟩, ⟨90039209955, 38304468878⟩],
      [⟨159687866410, 67934391151⟩, ⟨133481589470, 56834000439⟩, ⟨106287825829, 45289594100⟩, ⟨93797160289, 39979779620⟩, ⟨14487826308, 6175853741⟩, ⟨59760643073, 25475396681⟩, ⟨94620387273, 40336044746⟩, ⟨94620387273, 40336044746⟩, ⟨59760643073, 25475396681⟩, ⟨14487826308, 6175853741⟩, ⟨93797160289, 39979779620⟩, ⟨106287825829, 45289594100⟩, ⟨133481589470, 56834000439⟩, ⟨159687866410, 67934391151⟩]
    ],
  [⟨125164803260, 54823846969⟩, ⟨75581970608, 32218144681⟩, ⟨136392990698, 58014246149⟩, ⟨37048353456, 15754837529⟩, ⟨9756435389, 4148789905⟩, ⟨137800701713, 58597458047⟩, ⟨148467105408, 63133075367⟩, ⟨114690411715, 48770102753⟩, ⟨96409225669, 40996343269⟩, ⟨84008677198, 35723225513⟩, ⟨129504808644, 55069662103⟩, ⟨26204762091, 11143118219⟩, ⟨159758204410, 67934391151⟩],
  [
      [⟨951563613, 416797516⟩, ⟨78979779615, 34594193828⟩, ⟨60682474349, 26579730798⟩, ⟨19744944893, 8648548457⟩, ⟨92605415116, 40562403409⟩, ⟨64475128991, 28240963973⟩, ⟨78979779571, 34594193828⟩, ⟨78979779571, 34594193828⟩, ⟨64475128991, 28240963973⟩, ⟨92605415116, 40562403409⟩, ⟨19744944893, 8648548457⟩, ⟨60682474349, 26579730798⟩, ⟨78979779615, 34594193828⟩, ⟨951563613, 416797516⟩],
      [⟨93590187959, 40470841220⟩, ⟨4667657434, 2023542061⟩, ⟨152317365395, 66076728049⟩, ⟨106597566847, 46252389965⟩, ⟨109357728409, 47452893280⟩, ⟨152274771804, 66076728049⟩, ⟨93265244537, 40470841220⟩, ⟨93265244537, 40470841220⟩, ⟨152274771804, 66076728049⟩, ⟨109357728409, 47452893280⟩, ⟨106597566847, 46252389965⟩, ⟨152317365395, 66076728049⟩, ⟨4667657434, 2023542061⟩, ⟨93590187959, 40470841220⟩],
      [⟨43604157336, 18835121995⟩, ⟨26095664675, 11301073197⟩, ⟨35483180480, 15376048487⟩, ⟨130371895229, 56505365985⟩, ⟨152854614239, 66253703185⟩, ⟨106420891414, 46128145461⟩, ⟨32590324205, 14126341496⟩, ⟨32590324205, 14126341496⟩, ⟨106420891414, 46128145461⟩, ⟨152854614239, 66253703185⟩, ⟨130371895229, 56505365985⟩, ⟨35483180480, 15376048487⟩, ⟨26095664675, 11301073197⟩, ⟨43604157336, 18835121995⟩],
      [⟨16918808112, 7307290495⟩, ⟨33751915569, 14614580990⟩, ⟨536430121, 232414492⟩, ⟨10117601413, 4384374297⟩, ⟨8627212287, 3738741085⟩, ⟨20647229667, 8947957942⟩, ⟨16861350764, 7307290495⟩, ⟨16861350764, 7307290495⟩, ⟨20647229667, 8947957942⟩, ⟨8627212287, 3738741085⟩, ⟨10117601413, 4384374297⟩, ⟨536430121, 232414492⟩, ⟨33751915569, 14614580990⟩, ⟨16918808112, 7307290495⟩],
      [⟨83682047939, 36141836392⟩, ⟨111294048637, 48189115189⟩, ⟨103772014939, 44959057834⟩, ⟨127093974159, 55073274502⟩, ⟨149011896356, 64574546483⟩, ⟨103745590969, 44959057834⟩, ⟨127084185697, 55073274502⟩, ⟨127084185697, 55073274502⟩, ⟨103745590969, 44959057834⟩, ⟨149011896356, 64574546483⟩, ⟨127093974159, 55073274502⟩, ⟨103772014939, 44959057834⟩, ⟨111294048637, 48189115189⟩, ⟨83682047939, 36141836392⟩],
      [⟨90354206496, 39023351395⟩, ⟨18025182825, 7804670279⟩, ⟨12255054535, 5309450994⟩, ⟨102920858763, 44598115880⟩, ⟨105586291322, 45755681705⟩, ⟨147023336005, 63713411928⟩, ⟨18009769070, 7804670279⟩, ⟨18009769070, 7804670279⟩, ⟨147023336005, 63713411928⟩, ⟨105586291322, 45755681705⟩, ⟨102920858763, 44598115880⟩, ⟨12255054535, 5309450994⟩, ⟨18025182825, 7804670279⟩, ⟨90354206496, 39023351395⟩],
      [⟨36728267094, 15862668751⟩, ⟨146541894195, 63450675004⟩, ⟨55180623746, 23906744881⟩, ⟨102982231741, 44624650552⟩, ⟨120742011146, 52323320111⟩, ⟨84063439654, 36429325533⟩, ⟨102974343167, 44624650552⟩, ⟨102974343167, 44624650552⟩, ⟨84063439654, 36429325533⟩, ⟨120742011146, 52323320111⟩, ⟨102982231741, 44624650552⟩, ⟨55180623746, 23906744881⟩, ⟨146541894195, 63450675004⟩, ⟨36728267094, 15862668751⟩],
      [⟨149582318282, 64603492317⟩, ⟨16578267071, 7178165813⟩, ⟨121730264328, 52739049451⟩, ⟨149088308401, 64603492317⟩, ⟨87399652017, 37874461391⟩, ⟨121699404274, 52739049451⟩, ⟨7098899578, 3076356777⟩, ⟨7098899578, 3076356777⟩, ⟨121699404274, 52739049451⟩, ⟨87399652017, 37874461391⟩, ⟨149088308401, 64603492317⟩, ⟨121730264328, 52739049451⟩, ⟨16578267071, 7178165813⟩, ⟨149582318282, 64603492317⟩],
      [⟨24335177153, 10510181842⟩, ⟨145642171381, 63061091052⟩, ⟨30788398085, 13338924166⟩, ⟨145528849861, 63061091052⟩, ⟨85313000137, 36970212796⟩, ⟨39597950594, 17159970151⟩, ⟨145517705893, 63061091052⟩, ⟨145517705893, 63061091052⟩, ⟨39597950594, 17159970151⟩, ⟨85313000137, 36970212796⟩, ⟨145528849861, 63061091052⟩, ⟨30788398085, 13338924166⟩, ⟨145642171381, 63061091052⟩, ⟨24335177153, 10510181842⟩],
      [⟨76701407584, 33126766611⟩, ⟨105197983479, 45549304090⟩, ⟨36137718366, 15656491067⟩, ⟨21023226225, 9109860818⟩, ⟨20540652303, 8901249232⟩, ⟨42902661999, 18592083142⟩, ⟨52554040953, 22774652045⟩, ⟨52554040953, 22774652045⟩, ⟨42902661999, 18592083142⟩, ⟨20540652303, 8901249232⟩, ⟨21023226225, 9109860818⟩, ⟨36137718366, 15656491067⟩, ⟨105197983479, 45549304090⟩, ⟨76701407584, 33126766611⟩],
      [⟨12430141053, 5368485322⟩, ⟨74392420603, 32210911932⟩, ⟨121387960270, 52590744441⟩, ⟨151323879813, 65572213576⟩, ⟨118280274115, 51256512247⟩, ⟨82349520794, 35686576585⟩, ⟨10087486153, 4371480905⟩, ⟨10087486153, 4371480905⟩, ⟨82349520794, 35686576585⟩, ⟨118280274115, 51256512247⟩, ⟨151323879813, 65572213576⟩, ⟨121387960270, 52590744441⟩, ⟨74392420603, 32210911932⟩, ⟨12430141053, 5368485322⟩],
      [⟨153685199704, 66375492841⟩, ⟨153296919802, 66375492841⟩, ⟨125069195630, 54185621763⟩, ⟨87530081581, 37928853052⟩, ⟨21324688917, 9241009849⟩, ⟨103927265015, 45037399907⟩, ⟨127306733136, 55169240803⟩, ⟨127306733136, 55169240803⟩, ⟨103927265015, 45037399907⟩, ⟨21324688917, 9241009849⟩, ⟨87530081581, 37928853052⟩, ⟨125069195630, 54185621763⟩, ⟨153296919802, 66375492841⟩, ⟨153685199704, 66375492841⟩],
      [⟨90925319285, 39269968027⟩, ⟨20879562560, 9040568179⟩, ⟨83462616279, 36159773266⟩, ⟨129872560613, 56276849941⟩, ⟨97845183938, 42401008139⟩, ⟨15138250735, 6560236643⟩, ⟨83446876119, 36162272716⟩, ⟨83446876119, 36162272716⟩, ⟨15138250735, 6560236643⟩, ⟨97845183938, 42401008139⟩, ⟨129872560613, 56276849941⟩, ⟨83462616279, 36159773266⟩, ⟨20879562560, 9040568179⟩, ⟨90925319285, 39269968027⟩]
    ],
  [
      [⟨951563613, 416797516⟩, ⟨78979779615, 34594193828⟩, ⟨60682474349, 26579730798⟩, ⟨19744944893, 8648548457⟩, ⟨92605415116, 40562403409⟩, ⟨64475128991, 28240963973⟩, ⟨78979779571, 34594193828⟩, ⟨78979779571, 34594193828⟩, ⟨64475128991, 28240963973⟩, ⟨92605415116, 40562403409⟩, ⟨19744944893, 8648548457⟩, ⟨60682474349, 26579730798⟩, ⟨78979779615, 34594193828⟩, ⟨951563613, 416797516⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩]
    ],
  [
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨43354433284, 157255989147⟩, ⟨42168960521, 152956020695⟩, ⟨38399579933, 139283654847⟩, ⟨56225280699, 203941360925⟩, ⟨13185059486, 47825087613⟩, ⟨34424623418, 124865620265⟩, ⟨56225280699, 203941360925⟩, ⟨56225280699, 203941360925⟩, ⟨34424623418, 124865620265⟩, ⟨13185059486, 47825087613⟩, ⟨56225280699, 203941360925⟩, ⟨38399579933, 139283654847⟩, ⟨42168960521, 152956020695⟩, ⟨43354433284, 157255989147⟩],
      [⟨24252029201, 85460617428⟩, ⟨63580982585, 224334120751⟩, ⟨13168807205, 46510506549⟩, ⟨2150028722, 7596499327⟩, ⟨49625712163, 175357578774⟩, ⟨57583582273, 203483466152⟩, ⟨56429919366, 199408107337⟩, ⟨56429919366, 199408107337⟩, ⟨57583582273, 203483466152⟩, ⟨49625712163, 175357578774⟩, ⟨2150028722, 7596499327⟩, ⟨13168807205, 46510506549⟩, ⟨63580982585, 224334120751⟩, ⟨24252029201, 85460617428⟩],
      [⟨54547171766, 191759035793⟩, ⟨60224978605, 211876613208⟩, ⟨65601734927, 230991504248⟩, ⟨32132354817, 113182607768⟩, ⟨2535492421, 8931996628⟩, ⟨6044190303, 21293044013⟩, ⟨51257542352, 180576240311⟩, ⟨51257542352, 180576240311⟩, ⟨6044190303, 21293044013⟩, ⟨2535492421, 8931996628⟩, ⟨32132354817, 113182607768⟩, ⟨65601734927, 230991504248⟩, ⟨60224978605, 211876613208⟩, ⟨54547171766, 191759035793⟩],
      [⟨56579231593, 198848656578⟩, ⟨43932545698, 154496085127⟩, ⟨62053068955, 218394548204⟩, ⟨12352089824, 43487786925⟩, ⟨41014057364, 144413155779⟩, ⟨34440814636, 121271972683⟩, ⟨35625835143, 125445539206⟩, ⟨35625835143, 125445539206⟩, ⟨34440814636, 121271972683⟩, ⟨41014057364, 144413155779⟩, ⟨12352089824, 43487786925⟩, ⟨62053068955, 218394548204⟩, ⟨43932545698, 154496085127⟩, ⟨56579231593, 198848656578⟩],
      [⟨12622905999, 44361455800⟩, ⟨60539673479, 212883001760⟩, ⟨56437465648, 198613714953⟩, ⟨38874779295, 136853358271⟩, ⟨54122431557, 190550985703⟩, ⟨41026062778, 144446338145⟩, ⟨22335615502, 78640762555⟩, ⟨22335615502, 78640762555⟩, ⟨41026062778, 144446338145⟩, ⟨54122431557, 190550985703⟩, ⟨38874779295, 136853358271⟩, ⟨56437465648, 198613714953⟩, ⟨60539673479, 212883001760⟩, ⟨12622905999, 44361455800⟩],
      [⟨55973610023, 196709765440⟩, ⟨64116045343, 225455999278⟩, ⟨45154104334, 158902860063⟩, ⟨43925642945, 154631425287⟩, ⟨41795678742, 147148947721⟩, ⟨16165978189, 56916802288⟩, ⟨40736814161, 143426249540⟩, ⟨40736814161, 143426249540⟩, ⟨16165978189, 56916802288⟩, ⟨41795678742, 147148947721⟩, ⟨43925642945, 154631425287⟩, ⟨45154104334, 158902860063⟩, ⟨64116045343, 225455999278⟩, ⟨55973610023, 196709765440⟩],
      [⟨50938161101, 179013192278⟩, ⟨61249409866, 215375246959⟩, ⟨42610310783, 149950428023⟩, ⟨19325087524, 68029844729⟩, ⟨1930965169, 6798271996⟩, ⟨62438339437, 219830600215⟩, ⟨43022386586, 151472701157⟩, ⟨43022386586, 151472701157⟩, ⟨62438339437, 219830600215⟩, ⟨1930965169, 6798271996⟩, ⟨19325087524, 68029844729⟩, ⟨42610310783, 149950428023⟩, ⟨61249409866, 215375246959⟩, ⟨50938161101, 179013192278⟩],
      [⟨20629929109, 72500220655⟩, ⟨20617960144, 72500220655⟩, ⟨56761871152, 199751205005⟩, ⟨9755523125, 34342209784⟩, ⟨37611246195, 132416306276⟩, ⟨19639124551, 69144647887⟩, ⟨48877858929, 172088435842⟩, ⟨48877858929, 172088435842⟩, ⟨19639124551, 69144647887⟩, ⟨37611246195, 132416306276⟩, ⟨9755523125, 34342209784⟩, ⟨56761871152, 199751205005⟩, ⟨20617960144, 72500220655⟩, ⟨20629929109, 72500220655⟩],
      [⟨66613771402, 234102243179⟩, ⟨39528980824, 138998206887⟩, ⟨50128779381, 176408607268⟩, ⟨31907030388, 112321783343⟩, ⟨751171716, 2644617695⟩, ⟨60768806606, 213952358283⟩, ⟨18609784573, 65521040284⟩, ⟨18609784573, 65521040284⟩, ⟨60768806606, 213952358283⟩, ⟨751171716, 2644617695⟩, ⟨31907030388, 112321783343⟩, ⟨50128779381, 176408607268⟩, ⟨39528980824, 138998206887⟩, ⟨66613771402, 234102243179⟩],
      [⟨43366523007, 152403923338⟩, ⟨18126484087, 63739278607⟩, ⟨26412000677, 92946689940⟩, ⟨45064552533, 158639982311⟩, ⟨17344898590, 61065430357⟩, ⟨60854992097, 214255788938⟩, ⟨39757179617, 139976454980⟩, ⟨39757179617, 139976454980⟩, ⟨60854992097, 214255788938⟩, ⟨17344898590, 61065430357⟩, ⟨45064552533, 158639982311⟩, ⟨26412000677, 92946689940⟩, ⟨18126484087, 63739278607⟩, ⟨43366523007, 152403923338⟩],
      [⟨45229859232, 158952286021⟩, ⟨46563259637, 163733272745⟩, ⟨23738902504, 83539767535⟩, ⟨34826265465, 122598312601⟩, ⟨46252939333, 162840711359⟩, ⟨116305093, 409482253⟩, ⟨45835706803, 161377637011⟩, ⟨45835706803, 161377637011⟩, ⟨116305093, 409482253⟩, ⟨46252939333, 162840711359⟩, ⟨34826265465, 122598312601⟩, ⟨23738902504, 83539767535⟩, ⟨46563259637, 163733272745⟩, ⟨45229859232, 158952286021⟩],
      [⟨7779438539, 27339451406⟩, ⟨35959029819, 126444962752⟩, ⟨57034908532, 200712016615⟩, ⟨65895582475, 231971102837⟩, ⟨38282973255, 134781198298⟩, ⟨35537554285, 125119179189⟩, ⟨43531954415, 153266621519⟩, ⟨43531954415, 153266621519⟩, ⟨35537554285, 125119179189⟩, ⟨38282973255, 134781198298⟩, ⟨65895582475, 231971102837⟩, ⟨57034908532, 200712016615⟩, ⟨35959029819, 126444962752⟩, ⟨7779438539, 27339451406⟩],
      [⟨20407100078, 71717119175⟩, ⟨38583967133, 135675192309⟩, ⟨64052201895, 225406631452⟩, ⟨27490660439, 96774906275⟩, ⟨63984106690, 225266060489⟩, ⟨40834448039, 143768267743⟩, ⟨44549435045, 156848951291⟩, ⟨44549435045, 156848951291⟩, ⟨40834448039, 143768267743⟩, ⟨63984106690, 225266060489⟩, ⟨27490660439, 96774906275⟩, ⟨64052201895, 225406631452⟩, ⟨38583967133, 135675192309⟩, ⟨20407100078, 71717119175⟩]
    ],
  [⟨0, 1⟩, ⟨43354433284, 157255989147⟩, ⟨63699567346, 224334120751⟩, ⟨53507144374, 187999054699⟩, ⟨45110076467, 158457523210⟩, ⟨55299563217, 194242957235⟩, ⟨11200449441, 39341953088⟩, ⟨61316309771, 215375246959⟩, ⟨42868680568, 150577381361⟩, ⟨52762862148, 185330942515⟩, ⟨48303818229, 169668430280⟩, ⟨1574016753, 5528775166⟩, ⟨45285326804, 159065899089⟩, ⟨8167013039, 28686847670⟩],
  [
      [⟨85892216527, 36540255470⟩, ⟨81918376475, 34879334767⟩, ⟨50023430153, 21315149024⟩, ⟨91442817201, 38976272501⟩, ⟨50595750915, 21567897827⟩, ⟨50594362085, 21567897827⟩, ⟨57821742543, 24649026088⟩, ⟨57821742543, 24649026088⟩, ⟨50594362085, 21567897827⟩, ⟨50595750915, 21567897827⟩, ⟨91442817201, 38976272501⟩, ⟨50023430153, 21315149024⟩, ⟨81918376475, 34879334767⟩, ⟨85892216527, 36540255470⟩],
      [⟨113879819785, 47325675877⟩, ⟨151600646399, 63100901169⟩, ⟨40998283791, 17089827400⟩, ⟨17610293594, 7345078443⟩, ⟨50420318122, 21033633723⟩, ⟨133103212893, 55528793029⟩, ⟨37961272314, 15837088921⟩, ⟨37961272314, 15837088921⟩, ⟨133103212893, 55528793029⟩, ⟨50420318122, 21033633723⟩, ⟨17610293594, 7345078443⟩, ⟨40998283791, 17089827400⟩, ⟨151600646399, 63100901169⟩, ⟨113879819785, 47325675877⟩],
      [⟨786024748, 326014493⟩, ⟨18383768977, 7633323715⟩, ⟨94150813764, 39145476799⟩, ⟨20668189523, 8598234286⟩, ⟨94518097379, 39327906050⟩, ⟨84949557176, 35348296509⟩, ⟨52276034949, 21752797852⟩, ⟨52276034949, 21752797852⟩, ⟨84949557176, 35348296509⟩, ⟨94518097379, 39327906050⟩, ⟨20668189523, 8598234286⟩, ⟨94150813764, 39145476799⟩, ⟨18383768977, 7633323715⟩, ⟨786024748, 326014493⟩],
      [⟨94302013740, 39104188771⟩, ⟨121993420119, 50636869444⟩, ⟨121837706587, 50636869444⟩, ⟨96401066661, 40087521643⟩, ⟨83038435489, 34536941723⟩, ⟨45409428243, 18887390005⟩, ⟨121090396746, 50366373347⟩, ⟨121090396746, 50366373347⟩, ⟨45409428243, 18887390005⟩, ⟨83038435489, 34536941723⟩, ⟨96401066661, 40087521643⟩, ⟨121837706587, 50636869444⟩, ⟨121993420119, 50636869444⟩, ⟨94302013740, 39104188771⟩],
      [⟨154149165391, 63918605448⟩, ⟨99000443780, 41090532073⟩, ⟨43257981825, 17977107782⟩, ⟨47785035412, 19869434917⟩, ⟨94928666337, 39479138659⟩, ⟨110457101339, 45939361348⟩, ⟨56644011924, 23558646845⟩, ⟨56644011924, 23558646845⟩, ⟨110457101339, 45939361348⟩, ⟨94928666337, 39479138659⟩, ⟨47785035412, 19869434917⟩, ⟨43257981825, 17977107782⟩, ⟨99000443780, 41090532073⟩, ⟨154149165391, 63918605448⟩],
      [⟨18980691084, 7870365035⟩, ⟨108805431893, 45159611787⟩, ⟨134291784973, 55808042975⟩, ⟨130150548085, 54116890158⟩, ⟨107216280331, 44588622506⟩, ⟨163642272370, 68058094177⟩, ⟨100625639767, 41850239362⟩, ⟨100625639767, 41850239362⟩, ⟨163642272370, 68058094177⟩, ⟨107216280331, 44588622506⟩, ⟨130150548085, 54116890158⟩, ⟨134291784973, 55808042975⟩, ⟨108805431893, 45159611787⟩, ⟨18980691084, 7870365035⟩],
      [⟨9338737152, 3872311931⟩, ⟨91862509437, 38127379013⟩, ⟨99392342171, 41304660598⟩, ⟨132450102705, 55072880797⟩, ⟨124180435069, 51643434007⟩, ⟨108652640300, 45188004757⟩, ⟨162977082146, 67782007135⟩, ⟨162977082146, 67782007135⟩, ⟨108652640300, 45188004757⟩, ⟨124180435069, 51643434007⟩, ⟨132450102705, 55072880797⟩, ⟨99392342171, 41304660598⟩, ⟨91862509437, 38127379013⟩, ⟨9338737152, 3872311931⟩],
      [⟨9338737152, 3872311931⟩, ⟨91862509437, 38127379013⟩, ⟨99392342171, 41304660598⟩, ⟨132450102705, 55072880797⟩, ⟨124180435069, 51643434007⟩, ⟨108652640300, 45188004757⟩, ⟨162977082146, 67782007135⟩, ⟨162977082146, 67782007135⟩, ⟨108652640300, 45188004757⟩, ⟨124180435069, 51643434007⟩, ⟨132450102705, 55072880797⟩, ⟨99392342171, 41304660598⟩, ⟨91862509437, 38127379013⟩, ⟨9338737152, 3872311931⟩],
      [⟨18980691084, 7870365035⟩, ⟨108805431893, 45159611787⟩, ⟨134291784973, 55808042975⟩, ⟨130150548085, 54116890158⟩, ⟨107216280331, 44588622506⟩, ⟨163642272370, 68058094177⟩, ⟨100625639767, 41850239362⟩, ⟨100625639767, 41850239362⟩, ⟨163642272370, 68058094177⟩, ⟨107216280331, 44588622506⟩, ⟨130150548085, 54116890158⟩, ⟨134291784973, 55808042975⟩, ⟨108805431893, 45159611787⟩, ⟨18980691084, 7870365035⟩],
      [⟨154149165391, 63918605448⟩, ⟨99000443780, 41090532073⟩, ⟨43257981825, 17977107782⟩, ⟨47785035412, 19869434917⟩, ⟨94928666337, 39479138659⟩, ⟨110457101339, 45939361348⟩, ⟨56644011924, 23558646845⟩, ⟨56644011924, 23558646845⟩, ⟨110457101339, 45939361348⟩, ⟨94928666337, 39479138659⟩, ⟨47785035412, 19869434917⟩, ⟨43257981825, 17977107782⟩, ⟨99000443780, 41090532073⟩, ⟨154149165391, 63918605448⟩],
      [⟨94302013740, 39104188771⟩, ⟨121993420119, 50636869444⟩, ⟨121837706587, 50636869444⟩, ⟨96401066661, 40087521643⟩, ⟨83038435489, 34536941723⟩, ⟨45409428243, 18887390005⟩, ⟨121090396746, 50366373347⟩, ⟨121090396746, 50366373347⟩, ⟨45409428243, 18887390005⟩, ⟨83038435489, 34536941723⟩, ⟨96401066661, 40087521643⟩, ⟨121837706587, 50636869444⟩, ⟨121993420119, 50636869444⟩, ⟨94302013740, 39104188771⟩],
      [⟨786024748, 326014493⟩, ⟨18383768977, 7633323715⟩, ⟨94150813764, 39145476799⟩, ⟨20668189523, 8598234286⟩, ⟨94518097379, 39327906050⟩, ⟨84949557176, 35348296509⟩, ⟨52276034949, 21752797852⟩, ⟨52276034949, 21752797852⟩, ⟨84949557176, 35348296509⟩, ⟨94518097379, 39327906050⟩, ⟨20668189523, 8598234286⟩, ⟨94150813764, 39145476799⟩, ⟨18383768977, 7633323715⟩, ⟨786024748, 326014493⟩],
      [⟨113879819785, 47325675877⟩, ⟨151600646399, 63100901169⟩, ⟨40998283791, 17089827400⟩, ⟨17610293594, 7345078443⟩, ⟨50420318122, 21033633723⟩, ⟨133103212893, 55528793029⟩, ⟨37961272314, 15837088921⟩, ⟨37961272314, 15837088921⟩, ⟨133103212893, 55528793029⟩, ⟨50420318122, 21033633723⟩, ⟨17610293594, 7345078443⟩, ⟨40998283791, 17089827400⟩, ⟨151600646399, 63100901169⟩, ⟨113879819785, 47325675877⟩],
      [⟨85892216527, 36540255470⟩, ⟨81918376475, 34879334767⟩, ⟨50023430153, 21315149024⟩, ⟨91442817201, 38976272501⟩, ⟨50595750915, 21567897827⟩, ⟨50594362085, 21567897827⟩, ⟨57821742543, 24649026088⟩, ⟨57821742543, 24649026088⟩, ⟨50594362085, 21567897827⟩, ⟨50595750915, 21567897827⟩, ⟨91442817201, 38976272501⟩, ⟨50023430153, 21315149024⟩, ⟨81918376475, 34879334767⟩, ⟨85892216527, 36540255470⟩]
    ],
  [⟨123386737923, 52468059136⟩, ⟨151975027781, 63100901169⟩, ⟨158596530588, 65724521789⟩, ⟨31003779667, 12845820466⟩, ⟨14692780043, 6087486233⟩, ⟨105717193228, 43800292369⟩, ⟨37385181613, 15489247724⟩, ⟨37385181613, 15489247724⟩, ⟨105717193228, 43800292369⟩, ⟨14692780043, 6087486233⟩, ⟨31003779667, 12845820466⟩, ⟨158596530588, 65724521789⟩, ⟨151975027781, 63100901169⟩, ⟨123386737923, 52468059136⟩],
  [
      [⟨64012372687, 27646466886⟩, ⟨31925323912, 13823233443⟩, ⟨128229769631, 55554925096⟩, ⟨550564537, 238572626⟩, ⟨92066154871, 39896677841⟩, ⟨146511158312, 63491342967⟩, ⟨44867573803, 19443669019⟩, ⟨44867573803, 19443669019⟩, ⟨146511158312, 63491342967⟩, ⟨92066154871, 39896677841⟩, ⟨550564537, 238572626⟩, ⟨128229769631, 55554925096⟩, ⟨31925323912, 13823233443⟩, ⟨64012372687, 27646466886⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩, ⟨0, 1⟩],
      [⟨64012372687, 27646466886⟩, ⟨31925323912, 13823233443⟩, ⟨128229769631, 55554925096⟩, ⟨550564537, 238572626⟩, ⟨92066154871, 39896677841⟩, ⟨146511158312, 63491342967⟩, ⟨44867573803, 19443669019⟩, ⟨44867573803, 19443669019⟩, ⟨146511158312, 63491342967⟩, ⟨92066154871, 39896677841⟩, ⟨550564537, 238572626⟩, ⟨128229769631, 55554925096⟩, ⟨31925323912, 13823233443⟩, ⟨64012372687, 27646466886⟩]
    ]
⟩

def cw_ball_14_25_n16_r_1_250 : CertWitness := ⟨
  14, 25, 14, 1, 250, 1160, 7,
  ⟨4, 125⟩, ⟨382823004, 3990493963⟩, ⟨3979280249, 28340139438⟩,
  ⟨21, 500⟩, ⟨3252547923, 25487234576⟩, ⟨2735160788, 14633174867⟩,
  ⟨13354638848, 412789234651⟩, ⟨36707195282, 179546458299⟩,
  ⟨56005556705, 1626699401909⟩, ⟨6671401309, 29580701579⟩,
  ⟨2519533322, 94010067179⟩, ⟨48258616691, 309512148715⟩,
  ⟨41149603143, 1275832658549⟩, ⟨5144010569, 21164164300⟩,
  ⟨36363687241, 1058622514010⟩, ⟨47569666049, 167212499626⟩,
  ⟨430003551, 3060595964⟩, ⟨4080884809, 4093036694⟩, false, sq_ball_14_25_n16_r_1_250
⟩

theorem cert_ball_14_25_n16_r_1_250_ok : verifyFullCert cw_ball_14_25_n16_r_1_250 = true := by decide +kernel
#print axioms cert_ball_14_25_n16_r_1_250_ok

end YM4D.CellsCarbonQ12

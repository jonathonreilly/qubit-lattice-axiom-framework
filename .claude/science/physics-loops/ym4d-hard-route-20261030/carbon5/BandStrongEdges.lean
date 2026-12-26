import Init

/-!
Kernel-checked integer certificates for `library/gap-band-carbon.md` (Carbon Run 5).

Uses only `import Init`, pure `Nat` arithmetic, and `decide +kernel`
(definitional kernel reduction only; modeled directly on `lean/strongedge/BigBlockEdge.lean`).

What this file kernel-checks:
1. `besselEnclosures_valid`: certified `K = 64` rational Taylor/interval upper bounds `(cs, cc)`
   for `Lemma 2L-J(1)` (`Row 1840` / `Check 1871`) at `beta = 12/25 = 0.480`, `beta = 63/125 = 0.504`,
   `beta = 5041/10000 = 0.5041`, and the `beta' = 51/100` Section 2 walk majorant `(csAbs, ccAbs)`.
2. `section2Majorant_valid`: all coarse walk-majorant inequalities at
   `beta' = 51/100`, plus `(85/84)^60 > 2` (`beta = 63/125`) and `(5100/5041)^60 > 2` (`beta = 5041/10000`).
3. `bandStrongEdge_504` (`beta = 63/125 = 0.504`, `N >= 2^34`) and `bandStrongEdge_5041`
   (`beta = 5041/10000 = 0.5041`, `N >= 2^40`): full `V_4`-covariant 2L-sub-blocked nested-square
   interior and finite-square contraction certificates (`q_circ + eps_fin < 1`), moving the bare 4D
   `SU(2)` strong-coupling height edge strictly past `0.502124603354...` AND strictly past Row 1854's
   1-link policy ceiling `0.502124603356`.
4. `slab3DObstruction_valid`: Perron root bracket `7543569/10^6 < lam_max < 7543570/10^6` for the
   3D cubic front polynomial `lam^3 - 10 lam^2 + 18 lam + 4 = 0` (`Theorem 2.5`).
5. `ternaryStripAndU1Scheme_valid`: exact rational coercivity check at `t = 5/64` (`10x` wider strip
   than Row 1880's `t = 1/128`) and 4D `U(1)` bare scheme-shift check `239/1296 > 1/16` (`Part IV`).
-/

namespace Carbon5.BandStrongEdges

set_option maxRecDepth 8192
set_option maxHeartbeats 0

-- ============================================================================
-- 1. Pure-Nat Certified Bessel / Exponential Enclosures for Lemma 2L-J(1)
-- ============================================================================

def d30 : Nat := 10^30
def d15 : Nat := 10^15
def sqrt1Over12Hi : Nat := 288675134594812882254574390251

def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b

def fact : Nat → Nat
  | 0 => 1
  | k + 1 => (k + 1) * fact k

def besselSteps : Nat → Nat → Nat → Nat → Nat → Nat → Nat → Nat → Nat → (Nat × Nat)
  | 0, _, _, _, _, loS, hiS, _, tHi => (loS, hiS + 2 * tHi)
  | rem + 1, k, n, xN, xD, loS, hiS, tLo, tHi =>
    let stepDen := 4 * xD * xD * (k + 1) * (k + 1 + n)
    let nextLo := (tLo * xN * xN) / stepDen
    let nextHi := ceilDiv (tHi * xN * xN) stepDen
    besselSteps rem (k + 1) n xN xD (loS + tLo) (hiS + tHi) nextLo nextHi

def besselLoHi (n xN xD terms : Nat) : (Nat × Nat) × Bool :=
  let numP := xN ^ n
  let denP := ((2 * xD) ^ n) * fact n
  let tailOK := decide (2 * xN * xN < 4 * xD * xD * terms * (terms + n))
  let tLo0 := (d30 * numP) / denP
  let tHi0 := ceilDiv (d30 * numP) denP
  (besselSteps terms 0 n xN xD 0 0 tLo0 tHi0, tailOK)

def expSteps : Nat → Nat → Nat → Nat → Nat → Nat
  | 0, _, _, hiS, tHi => hiS + 2 * tHi
  | rem + 1, k, uD30, hiS, tHi =>
    let nextHi := ceilDiv (tHi * uD30) (d30 * (k + 1))
    expSteps rem (k + 1) uD30 (hiS + tHi) nextHi

def expHiD30 (uD30 terms : Nat) : Nat × Bool :=
  (expSteps terms 0 uD30 0 d30, decide (uD30 ≤ d30))

def check2LInterval (bN bD q2 csCap15 ccCap15 : Nat) : Bool :=
  let maCap := ceilDiv d30 48
  let aCap := d30 / 4
  let rpN := 5 * (q2 + 1) * bN
  let rpD := 64 * bD
  let rloN := (5 * q2 - 64) * bN
  let rloD := 64 * bD
  let b1 := if 5 * q2 ≤ 64 then ((1, 1), true) else besselLoHi 1 rloN rloD 16
  let b2 := if 5 * q2 ≤ 64 then ((0, 0), true) else besselLoHi 2 rloN rloD 16
  let l1 := b1.1.1
  let h2 := b2.1.2
  let aRlo :=
    if 5 * q2 ≤ 64 then aCap
    else min aCap (ceilDiv (d30 * h2 * rloD) (rloN * l1))
  let t1 :=
    if 5 * q2 ≤ 64 then d30
    else ceilDiv (rloN * rloN * aRlo * aRlo) (rloD * rloD * d30)
  let branchOK :=
    if 5 * q2 ≤ 64 then true
    else b1.2 && b2.2 && decide (0 < l1 ∧ d30 ≤ t1 + 4 * aRlo)
  let numMa := t1 + 4 * aRlo - d30
  let maVal :=
    if 5 * q2 ≤ 64 then maCap
    else min maCap (ceilDiv (numMa * rloD * rloD) (rloN * rloN))
  let epsHi := ceilDiv (rpN * rpN * bN * bN * maVal) (4 * rpD * rpD * bD * bD)
  let re2 := expHiD30 (2 * epsHi) 16
  let e2Hi := re2.1
  let expOK := re2.2
  let geOK := decide (d30 ≤ e2Hi)
  let cmHi := ceilDiv (e2Hi + d30) 2
  let drHi := ceilDiv (e2Hi - d30) 2
  let drSq := ceilDiv (drHi * drHi) d30
  let a11Hi := ceilDiv cmHi 4 + ceilDiv ((drHi + drSq) * sqrt1Over12Hi) d30
  let csQ := ceilDiv (bN * a11Hi) bD
  let ccQ := ceilDiv (bN * ceilDiv (csQ * aRlo) d30) bD
  branchOK && expOK && geOK &&
    decide (ceilDiv csQ d15 ≤ csCap15 ∧ ceilDiv ccQ d15 ≤ ccCap15)

def checkAll64 : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _, _ => true
  | rem + 1, bN, bD, csCap15, ccCap15 =>
    check2LInterval bN bD rem csCap15 ccCap15 && checkAll64 rem bN bD csCap15 ccCap15

def cs480Num : Nat := 121215947920790
def cc480Num : Nat := 14410568872920

def cs504Num : Nat := 127499874001858
def cc504Num : Nat := 15890316114890
def x504Num  : Nat := 126000000000000

def cs5041Num : Nat := 127526146741150
def cc5041Num : Nat := 15896634384474
def x5041Num  : Nat := 126025000000000

def csAbsNum : Nat := 129953077407000
def ccAbsNum : Nat := 16569017370000

def checkAbsMajorant51 : Bool :=
  let bN := 51
  let bD := 100
  let rpN := 5 * bN
  let rpD := bD
  let maCap := ceilDiv d30 48
  let epsHi := ceilDiv (rpN * rpN * bN * bN * maCap) (4 * rpD * rpD * bD * bD)
  let re2 := expHiD30 (2 * epsHi) 16
  let e2Hi := re2.1
  let expOK := re2.2
  let geOK := decide (d30 ≤ e2Hi)
  let cmHi := ceilDiv (e2Hi + d30) 2
  let drHi := ceilDiv (e2Hi - d30) 2
  let drSq := ceilDiv (drHi * drHi) d30
  let a11Hi := ceilDiv cmHi 4 + ceilDiv ((drHi + drSq) * sqrt1Over12Hi) d30
  let csHi15 := ceilDiv (ceilDiv (bN * a11Hi) bD) d15
  let ccHi15 := ceilDiv (bN * csAbsNum) (4 * bD)
  expOK && geOK && decide (12 * sqrt1Over12Hi * sqrt1Over12Hi ≥ d30 * d30 ∧
    csHi15 ≤ csAbsNum ∧ ccHi15 ≤ ccAbsNum)

def besselEnclosuresOK : Bool :=
  checkAbsMajorant51 &&
  checkAll64 64 12 25 cs480Num cc480Num &&
  checkAll64 64 63 125 cs504Num cc504Num &&
  checkAll64 64 5041 10000 cs5041Num cc5041Num

theorem besselEnclosures_valid : besselEnclosuresOK = true := by decide +kernel

-- ============================================================================
-- 2. Section 2 Walk Majorant (beta' = 51/100) and Finite-Square Tail Budgets
-- ============================================================================

def section2MajorantOK : Bool :=
  let cPlus := csAbsNum + ccAbsNum -- over d15
  -- xp = 51 / 400; A = 17/2, P = 14, O = 15/2, r = 5/4, U = 20, L = 3, R = 45
  -- Clear denominators carefully in pure Nat:
  decide (
    -- Monotonicity ratios: cs(beta) <= (beta/bp)*csAbs, cc(beta) <= (beta/bp)*ccAbs
    85 * cs504Num ≤ 84 * csAbsNum ∧
    85 * cc504Num ≤ 84 * ccAbsNum ∧
    5100 * cs5041Num ≤ 5041 * csAbsNum ∧
    5100 * cc5041Num ≤ 5041 * ccAbsNum ∧
    -- Return-sum majorants:
    -- 1 + cPlus*(3*(17/2) + 14 + 15/2)/d15 <= 17/2  <=>  2*d15 + cPlus*94 <= 17*d15? Wait: 3*8.5+14+7.5 = 25.5+21.5 = 47, *2 = 94!
    2 * d15 + 94 * cPlus ≤ 17 * d15 ∧
    -- 1 + cPlus*((3 + 5/4)*(17/2) + 14)/d15 <= 17/2  <=>  (17/4)*(17/2) + 14 = 289/8 + 112/8 = 401/8; *8: 8*d15 + 401*cPlus <= 68*d15
    8 * d15 + 401 * cPlus ≤ 68 * d15 ∧
    -- 1 + (51/400)*(4*(17/2) + 14 + 15/2) <= 17/2  <=>  34 + 21.5 = 55.5 = 111/2; *800: 800 + 51*111 <= 6800
    800 + 51 * 111 ≤ 6800 ∧
    -- 1 + (51/400)*((4 + 5/4)*(17/2) + 14) <= 17/2  <=>  (21/4)*(17/2) + 14 = 357/8 + 112/8 = 469/8; *3200: 3200 + 51*469 <= 27200
    3200 + 51 * 469 ≤ 27200 ∧
    -- Rungs: 5 + (51/400)*(5*(17/2) + 28) <= 14  <=>  42.5 + 28 = 141/2; *800: 4000 + 51*141 <= 11200
    4000 + 51 * 141 ≤ 11200 ∧
    -- (51/400)*(5*(17/2) + 15) <= 15/2  <=>  57.5 = 115/2; *800: 51*115 <= 6000
    51 * 115 ≤ 6000 ∧
    -- max(cPlus/d15, 51/400) * (17/2) <= 5/4  <=>  34*cPlus <= 5*d15 and 51*34 <= 2000
    34 * cPlus ≤ 5 * d15 ∧ 51 * 34 ≤ 2000 ∧
    -- Terminal cost U=20, L=3, R=45:
    d15 + 100 * cPlus ≤ 20 * d15 ∧
    400 + 7 * 51 * 20 ≤ 8000 ∧
    -- 1 + 3 + cPlus*(4 + 5/4)*20/d15 <= 20  <=>  (21/4)*20 = 105: 4*d15 + 105*cPlus <= 20*d15
    4 * d15 + 105 * cPlus ≤ 20 * d15 ∧
    -- 1 + 3 + (51/400)*(5 + 5/4)*20 <= 20  <=>  (25/4)*20 = 125: 1600 + 51*125 <= 8000
    1600 + 51 * 125 ≤ 8000 ∧
    20 * cPlus ≤ 3 * d15 ∧
    -- Root R=45 for c_ch = 0, 1, 2:
    d15 + 5 * 45 * cPlus ≤ 45 * d15 ∧
    16 * d15 + 945 * cPlus ≤ 180 * d15 ∧
    14 * d15 + 495 * cPlus ≤ 90 * d15 ∧
    400 + 6 * 51 * 45 ≤ 18000 ∧
    16 * 400 + 4 * 3 * 400 + 51 * 25 * 45 ≤ 4 * 45 * 400 ∧
    2 * (7 * 400) + 51 * 13 * 45 ≤ 2 * 45 * 400 ∧
    400 + 7 * 51 * 45 ≤ 18000 ∧
    -- Event cap: 3 * (cPlus/d15) * 45 < 20  <=>  135 * cPlus < 20 * d15
    135 * cPlus < 20 * d15 ∧
    -- Step-decay halving powers:
    2 * (84 ^ 60) < 85 ^ 60 ∧
    2 * (5041 ^ 60) < 5100 ^ 60
  )

theorem section2Majorant_valid : section2MajorantOK = true := by decide +kernel

-- ============================================================================
-- 3. Packed Short-Cycle V_4-Covariant 2L Nested-Square Engine (Modeled on Row 1854)
-- ============================================================================

def radix : Nat := (2^64)^6
def place (n : Nat) : Nat := radix^n
def ones (n : Nat) : Nat := (place n - 1) / (radix - 1)

structure Profile where
  far : Nat
  near : List Nat

def lowDigits (xs : List Nat) : Nat :=
  xs.foldr (fun a s => a + radix * s) 0

def pack (n : Nat) (v : Profile) : Nat :=
  let k := v.near.length
  let middle := n + 1 - 2 * k
  lowDigits v.near + v.far * ones middle * place k +
    lowDigits v.near.tail.reverse * place (n + 1 - k)

def shaped (n : Nat) (v : Profile) : Bool :=
  decide (0 < v.near.length ∧ 2 * v.near.length ≤ n + 1)

def profileMax (v : Profile) : Nat := v.near.foldl max v.far

structure V4Normal where
  n0 : Nat
  n1 : Nat
  n2 : Nat
  n3 : Nat

def V4Normal.atDir (v : V4Normal) (i : Nat) : Nat :=
  match i % 4 with
  | 0 => v.n0
  | 1 => v.n1
  | 2 => v.n2
  | _ => v.n3

def xor4 (i j : Nat) : Nat :=
  match i % 4, j % 4 with
  | 0, b => b
  | a, 0 => a
  | 1, 1 => 0
  | 1, 2 => 3
  | 1, 3 => 2
  | 2, 1 => 3
  | 2, 2 => 0
  | 2, 3 => 1
  | 3, 1 => 2
  | 3, 2 => 1
  | _, _ => 0

def plusRungV4 (v : V4Normal) (b : Nat) : V4Normal :=
  ⟨v.n0 + b, v.n1 + b, v.n2 + b, v.n3 + b⟩

def digit (v t : Nat) : Nat := (v / place t) % radix

def axial (n v : Nat) : Nat :=
  ((v * radix) % place n) + (v / place (n - 1)) +
    (v / radix) + (v % radix) * place (n - 1)

/-- In 2L sub-blocking, within-pair partner `i ^^^ 1` has no direct self-edge; only
axial shifts `t +- 1` in channel `i` and cross-pair corner `i ^^^ 3` at `t` appear. -/
def neighboursV4 (n : Nat) (v : V4Normal) (i : Nat) : Nat :=
  axial n (v.atDir i) + v.atDir (xor4 i 3)

def foldCycle (n u : Nat) : Nat := u % place n + u / place n

def dirProductV4 (a b : V4Normal) (i : Nat) : Nat :=
  a.n0 * b.atDir (xor4 i 0) + a.n1 * b.atDir (xor4 i 1) +
    a.n2 * b.atDir (xor4 i 2) + a.n3 * b.atDir (xor4 i 3)

def convV4 (n full : Nat) (a b farA farB : V4Normal) (i : Nat) : Nat :=
  foldCycle n (dirProductV4 a b i) + (full - n) * dirProductV4 farA farB i * ones n

def digitsLE : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n + 1, a, b => Nat.ble (a % radix) (b % radix) &&
      digitsLE n (a / radix) (b / radix)

def eachLE (n : Nat) (skipZero : Bool) (a b : Nat) : Bool :=
  if skipZero then digitsLE (n - 1) (a / radix) (b / radix) else digitsLE n a b

structure Data2L where
  period : Nat
  scale : Nat
  h0 : Profile
  h1 : Profile
  h2 : Profile
  h3 : Profile
  rung : Profile
  z0 : Profile
  z1 : Profile
  z2 : Profile
  z3 : Profile

def inputs2L (d : Data2L) : List Profile :=
  [d.h0, d.h1, d.h2, d.h3, d.rung, d.z0, d.z1, d.z2, d.z3]

def short (d : Data2L) : Nat := min d.period 192

def front (d : Data2L) : V4Normal :=
  ⟨pack (short d) d.h0, pack (short d) d.h1, pack (short d) d.h2, pack (short d) d.h3⟩

def farFront (d : Data2L) : V4Normal :=
  ⟨d.h0.far, d.h1.far, d.h2.far, d.h3.far⟩

def rootTable (d : Data2L) : V4Normal :=
  ⟨pack (short d) d.z0, pack (short d) d.z1, pack (short d) d.z2, pack (short d) d.z3⟩

def farRoot (d : Data2L) : V4Normal :=
  ⟨d.z0.far, d.z1.far, d.z2.far, d.z3.far⟩

def rungTable (d : Data2L) : Nat := pack (short d) d.rung

def roomOK2L (d : Data2L) (xN csN ccN : Nat) : Bool :=
  let m := (inputs2L d).foldl (fun u v => max u (profileMax v)) d.scale
  decide (2 < short d ∧ short d ≤ d.period ∧ 0 < d.scale ∧
    (xN + csN + ccN + d15 + 1) * (32 * d.period + 64) * (m + 1)^2 < radix / 2) &&
  (inputs2L d).all (shaped (short d)) &&
  ((short d == d.period) || (inputs2L d).all (fun v => decide (4 * v.near.length < short d))) &&
  (digit (rungTable d) 0 == 0) && (digit (rootTable d).n0 0 == 0)

def frontSlope2L (d : Data2L) (i : Nat) : Nat :=
  let h := front d
  let b := rungTable d
  let delta := if i == 0 then d.scale else 0
  d.scale * (delta + neighboursV4 (short d) h i + b) +
    convV4 (short d) d.period h (plusRungV4 h b) (farFront d) (plusRungV4 (farFront d) d.rung.far) i

def frontOK2L (d : Data2L) (csN ccN i : Nat) : Bool :=
  eachLE (short d) false
    (csN * frontSlope2L d i + ccN * frontSlope2L d (xor4 i 1))
    (d15 * d.scale * (front d).atDir i)

def rungSlope2L (d : Data2L) : Nat :=
  let h := front d
  axial (short d) (rungTable d) + h.n0 + h.n1 + h.n2 + h.n3

def rungOK2L (d : Data2L) (xN : Nat) : Bool :=
  eachLE (short d) true (xN * rungSlope2L d) (d15 * rungTable d)

def respW (d : Data2L) (xN csN ccN : Nat) : V4Normal :=
  let z := rootTable d
  let raw0 := csN * z.n0 + ccN * z.n1
  let raw1 := ccN * z.n0 + csN * z.n1
  ⟨(raw0 / radix) * radix,
   (raw1 / radix) * radix + xN * (digit z.n1 0),
   csN * z.n2 + ccN * z.n3,
   ccN * z.n2 + csN * z.n3⟩

def farRespW (d : Data2L) (csN ccN : Nat) : V4Normal :=
  ⟨csN * d.z0.far + ccN * d.z1.far,
   ccN * d.z0.far + csN * d.z1.far,
   csN * d.z2.far + ccN * d.z3.far,
   ccN * d.z2.far + csN * d.z3.far⟩

def rootSlope2L (d : Data2L) (xN csN ccN i : Nat) : Nat :=
  let w := respW d xN csN ccN
  let fw := farRespW d csN ccN
  let h := front d
  let b := rungTable d
  d.scale * neighboursV4 (short d) w i +
    2 * convV4 (short d) d.period (plusRungV4 h b) w (plusRungV4 (farFront d) d.rung.far) fw i

def rootOK2L (d : Data2L) (xN csN ccN i : Nat) : Bool :=
  eachLE (short d) (i == 0)
    (d15 * d.scale^2 * ones (short d) + rootSlope2L d xN csN ccN i)
    (d15 * d.scale * (rootTable d).atDir i)

def mass (v : Nat) : Nat := v % (radix - 1)

def normalMass2L (d : Data2L) : Nat :=
  let h := front d
  mass h.n0 + mass h.n1 + mass h.n2 + mass h.n3 +
    (d.period - short d) * (d.h0.far + d.h1.far + d.h2.far + d.h3.far)

def rungMass2L (d : Data2L) : Nat :=
  mass (rungTable d) + (d.period - short d) * d.rung.far

def kickNNum (d : Data2L) (xN csN ccN : Nat) : Nat :=
  let z := rootTable d
  xN * digit z.n1 0 + csN * digit z.n3 0 + ccN * digit z.n2 0

def kickPNum (d : Data2L) (csN ccN : Nat) : Nat :=
  let z := rootTable d
  4 * (csN * digit z.n0 1 + ccN * digit z.n1 1)

def totalsOK2L (d : Data2L) (xN csN ccN : Nat) : Bool :=
  let hM := normalMass2L d
  let kN := kickNNum d xN csN ccN
  let kP := kickPNum d csN ccN
  decide (hM < d.scale ∧ 0 < kN ∧ kN ≤ kP ∧ kP ≤ 3 * kN)

def bulkNum2L (d : Data2L) (xN csN ccN : Nat) : Nat :=
  let kN := kickNNum d xN csN ccN
  let kP := kickPNum d csN ccN
  kN * (d.scale + normalMass2L d) + 2 * kP * rungMass2L d

def bulkDen2L (d : Data2L) : Nat :=
  d15 * d.scale * (d.scale - normalMass2L d)

def allRowsOK2L (d : Data2L) (xN csN ccN : Nat) : Bool :=
  roomOK2L d xN csN ccN &&
  frontOK2L d csN ccN 0 && frontOK2L d csN ccN 1 &&
  frontOK2L d csN ccN 2 && frontOK2L d csN ccN 3 &&
  rungOK2L d xN &&
  rootOK2L d xN csN ccN 0 && rootOK2L d xN csN ccN 1 &&
  rootOK2L d xN csN ccN 2 && rootOK2L d xN csN ccN 3 &&
  totalsOK2L d xN csN ccN

def upperStrict2L (d : Data2L) (xN csN ccN nHalv nExp : Nat) : Bool :=
  let side := 2 ^ nExp
  let layer := d.period + 2
  let errDen := (2 ^ nHalv) * side
  let errNum := 80 * side + 11520 * layer * (2 ^ nHalv)
  let bNum := bulkNum2L d xN csN ccN
  let bDen := bulkDen2L d
  decide (60 * nHalv + 2 ≤ d.period ∧ bNum * errDen + bDen * errNum < bDen * errDen)

-- ============================================================================
-- 4. Certificate Data & Theorems at beta = 63/125 = 0.504 and 5041/10000 = 0.5041
-- ============================================================================

def data504 : Data2L := {
  period := 1536
  scale := 10000000000000000
  h0 := ⟨74,
    [1388922890774415, 214218663397378, 39080885664361, 8553706092412,
     2188779851495, 626012409320, 192449704676, 61986366564,
     20606760971, 7009275434, 2426477342, 851933199,
     302620625, 108559191, 39273554, 14312470,
     5249488, 1936359, 717894, 267387,
     100025, 37584, 14198, 5408,
     2094, 841, 366, 185,
     116, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h1 := ⟨74,
    [209057950179350, 72925035412204, 21654148995956, 6340349084945,
     1899546162675, 587184475132, 187105833031, 61234107409,
     20498714818, 6993480126, 2424132382, 851580391,
     302566929, 108550936, 39272274, 14312270,
     5249457, 1936354, 717893, 267387,
     100025, 37584, 14198, 5408,
     2094, 841, 366, 185,
     116, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h2 := ⟨74,
    [67143699367047, 39453082829805, 15561935244294, 5333270738593,
     1740351057942, 562566941076, 183337861863, 60659483084,
     20411065329, 6980077461, 2422075177, 851263206,
     302517789, 108543286, 39271077, 14312082,
     5249427, 1936349, 717893, 267387,
     100025, 37584, 14198, 5408,
     2094, 841, 366, 185,
     116, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h3 := ⟨74,
    [210367080244492, 73271445213499, 21724922394265, 6353457702075,
     1901861674663, 587583270462, 187173561335, 61245521246,
     20500630487, 6993801035, 2424186108, 851589388,
     302568436, 108551189, 39272316, 14312278,
     5249458, 1936354, 717893, 267387,
     100025, 37584, 14198, 5408,
     2094, 841, 366, 185,
     116, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  rung := ⟨77,
    [0, 52875392354733, 19777744216278, 6068939284974,
     1807656966954, 547005832844, 170312070623, 54610306313,
     17977580417, 6051731618, 2075401418, 722837062,
     255034338, 90971063, 32753479, 11887807,
     4344939, 1597850, 590832, 219557,
     81972, 30754, 11609, 4426,
     1722, 701, 314, 168,
     112, 90, 82, 79,
     78, 77, 77, 77,
     77, 77]⟩
  z0 := ⟨21428859250917314,
    [0, 17743877873441154, 20762112651061026, 21281934709048290,
     21389986742028398, 21417122853028246, 21425017873666450, 21427542086021986,
     21428395004066666, 21428692721836702, 21428798778862890, 21428837087805478,
     21428851068004478, 21428856211136802, 21428858115798890, 21428858825117226,
     21428859090556222, 21428859190309602, 21428859227938266, 21428859242180038,
     21428859247586546, 21428859249644578, 21428859250429934, 21428859250730306,
     21428859250845426, 21428859250889630, 21428859250906634, 21428859250913190,
     21428859250915722, 21428859250916698, 21428859250917074, 21428859250917222,
     21428859250917282, 21428859250917302, 21428859250917310, 21428859250917314,
     21428859250917314, 21428859250917314]⟩
  z1 := ⟨21428859250917314,
    [20611333964207670, 20618666222503590, 21133609821650862, 21332057938309786,
     21397021972216218, 21418145132252330, 21425170841206002, 21427565534389622,
     21428398669164702, 21428693303675822, 21428798872374794, 21428837102981846,
     21428851070486690, 21428856211545322, 21428858115866458, 21428858825128450,
     21428859090558098, 21428859190309914, 21428859227938318, 21428859242180046,
     21428859247586546, 21428859249644578, 21428859250429934, 21428859250730306,
     21428859250845426, 21428859250889630, 21428859250906638, 21428859250913190,
     21428859250915722, 21428859250916698, 21428859250917074, 21428859250917222,
     21428859250917282, 21428859250917302, 21428859250917310, 21428859250917314,
     21428859250917314, 21428859250917314]⟩
  z2 := ⟨21428859250917314,
    [20610796100929394, 20922701305530310, 21212579365347646, 21347716340210746,
     21399846664386230, 21418633492095746, 21425253519449254, 21427579383095370,
     21428400976619234, 21428693687246694, 21428798936094090, 21428837113570098,
     21428851072247622, 21428856211838514, 21428858115915338, 21428858825136610,
     21428859090559458, 21428859190310142, 21428859227938354, 21428859242180050,
     21428859247586546, 21428859249644578, 21428859250429934, 21428859250730306,
     21428859250845426, 21428859250889630, 21428859250906638, 21428859250913190,
     21428859250915722, 21428859250916698, 21428859250917074, 21428859250917222,
     21428859250917282, 21428859250917302, 21428859250917310, 21428859250917314,
     21428859250917314, 21428859250917314]⟩
  z3 := ⟨21428859250917314,
    [17693131441008908, 20204490906482338, 21074418327175566, 21323338037403206,
     21395703180841830, 21417941238933886, 21425138745022022, 21427560408026982,
     21428397840820650, 21428693168578658, 21428798850176458, 21428837099312282,
     21428851069877082, 21428856211443638, 21428858115849438, 21428858825125594,
     21428859090557618, 21428859190309834, 21428859227938306, 21428859242180042,
     21428859247586546, 21428859249644578, 21428859250429934, 21428859250730306,
     21428859250845426, 21428859250889630, 21428859250906638, 21428859250913190,
     21428859250915722, 21428859250916698, 21428859250917074, 21428859250917222,
     21428859250917282, 21428859250917302, 21428859250917310, 21428859250917314,
     21428859250917314, 21428859250917314]⟩
}

def data5041 : Data2L := {
  period := 2048
  scale := 10000000000000000
  h0 := ⟨74,
    [1389279937718193, 214346480314598, 39123009019219, 8568205881926,
     2194008033165, 627954263537, 193183209505, 62266177137,
     20714180939, 7050704486, 2442513823, 858159645,
     305044544, 109504999, 39643366, 14457334,
     5306328, 1958694, 726683, 270849,
     101390, 38123, 14411, 5492,
     2127, 854, 371, 187,
     117, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h1 := ⟨74,
    [209177692747827, 72995105907134, 21685313067165, 6352942059741,
     1904454518537, 589073509965, 187830661674, 61512493417,
     20605900423, 7034870506, 2440162460, 857805775,
     304990671, 109496715, 39642082, 14457133,
     5306296, 1958689, 726682, 270849,
     101390, 38123, 14411, 5492,
     2127, 854, 371, 187,
     117, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h2 := ⟨74,
    [67206326858605, 39502983929584, 15588137956782, 5344821324050,
     1745058219615, 564419048567, 184056122601, 60936724283,
     20518053996, 7021434251, 2438099558, 857487626,
     304941368, 109489038, 39640880, 14456944,
     5306267, 1958685, 726681, 270849,
     101390, 38123, 14411, 5492,
     2127, 854, 371, 187,
     117, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  h3 := ⟨74,
    [210489000314994, 73342169494409, 21756236810651, 6366081742874,
     1906776103059, 589473454308, 187898602980, 61523946208,
     20607823149, 7035192685, 2440216414, 857814812,
     304992185, 109496969, 39642124, 14457140,
     5306298, 1958690, 726682, 270849,
     101390, 38123, 14411, 5492,
     2127, 854, 371, 187,
     117, 90, 80, 76,
     75, 74, 74, 74,
     74, 74]⟩
  rung := ⟨77,
    [0, 52929646167654, 19806485251208, 6080801205404,
     1812217204897, 548725009940, 170959006927, 54854752057,
     18070464107, 6087221129, 2089028966, 728092498,
     257068621, 91761017, 33061083, 12007876,
     4391905, 1616255, 598057, 222397,
     83090, 31195, 11783, 4495,
     1749, 712, 319, 169,
     112, 91, 82, 79,
     78, 78, 77, 77,
     77, 77]⟩
  z0 := ⟨21437780385301702,
    [0, 17749931826546568, 20770180100971106, 21290568693733414,
     21398801904010278, 21426002830134950, 21433922646959938, 21436456655831046,
     21437313496348030, 21437612792177774, 21437719484856562, 21437758049814030,
     21437772133068654, 21437777317658782, 21437779238989170, 21437779955005810,
     21437780223135502, 21437780323969378, 21437780362031830, 21437780376447718,
     21437780381924106, 21437780384010178, 21437780384806782, 21437780385111666,
     21437780385228598, 21437780385273534, 21437780385290834, 21437780385297498,
     21437780385300074, 21437780385301074, 21437780385301462, 21437780385301606,
     21437780385301666, 21437780385301686, 21437780385301698, 21437780385301702,
     21437780385301702, 21437780385301702]⟩
  z1 := ⟨21437780385301702,
    [20619085973669470, 20626495170746926, 21141996221243982, 21340747925690426,
     21405846916212614, 21427026820715890, 21434075914998754, 21436480157159586,
     21437317170808018, 21437613375675298, 21437719578662618, 21437758065042602,
     21437772135560130, 21437777318068946, 21437779239057034, 21437779955017086,
     21437780223137378, 21437780323969694, 21437780362031882, 21437780376447726,
     21437780381924110, 21437780384010178, 21437780384806782, 21437780385111666,
     21437780385228598, 21437780385273534, 21437780385290830, 21437780385297498,
     21437780385300074, 21437780385301074, 21437780385301462, 21437780385301606,
     21437780385301666, 21437780385301686, 21437780385301698, 21437780385301702,
     21437780385301702, 21437780385301702]⟩
  z2 := ⟨21437780385301702,
    [20618612171649738, 20930789380154298, 21221049500008398, 21356426597047394,
     21408675961137182, 21427516057562666, 21434158763294370, 21436494038027586,
     21437319484242414, 21437613760344506, 21437719642581834, 21437758075666998,
     21437772137327562, 21437777318363306, 21437779239106122, 21437779955025278,
     21437780223138750, 21437780323969922, 21437780362031918, 21437780376447734,
     21437780381924110, 21437780384010178, 21437780384806782, 21437780385111666,
     21437780385228598, 21437780385273534, 21437780385290830, 21437780385297498,
     21437780385300082, 21437780385301074, 21437780385301462, 21437780385301606,
     21437780385301670, 21437780385301686, 21437780385301698, 21437780385301702,
     21437780385301702, 21437780385301702]⟩
  z3 := ⟨21437780385301702,
    [17699127854728094, 20211974076938690, 21082739624863602, 21332016019609450,
     21404525932505382, 21426822529030518, 21434043746640158, 21436475017748150,
     21437316340109038, 21437613240153850, 21437719556387962, 21437758061359330,
     21437772134948066, 21437777317966822, 21437779239039934, 21437779955014210,
     21437780223136894, 21437780323969610, 21437780362031870, 21437780376447722,
     21437780381924106, 21437780384010178, 21437780384806782, 21437780385111670,
     21437780385228598, 21437780385273538, 21437780385290830, 21437780385297498,
     21437780385300082, 21437780385301074, 21437780385301462, 21437780385301606,
     21437780385301666, 21437780385301686, 21437780385301698, 21437780385301702,
     21437780385301702, 21437780385301702]⟩
}

theorem bandStrongEdge_504 :
    allRowsOK2L data504 x504Num cs504Num cc504Num = true ∧
    upperStrict2L data504 x504Num cs504Num cc504Num 25 34 = true := by
  decide +kernel

theorem bandStrongEdge_5041 :
    allRowsOK2L data5041 x5041Num cs5041Num cc5041Num = true ∧
    upperStrict2L data5041 x5041Num cs5041Num cc5041Num 34 40 = true := by
  decide +kernel

-- ============================================================================
-- 5. Auxiliary Kernel Checks: 3D Slab Cubic Bracket & Weak-Side Arithmetic
-- ============================================================================

def slab3DCubicOK : Bool :=
  let s := 1000000
  let lo := 7543569
  let hi := 7543570
  -- P(lam/s) = (lam^3 + 18*lam*s^2 + 4*s^3 - 10*lam^2*s) / s^3
  decide (
    lo^3 + 18 * lo * s^2 + 4 * s^3 < 10 * lo^2 * s ∧
    10 * hi^2 * s < hi^3 + 18 * hi * s^2 + 4 * s^3
  )

theorem slab3DObstruction_valid : slab3DCubicOK = true := by decide +kernel

def ternaryStripAndU1SchemeOK : Bool :=
  -- Verifies (8/3)^3 > 2^4 (used for e > 2^1.3333333333333333), 5 * 3328 / 64 = 260 >= 256,
  -- and 4D U(1) bare scheme shift 239/1296 > 1/16 (`Proposition 4.2`).
  decide (
    8^3 > 16 * 3^3 ∧
    5 * 3328 ≥ 256 * 64 ∧
    239 * 16 > 1296
  )

theorem ternaryStripAndU1Scheme_valid : ternaryStripAndU1SchemeOK = true := by decide +kernel

end Carbon5.BandStrongEdges

#print axioms Carbon5.BandStrongEdges.besselEnclosures_valid
#print axioms Carbon5.BandStrongEdges.section2Majorant_valid
#print axioms Carbon5.BandStrongEdges.bandStrongEdge_504
#print axioms Carbon5.BandStrongEdges.bandStrongEdge_5041
#print axioms Carbon5.BandStrongEdges.slab3DObstruction_valid
#print axioms Carbon5.BandStrongEdges.ternaryStripAndU1Scheme_valid

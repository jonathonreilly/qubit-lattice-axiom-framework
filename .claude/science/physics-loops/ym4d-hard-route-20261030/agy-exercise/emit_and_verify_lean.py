#!/usr/bin/env python3
"""Deterministic emitter and bit-exact dual verifier for `agy-exercise/CruxExerciseAgy.lean`.

Emits a standalone Lean 4.36.0 file (`import Init` only, `decide +kernel`,
pure `Nat`/`Bool` arithmetic, max structural recursion depth = 23 << 8192) certifying
all seven exact arithmetic and combinatorial families in Steps 3 & 8 of
`library/gap-crux-exercise-agy.md`.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


LEAN_TEXT = """import Init

/-!
Standalone natural-number and kernel-reduction certificate for
`library/gap-crux-exercise-agy.md` (Steps 3 & 8), generated and dual-verified by
`agy-exercise/emit_and_verify_lean.py`.

Compatible with Lean 4.36.0 (`lean -j1 -M 4000 agy-exercise/CruxExerciseAgy.lean`):
  - `import Init` only (zero external dependencies),
  - pure `Nat`/`Bool` kernel reduction (`decide +kernel` only),
  - max structural recursion depth = 23 << 8192,
  - verified at the end via `#print axioms`.
-/

set_option autoImplicit false

namespace CruxExerciseAgy

set_option maxRecDepth 8192
set_option maxHeartbeats 0

/-- Strict `<` on `Nat` returning `Bool`, built solely from `Init`'s `Nat.ble`. -/
def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b

/-- `max(1, n)` on `Nat`. -/
def natMax1 (n : Nat) : Nat := if Nat.ble n 1 then 1 else n

/-- `[0, 1, ..., n - 1]` built structurally with max depth `<= 21`. -/
def rangeList : Nat → List Nat
  | 0 => []
  | n + 1 => rangeList n ++ [n]

/-- Fixed-point scale `10^18` and cap `10^95` for conservative floored repeated squaring. -/
def sqScale18 : Nat := 1000000000000000000
def sqCap95 : Nat := 10^95

/-- One conservative floored squaring step: `min(cap * scale, (a * a) / scale)`.
    Invariant: if `a <= R * scale`, then `powStepFloor scale cap a <= R^2 * scale`. -/
def powStepFloor (scale cap a : Nat) : Nat :=
  let sq := (a * a) / scale
  let lim := cap * scale
  if Nat.ble lim sq then lim else sq

/-- `k` conservative floored squarings of `(sNum * scale) / sDen`, returning integer lower bound
    `M <= floor((sNum / sDen)^(2^k))`. Max `k` used here is `23`. -/
def pow2kFloorRatio (sNum sDen k : Nat) : Nat :=
  let rec loop : Nat → Nat → Nat
    | 0, a => a / sqScale18
    | m + 1, a => loop m (powStepFloor sqScale18 sqCap95 a)
  loop k ((sNum * sqScale18) / sDen)

-- ============================================================================
-- Part 0: Proposition 3.2 — Exact 2-Link Antipodal Saddle Gap & S^3 Cap Bound
-- ============================================================================

def prop32SaddleGapOK : Bool :=
  let grid := rangeList 21
  let gapAtHalfBeta := Nat.beq (2 * 4 * 2 * 2 - 2 * 2) 28
  let gapAtEqualBeta := Nat.beq (2 * 4 * 2 * 4 - 4 * 4) 48
  let strictBelowTwoMin := natLt 48 (2 * 4 * 2 * 4)
  let gridDominanceOK :=
    grid.all (fun k => Nat.ble (1600 + 160 * k) (2400 + 8 * k * k))
  let piSqLtTwelveOK := natLt (22 * 22) (12 * 7 * 7)
  gapAtHalfBeta && gapAtEqualBeta && strictBelowTwoMin && gridDominanceOK && piSqLtTwelveOK

-- ============================================================================
-- Part 1: Theorem 8.1(A)-(B) & Prop 8.1c — Dynamic (EB-cub) & 64-Pair (PUR-io)
-- ============================================================================

structure IrxBallSpec where
  betaNum : Nat
  betaDen : Nat
  rNum : Nat
  rDen : Nat
  sNum : Nat
  sDen : Nat
  oneMinusQDen : Nat
  oneMinusQNum : Nat
  dNum : Nat
  dDen : Nat
  g : Nat
  nMinus : Nat
  h : Nat
  kExp : Nat

def checkMinPeriodGeom (h : Nat) : Bool :=
  let n := 8 * (h + 3)
  let k := n / 16
  let n2 := 8 * (h + 5)
  let k2 := n2 / 16
  natLt (n / 4 + 2 * natMax1 (k - 1) + h) (n / 2 - 1) &&
  Nat.ble (n2 / 4 + 2 * k2 + h + 4) (n2 / 2 - 1)

/-- Checks both:
    (A) `(EB-cub)` at `q = 256` (`(q - 1)/81 = 85/27`):
        `(256 * N0)^4 * (4 * r_* / 2^400 + prefA * N0^4 / sPowLb) <= 85/27`, and
    (B) Direct 64-pair two-seam `(PUR-io)` coarse error at `u0 = N0`, `n0 = 512 * u0`:
        `8 * n0^3 * u0 * r_* / 2^400 + 2 * prefA * n0^3 * u0^2 / sPowLb <= 13/1000`,
    where `prefA = D * g * (6 * beta + r_*) / (nMinus * (1 - q_*))`. -/
def checkIrxBall (b : IrxBallSpec) : Bool :=
  let n0 := 4 * (2 ^ b.kExp)
  let kTrunc := n0 / 16
  let geomOK :=
    Nat.beq (n0 % 2) 0 &&
    Nat.ble (8 * (b.h + 3)) n0 &&
    Nat.ble 400 kTrunc &&
    natLt (n0 / 4 + 2 * natMax1 (kTrunc - 1) + b.h) (n0 / 2 - 1)
  let sPowLb := pow2kFloorRatio b.sNum b.sDen b.kExp
  let pow2Lb := 2 ^ 400
  let sixBetaPlusRNum := 6 * b.betaNum * b.rDen + b.rNum * b.betaDen
  let sixBetaPlusRDen := b.betaDen * b.rDen
  let prefNum := b.dNum * b.g * sixBetaPlusRNum * b.oneMinusQDen
  let prefDen := b.dDen * sixBetaPlusRDen * b.nMinus * b.oneMinusQNum
  let volQ := (256 * n0) ^ 4
  let cubTruncOK := Nat.ble (27 * volQ * 4 * b.rNum) (5 * b.rDen * pow2Lb)
  let cubDobrOK := Nat.ble (27 * volQ * prefNum * (n0 ^ 4)) (80 * prefDen * sPowLb)
  let nSp3 := (512 * n0) ^ 3
  let purTruncOK := Nat.ble (1000 * 8 * nSp3 * n0 * b.rNum) (1 * b.rDen * pow2Lb)
  let purDobrOK := Nat.ble (1000 * 2 * prefNum * nSp3 * (n0 ^ 2)) (12 * prefDen * sPowLb)
  geomOK && natLt 0 sPowLb && natLt 0 prefDen &&
  cubTruncOK && cubDobrOK && purTruncOK && purDobrOK

def ballSingleLink021 : IrxBallSpec :=
  ⟨21, 100, 7, 30, 201, 200, 1000, 3, 2, 1, 4, 1, 2, 15⟩

def ballStrip0438 : IrxBallSpec :=
  ⟨219, 500, 1, 50, 20001, 20000, 10000, 1, 5008, 5, 1, 72, 11, 23⟩

def ballStrip0440 : IrxBallSpec :=
  ⟨11, 25, 1, 64, 20001, 20000, 10000, 1, 5008, 5, 1, 72, 11, 23⟩

def dynamicEbCubAndPurIoOK : Bool :=
  let fixedR0ExtensiveAt112 := natLt (85 * (10 ^ 15) * 64) (27 * ((256 * 112) ^ 4))
  let minPeriodOK :=
    checkMinPeriodGeom 2 &&
    checkMinPeriodGeom 11 &&
    natLt (112 / 2 - 1) (112 / 4 + 8 + 20)
  let prop81cQuarterExpOK := natLt (25 * 9) (16 * 16) && natLt (4 * 16) (9 * 9)
  checkIrxBall ballSingleLink021 &&
  checkIrxBall ballStrip0438 &&
  checkIrxBall ballStrip0440 &&
  fixedR0ExtensiveAt112 &&
  minPeriodOK &&
  prop81cQuarterExpOK

-- ============================================================================
-- Part 2: Check 1919 Repairs (Pinned 12*beta U(1), Tilted 8-Link Star, exp(-313/1000))
-- ============================================================================

def check1919RepairsOK : Bool :=
  let u1PinnedOK :=
    Nat.beq (2 * 98) (4 * (24 * 2 + 1)) &&
    Nat.beq (4 * 97) (4 * (24 * 4 + 1)) &&
    Nat.beq (8 * 193) (2 * 4 * (24 * 8 + 1))
  let d := 100000
  let xPass := 9023
  let xFail := 9024
  let starSharpOK :=
    natLt (12 * xPass * xPass + 10 * xPass * d) (d * d) &&
    natLt (d * d) (12 * xFail * xFail + 10 * xFail * d) &&
    natLt (12 * 30 + 10 * 12 * 30 + 2 * 12 * 14) (12 * 12 * 30) &&
    natLt (12 * 12 * 20) (12 * 20 + 10 * 12 * 20 + 2 * 12 * 14)
  let a := 313
  let b := 1000
  let den7 := 5040 * (b ^ 7)
  let pos7 :=
    5040 * (b ^ 7) +
    2520 * (a ^ 2) * (b ^ 5) +
    210 * (a ^ 4) * (b ^ 3) +
    7 * (a ^ 6) * b
  let neg7 :=
    5040 * a * (b ^ 6) +
    840 * (a ^ 3) * (b ^ 4) +
    42 * (a ^ 5) * (b ^ 2) +
    (a ^ 7)
  let expLowerOK := natLt neg7 pos7 && natLt (457 * den7) (625 * (pos7 - neg7))
  u1PinnedOK && starSharpOK && expLowerOK && Nat.beq (13 + 300) 313

-- ============================================================================
-- Part 3: Lemma 8.2a, Prop 8.2b, Lemma 8.2c — Collared Surgery & Percolation
-- ============================================================================

def checkCollarCase (betaFine qNum qDen sNum sDen kSize diamGamma ell0 : Nat) : Bool :=
  let ellA := 2 * kSize + ell0
  let ellB := diamGamma + kSize + ell0
  let ell := if Nat.ble ellB ellA then ellA else ellB
  let dAlpha := diamGamma + 2 * ell + 1
  let fourEllMinus4 := 4 * (ell - 1)
  let mExp := (fourEllMinus4 - dAlpha) / 4
  let oneMinusQ := qDen - qNum
  let lhs := 44 * betaFine * (qNum ^ 2) * (kSize ^ 2) * qDen * (sDen ^ mExp)
  let rhs := 7 * (oneMinusQ ^ 3) * (sNum ^ mExp)
  natLt 1 ell && natLt qNum qDen && natLt dAlpha fourEllMinus4 && natLt 0 mExp && Nat.ble lhs rhs

def checkNearOneCollar : Bool :=
  let ell := 8204
  let dAlpha := 1 + 2 * ell + 1
  let fourEllMinus4 := 4 * (ell - 1)
  let mExp := (fourEllMinus4 - dAlpha) / 4
  let sPowLb := pow2kFloorRatio 101 100 12
  let lhs := 44 * 2 * (99 ^ 2) * (2 ^ 2) * 100
  let rhs := 7 * 1 * sPowLb
  Nat.ble (2 ^ 12) mExp && natLt 0 sPowLb && Nat.ble lhs rhs

def collaredSurgeryBenchmarksOK : Bool :=
  let zeroCollarFails := natLt (7 * 1) (44 * 2 * 1 * 4 * 2)
  let highS0PrefactorOK := natLt (81 * 16 * 20) (81 * 20 * 20)
  let peierls2048Div6075OK :=
    Nat.beq ((4 ^ 4) * 24 * 6075) (2048 * (9 ^ 3) * 25) &&
    natLt (2048 * 2) 6075
  let cellPartitionSizeOK := Nat.beq (16 * 64) (4 * (4 ^ 4))
  checkCollarCase 2 1 2 3 2 2 1 36 &&
  checkCollarCase 4 3 4 5 4 4 1 96 &&
  checkCollarCase 8 4 5 6 5 8 2 160 &&
  checkCollarCase 2 1 2 3 2 2 80 36 &&
  checkNearOneCollar &&
  zeroCollarFails &&
  highS0PrefactorOK &&
  peierls2048Div6075OK &&
  cellPartitionSizeOK

-- ============================================================================
-- Part 4: Theorem 8.3 — S^3 Riccati, KR All-beta>=1/4 Lower Bound & TWIN Spinodal
-- ============================================================================

def checkPythagoreanRiccati (sNum sDen rtNum rtDen : Nat) : Bool :=
  let pythOK := Nat.beq ((sNum ^ 2 + 4 * (sDen ^ 2)) * (rtDen ^ 2)) ((rtNum ^ 2) * (sDen ^ 2))
  let slopeOK := natLt (2 * rtDen) rtNum
  pythOK && slopeOK

def checkTwinSpinodalAtQ (q : Nat) : Bool :=
  let lhs := 520 * (2 * q - 1) * ((2 * q - 1) ^ (q - 1))
  let rhs := 57 * 2 * (2 * q + 1) * ((2 * q + 1) ^ (q - 1))
  natLt 1 q && natLt rhs lhs

def s3RiccatiAndTwinSpinodalOK : Bool :=
  let eNumUb := 35280 + 35280 + 17640 + 5880 + 1470 + 294 + 49 + 7 + 1
  let eDen := 35280
  let eBoundOK := Nat.beq eNumUb 95901 && natLt (19 * eNumUb) (52 * eDen)
  let universalConstOK := natLt (1 * 520) (10 * 57) && natLt (52 * 520) (57 * 483)
  let krQuarterObstructionOK := Nat.beq (3 * 3) (2 * 2 + 5) && natLt (9 + 25) 36
  checkPythagoreanRiccati 3 2 5 2 &&
  checkPythagoreanRiccati 8 3 10 3 &&
  eBoundOK && universalConstOK && krQuarterObstructionOK &&
  checkTwinSpinodalAtQ 2 &&
  checkTwinSpinodalAtQ 3 &&
  checkTwinSpinodalAtQ 4 &&
  checkTwinSpinodalAtQ 10

-- ============================================================================
-- Part 5: Proposition 8.4a — Exact F_2^4 Quarter-Plaquette Partition on Even Tori
-- ============================================================================

structure Site4 where
  x0 : Nat
  x1 : Nat
  x2 : Nat
  x3 : Nat

def inQuarterCover (x0 x1 x2 x3 mu : Nat) : Bool :=
  let p0 := x0 % 2
  let p1 := x1 % 2
  let p2 := x2 % 2
  let p3 := x3 % 2
  if Nat.beq mu 0 then
    Nat.beq p1 p2 && Nat.beq p2 p3
  else if Nat.beq mu 1 then
    Nat.beq p2 p0 && !Nat.beq p3 p0
  else if Nat.beq mu 2 then
    Nat.beq p3 p0 && !Nat.beq p1 p0
  else if Nat.beq mu 3 then
    Nat.beq p1 p0 && !Nat.beq p2 p0
  else false

def boolToNat (b : Bool) : Nat := if b then 1 else 0

def shiftSite (x0 x1 x2 x3 mu side : Nat) : Site4 :=
  if Nat.beq mu 0 then ⟨(x0 + 1) % side, x1, x2, x3⟩
  else if Nat.beq mu 1 then ⟨x0, (x1 + 1) % side, x2, x3⟩
  else if Nat.beq mu 2 then ⟨x0, x1, (x2 + 1) % side, x3⟩
  else ⟨x0, x1, x2, (x3 + 1) % side⟩

def checkQuarterCoverOnCube (side : Nat) : Bool :=
  let coords := rangeList side
  let dirs := [0, 1, 2, 3]
  let plaqPairs := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  let chosenLinks :=
    coords.foldl (fun a0 x0 =>
      coords.foldl (fun a1 x1 =>
        coords.foldl (fun a2 x2 =>
          coords.foldl (fun a3 x3 =>
            dirs.foldl (fun ad mu =>
              ad + boolToNat (inQuarterCover x0 x1 x2 x3 mu)) a3) a2) a1) a0) 0
  let allPlaqsOnce :=
    coords.all (fun x0 =>
      coords.all (fun x1 =>
        coords.all (fun x2 =>
          coords.all (fun x3 =>
            plaqPairs.all (fun pair =>
              let mu := pair.1
              let nu := pair.2
              let xm := shiftSite x0 x1 x2 x3 mu side
              let xn := shiftSite x0 x1 x2 x3 nu side
              let cnt :=
                boolToNat (inQuarterCover x0 x1 x2 x3 mu) +
                boolToNat (inQuarterCover xm.x0 xm.x1 xm.x2 xm.x3 nu) +
                boolToNat (inQuarterCover xn.x0 xn.x1 xn.x2 xn.x3 mu) +
                boolToNat (inQuarterCover x0 x1 x2 x3 nu)
              Nat.beq cnt 1)))))
  Nat.beq chosenLinks (side ^ 4) && allPlaqsOnce

def quarterPlaquettePartitionOK : Bool :=
  checkQuarterCoverOnCube 2 && checkQuarterCoverOnCube 4

-- ============================================================================
-- Part 6: Theorem 8.4b — Rotated-Star Single-Link Dobrushin (< 2 / sqrt(39))
-- ============================================================================

def rotatedStarDobrushinOK : Bool :=
  let bareEdgeOK :=
    natLt (3 * 4) (8 * 81) &&
    Nat.beq (75 * 4 * 53) (25 * (8 * 81 - 3 * 4)) &&
    natLt (2 * 25) 53
  let d := 100000
  let bPass := 32025
  let bFail := 32026
  let sharpEdgeOK :=
    natLt (3 * bPass * bPass) (8 * d * d) &&
    natLt (75 * bPass * bPass) (8 * d * d - 3 * bPass * bPass) &&
    natLt (39 * bPass * bPass) (4 * d * d) &&
    natLt (4 * d * d) (39 * bFail * bFail)
  bareEdgeOK && sharpEdgeOK

-- ============================================================================
-- Master Certificate
-- ============================================================================

structure CruxExerciseMasterCertificate : Prop where
  field0Prop32SaddleGap : prop32SaddleGapOK = true
  field1DynamicEbCubAndPurIo : dynamicEbCubAndPurIoOK = true
  field2Check1919Repairs : check1919RepairsOK = true
  field3CollaredSurgeryBenchmarks : collaredSurgeryBenchmarksOK = true
  field4S3RiccatiAndTwinSpinodal : s3RiccatiAndTwinSpinodalOK = true
  field5QuarterPlaquettePartition : quarterPlaquettePartitionOK = true
  field6RotatedStarDobrushin : rotatedStarDobrushinOK = true

theorem crux_exercise_master_certificate : CruxExerciseMasterCertificate where
  field0Prop32SaddleGap := by decide +kernel
  field1DynamicEbCubAndPurIo := by decide +kernel
  field2Check1919Repairs := by decide +kernel
  field3CollaredSurgeryBenchmarks := by decide +kernel
  field4S3RiccatiAndTwinSpinodal := by decide +kernel
  field5QuarterPlaquettePartition := by decide +kernel
  field6RotatedStarDobrushin := by decide +kernel

end CruxExerciseAgy

#print axioms CruxExerciseAgy.crux_exercise_master_certificate
"""


def dual_verify_lean_semantics() -> None:
    """Bit-exact Python mirror of all seven Lean Bool certificates in CruxExerciseAgy.lean."""
    sq_scale = 10 ** 18
    sq_cap = 10 ** 95

    def pow_step_floor(scale: int, cap: int, a: int) -> int:
        sq = (a * a) // scale
        lim = cap * scale
        return lim if lim <= sq else sq

    def pow2k_floor_ratio(s_num: int, s_den: int, k: int) -> int:
        a = (s_num * sq_scale) // s_den
        for _ in range(k):
            a = pow_step_floor(sq_scale, sq_cap, a)
        return a // sq_scale

    # Field 0:
    assert (2 * 4 * 2 * 2 - 2 * 2 == 28) and (2 * 4 * 2 * 4 - 4 * 4 == 48) and (48 < 64)
    assert all(1600 + 160 * k <= 2400 + 8 * k * k for k in range(21))
    assert 22 * 22 < 12 * 7 * 7

    # Field 1:
    def check_min_period_geom(h: int) -> bool:
        n = 8 * (h + 3)
        k = n // 16
        n2 = 8 * (h + 5)
        k2 = n2 // 16
        return (n // 4 + 2 * max(1, k - 1) + h < n // 2 - 1) and (n2 // 4 + 2 * k2 + h + 4 <= n2 // 2 - 1)

    assert check_min_period_geom(2) and check_min_period_geom(11)
    assert 112 // 2 - 1 < 112 // 4 + 8 + 20
    assert 25 * 9 < 16 * 16 and 4 * 16 < 9 * 9

    def check_irx_ball(
        beta_num: int, beta_den: int, r_num: int, r_den: int,
        s_num: int, s_den: int, omq_den: int, omq_num: int,
        d_num: int, d_den: int, g: int, n_minus: int, h: int, k_exp: int,
    ) -> bool:
        n0 = 4 * (2 ** k_exp)
        k_trunc = n0 // 16
        geom_ok = (
            (n0 % 2 == 0)
            and (8 * (h + 3) <= n0)
            and (400 <= k_trunc)
            and (n0 // 4 + 2 * max(1, k_trunc - 1) + h < n0 // 2 - 1)
        )
        s_pow_lb = pow2k_floor_ratio(s_num, s_den, k_exp)
        pow2_lb = 2 ** 400
        six_num = 6 * beta_num * r_den + r_num * beta_den
        six_den = beta_den * r_den
        pref_num = d_num * g * six_num * omq_den
        pref_den = d_den * six_den * n_minus * omq_num
        vol_q = (256 * n0) ** 4
        cub_trunc_ok = 27 * vol_q * 4 * r_num <= 5 * r_den * pow2_lb
        cub_dobr_ok = 27 * vol_q * pref_num * (n0 ** 4) <= 80 * pref_den * s_pow_lb
        n_sp3 = (512 * n0) ** 3
        pur_trunc_ok = 1000 * 8 * n_sp3 * n0 * r_num <= 1 * r_den * pow2_lb
        pur_dobr_ok = 1000 * 2 * pref_num * n_sp3 * (n0 ** 2) <= 12 * pref_den * s_pow_lb
        return (
            geom_ok and (0 < s_pow_lb) and (0 < pref_den)
            and cub_trunc_ok and cub_dobr_ok and pur_trunc_ok and pur_dobr_ok
        )

    assert check_irx_ball(21, 100, 7, 30, 201, 200, 1000, 3, 2, 1, 4, 1, 2, 15)
    assert check_irx_ball(219, 500, 1, 50, 20001, 20000, 10000, 1, 5008, 5, 1, 72, 11, 23)
    assert check_irx_ball(11, 25, 1, 64, 20001, 20000, 10000, 1, 5008, 5, 1, 72, 11, 23)
    assert 85 * (10 ** 15) * 64 < 27 * ((256 * 112) ** 4)

    # Field 2:
    assert (2 * 98 == 4 * (24 * 2 + 1)) and (4 * 97 == 4 * (24 * 4 + 1)) and (8 * 193 == 2 * 4 * (24 * 8 + 1))
    d = 100000
    assert 12 * 9023 * 9023 + 10 * 9023 * d < d * d < 12 * 9024 * 9024 + 10 * 9024 * d
    assert 12 * 30 + 10 * 12 * 30 + 2 * 12 * 14 < 12 * 12 * 30
    assert 12 * 12 * 20 < 12 * 20 + 10 * 12 * 20 + 2 * 12 * 14
    a, b = 313, 1000
    den7 = 5040 * (b ** 7)
    pos7 = 5040 * (b ** 7) + 2520 * (a ** 2) * (b ** 5) + 210 * (a ** 4) * (b ** 3) + 7 * (a ** 6) * b
    neg7 = 5040 * a * (b ** 6) + 840 * (a ** 3) * (b ** 4) + 42 * (a ** 5) * (b ** 2) + (a ** 7)
    assert neg7 < pos7 and 457 * den7 < 625 * (pos7 - neg7) and 13 + 300 == 313

    # Field 3:
    def check_collar(bf: int, qn: int, qd: int, sn: int, sd: int, ks: int, dg: int, e0: int) -> bool:
        ell = max(2 * ks + e0, dg + ks + e0)
        da = dg + 2 * ell + 1
        fe = 4 * (ell - 1)
        me = (fe - da) // 4
        omq = qd - qn
        lhs = 44 * bf * (qn ** 2) * (ks ** 2) * qd * (sd ** me)
        rhs = 7 * (omq ** 3) * (sn ** me)
        return (1 < ell) and (qn < qd) and (da < fe) and (0 < me) and (lhs <= rhs)

    assert check_collar(2, 1, 2, 3, 2, 2, 1, 36)
    assert check_collar(4, 3, 4, 5, 4, 4, 1, 96)
    assert check_collar(8, 4, 5, 6, 5, 8, 2, 160)
    assert check_collar(2, 1, 2, 3, 2, 2, 80, 36)
    ell_near = 8204
    da_near = 1 + 2 * ell_near + 1
    me_near = (4 * (ell_near - 1) - da_near) // 4
    sp_near = pow2k_floor_ratio(101, 100, 12)
    assert (2 ** 12 <= me_near) and (0 < sp_near) and (44 * 2 * (99 ** 2) * 4 * 100 <= 7 * sp_near)
    assert 7 < 44 * 2 * 1 * 4 * 2
    assert 81 * 16 * 20 < 81 * 20 * 20
    assert (4 ** 4) * 24 * 6075 == 2048 * (9 ** 3) * 25 and 2048 * 2 < 6075
    assert 16 * 64 == 4 * (4 ** 4)

    # Field 4:
    for sn, sd, rn, rd in [(3, 2, 5, 2), (8, 3, 10, 3)]:
        assert (sn ** 2 + 4 * (sd ** 2)) * (rd ** 2) == (rn ** 2) * (sd ** 2) and 2 * rd < rn
    e_num = 35280 + 35280 + 17640 + 5880 + 1470 + 294 + 49 + 7 + 1
    assert e_num == 95901 and 19 * e_num < 52 * 35280 and 520 < 570 and 52 * 520 < 57 * 483
    assert 3 * 3 == 2 * 2 + 5 and 9 + 25 < 36
    for q in (2, 3, 4, 10):
        assert 57 * 2 * (2 * q + 1) * ((2 * q + 1) ** (q - 1)) < 520 * (2 * q - 1) * ((2 * q - 1) ** (q - 1))

    # Field 5:
    def in_qc(x0: int, x1: int, x2: int, x3: int, mu: int) -> int:
        p0, p1, p2, p3 = x0 % 2, x1 % 2, x2 % 2, x3 % 2
        if mu == 0:
            return int(p1 == p2 and p2 == p3)
        if mu == 1:
            return int(p2 == p0 and p3 != p0)
        if mu == 2:
            return int(p3 == p0 and p1 != p0)
        if mu == 3:
            return int(p1 == p0 and p2 != p0)
        return 0

    for side in (2, 4):
        chosen = sum(
            in_qc(x0, x1, x2, x3, mu)
            for x0 in range(side) for x1 in range(side) for x2 in range(side) for x3 in range(side)
            for mu in range(4)
        )
        assert chosen == side ** 4
        for x0 in range(side):
            for x1 in range(side):
                for x2 in range(side):
                    for x3 in range(side):
                        for mu, nu in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
                            xm = [x0, x1, x2, x3]
                            xm[mu] = (xm[mu] + 1) % side
                            xn = [x0, x1, x2, x3]
                            xn[nu] = (xn[nu] + 1) % side
                            cnt = (
                                in_qc(x0, x1, x2, x3, mu)
                                + in_qc(xm[0], xm[1], xm[2], xm[3], nu)
                                + in_qc(xn[0], xn[1], xn[2], xn[3], mu)
                                + in_qc(x0, x1, x2, x3, nu)
                            )
                            assert cnt == 1

    # Field 6:
    assert 75 * 4 * 53 == 25 * (8 * 81 - 3 * 4) and 50 < 53
    assert 75 * 32025 * 32025 < 8 * d * d - 3 * 32025 * 32025
    assert 39 * 32025 * 32025 < 4 * d * d < 39 * 32026 * 32026

    # Audit emitted text for forbidden Lean constructs:
    forbidden_patterns = [r"\bsorry\b", r"\bnative_decide\b", r"^\s*axiom\b", r"\bFloat\b", r"\bInt\b"]
    for pat in forbidden_patterns:
        assert not re.search(pat, LEAN_TEXT, flags=re.MULTILINE), f"Forbidden pattern {pat!r} found!"


def main() -> None:
    dual_verify_lean_semantics()
    out_lean = Path(__file__).resolve().parent / "CruxExerciseAgy.lean"
    out_lean.write_text(LEAN_TEXT, encoding="utf-8")
    digest = hashlib.sha256(LEAN_TEXT.encode("utf-8")).hexdigest()
    print(f"Wrote and dual-verified {out_lean} ({len(LEAN_TEXT.splitlines())} lines, sha256={digest[:16]}...)")


if __name__ == "__main__":
    main()

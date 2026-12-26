import Init

/-!
Small, self-contained natural-number kernel-reduction certificate for
`library/gap-crux-carbon3.md` (Sections 1–8), generated and dual-verified by
`carbon3/crux3_verify_sec5_rg_and_lean.py`.

Design rules (matching `agy-exercise/CruxExerciseAgy.lean`, FINISH row 1978 receipt):
  - `import Init` only (zero external dependencies),
  - 100% pure `Nat`/`Bool` arithmetic (`Nat.ble`, `Nat.beq`, `decide +kernel`; zero `Int`,
    zero compiler-evaluated tactics, zero proof placeholders, zero unguarded `Nat` subtractions),
  - max list length = 16, max recursion depth <= 64, zero `match` indentation blocks,
  - verified at the end via `#print axioms`.
  - NOTE: Not called Lean-checked until an external Lean 4.36.0 receipt confirms compilation.
-/

set_option autoImplicit false

namespace CruxCarbon3

set_option maxRecDepth 8192
set_option maxHeartbeats 0
set_option exponentiation.threshold 1024

def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b

def natMax (a b : Nat) : Nat := if Nat.ble a b then b else a

def natMax1 (n : Nat) : Nat := if Nat.ble n 1 then 1 else n

def natMax3 (a b c : Nat) : Nat := natMax (natMax a b) c

def rangeList : Nat → List Nat
  | 0 => []
  | n + 1 => rangeList n ++ [n]

def sqScale30 : Nat := 10 ^ 30
def sqCap220 : Nat := 10 ^ 220

def powStepFloor (scale cap a : Nat) : Nat :=
  let sq := (a * a) / scale
  let lim := cap * scale
  if Nat.ble lim sq then lim else sq

def pow2kFloorRatio (sNum sDen k : Nat) : Nat :=
  let rec loop : Nat → Nat → Nat
    | 0, a => a / sqScale30
    | m + 1, a => loop m (powStepFloor sqScale30 sqCap220 a)
  loop k ((sNum * sqScale30) / sDen)

-- ============================================================================
-- Field 1 (Section 1, Theorem 1.1): Pure-Nat Polynomial Identities for 4 G_3
-- ============================================================================

def checkWatsonLoAt (t : Nat) : Bool :=
  let p8 := 8 + 4 * t + 3 * t * t
  let lhs := 64 + t * p8 * p8
  let rhs := p8 * p8 + t * t * t * (40 + 15 * t + 9 * t * t)
  Nat.beq lhs rhs

def checkWatsonHiAt (v : Nat) : Bool :=
  let v1 := 1 + v
  let nv := 64 * v1 * v1 * v1 + 16 * v * v1 * v1 + 6 * v * v * v1 + 5 * v * v * v
  let lhs := (2 + v) * nv * nv
  let rhs := 8192 * (v1 ^ 7) + v * v * v * (640 + 2120 * v + 2444 * v * v + 1078 * v * v * v + 89 * v * v * v * v)
  Nat.beq lhs rhs

def sec1WatsonPolynomialCertOK : Bool :=
  let loOK := (rangeList 7).all checkWatsonLoAt
  let hiOK := (rangeList 8).all checkWatsonHiAt
  let machinOK := Nat.beq (120 * 239) (28561 + 119) && Nat.beq (119 * 239 + 120) 28561
  loOK && hiOK && machinOK

-- ============================================================================
-- Field 2 (Section 2, Theorems 2.1(a) & 2.3): G_{2,3} Moment Surplus & Clifford Algebra
-- Signed entries in {-1, 0, +1} encoded as `(pos, neg) : Nat × Nat` (pure Nat!).
-- ============================================================================

def cliffEntryPM (m i j : Nat) : Nat × Nat :=
  if Nat.beq m 0 then
    if Nat.beq i 0 && Nat.beq j 1 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 0 then (1, 0)
    else if Nat.beq i 2 && Nat.beq j 3 then (0, 1)
    else if Nat.beq i 3 && Nat.beq j 2 then (1, 0)
    else (0, 0)
  else if Nat.beq m 1 then
    if Nat.beq i 0 && Nat.beq j 2 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 3 then (1, 0)
    else if Nat.beq i 2 && Nat.beq j 0 then (1, 0)
    else if Nat.beq i 3 && Nat.beq j 1 then (0, 1)
    else (0, 0)
  else
    if Nat.beq i 0 && Nat.beq j 3 then (0, 1)
    else if Nat.beq i 1 && Nat.beq j 2 then (0, 1)
    else if Nat.beq i 2 && Nat.beq j 1 then (1, 0)
    else if Nat.beq i 3 && Nat.beq j 0 then (1, 0)
    else (0, 0)

def mulPM (x y : Nat × Nat) : Nat × Nat :=
  (x.1 * y.1 + x.2 * y.2, x.1 * y.2 + x.2 * y.1)

def addPM (x y : Nat × Nat) : Nat × Nat :=
  (x.1 + y.1, x.2 + y.2)

def termAntiCommPM (a b i j k : Nat) : Nat × Nat :=
  addPM (mulPM (cliffEntryPM a i k) (cliffEntryPM b k j))
        (mulPM (cliffEntryPM b i k) (cliffEntryPM a k j))

def checkCliffAntiComm (a b i j : Nat) : Bool :=
  let s01 := addPM (termAntiCommPM a b i j 0) (termAntiCommPM a b i j 1)
  let s23 := addPM (termAntiCommPM a b i j 2) (termAntiCommPM a b i j 3)
  let tot := addPM s01 s23
  let targetNeg := if Nat.beq a b && Nat.beq i j then 2 else 0
  Nat.beq (tot.1 + targetNeg) tot.2

def sec2DiaG23AndCliffordCertOK : Bool :=
  let g23SurplusOK := Nat.beq (540 + 864 + 371) (459 + 864 + 399 + 53)
  let idx3 := rangeList 3
  let idx4 := rangeList 4
  let cliffOK :=
    idx3.all (fun a =>
      idx3.all (fun b =>
        idx4.all (fun i =>
          idx4.all (fun j => checkCliffAntiComm a b i j))))
  g23SurplusOK && cliffOK

-- ============================================================================
-- Field 3 (Section 3, Theorems 3.1 & 3.2): Irreducible SAW Bridges & Bessel Bounds
-- ============================================================================

def sawBridgeCounts11 : List (Nat × Nat) :=
  [(1, 1), (2, 4), (3, 12), (4, 36), (5, 100), (6, 296),
   (7, 924), (8, 3276), (9, 12672), (10, 52004), (11, 217776)]

def sumBridge10 : List (Nat × Nat) → Nat
  | [] => 0
  | p :: rest =>
    (if Nat.ble p.1 10 then p.2 * (5 ^ p.1) * (21 ^ (10 - p.1)) else 0) + sumBridge10 rest

def sumBridge11 : List (Nat × Nat) → Nat
  | [] => 0
  | p :: rest =>
    (if Nat.ble p.1 11 then p.2 * (25 ^ p.1) * (106 ^ (11 - p.1)) else 0) + sumBridge11 rest

def sec3SawBridgeAndBesselCertOK : Bool :=
  let bridge10OK := natLt (21 ^ 10) (sumBridge10 sawBridgeCounts11)
  let bridge11OK := natLt (106 ^ 11) (sumBridge11 sawBridgeCounts11)
  let bessel099OK := natLt (25 * 249801) (59400 * 106)
  let smallBeta16OK := natLt (11 ^ 13) (4 * (10 ^ 13))
  bridge10OK && bridge11OK && bessel099OK && smallBeta16OK

-- ============================================================================
-- Field 4 (Section 4, Theorem 4.1): Calibrated Two-Wilson Marked-Transfer Constants
-- ============================================================================

def sec4MarkTwoWilsonCertOK : Bool :=
  let d := 362880
  let piOK := Nat.beq (d / 2 + d / 160 + d / 3) (d / 24 + d / 896 + d / 81 + 47 * (d / 60) + 407)
  let expOK := natLt 6600 (3 * 2209) && natLt 1650 2209 && natLt (8 * 1025 * 826) (3 * 1024 * 2209)
  let varOK := natLt (88 * (4 * 10000 + 512)) (512 * 10000) && natLt 40 88
  let purOK := natLt (100 * 100 * 4 * 457) (99 * 99 * 3 * 625) && natLt (2 * 625) (3 * 457)
  piOK && expOK && varOK && purOK

-- ============================================================================
-- Field 5 (Section 5, Theorem 5.1 & Complete Row 1981 Strip Exit Repair):
-- Center-Orbit Seam Cancellation & Full Repaired 0.468 / 0.472 Strip Exits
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

def checkIrxBall (b : IrxBallSpec) : Bool :=
  let n0 := 4 * (2 ^ b.kExp)
  let kTrunc := n0 / 16
  let geomOK :=
    Nat.beq (n0 % 2) 0 &&
    Nat.ble (8 * (b.h + 3)) n0 &&
    Nat.ble 400 kTrunc &&
    natLt (n0 / 4 + 2 * natMax1 (kTrunc - 1) + b.h + 1) (n0 / 2)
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
  let purTruncOK := Nat.ble (1000 * 8 * nSp3 * n0 * b.rNum) (b.rDen * pow2Lb)
  let purDobrOK := Nat.ble (1000 * 2 * prefNum * nSp3 * (n0 ^ 2)) (12 * prefDen * sPowLb)
  geomOK && natLt 0 sPowLb && natLt 0 prefDen &&
  cubTruncOK && cubDobrOK && purTruncOK && purDobrOK

structure Strip3TypeCert where
  nSide : Nat
  xNum : Nat
  lamNum : Nat
  vNum : Nat
  rDenPow : Nat
  sNum : Nat
  sDen : Nat
  kExp : Nat
  Ani : Nat
  Ane : Nat
  Ae : Nat
  Pi : Nat
  Pe : Nat
  Oi : Nat
  Oe : Nat
  Rni : Nat
  Rne : Nat
  Re : Nat
  Uni : Nat
  Une : Nat
  Ue : Nat
  Yi : Nat
  Ye : Nat
  Tni : Nat
  Tne : Nat
  Te : Nat
  Wni : Nat
  Wne : Nat
  We : Nat
  Zi : Nat
  Ze : Nat
  jStar10 : Nat
  zMax : Nat

def checkStrip3TypeRepaired (c : Strip3TypeCert) : Bool :=
  let D := 10000
  let xN := c.xNum
  let xD := 1000
  let orderHypOK :=
    Nat.ble 4 c.nSide && Nat.ble 1 c.rDenPow && Nat.ble 10 c.jStar10 &&
    natLt 20 c.lamNum && Nat.ble c.lamNum c.vNum &&
    Nat.ble c.Ani c.Ane && Nat.ble c.Uni c.Une && Nat.ble c.Wni c.Wne
  if !orderHypOK then false
  else
    let Amax := natMax3 c.Ani c.Ane c.Ae
    let Pmax := natMax c.Pi c.Pe
    let Omax := natMax c.Oi c.Oe
    let piOK := Nat.ble (4 * D * xD + xN * (4 * c.Ani + c.Pi + Pmax)) (c.Pi * xD)
    let peOK := Nat.ble ((80 + c.lamNum) * D * xD + xN * (80 * c.Ane + c.lamNum * c.Ae + 20 * c.Pi)) (20 * c.Pe * xD)
    let oiOK := Nat.ble (xN * (4 * c.Ani + c.Oi + Omax)) (c.Oi * xD)
    let oeOK := Nat.ble (xN * (80 * c.Ane + c.lamNum * c.Ae + 20 * c.Oi)) (20 * c.Oe * xD)
    let Bni11 := xN * ((3 * c.Ani + c.Ane) * D + natMax (c.Oi * D) (c.Rni * Amax))
    let Bne11_20 := xN * ((20 * (2 * c.Ane + c.Ani) + c.lamNum * c.Ae) * D + 20 * natMax (c.Oe * D) (c.Rne * Amax))
    let Be11_20 := xN * (80 * c.Ane * D + natMax (20 * c.Oe * D) (c.Re * c.lamNum * Amax))
    let aniOK := Nat.ble (D * D * xD + Bni11 + xN * c.Pi * D) (c.Ani * D * xD)
    let aneOK := Nat.ble (20 * D * D * xD + Bne11_20 + 20 * xN * c.Pe * D) (20 * c.Ane * D * xD)
    let aeOK  := Nat.ble (c.lamNum * D * D * xD + Be11_20 + 20 * xN * c.Pe * D) (c.lamNum * c.Ae * D * xD)
    let rniOK := Nat.ble (xN * (D * D * xD + Bni11)) (c.Rni * D * xD * xD)
    let rneOK := Nat.ble (xN * (20 * D * D * xD + Bne11_20)) (20 * c.Rne * D * xD * xD)
    let reOK  := Nat.ble (xN * (c.lamNum * D * D * xD + Be11_20)) (c.lamNum * c.Re * D * xD * xD)
    let Umax := natMax3 c.Uni c.Une c.Ue
    let Ymax := natMax c.Yi c.Ye
    let yiOK := Nat.ble (c.vNum * D * xD + 20 * xN * (4 * c.Uni + c.Yi + Ymax)) (20 * c.Yi * xD)
    let yeOK := Nat.ble (c.vNum * D * xD + xN * (80 * c.Une + c.lamNum * c.Ue + 20 * c.Yi)) (20 * c.Ye * xD)
    let Cni11 := natMax (xN * (3 * c.Uni + c.Une + c.Yi) * D) (c.Tni * D * xD + xN * ((3 * c.Uni + c.Une) * D + c.Rni * Umax))
    let Cne11_20 := natMax (xN * (20 * (2 * c.Une + c.Uni + c.Ye) + c.lamNum * c.Ue) * D) (20 * c.Tne * D * xD + xN * ((20 * (2 * c.Une + c.Uni) + c.lamNum * c.Ue) * D + 20 * c.Rne * Umax))
    let Ce11_20 := natMax (20 * xN * (4 * c.Une + c.Ye) * D) (c.Te * c.lamNum * D * xD + xN * (80 * c.Une * D + c.Re * c.lamNum * Umax))
    let uniOK := Nat.ble (D * D * xD + Cni11 + xN * c.Yi * D) (c.Uni * D * xD)
    let uneOK := Nat.ble (20 * D * D * xD + Cne11_20 + 20 * xN * c.Ye * D) (20 * c.Une * D * xD)
    let ueOK  := Nat.ble (c.vNum * D * D * xD + Ce11_20 + 20 * xN * c.Ye * D) (c.lamNum * c.Ue * D * xD)
    let tniOK := Nat.ble (xN * (D * D * xD + Cni11)) (c.Tni * D * xD * xD)
    let tneOK := Nat.ble (xN * (20 * D * D * xD + Cne11_20)) (20 * c.Tne * D * xD * xD)
    let teOK  := Nat.ble (xN * (c.vNum * D * D * xD + Ce11_20)) (c.lamNum * c.Te * D * xD * xD)
    let Wmax := natMax3 c.Wni c.Wne c.We
    let Zmax := natMax c.Zi c.Ze
    let ziOK := Nat.ble (c.vNum * D * xD + 20 * xN * (4 * c.Wni + c.Zi + Zmax)) (20 * c.Zi * xD)
    let zeOK := Nat.ble (c.vNum * D * xD + xN * (80 * c.Wne + c.lamNum * c.We + 20 * c.Zi)) (20 * c.Ze * xD)
    let rootOKFor (nc : Nat) : Bool :=
      Nat.ble ((D + nc * c.Tni) * D * xD + xN * ((3 * c.Wni + c.Wne + (2 - nc) * c.Zi) * D + nc * c.Rni * Wmax)) (c.Wni * D * xD) &&
      Nat.ble (20 * (D + nc * c.Tne) * D * xD + xN * ((20 * (2 * c.Wne + c.Wni + (2 - nc) * c.Ze) + c.lamNum * c.We) * D + 20 * nc * c.Rne * Wmax)) (20 * c.Wne * D * xD) &&
      Nat.ble ((c.vNum * D + nc * c.Te * c.lamNum) * D * xD + xN * (80 * c.Wne * D + nc * c.Re * c.lamNum * Wmax + 20 * (2 - nc) * c.Ze * D)) (c.lamNum * c.We * D * xD)
    let remNi20 := 20 * (2 * c.Wni + c.Wne)
    let remNe20 := 20 * (c.Wne + c.Wni) + natMax (20 * c.Wne) (c.lamNum * c.We)
    let cNiNum (nc : Nat) : Nat := xN * (20 * (D + nc * c.Tni) * D * xD + xN * (remNi20 * D + 20 * nc * c.Rni * Wmax + 20 * (2 - nc) * c.Zi * D))
    let cNeNum (nc : Nat) : Nat := xN * (20 * (D + nc * c.Tne) * D * xD + xN * (remNe20 * D + 20 * nc * c.Rne * Wmax + 20 * (2 - nc) * c.Ze * D))
    let cNi := natMax (cNiNum 1) (cNiNum 2)
    let cNe := natMax (cNeNum 1) (cNeNum 2)
    let cPl := xN * natMax3 (c.lamNum * c.We) (20 * c.Zi) (20 * c.Ze) * D * xD
    let cDen := 20 * D * D * xD * xD
    let N := c.nSide
    let alphaNumN := 4 * N * (N - 2) * cNi + 16 * N * cNe
    let alphaDenN := 2 * N * N * cDen
    let alphaNumP := 20 * (4 * N * (N - 1) * cNi + 8 * N * cNe + (2 * N + 2) * cPl)
    let alphaDenP := c.vNum * N * (N + 1) * cDen
    let jCapRepairedOK :=
      Nat.ble (10 * Wmax) (c.jStar10 * D) &&
      Nat.ble (10 * Umax * xD * D + xN * Amax * c.jStar10 * D) (c.jStar10 * D * xD * D) &&
      Nat.ble (10 * c.Yi * xD + xN * c.Pi * c.jStar10) (10 * c.zMax * D * xD) &&
      Nat.ble (10 * c.Ye * xD + xN * c.Pe * c.jStar10) (10 * c.zMax * D * xD) &&
      Nat.ble c.Zi (c.zMax * D) && Nat.ble c.Ze (c.zMax * D) &&
      Nat.ble (c.lamNum * c.jStar10) (200 * c.zMax) &&
      Nat.ble (200 * c.zMax) (c.vNum * c.jStar10)
    let Mw := 32 * c.rDenPow
    let kNum := (2 * Mw - 1) * (Mw - 1) * 1732 + 2 * Mw * 1000
    let kDen := 8 * (Mw - 1) * (Mw - 1) * 1732
    let tauDen := c.sDen * kDen
    let tauNum := natMax tauDen (4 * c.sNum * kNum)
    let minCheckOK := Nat.ble (c.vNum * (N + 1)) (40 * N)
    let rhoNum := 3 * (c.sNum ^ 3)
    let rhoDen := 64 * c.rDenPow * (c.sDen ^ 3)
    let denCommon := 10 * tauDen * rhoDen
    let subTerm := (c.jStar10 - 10) * (tauNum - tauDen) * rhoDen + 10 * c.zMax * tauDen * rhoNum
    let posDenOK := natLt subTerm denCommon
    if !posDenOK then false
    else
      let den17 := denCommon - subTerm
      let q17BranchOK (aN aD : Nat) : Bool :=
        let num17 :=
          10 * aN * tauNum * rhoDen * c.vNum * (N + 1) +
          10 * aD * c.zMax * 40 * N * tauDen * rhoNum
        natLt (10000 * num17) (9995 * aD * c.vNum * (N + 1) * den17)
      let dNum20 := 2 * (2 * N * (N + 1) * c.vNum + 80 * N * N)
      let irxOK := checkIrxBall {
        betaNum := 4 * xN, betaDen := xD,
        rNum := 1, rDen := c.rDenPow,
        sNum := c.sNum, sDen := c.sDen,
        oneMinusQDen := 10000, oneMinusQNum := 5,
        dNum := dNum20, dDen := 20,
        g := 1, nMinus := N * (N + 1), h := N + 3, kExp := c.kExp
      }
      piOK && peOK && oiOK && oeOK && aniOK && aneOK && aeOK && rniOK && rneOK && reOK &&
      yiOK && yeOK && uniOK && uneOK && ueOK && tniOK && tneOK && teOK &&
      ziOK && zeOK && rootOKFor 1 && rootOKFor 2 &&
      natLt alphaNumN alphaDenN && natLt alphaNumP alphaDenP &&
      jCapRepairedOK && minCheckOK &&
      q17BranchOK alphaNumN alphaDenN && q17BranchOK alphaNumP alphaDenP && irxOK

def cert0468Repaired : Strip3TypeCert := {
  nSide := 32, xNum := 117, lamNum := 23, vNum := 37, rDenPow := 1024,
  sNum := 100001, sDen := 100000, kExp := 25,
  Ani := 42466, Ane := 44280, Ae := 39838, Pi := 79325, Pe := 86870, Oi := 26380, Oe := 29176,
  Rni := 3885, Rne := 3994, Re := 3630,
  Uni := 42147, Une := 43996, Ue := 45921, Yi := 50072, Ye := 51133,
  Tni := 4249, Tne := 4450, Te := 4767,
  Wni := 43522, Wne := 45717, We := 48336, Zi := 50964, Ze := 52368,
  jStar10 := 96, zMax := 16
}

def cert0472Repaired : Strip3TypeCert := {
  nSide := 128, xNum := 118, lamNum := 23, vNum := 39, rDenPow := 256,
  sNum := 50001, sDen := 50000, kExp := 24,
  Ani := 43426, Ane := 45263, Ae := 40695, Pi := 80354, Pe := 87875, Oi := 27275, Oe := 30111,
  Rni := 4008, Rne := 4120, Re := 3741,
  Uni := 44093, Une := 46187, Ue := 48731, Yi := 52959, Ye := 54168,
  Tni := 4468, Tne := 4699, Te := 5097,
  Wni := 45648, Wne := 48134, We := 51454, Zi := 53980, Ze := 55578,
  jStar10 := 106, zMax := 17
}

def countEvenParityMasks : List Nat → Nat
  | [] => 0
  | mask :: rest =>
    let par := (mask % 2 + (mask / 2) % 2 + (mask / 4) % 2 + (mask / 8) % 2) % 2
    (if Nat.beq par 0 then 1 else 0) + countEvenParityMasks rest

def sec5CenterOrbitRgAndStripRepairCertOK : Bool :=
  let orbitZeroOK := Nat.beq (countEvenParityMasks (rangeList 16)) 8
  let qFib0380OK := natLt 133097090 135691641
  orbitZeroOK && qFib0380OK &&
  checkStrip3TypeRepaired cert0468Repaired && checkStrip3TypeRepaired cert0472Repaired

-- ============================================================================
-- Field 6 (Section 6, Lemma 6.1 & Theorem 6.2):
-- Bessel Curvature Polynomial Identity & Q_{8x8} (0.4920) / Q_{12x12} (0.5000) / Height (0.52021) IR-X Exits
-- ============================================================================

def checkLemma61CurvPolyAt (k : Nat) : Bool :=
  let j := k + 1
  let lhs := (j + 2) * (j + 3) * (j + 3) * (j + 4)
  let rhs := 24 * (2 * j + 3) + 6 * j * (j + 3) * (j + 4) + j * k * (j * j + 7 * j + 18)
  Nat.beq lhs rhs

def irxSpecQ8x8At04920 : IrxBallSpec := {
  betaNum := 123, betaDen := 250, rNum := 3, rDen := 25600000,
  sNum := 88003, sDen := 88000, oneMinusQDen := 2000, oneMinusQNum := 3,
  dNum := 25256, dDen := 25, g := 1, nMinus := 72, h := 11, kExp := 28
}

def irxSpecQ12x12At05000 : IrxBallSpec := {
  betaNum := 1, betaDen := 2, rNum := 1, rDen := 9472000,
  sNum := 20001, sDen := 20000, oneMinusQDen := 1000, oneMinusQNum := 3,
  dNum := 57036, dDen := 25, g := 1, nMinus := 156, h := 15, kExp := 28
}

def irxSpecHeight052021 : IrxBallSpec :=
  let nHt := 2 ^ 31
  let bHt := 6 * nHt * nHt + 2 * nHt
  let hHt := nHt + 3
  let nMinHt := nHt * (nHt + 1)
  let nPlusHt := 2 * nHt * nHt
  let e8 := 100000000
  {
    betaNum := 52021, betaDen := 100000, rNum := 399, rDen := 64 * e8 * bHt,
    sNum := 8 * hHt * e8 + 399, sDen := 8 * hHt * e8,
    oneMinusQDen := 2 * e8, oneMinusQNum := 399,
    dNum := 12 * nMinHt + 4 * nPlusHt, dDen := 1,
    g := 1, nMinus := nMinHt, h := hHt, kExp := 64
  }

def sec6StrongAlternatingStarCertOK : Bool :=
  let polyOK := (rangeList 8).all checkLemma61CurvPolyAt
  let qMarginsOK := natLt (398590533 * 1000) (997 * 400000000) && natLt (3575162633 * 500) (497 * 3600000000)
  let uHt := 258531
  let aHt := 258974
  let e8 := 100000000
  let htPremOK :=
    Nat.ble uHt (2 * aHt) && Nat.ble (2 * aHt) (3 * uHt) &&
    natLt ((176085443407 * 132808441856 + 1021047 * 176087500000) * e8 + 399 * 176087500000 * 132808441856)
          (e8 * 176087500000 * 132808441856)
  polyOK && qMarginsOK && htPremOK &&
  checkIrxBall irxSpecQ8x8At04920 && checkIrxBall irxSpecQ12x12At05000 && checkIrxBall irxSpecHeight052021

-- ============================================================================
-- Field 7 (Section 7, Theorem 7.1): Shell Budget & L_c=2 RG Entry Ordering to 3/10
-- ============================================================================

def sec7RgEntry0300CertOK : Bool :=
  let shellPowOK := natLt (5 * (501 ^ 4)) (6 * (500 ^ 4))
  let qSurvOK := natLt (242094171069 * 100) (61 * 399746591800) && natLt (352360559 * 4) (3 * 500212165)
  let rhoOK := natLt (19371477399649480012923 * 1000) (991 * 19550000000000000000000)
  let orderOK :=
    natLt (21 * 9) (2 * 100) && natLt (2 * 4) (1 * 9) &&
    natLt (1 * 250) (69 * 4) && natLt (69 * 27) (8 * 250) && natLt (8 * 10) (3 * 27)
  shellPowOK && qSurvOK && rhoOK && orderOK

-- ============================================================================
-- Field 8 (Section 8, Theorems 8.1 & 8.2 & Corollary 8.3):
-- Klein-K_4 4-Chromatic Plaquette-Rainbow Partition on (Z/2Z)^4, Two-Wilson Constants & (BN') Sharpening
-- ============================================================================

def chiColorZ24 (x mu : Nat) : Nat :=
  let x0 := x % 2
  let x1 := (x / 2) % 2
  let x2 := (x / 4) % 2
  let x3 := (x / 8) % 2
  if Nat.beq mu 0 then 2 * ((x1 + x3) % 2) + ((x2 + x3) % 2)
  else if Nat.beq mu 1 then 2 * ((x0 + x2) % 2) + ((x2 + x3 + 1) % 2)
  else if Nat.beq mu 2 then 2 * ((x1 + x3 + 1) % 2) + ((x0 + x1 + 1) % 2)
  else 2 * ((x0 + x2 + 1) % 2) + ((x0 + x1) % 2)

def flipSiteBitZ24 (x mu : Nat) : Nat :=
  let b0 := (x % 2 + (if Nat.beq mu 0 then 1 else 0)) % 2
  let b1 := ((x / 2) % 2 + (if Nat.beq mu 1 then 1 else 0)) % 2
  let b2 := ((x / 4) % 2 + (if Nat.beq mu 2 then 1 else 0)) % 2
  let b3 := ((x / 8) % 2 + (if Nat.beq mu 3 then 1 else 0)) % 2
  b0 + 2 * b1 + 4 * b2 + 8 * b3

def countEdgesOfColorOnSites (c : Nat) : List Nat → Nat
  | [] => 0
  | x :: rest =>
    (if Nat.beq (chiColorZ24 x 0) c then 1 else 0) + (if Nat.beq (chiColorZ24 x 1) c then 1 else 0) +
    (if Nat.beq (chiColorZ24 x 2) c then 1 else 0) + (if Nat.beq (chiColorZ24 x 3) c then 1 else 0) +
    countEdgesOfColorOnSites c rest

def checkPlaquetteRainbowZ24 (x mu nu : Nat) : Bool :=
  if natLt mu nu then
    let xm := flipSiteBitZ24 x mu
    let xn := flipSiteBitZ24 x nu
    let mask := (2 ^ chiColorZ24 x mu) + (2 ^ chiColorZ24 xm nu) + (2 ^ chiColorZ24 xn mu) + (2 ^ chiColorZ24 x nu)
    Nat.beq mask 15
  else true

def qBasisIdx (a b : Nat) : Nat :=
  if Nat.beq a 0 then b
  else if Nat.beq b 0 then a
  else if Nat.beq a b then 0
  else 6 - a - b

def qBasisNeg (a b : Nat) : Bool :=
  if Nat.beq a 0 || Nat.beq b 0 then false
  else if Nat.beq a b then true
  else (Nat.beq a 2 && Nat.beq b 1) || (Nat.beq a 3 && Nat.beq b 2) || (Nat.beq a 1 && Nat.beq b 3)

def boolEq (a b : Bool) : Bool := (a && b) || (!a && !b)

def cor83UnitTermPM (w q c comp j : Nat) : Nat × Nat :=
  let lHit := Nat.beq (qBasisIdx j q) c && Nat.beq (qBasisIdx j w) comp
  let lSame := boolEq (qBasisNeg j q) (qBasisNeg j w)
  let rHit := Nat.beq (qBasisIdx q j) c && Nat.beq (qBasisIdx w j) comp
  let rSame := boolEq (qBasisNeg q j) (qBasisNeg w j)
  let lp : Nat × Nat := if lHit then (if lSame then (1, 0) else (0, 1)) else (0, 0)
  let rp : Nat × Nat := if rHit then (if rSame then (1, 0) else (0, 1)) else (0, 0)
  addPM lp rp

def checkCor83QuatAt (w q c comp : Nat) : Bool :=
  let t12 := addPM (cor83UnitTermPM w q c comp 1) (cor83UnitTermPM w q c comp 2)
  let tot := addPM t12 (cor83UnitTermPM w q c comp 3)
  let rhsPos := if Nat.beq w q && Nat.beq c comp then 2 else 0
  let rhsNeg := if Nat.beq c w && Nat.beq q comp then 2 else 0
  Nat.beq (tot.1 + rhsNeg) (tot.2 + rhsPos)

def sec8ChromaticRainbowCertOK : Bool :=
  let sites16 := rangeList 16
  let dirs4 := rangeList 4
  let countsOK := dirs4.all (fun c => Nat.beq (countEdgesOfColorOnSites c sites16) 16)
  let rainbowOK :=
    sites16.all (fun x =>
      dirs4.all (fun mu =>
        dirs4.all (fun nu => checkPlaquetteRainbowZ24 x mu nu)))
  let quatIdOK :=
    dirs4.all (fun w =>
      dirs4.all (fun q =>
        dirs4.all (fun c =>
          dirs4.all (fun comp => checkCor83QuatAt w q c comp))))
  let expConstsOK := natLt (271 * 720) (1957 * 100) && natLt (128 * (100 ^ 5)) (271 ^ 5) && natLt 216 225
  let d51 := 20 * 3240 + 408 * 171
  let bn5150OK :=
    Nat.beq (5 * 3 + 1 * 2) 17 &&
    natLt (47241 * 400) (87 * 87 * 2500) &&
    Nat.beq ((d51 + 12 * 85 * 171) * 14952) (12 * d51 * 2861) &&
    natLt (2861 * 256) (49 * 14952) && natLt (49 * 125) (24 * 256) &&
    natLt (4 * 51 * 51 * 2861 * 5) (4 * 50 * 50 * 14952)
  let d28 := 100 * 3240 + 408 * 969
  let bn2825OK :=
    natLt (55801 * 10000) (473 * 473 * 2500) &&
    Nat.beq ((d28 + 12 * 85 * 969) * 239784) (12 * d28 * 47437) &&
    Nat.beq (4 * 28 * 28 * 47437 * 4) 595049728 &&
    Nat.beq (25 * 25 * 239784 * 4) 599460000 &&
    natLt 595049728 599460000
  let bnForestOK :=
    natLt (96 * 25) (49 * 49) &&
    natLt (199 * (7 * 10 * 99 * 99 + 49 * 16 * 100) * 51) (25 * 198 * 160 * 99 * 99)
  let dm1 := 20 * 2835 + 353 * 171
  let dm3 := 50 * 2835 + 353 * 447
  let bnMatchOK :=
    Nat.beq (15 * 21 + 19 * 2) 353 &&
    Nat.beq ((56 * dm1 + 12 * 15 * 353 * 171) * 2185176) (12 * 56 * dm1 * 483913) &&
    natLt (479 * 2185176) (483913 * 2328) &&
    natLt (483913 * 9) (2 * 2185176) &&
    natLt 50146 (112 * 112 * 4) &&
    Nat.beq ((56 * dm3 + 12 * 15 * 353 * 447) * 16774296) (12 * 56 * dm3 * 3764723) &&
    natLt (1243 * 16774296) (3764723 * 5976) &&
    natLt (4 * 211 * 211 * 3764723) (200 * 200 * 16774296)
  countsOK && rainbowOK && quatIdOK && expConstsOK && bn5150OK && bn2825OK && bnForestOK && bnMatchOK

-- ============================================================================
-- Master Certificate
-- ============================================================================

structure CruxCarbon3MasterCertificate : Prop where
  field1Sec1Watson : sec1WatsonPolynomialCertOK = true
  field2Sec2Dia : sec2DiaG23AndCliffordCertOK = true
  field3Sec3Saw : sec3SawBridgeAndBesselCertOK = true
  field4Sec4Mark : sec4MarkTwoWilsonCertOK = true
  field5Sec5RgAndStrip : sec5CenterOrbitRgAndStripRepairCertOK = true
  field6Sec6Strong : sec6StrongAlternatingStarCertOK = true
  field7Sec7RgEntry : sec7RgEntry0300CertOK = true
  field8Sec8Chromatic : sec8ChromaticRainbowCertOK = true

theorem crux_carbon3_master_certificate : CruxCarbon3MasterCertificate where
  field1Sec1Watson := by decide +kernel
  field2Sec2Dia := by decide +kernel
  field3Sec3Saw := by decide +kernel
  field4Sec4Mark := by decide +kernel
  field5Sec5RgAndStrip := by decide +kernel
  field6Sec6Strong := by decide +kernel
  field7Sec7RgEntry := by decide +kernel
  field8Sec8Chromatic := by decide +kernel

end CruxCarbon3

#print axioms CruxCarbon3.crux_carbon3_master_certificate

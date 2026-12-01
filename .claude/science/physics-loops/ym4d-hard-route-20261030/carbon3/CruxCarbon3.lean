import Init

/-!
Small, self-contained natural-number kernel-reduction certificate for
`library/gap-crux-carbon3.md` (Sections 1–5), generated and dual-verified by
`carbon3/crux3_verify_sec5_rg_and_lean.py`.

Design rules (matching `agy-exercise/CruxExerciseAgy.lean`, FINISH row 1978 receipt):
  - `import Init` only (zero external dependencies),
  - 100% pure `Nat`/`Bool` arithmetic (`Nat.ble`, `Nat.beq`, `decide +kernel`; zero `Int`,
    zero `native_decide`, zero `sorry`),
  - max list length = 16, max recursion depth <= 16, zero `match` indentation blocks,
  - verified at the end via `#print axioms`.
  - NOTE: Not called Lean-checked until an external Lean 4.36.0 receipt confirms compilation.
-/

set_option autoImplicit false

namespace CruxCarbon3

set_option maxRecDepth 4096
set_option maxHeartbeats 0

def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b

def natMax (a b : Nat) : Nat := if Nat.ble a b then b else a

def natMax3 (a b c : Nat) : Nat := natMax (natMax a b) c

def rangeList : Nat → List Nat
  | 0 => []
  | n + 1 => rangeList n ++ [n]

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
  let machinOK := Nat.beq (120 * 239 - 119) 28561 && Nat.beq (119 * 239 + 120) 28561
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
  let g23SurplusOK := Nat.beq ((540 + 864 + 371) - (459 + 864 + 399)) 53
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
    p.2 * (25 ^ p.1) * (106 ^ (11 - p.1)) + sumBridge11 rest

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
  let piNum := (d / 2 - d / 24 + d / 160 - d / 896) + (d / 3 - d / 81) - 47 * (d / 60)
  let piOK := Nat.beq piNum 407
  let expOK := natLt 6600 (3 * 2209) && natLt 1650 2209
  let varOK := natLt (88 * (4 * 10000 + 512)) (512 * 10000) && natLt 40 88
  let purOK := natLt (100 * 100 * 4 * 457) (99 * 99 * 3 * 625) && natLt (2 * 625) (3 * 457)
  piOK && expOK && varOK && purOK

-- ============================================================================
-- Field 5 (Section 5, Theorem 5.1 & Row 1981 Strip Scale Repair):
-- Center-Orbit Seam Cancellation & Repaired 0.468 / 0.472 Strip Caps
-- ============================================================================

structure StripCapCert where
  nSide : Nat
  xNum : Nat
  lamNum : Nat
  vNum : Nat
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

def checkStripCapRepaired (c : StripCapCert) : Bool :=
  let D := 10000
  let xN := c.xNum
  let xD := 1000
  let orderHypOK :=
    Nat.ble 4 c.nSide && natLt 20 c.lamNum && Nat.ble c.lamNum c.vNum &&
    Nat.ble c.Ani c.Ane && Nat.ble c.Uni c.Une && Nat.ble c.Wni c.Wne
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
  let jCapRepairedOK :=
    Nat.ble (10 * Wmax) (c.jStar10 * D) &&
    Nat.ble (10 * Umax * xD * D + xN * Amax * c.jStar10 * D) (c.jStar10 * D * xD * D) &&
    Nat.ble (10 * c.Yi * xD + xN * c.Pi * c.jStar10) (10 * c.zMax * D * xD) &&
    Nat.ble (10 * c.Ye * xD + xN * c.Pe * c.jStar10) (10 * c.zMax * D * xD) &&
    Nat.ble c.Zi (c.zMax * D) && Nat.ble c.Ze (c.zMax * D) &&
    Nat.ble (c.lamNum * c.jStar10) (200 * c.zMax) &&
    Nat.ble (200 * c.zMax) (c.vNum * c.jStar10)
  orderHypOK && piOK && peOK && oiOK && oeOK && aniOK && aneOK && aeOK && rniOK && rneOK && reOK &&
  yiOK && yeOK && uniOK && uneOK && ueOK && tniOK && tneOK && teOK &&
  ziOK && zeOK && rootOKFor 1 && rootOKFor 2 && jCapRepairedOK

def cert0468Repaired : StripCapCert := {
  nSide := 32, xNum := 117, lamNum := 23, vNum := 37,
  Ani := 42466, Ane := 44280, Ae := 39838, Pi := 79325, Pe := 86870, Oi := 26380, Oe := 29176,
  Rni := 3885, Rne := 3994, Re := 3630,
  Uni := 42147, Une := 43996, Ue := 45921, Yi := 50072, Ye := 51133,
  Tni := 4249, Tne := 4450, Te := 4767,
  Wni := 43522, Wne := 45717, We := 48336, Zi := 50964, Ze := 52368,
  jStar10 := 96, zMax := 16
}

def cert0472Repaired : StripCapCert := {
  nSide := 128, xNum := 118, lamNum := 23, vNum := 39,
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
  checkStripCapRepaired cert0468Repaired && checkStripCapRepaired cert0472Repaired

-- ============================================================================
-- Master Certificate
-- ============================================================================

structure CruxCarbon3MasterCertificate : Prop where
  field1Sec1Watson : sec1WatsonPolynomialCertOK = true
  field2Sec2Dia : sec2DiaG23AndCliffordCertOK = true
  field3Sec3Saw : sec3SawBridgeAndBesselCertOK = true
  field4Sec4Mark : sec4MarkTwoWilsonCertOK = true
  field5Sec5RgAndStrip : sec5CenterOrbitRgAndStripRepairCertOK = true

theorem crux_carbon3_master_certificate : CruxCarbon3MasterCertificate where
  field1Sec1Watson := by decide +kernel
  field2Sec2Dia := by decide +kernel
  field3Sec3Saw := by decide +kernel
  field4Sec4Mark := by decide +kernel
  field5Sec5RgAndStrip := by decide +kernel

end CruxCarbon3

#print axioms CruxCarbon3.crux_carbon3_master_certificate

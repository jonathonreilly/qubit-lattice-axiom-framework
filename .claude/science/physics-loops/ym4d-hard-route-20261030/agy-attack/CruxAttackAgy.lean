import Init

/-!
Standalone zero-axiom kernel-reduction certificate for
`library/gap-crux-brainstorm-attack-agy.md` (Attack Fronts 1–4),
deterministically generated and dual-verified by `agy-attack/emit_and_verify_lean.py`.

Compatible with Lean 4.36.0 (`lean -j1 -M 4000 agy-attack/CruxAttackAgy.lean`):
  - `import Init` only (zero external dependencies),
  - pure `Nat`/`Bool` kernel reduction (`decide +kernel` only; zero `sorry`/`axiom`/`native_decide`),
  - tail-recursive list helpers + bounded recursion depth <= 64 << 8192,
  - verified at the end via `#print axioms`.
-/

set_option autoImplicit false

namespace CruxAttackAgy

set_option maxRecDepth 8192
set_option maxHeartbeats 0

def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b
def natMax (a b : Nat) : Nat := if Nat.ble a b then b else a
def natMin (a b : Nat) : Nat := if Nat.ble a b then a else b
def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b

def allTail {α : Type} (p : α → Bool) : List α → Bool
  | [] => true
  | x :: xs => if p x then allTail p xs else false

def foldlTail {α β : Type} (f : β → α → β) : List α → β → β
  | [], acc => acc
  | x :: xs, acc => foldlTail f xs (f acc x)

def getNatAt (xs : List Nat) (idx : Nat) : Nat :=
  let rec loop : List Nat → Nat → Nat
    | [], _ => 0
    | x :: _, 0 => x
    | _ :: rest, k + 1 => loop rest k
  loop xs idx

def getPairAt (xs : List (Nat × Nat)) (idx : Nat) : Nat × Nat :=
  let rec loop : List (Nat × Nat) → Nat → Nat × Nat
    | [], _ => (0, 0)
    | x :: _, 0 => x
    | _ :: rest, k + 1 => loop rest k
  loop xs idx

/-- Minimal signed integer built 100% from `Nat` and `Bool` (`Init` primitives only). -/
structure SInt where
  neg : Bool
  mag : Nat

def sNorm (x : SInt) : SInt :=
  if Nat.beq x.mag 0 then { neg := false, mag := 0 } else x

def sOfNat (n : Nat) : SInt := { neg := false, mag := n }
def sNegOfNat (n : Nat) : SInt := sNorm { neg := true, mag := n }
def sNeg (x : SInt) : SInt := sNorm { neg := !x.neg, mag := x.mag }

def sAdd (a b : SInt) : SInt :=
  if Bool.beq a.neg b.neg then
    sNorm { neg := a.neg, mag := a.mag + b.mag }
  else if Nat.ble b.mag a.mag then
    sNorm { neg := a.neg, mag := a.mag - b.mag }
  else
    sNorm { neg := b.neg, mag := b.mag - a.mag }

def sSub (a b : SInt) : SInt := sAdd a (sNeg b)

def sMul (a b : SInt) : SInt :=
  sNorm { neg := !(Bool.beq a.neg b.neg), mag := a.mag * b.mag }

def sEqZero (a : SInt) : Bool := Nat.beq a.mag 0

-- ============================================================================
-- Part 1: Attack Front 1 (`Theorem 2.1` — 64-Bin S_2 Taylor Proof, Hull, Tail & Exit)
-- ============================================================================

def besselIv24 (n xNum xDen : Nat) : Nat × Nat :=
  let dB := 10 ^ 30
  let hNum := xNum * xNum
  let hDen := 4 * xDen * xDen
  let factN := if Nat.beq n 1 then 1 else 2
  let t0Num := xNum ^ n
  let t0Den := (2 ^ n) * factN * (xDen ^ n)
  let tLo0 := (t0Num * dB) / t0Den
  let tHi0 := ceilDiv (t0Num * dB) t0Den
  let rec loop : Nat → Nat → Nat → Nat → Nat → Nat → Nat × Nat × Nat
    | 0, _, sLo, sHi, _, tHi => (sLo, sHi, tHi)
    | rem + 1, k, sLo, sHi, tLo, tHi =>
      let dk := hDen * (k + 1) * (k + 1 + n)
      loop rem (k + 1) (sLo + tLo) (sHi + tHi) ((tLo * hNum) / dk) (ceilDiv (tHi * hNum) dk)
  match loop 16 0 0 0 tLo0 tHi0 with
  | (sLo, sHi, tHi) =>
    if natLt (2 * hNum) (hDen * 17 * (17 + n)) then
      (sLo / 1000000, ceilDiv (sHi + 2 * tHi) 1000000)
    else (0, 0)

def expHi24 (uNum uDen : Nat) : Nat :=
  let dB := 10 ^ 30
  let rec loop : Nat → Nat → Nat → Nat → Nat × Nat
    | 0, _, sHi, tHi => (sHi, tHi)
    | rem + 1, k, sHi, tHi =>
      loop rem (k + 1) (sHi + tHi) (ceilDiv (tHi * uNum) (uDen * (k + 1)))
  match loop 12 0 0 dB with
  | (sHi, tHi) =>
    if Nat.ble (2 * uNum) (13 * uDen) then ceilDiv (sHi + 2 * tHi) 1000000 else 0

def s2BinHi (bNum bDen q dOut : Nat) : Nat × Nat :=
  let d18 := 10 ^ 18
  let d24 := 10 ^ 24
  let sqNum := 2886751346
  let sqDen := 10 ^ 10
  let rloMult := if natLt 64 (5 * q) then 5 * q - 64 else 0
  let pairAM :=
    if Nat.beq rloMult 0 then
      (d18 / 4, ceilDiv d18 48)
    else
      let rNum := rloMult * bNum
      let rDen := 64 * bDen
      let l1 := (besselIv24 1 rNum rDen).1
      let h2 := (besselIv24 2 rNum rDen).2
      let aCand := ceilDiv (h2 * rDen * d18) (l1 * rNum)
      let aR := natMin (d18 / 4) aCand
      let posP := rNum * rNum * aR * aR + 4 * rDen * rDen * aR * d18
      let negP := rDen * rDen * d18 * d18
      let maCand := ceilDiv (posP - negP) (rNum * rNum * d18)
      (aR, natMin (ceilDiv d18 48) maCand)
  let aRlo18 := pairAM.1
  let ma18 := pairAM.2
  let epsNum := 25 * (q + 1) * (q + 1) * (bNum ^ 4) * ma18
  let epsDen := 16384 * (bDen ^ 4)
  let epsHi18 := ceilDiv epsNum epsDen
  let e2Hi24 := expHi24 (2 * epsHi18) d18
  let cmHi24 := ceilDiv (e2Hi24 + d24) 2
  let drHi24 := ceilDiv (e2Hi24 - d24) 2
  let drSq24 := ceilDiv (drHi24 * drHi24) d24
  let a11_24 := ceilDiv cmHi24 4 + ceilDiv ((drHi24 + drSq24) * sqNum) sqDen
  let csOut := ceilDiv (bNum * a11_24 * dOut) (bDen * d24)
  let ccOut := ceilDiv (bNum * bNum * a11_24 * aRlo18 * dOut) (bDen * bDen * d24 * d18)
  (csOut, ccOut)

def hull04838 : List (Nat × Nat) := [
  (121028740, 14640185), (121054157, 14642004), (121098720, 14633294), (121150552, 14609910), (121229883, 14556242), (121319257, 14477598), (121416635, 14375107), (121519817, 14250215), (121626552, 14104634), (121734640, 13940288), (121842025, 13759242), (121946859, 13563652), (122047560, 13355694), (122142830, 13137518), (122210109, 12968434)
]

def hullWitnesses04838 : List (Nat × Nat × Nat × Nat) := [
  (0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0), (3, 0, 0, 0), (4, 0, 0, 0), (5, 0, 0, 0), (6, 0, 0, 0), (7, 0, 0, 0), (8, 0, 0, 0), (9, 0, 0, 0), (10, 0, 0, 0), (11, 0, 0, 0), (12, 0, 0, 0), (13, 1, 1, 0), (14, 1, 1, 0), (15, 1, 2, 269592), (16, 1, 2, 603059), (17, 2, 2, 0), (18, 2, 3, 279695), (19, 2, 3, 613171), (20, 3, 3, 0), (21, 3, 4, 211623), (22, 3, 4, 457471), (23, 3, 4, 711980), (24, 4, 4, 0), (25, 4, 5, 217936), (26, 4, 5, 464945), (27, 4, 5, 718294), (28, 5, 5, 0), (29, 5, 6, 222616), (30, 5, 6, 470569), (31, 4, 6, 855548), (32, 6, 6, 0), (33, 6, 7, 226188), (34, 6, 7, 474942), (35, 5, 7, 859308), (36, 7, 7, 0), (37, 7, 8, 228953), (38, 7, 8, 478403), (39, 6, 8, 862347), (40, 8, 8, 0), (41, 8, 9, 231088), (42, 8, 9, 481155), (43, 7, 9, 864849), (44, 9, 9, 0), (45, 9, 10, 232697), (46, 9, 10, 483319), (47, 8, 10, 866918), (48, 10, 10, 0), (49, 10, 11, 233834), (50, 10, 11, 484967), (51, 9, 11, 868635), (52, 11, 11, 0), (53, 11, 12, 234539), (54, 11, 12, 486141), (55, 10, 12, 870036), (56, 12, 12, 0), (57, 12, 13, 234806), (58, 12, 13, 486854), (59, 11, 13, 871159), (60, 13, 13, 0), (61, 13, 14, 309839), (62, 12, 14, 852332), (63, 14, 14, 0)
]

def range64 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63]

def pow2kFloorGen (sNum sDen k scale cap : Nat) : Nat :=
  let lim := cap * scale
  let rec loop : Nat → Nat → Nat
    | 0, acc => acc / scale
    | m + 1, acc =>
      let sq := (acc * acc) / scale
      loop m (if Nat.ble lim sq then lim else sq)
  loop k ((sNum * scale) / sDen)

def checkDynBall (bN bD rN rD sN sD qN qD dN dD gM nM hS kE scE capE : Nat) : Bool :=
  let n0 := 4 * (2 ^ kE)
  let kt := n0 / 16
  let sp := pow2kFloorGen sN sD kE (10 ^ scE) (10 ^ capE)
  let p2 := 2 ^ (natMin 800 kt)
  let vq := (256 * n0) ^ 4
  let prefNum := dN * gM * (6 * bN * rD + rN * bD) * qD
  let prefDen := dD * bD * rD * nM * (qD - qN)
  let nsp3 := (512 * n0) ^ 3
  Nat.ble (8 * (hS + 3)) n0 &&
  Nat.ble 400 kt &&
  natLt 0 sp &&
  Nat.ble (27 * vq * 4 * rN) (5 * rD * p2) &&
  Nat.ble (27 * vq * prefNum * (n0 ^ 4)) (80 * prefDen * sp) &&
  Nat.ble (1000 * 8 * nsp3 * n0 * rN) (rD * p2) &&
  Nat.ble (1000 * 2 * prefNum * nsp3 * (n0 * n0)) (12 * prefDen * sp)

def strip1L04735OK : Bool :=
  let Ani := 43761488
  let Ane := 45606668
  let Ae := 40994148
  let Pi := 80721323
  let Pe := 88231229
  let Oi := 27591245
  let Oe := 30441956
  let Rni := 4049589
  let Rne := 4162778
  let Re := 3778034
  let Uni := 44889635
  let Une := 47103925
  let Ue := 49977245
  let Yi := 54251029
  let Ye := 55529639
  let Tni := 4554052
  let Tne := 4798251
  let Te := 5239874
  let Wni := 46503758
  let Wne := 49131075
  let We := 52825734
  let Zi := 55315804
  let Ze := 57003306
  let D := 10000000
  let Amax := natMax (natMax Ani Ane) Ae
  let Pmax := natMax Pi Pe
  let Omax := natMax Oi Oe
  let Umax := natMax (natMax Uni Une) Ue
  let Ymax := natMax Yi Ye
  let Wmax := natMax (natMax Wni Wne) We
  let Zmax := natMax Zi Ze
  let sB := 160000 * D * D
  let bNi := 947 * 20 * (3 * Ani * D + Ane * D + natMax (Oi * D) (Rni * Amax))
  let bNe := 947 * (20 * (2 * Ane * D + Ani * D) + 23 * Ae * D + natMax (20 * Oe * D) (20 * Rne * Amax))
  let bE  := 947 * (80 * Ane * D + natMax (20 * Oe * D) (23 * Re * Amax))
  let cNi := natMax (947 * 20 * D * (3 * Uni + Une + Yi)) (160000 * D * Tni + 947 * 20 * (D * (3 * Uni + Une) + Rni * Umax))
  let cNe := natMax (947 * D * (20 * (2 * Une + Uni + Ye) + 23 * Ue)) (160000 * D * Tne + 947 * (20 * D * (2 * Une + Uni) + 23 * D * Ue + 20 * Rne * Umax))
  let cE  := natMax (947 * 20 * D * (4 * Une + Ye)) (8000 * 23 * D * Te + 947 * (80 * D * Une + 23 * Re * Umax))
  let remNi := 2 * Wni + Wne
  let remNe20 := 20 * (Wne + Wni) + natMax (20 * Wne) (23 * We)
  let cNiN := 947 * natMax (sB + 160000 * D * Tni + 947 * 20 * (D * (remNi + Zi) + Rni * Wmax)) (sB + 320000 * D * Tni + 947 * 20 * (D * remNi + 2 * Rni * Wmax))
  let cNeN := 947 * natMax (sB + 160000 * D * Tne + 947 * (D * remNe20 + 20 * D * Ze + 20 * Rne * Wmax)) (sB + 320000 * D * Tne + 947 * (D * remNe20 + 40 * Rne * Wmax))
  let cPlN := 947 * 8000 * D * natMax (23 * We) (20 * Zmax)
  let denC := 8000 * sB
  let aNn := 4 * 512 * 510 * cNiN + 16 * 512 * cNeN
  let aDn := 2 * 512 * 512 * denC
  let aNp := 4 * 512 * 511 * cNiN + 8 * 512 * cNeN + 1026 * cPlN
  let aDp := 2 * 512 * 513 * denC
  let mw := 32 * 512
  let kNum := (2 * mw - 1) * (mw - 1) * 1732 + 2 * mw * 1000
  let kDen := 8 * (mw - 1) * (mw - 1) * 1732
  let tauNum := natMax (100000 * kDen) (4 * 100001 * kNum)
  let tauDen := 100000 * kDen
  let rhoNum := 3 * (100001 ^ 3)
  let rhoDen := 64 * 512 * (100000 ^ 3)
  let denCommon := tauDen * rhoDen
  let subTerm := 11 * (tauNum - tauDen) * rhoDen + 19 * tauDen * rhoNum
  let den17 := denCommon - subTerm
  let q17OK (aN aD : Nat) : Bool :=
    natLt (10000 * (aN * tauNum * rhoDen + aD * 19 * tauDen * rhoNum)) (9995 * aD * den17)
  natLt (1732 * 1732) (3 * 1000 * 1000) &&
  Nat.ble Ani Ane && Nat.ble Uni Une && Nat.ble Wni Wne &&
  Nat.ble (8000 * 4 * D + 947 * (4 * Ani + Pi + Pmax)) (8000 * Pi) &&
  Nat.ble (8000 * 103 * D + 947 * (20 * (4 * Ane + Pi) + 23 * Ae)) (160000 * Pe) &&
  Nat.ble (947 * (4 * Ani + Oi + Omax)) (8000 * Oi) &&
  Nat.ble (947 * (20 * (4 * Ane + Oi) + 23 * Ae)) (160000 * Oe) &&
  Nat.ble (sB + bNi + 947 * 20 * D * Pi) (160000 * D * Ani) &&
  Nat.ble (sB + bNe + 947 * 20 * D * Pe) (160000 * D * Ane) &&
  Nat.ble (23 * 8000 * D * D + bE + 947 * 20 * D * Pe) (8000 * 23 * D * Ae) &&
  Nat.ble (947 * (sB + bNi)) (8000 * 160000 * D * Rni) &&
  Nat.ble (947 * (sB + bNe)) (8000 * 160000 * D * Rne) &&
  Nat.ble (947 * (23 * 8000 * D * D + bE)) (8000 * 8000 * 23 * D * Re) &&
  Nat.ble (8000 * 2 * D + 947 * (4 * Uni + Yi + Ymax)) (8000 * Yi) &&
  Nat.ble (160000 * 2 * D + 947 * (20 * (4 * Une + Yi) + 23 * Ue)) (160000 * Ye) &&
  Nat.ble (sB + cNi + 947 * 20 * D * Yi) (160000 * D * Uni) &&
  Nat.ble (sB + cNe + 947 * 20 * D * Ye) (160000 * D * Une) &&
  Nat.ble (2 * sB + cE + 947 * 20 * D * Ye) (8000 * 23 * D * Ue) &&
  Nat.ble (947 * (sB + cNi)) (8000 * 160000 * D * Tni) &&
  Nat.ble (947 * (sB + cNe)) (8000 * 160000 * D * Tne) &&
  Nat.ble (947 * (2 * sB + cE)) (8000 * 8000 * 23 * D * Te) &&
  Nat.ble (8000 * 2 * D + 947 * (4 * Wni + Zi + Zmax)) (8000 * Zi) &&
  Nat.ble (160000 * 2 * D + 947 * (20 * (4 * Wne + Zi) + 23 * We)) (160000 * Ze) &&
  Nat.ble (sB + 160000 * D * Tni + 947 * 20 * (D * (3 * Wni + Wne + Zi) + Rni * Wmax)) (160000 * D * Wni) &&
  Nat.ble (sB + 2 * 160000 * D * Tni + 947 * 20 * (D * (3 * Wni + Wne) + 2 * Rni * Wmax)) (160000 * D * Wni) &&
  Nat.ble (sB + 160000 * D * Tne + 947 * (20 * D * (2 * Wne + Wni + Ze) + 23 * D * We + 20 * Rne * Wmax)) (160000 * D * Wne) &&
  Nat.ble (sB + 2 * 160000 * D * Tne + 947 * (20 * D * (2 * Wne + Wni) + 23 * D * We + 40 * Rne * Wmax)) (160000 * D * Wne) &&
  Nat.ble (2 * sB + 8000 * 23 * D * Te + 947 * (20 * D * (4 * Wne + Ze) + 23 * Re * Wmax)) (8000 * 23 * D * We) &&
  Nat.ble (2 * sB + 16000 * 23 * D * Te + 947 * (80 * D * Wne + 46 * Re * Wmax)) (8000 * 23 * D * We) &&
  natLt (aNn * 100) (98 * aDn) && natLt (aNp * 100) (98 * aDp) &&
  Nat.ble Wmax (12 * D) && Nat.ble (8000 * Umax + 947 * 12 * Amax) (8000 * 12 * D) &&
  Nat.ble (8000 * Yi + 947 * 12 * Pi) (8000 * 19 * D) &&
  Nat.ble (8000 * Ye + 947 * 12 * Pe) (8000 * 19 * D) &&
  Nat.ble Zi (19 * D) && Nat.ble Ze (19 * D) &&
   natLt subTerm denCommon && q17OK aNn aDn && q17OK aNp aDp

def front1ExitAndRow1912ClosureOK : Bool :=
  let sq12OK := natLt (10 ^ 20) (12 * 2886751346 * 2886751346)
  let hullOK := allTail (fun w => match w with | (q, r1, r2, th6) =>
    let bHi := s2BinHi 2419 5000 q (10 ^ 12)
    let p1 := getPairAt hull04838 r1
    let p2 := getPairAt hull04838 r2
    Nat.ble th6 1000000 &&
    Nat.ble (bHi.1 * 1000) ((1000000 - th6) * p1.1 + th6 * p2.1) &&
    Nat.ble (bHi.2 * 1000) ((1000000 - th6) * p1.2 + th6 * p2.2)) hullWitnesses04838
  let maxPair5065 := foldlTail (fun acc q =>
    let bHi := s2BinHi 1013 2000 q (10 ^ 15)
    (natMax acc.1 bHi.1, natMax acc.2 bHi.2)) range64 (0, 0)
  let csMax5065 := maxPair5065.1
  let ccMax5065 := maxPair5065.2
  let uN := 1013; let uD := 8000
  let tail5065OK :=
    natLt (csMax5065 * (uD * uD - uN * uN)) (uN * uD * (10 ^ 15)) &&
    natLt (ccMax5065 * (uD * uD - uN * uN)) (uN * uN * (10 ^ 15)) &&
    natLt (2 * (1013 ^ 102)) (1020 ^ 102)
  let nBig := 2 ^ 40
  let bBig := 6 * nBig * nBig + 2 * nBig
  let hBig := nBig + 3
  let nmBig := nBig * (nBig + 1)
  let dynOK :=
    checkDynBall 947 2000 1 512 100001 100000 9995 10000 (2 * (4 * 512 * 513 + 4 * 512 * 512)) 1 2 (512 * 513) 515 25 18 95 &&
    checkDynBall 2419 5000 1 25600000 88001 88000 1999 2000 (2 * (144 * 43 + 256 * 25)) 25 1 72 11 29 18 95 &&
    checkDynBall 1013 2000 1 (64000 * bBig) (8000 * hBig + 1) (8000 * hBig) 1999 2000 (2 * (6 * nmBig + 4 * nBig * nBig)) 1 1 nmBig hBig 64 30 250
  sq12OK && hullOK && tail5065OK && strip1L04735OK && dynOK

-- ============================================================================
-- Part 2: Attack Front 2 (`Theorem 3.2` — 31-Link Star RG Entry at 21/100)
-- ============================================================================

def wInt31 : List Nat := [6022, 6513, 6745, 6696, 6485, 7177, 6988, 7016, 8341, 8224, 8355, 8443, 8071, 8637, 8429, 8478, 8300, 8375, 8382, 9055, 9062, 9122, 9286, 9146, 9419, 9292, 9199, 9438, 10000, 9716, 9767]
def zNum31 : List Nat := [723241, 275276, 729003, 728990, 275241, 409913, 406948, 407045, 806016, 805865, 806616, 1957029, 274960, 1890941, 1957076, 1890124, 277303, 334157, 417163, 1959954, 1892247, 281737, 340058, 421487, 154859, 340864, 421593, 154922, 183477, 181788, 181921]
def rowDen31 : List Nat := [15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15823600, 15823600, 15823600, 15823600, 15735400, 15823600, 15823600, 15823600, 15735400, 15735400, 15735400, 15823600, 15823600, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400, 15735400]
def kbrNum31 : List Nat := [888174, 265923, 888174, 888174, 265923, 444969, 444969, 444969, 840000, 840000, 840000, 2714964, 88641, 2536800, 2714964, 2536800, 88641, 178164, 266805, 2714964, 2536800, 88641, 178164, 266805, 0, 178164, 266805, 0, 0, 0, 0]

def mNum31 : List (List Nat) := [
  [89082, 89082, 89082, 89082, 88641, 356328, 443205, 88641, 0, 0, 89082, 356328, 178164, 89082, 89082, 177723, 177282, 355887, 177282, 0, 0, 0, 89082, 178164, 0, 0, 0, 0, 89082, 177723, 0],
  [89082, 89082, 353241, 88641, 353241, 353241, 177282, 353241, 0, 0, 0, 89082, 88641, 0, 0, 0, 0, 89082, 0, 89082, 0, 177723, 356328, 88641, 443205, 178164, 0, 88641, 88641, 88641, 88641],
  [89082, 353241, 89082, 89082, 89082, 88641, 356328, 443205, 89082, 0, 0, 89082, 177282, 177723, 0, 0, 0, 0, 0, 356328, 89082, 178164, 355887, 177282, 88641, 89082, 178164, 0, 0, 89082, 177723],
  [89082, 88641, 89082, 89082, 353241, 443205, 88641, 356328, 0, 89082, 0, 0, 0, 0, 356328, 89082, 178164, 89082, 178164, 89082, 177723, 177282, 0, 0, 0, 355887, 177282, 88641, 177723, 0, 89082],
  [88641, 353241, 89082, 353241, 89082, 353241, 353241, 177282, 0, 0, 0, 0, 0, 0, 89082, 0, 177723, 178164, 0, 89082, 0, 88641, 89082, 0, 88641, 356328, 88641, 443205, 88641, 88641, 88641],
  [356328, 353241, 88641, 443205, 353241, 89082, 353241, 353241, 0, 0, 0, 89082, 0, 0, 89082, 0, 89082, 356328, 89082, 0, 0, 0, 178164, 177723, 88641, 89082, 0, 88641, 443205, 88641, 88641],
  [443205, 177282, 356328, 88641, 353241, 353241, 89082, 353241, 0, 0, 0, 89082, 89082, 0, 0, 0, 0, 89082, 0, 89082, 0, 0, 356328, 89082, 88641, 178164, 177723, 88641, 88641, 443205, 88641],
  [88641, 353241, 443205, 356328, 177282, 353241, 353241, 89082, 0, 0, 0, 0, 0, 0, 89082, 0, 0, 178164, 177723, 89082, 0, 89082, 89082, 0, 88641, 356328, 89082, 88641, 88641, 88641, 443205],
  [0, 0, 89082, 0, 0, 0, 0, 0, 89082, 265041, 265041, 0, 443205, 267246, 88641, 266805, 88641, 0, 89082, 928200, 88200, 353241, 88641, 88641, 88641, 88641, 355887, 177282, 0, 89082, 178164],
  [0, 0, 0, 89082, 0, 0, 0, 0, 265041, 89082, 265041, 88641, 88641, 266805, 928200, 88200, 353241, 88641, 355887, 0, 267246, 443205, 0, 89082, 177723, 88641, 88641, 88641, 178164, 0, 89082],
  [89082, 0, 0, 0, 0, 0, 0, 0, 265041, 265041, 89082, 928200, 353241, 88200, 0, 267246, 443205, 88641, 88641, 88641, 266805, 88641, 88641, 355887, 177282, 0, 89082, 177723, 89082, 178164, 0],
  [356328, 89082, 89082, 0, 0, 89082, 89082, 0, 0, 88641, 928200, 0, 353241, 928200, 0, 89082, 88641, 443205, 88641, 0, 0, 0, 443205, 356328, 88641, 0, 0, 0, 89082, 89082, 0],
  [178164, 88641, 177282, 0, 0, 0, 89082, 0, 443205, 88641, 353241, 353241, 89082, 353241, 0, 89082, 88641, 88641, 88641, 88641, 88641, 88641, 353241, 177282, 353241, 0, 89082, 88641, 89082, 356328, 88641],
  [89082, 0, 177723, 0, 0, 0, 0, 0, 267246, 266805, 88200, 928200, 353241, 89082, 0, 267246, 88641, 88641, 443205, 89082, 267246, 89082, 88641, 355887, 177282, 0, 89082, 0, 89082, 178164, 177723],
  [89082, 0, 0, 356328, 89082, 89082, 0, 89082, 88641, 928200, 0, 0, 0, 0, 0, 928200, 353241, 443205, 356328, 0, 89082, 88641, 0, 0, 0, 443205, 88641, 88641, 89082, 0, 89082],
  [177723, 0, 0, 89082, 0, 0, 0, 0, 266805, 88200, 267246, 89082, 89082, 267246, 928200, 89082, 353241, 88641, 355887, 0, 267246, 88641, 0, 89082, 0, 88641, 443205, 88641, 178164, 177723, 89082],
  [177282, 0, 0, 178164, 177723, 89082, 0, 0, 88641, 353241, 443205, 88641, 88641, 88641, 353241, 353241, 89082, 353241, 177282, 0, 89082, 88641, 0, 89082, 88641, 88641, 88641, 443205, 356328, 88641, 89082],
  [355887, 89082, 0, 89082, 178164, 356328, 89082, 178164, 0, 88641, 88641, 443205, 88641, 88641, 443205, 88641, 353241, 89082, 353241, 0, 0, 0, 177723, 89082, 177282, 177723, 0, 88641, 355887, 177282, 88641],
  [177282, 0, 0, 178164, 0, 89082, 0, 177723, 89082, 355887, 88641, 88641, 88641, 443205, 356328, 355887, 177282, 353241, 89082, 0, 89082, 89082, 0, 89082, 88641, 89082, 89082, 89082, 356328, 88641, 443205],
  [0, 89082, 356328, 89082, 89082, 0, 89082, 89082, 928200, 0, 88641, 0, 88641, 89082, 0, 0, 0, 0, 0, 0, 928200, 353241, 443205, 88641, 88641, 443205, 356328, 88641, 0, 89082, 89082],
  [0, 0, 89082, 177723, 0, 0, 0, 0, 88200, 267246, 266805, 0, 88641, 267246, 89082, 267246, 89082, 0, 89082, 928200, 89082, 353241, 88641, 443205, 88641, 88641, 355887, 177282, 177723, 89082, 178164],
  [0, 177723, 178164, 177282, 88641, 0, 0, 89082, 353241, 443205, 88641, 0, 88641, 89082, 88641, 88641, 88641, 0, 89082, 353241, 353241, 89082, 88641, 88641, 443205, 353241, 177282, 353241, 88641, 89082, 356328],
  [89082, 356328, 355887, 0, 89082, 178164, 356328, 89082, 88641, 0, 88641, 443205, 353241, 88641, 0, 0, 0, 177723, 0, 443205, 88641, 88641, 89082, 353241, 353241, 177723, 89082, 177282, 88641, 355887, 177282],
  [178164, 88641, 177282, 0, 0, 177723, 89082, 0, 88641, 89082, 355887, 356328, 177282, 355887, 0, 89082, 89082, 89082, 89082, 88641, 443205, 88641, 353241, 89082, 353241, 0, 89082, 88641, 443205, 356328, 88641],
  [0, 443205, 88641, 0, 88641, 88641, 88641, 88641, 88641, 177723, 177282, 88641, 353241, 177282, 0, 0, 88641, 177282, 88641, 88641, 88641, 443205, 353241, 353241, 89082, 88641, 89082, 353241, 353241, 177282, 353241],
  [0, 178164, 89082, 355887, 356328, 89082, 178164, 356328, 88641, 88641, 0, 0, 0, 0, 443205, 88641, 88641, 177723, 89082, 443205, 88641, 353241, 177723, 0, 88641, 89082, 353241, 353241, 177282, 88641, 355887],
  [0, 0, 178164, 177282, 88641, 0, 177723, 89082, 355887, 88641, 89082, 0, 89082, 89082, 88641, 443205, 88641, 0, 89082, 356328, 355887, 177282, 89082, 89082, 89082, 353241, 89082, 353241, 88641, 443205, 356328],
  [0, 88641, 0, 88641, 443205, 88641, 88641, 88641, 177282, 88641, 177723, 0, 88641, 0, 88641, 88641, 443205, 88641, 89082, 88641, 177282, 353241, 177282, 88641, 353241, 353241, 353241, 89082, 353241, 353241, 177282],
  [89082, 88641, 0, 177723, 88641, 443205, 88641, 88641, 0, 178164, 89082, 89082, 89082, 89082, 89082, 178164, 356328, 355887, 356328, 0, 177723, 88641, 88641, 443205, 353241, 177282, 88641, 353241, 89082, 353241, 353241],
  [177723, 88641, 89082, 0, 88641, 88641, 443205, 88641, 89082, 0, 178164, 89082, 356328, 178164, 0, 177723, 88641, 177282, 88641, 89082, 89082, 89082, 355887, 356328, 177282, 88641, 443205, 353241, 353241, 89082, 353241],
  [0, 88641, 177723, 89082, 88641, 88641, 88641, 443205, 178164, 89082, 0, 0, 88641, 177723, 89082, 89082, 89082, 88641, 443205, 89082, 178164, 356328, 177282, 88641, 353241, 355887, 356328, 177282, 353241, 353241, 89082]
]

def range31 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

def dotNatList (xs ys : List Nat) : Nat :=
  let rec loop : List Nat → List Nat → Nat → Nat
    | [], _, acc => acc
    | _, [], acc => acc
    | x :: xr, y :: yr, acc => loop xr yr (acc + x * y)
  loop xs ys 0

def oscDirData : List (Nat × Nat × Nat × List Nat × List Nat × List Nat) := [
  (303, 0, 0, [0, 0, 0, 0, 0, 0, 0, 0, 100, 100, 100, 201, 0, 101, 201, 101, 0, 0, 0, 201, 101, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
  (101, 202, 404, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 101, 201, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 101, 201, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [202, 402, 302, 0, 201, 403, 404, 202, 0, 0, 0, 202, 0, 0, 0, 0, 0, 0, 0, 202, 0, 201, 202, 403, 0, 202, 202, 0, 0, 0, 0]),
  (101, 202, 404, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 101, 201, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [201, 0, 0, 101, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 202, 302, 402, 202, 403, 404, 0, 0, 0, 0, 0, 0, 202, 0, 201, 202, 202, 202, 0, 0, 0, 0, 0, 202, 403, 0, 0, 0, 0]),
  (101, 202, 404, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 101, 0, 201, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [101, 0, 201, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [302, 201, 0, 202, 0, 404, 202, 403, 0, 0, 0, 202, 201, 0, 202, 0, 0, 202, 403, 0, 0, 0, 202, 202, 0, 0, 0, 0, 0, 0, 0])
]

def front2Lc2StarRgEntryOK : Bool :=
  -- 1) Machin bound `pi / 2 < 1571 / 1000`:
  let machinOK := natLt ((16 * 9253 * 3 * (239 ^ 4) - 4 * 46875 * (3 * (239 ^ 3) - 1)) * 1000) (1571 * 2 * 46875 * 3 * (239 ^ 4))
  -- 2) All 31 linear supersolution inequalities `z_s >= k_br + M_s * z_s`:
  let rec checkZ : List Nat → List Nat → List Nat → List (List Nat) → Bool
    | [], _, _, _ => true
    | zi :: zs, rdi :: rds, ki :: ks, mrow :: mrows =>
      if Nat.ble (ki * 10000000 + dotNatList mrow zNum31) (zi * rdi) then
        checkZ zs rds ks mrows
      else false
    | _, _, _, _ => false
  let zOK := checkZ zNum31 rowDen31 kbrNum31 mNum31
  -- 3) Left Perron-Frobenius column contraction `q_surv < 3 / 10`:
  let dPf := 10 ^ 15
  let pfOK := allTail (fun kc =>
    let wk := getNatAt wInt31 kc
    let rec sumRows : List Nat → List Nat → List (List Nat) → Nat → Nat
      | wi :: ws, rdi :: rds, mrow :: mrows, acc =>
        sumRows ws rds mrows (acc + ceilDiv (wi * (getNatAt mrow kc) * dPf) rdi)
      | _, _, _, acc => acc
    natLt (10 * sumRows wInt31 rowDen31 mNum31 0) (3 * wk * dPf)) range31
  -- 4) Bessel bound on `m(6 * 21/100)` and `rho_s < 955 / 1000`:
  let l1_6b := (besselIv24 1 126 100).1
  let h2_6b := (besselIv24 2 126 100).2
  let m6_12 := ceilDiv (h2_6b * (10 ^ 12)) l1_6b
  let bQuarter12 := (21 * (10 ^ 12)) / 400
  let rhoOK := allTail (fun dRec => match dRec with | (db, ds, dd, ob, os, oo) =>
    let dir12 :=
      ceilDiv (db * 21 * m6_12) 10000 +
      ceilDiv (ds * 21 * (m6_12 + bQuarter12)) 10000 +
      ceilDiv (dd * 441 * (10 ^ 12)) 4000000
    let rec sumOsc : List Nat → List Nat → List Nat → List Nat → Nat → Nat
      | b :: bs, s :: ss, o :: os_, z :: zs, acc =>
        let oix :=
          ceilDiv (b * 21 * (10 ^ 12)) 10000 +
          ceilDiv (s * 21 * (m6_12 + bQuarter12)) 10000 +
          ceilDiv (o * 441 * (10 ^ 12)) 4000000
        sumOsc bs ss os_ zs (acc + ceilDiv (oix * z) 10000000)
      | _, _, _, _, acc => acc
    natLt (1571 * (dir12 + sumOsc ob os oo zNum31 0)) (955 * (10 ^ 12))) oscDirData
  machinOK && zOK && pfOK && rhoOK

-- ============================================================================
-- Part 3: Attack Front 3 (`Theorems 4.1-4.3` — 18/25 Buffer & 49 Free-Group Lassos)
-- ============================================================================

structure Vtx4 where
  x0 : Nat
  x1 : Nat
  x2 : Nat
  x3 : Nat

def vtxEq (a b : Vtx4) : Bool :=
  Nat.beq a.x0 b.x0 && Nat.beq a.x1 b.x1 && Nat.beq a.x2 b.x2 && Nat.beq a.x3 b.x3

def stepV4 (v : Vtx4) (mu : Nat) (pos : Bool) : Vtx4 :=
  match mu, pos with
  | 0, true  => { v with x0 := v.x0 + 1 }
  | 0, false => { v with x0 := v.x0 - 1 }
  | 1, true  => { v with x1 := v.x1 + 1 }
  | 1, false => { v with x1 := v.x1 - 1 }
  | 2, true  => { v with x2 := v.x2 + 1 }
  | 2, false => { v with x2 := v.x2 - 1 }
  | _, true  => { v with x3 := v.x3 + 1 }
  | _, false => { v with x3 := v.x3 - 1 }

structure DirEdge4 where
  base : Vtx4
  mu : Nat
  pos : Bool

def dirEdgeEq (a b : DirEdge4) : Bool :=
  vtxEq a.base b.base && Nat.beq a.mu b.mu && Bool.beq a.pos b.pos

def mkDirEdge (u : Vtx4) (mu : Nat) (pos : Bool) : DirEdge4 :=
  if pos then { base := u, mu := mu, pos := true }
  else { base := stepV4 u mu false, mu := mu, pos := false }

def invDirEdge (e : DirEdge4) : DirEdge4 := { e with pos := !e.pos }
def startVtx (e : DirEdge4) : Vtx4 := if e.pos then e.base else stepV4 e.base e.mu true
def endVtx (e : DirEdge4) : Vtx4 := if e.pos then stepV4 e.base e.mu true else e.base

def revInvPath (xs : List DirEdge4) : List DirEdge4 :=
  let rec loop : List DirEdge4 → List DirEdge4 → List DirEdge4
    | [], acc => acc
    | e :: es, acc => loop es (invDirEdge e :: acc)
  loop xs []

def revList {α : Type} (xs : List α) : List α :=
  let rec loop : List α → List α → List α
    | [], acc => acc
    | x :: xr, acc => loop xr (x :: acc)
  loop xs []

def freeReduce (word : List DirEdge4) : List DirEdge4 :=
  let rec loop : List DirEdge4 → List DirEdge4 → List DirEdge4
    | [], st => revList st
    | e :: es, [] => loop es [e]
    | e :: es, top :: rest =>
      if dirEdgeEq top (invDirEdge e) then loop es rest
      else loop es (e :: top :: rest)
  loop word []

def wordEq : List DirEdge4 → List DirEdge4 → Bool
  | [], [] => true
  | a :: as_, b :: bs => if dirEdgeEq a b then wordEq as_ bs else false
  | _, _ => false

def walkContinuous : List DirEdge4 → Bool
  | [] => false
  | [e] => vtxEq (startVtx e) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 } && vtxEq (endVtx e) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 }
  | e0 :: rest =>
    let rec loop : List DirEdge4 → DirEdge4 → Bool
      | [], prev => vtxEq (endVtx prev) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 }
      | cur :: more, prev => if vtxEq (endVtx prev) (startVtx cur) then loop more cur else false
    vtxEq (startVtx e0) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 } && loop rest e0

def plaqBdry (z : Vtx4) (mu nu : Nat) (posOr : Bool) : List DirEdge4 :=
  let zm := stepV4 z mu true
  let zn := stepV4 z nu true
  let zmn := stepV4 zm nu true
  let w := [mkDirEdge z mu true, mkDirEdge zm nu true, mkDirEdge zmn mu false, mkDirEdge zn nu false]
  if posOr then w else revInvPath w

def expandLassos : List (List DirEdge4 × Vtx4 × Nat × Nat × Bool) → List DirEdge4
  | [] => []
  | item :: rest =>
    match item with
    | (pref, z, mu, nu, posOr) =>
      pref ++ plaqBdry z mu nu posOr ++ revInvPath pref ++ expandLassos rest

def lassoRecords45 : List (List DirEdge4 × List (List DirEdge4 × Vtx4 × Nat × Nat × Bool)) := [
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 3, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 2, true⟩, ⟨⟨2, 2, 4, 2⟩, 3, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 2, 3, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 3, true⟩, ⟨⟨2, 2, 2, 4⟩, 2, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩], ⟨2, 2, 2, 3⟩, 2, 3, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 3, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 1, 3, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 3, true⟩, ⟨⟨2, 2, 2, 4⟩, 1, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 1, false⟩], ⟨2, 2, 2, 3⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 2, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 1, 2, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 2, true⟩, ⟨⟨2, 2, 4, 2⟩, 1, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, true⟩, ⟨⟨2, 3, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, false⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 1, 3, false), ([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩], ⟨2, 3, 3, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 2, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨3, 2, 3, 2⟩, 1, false⟩], ⟨3, 2, 3, 2⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, true⟩, ⟨⟨2, 3, 3, 3⟩, 1, true⟩, ⟨⟨2, 4, 2, 3⟩, 2, false⟩, ⟨⟨2, 4, 2, 2⟩, 3, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 1, 3, false), ([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩], ⟨2, 3, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 1, true⟩], ⟨2, 4, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, true⟩, ⟨⟨2, 3, 3, 3⟩, 2, true⟩, ⟨⟨2, 3, 4, 2⟩, 3, false⟩, ⟨⟨2, 2, 4, 2⟩, 1, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 1, 3, false), ([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩], ⟨2, 3, 3, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, true⟩, ⟨⟨2, 3, 3, 3⟩, 3, true⟩, ⟨⟨2, 2, 3, 4⟩, 1, false⟩, ⟨⟨2, 2, 2, 4⟩, 2, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 1, 3, false), ([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, false⟩], ⟨2, 2, 3, 3⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩], ⟨2, 2, 2, 3⟩, 2, 3, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, true⟩, ⟨⟨3, 2, 2, 3⟩, 0, true⟩, ⟨⟨4, 2, 2, 2⟩, 3, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 3, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, true⟩, ⟨⟨3, 2, 2, 3⟩, 1, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, false⟩, ⟨⟨2, 3, 2, 2⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, true⟩, ⟨⟨3, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, true⟩, ⟨⟨3, 2, 2, 3⟩, 3, true⟩, ⟨⟨2, 2, 2, 4⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 0, false⟩], ⟨2, 2, 2, 3⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, true⟩, ⟨⟨3, 2, 3, 2⟩, 0, true⟩, ⟨⟨4, 2, 2, 2⟩, 2, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 2, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, true⟩, ⟨⟨3, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, false⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, true⟩, ⟨⟨3, 2, 3, 2⟩, 2, true⟩, ⟨⟨2, 2, 4, 2⟩, 0, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, true⟩, ⟨⟨3, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 0, true⟩, ⟨⟨4, 2, 2, 3⟩, 2, false⟩, ⟨⟨4, 2, 2, 2⟩, 3, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 0, true⟩], ⟨4, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 2, true⟩, ⟨⟨2, 2, 4, 3⟩, 0, false⟩, ⟨⟨2, 2, 4, 2⟩, 3, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨3, 2, 3, 2⟩, 2, true⟩, ⟨⟨2, 2, 4, 2⟩, 0, false⟩], ⟨2, 2, 4, 2⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 3, true⟩, ⟨⟨2, 2, 3, 4⟩, 0, false⟩, ⟨⟨2, 2, 2, 4⟩, 2, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨3, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩], ⟨2, 2, 3, 3⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩], ⟨2, 2, 2, 3⟩, 2, 3, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, true⟩, ⟨⟨3, 3, 2, 2⟩, 0, true⟩, ⟨⟨4, 2, 2, 2⟩, 1, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 1, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, true⟩, ⟨⟨3, 3, 2, 2⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 0, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, false⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, true⟩, ⟨⟨3, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, false⟩, ⟨⟨2, 3, 2, 2⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, true⟩, ⟨⟨3, 3, 2, 3⟩, 0, true⟩, ⟨⟨4, 3, 2, 2⟩, 3, false⟩, ⟨⟨4, 2, 2, 2⟩, 1, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 1, false)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, true⟩, ⟨⟨3, 3, 2, 3⟩, 1, true⟩, ⟨⟨2, 4, 2, 3⟩, 0, false⟩, ⟨⟨2, 4, 2, 2⟩, 3, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 0, false⟩], ⟨2, 4, 2, 2⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, true⟩, ⟨⟨3, 3, 2, 3⟩, 2, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, false⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨3, 2, 3, 2⟩, 1, false⟩], ⟨3, 2, 3, 2⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, true⟩, ⟨⟨3, 3, 2, 3⟩, 3, true⟩, ⟨⟨2, 3, 2, 4⟩, 0, false⟩, ⟨⟨2, 2, 2, 4⟩, 1, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 3, 2, 3⟩, 0, false⟩], ⟨2, 3, 2, 3⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 1, false⟩], ⟨2, 2, 2, 3⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, true⟩, ⟨⟨3, 3, 3, 2⟩, 0, true⟩, ⟨⟨4, 2, 3, 2⟩, 1, false⟩, ⟨⟨4, 2, 2, 2⟩, 2, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 2, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 0, true⟩], ⟨4, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, true⟩, ⟨⟨3, 3, 3, 2⟩, 1, true⟩, ⟨⟨2, 4, 3, 2⟩, 0, false⟩, ⟨⟨2, 4, 2, 2⟩, 2, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 2, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 0, false⟩], ⟨2, 4, 2, 2⟩, 0, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, true⟩, ⟨⟨3, 3, 3, 2⟩, 2, true⟩, ⟨⟨2, 3, 4, 2⟩, 0, false⟩, ⟨⟨2, 2, 4, 2⟩, 1, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 2, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, false⟩], ⟨2, 3, 3, 2⟩, 0, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, true⟩, ⟨⟨3, 3, 3, 2⟩, 3, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, false⟩, ⟨⟨2, 2, 3, 3⟩, 0, false⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩], ⟨2, 3, 2, 2⟩, 0, 2, false), ([], ⟨2, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨3, 2, 3, 2⟩, 1, false⟩], ⟨3, 2, 3, 2⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 0, false⟩], ⟨2, 2, 3, 2⟩, 0, 3, true), ([], ⟨2, 2, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, true⟩, ⟨⟨3, 3, 3, 3⟩, 0, true⟩, ⟨⟨4, 2, 3, 3⟩, 1, false⟩, ⟨⟨4, 2, 2, 3⟩, 2, false⟩, ⟨⟨4, 2, 2, 2⟩, 3, false⟩, ⟨⟨3, 2, 2, 2⟩, 0, false⟩, ⟨⟨2, 2, 2, 2⟩, 0, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩], ⟨3, 3, 3, 2⟩, 0, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 0, 1, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 0, true⟩, ⟨⟨4, 2, 2, 2⟩, 1, true⟩, ⟨⟨4, 3, 2, 2⟩, 2, true⟩, ⟨⟨4, 2, 3, 2⟩, 1, false⟩], ⟨4, 2, 3, 2⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 0, true⟩], ⟨4, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 0, true⟩], ⟨4, 2, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, true⟩, ⟨⟨3, 3, 3, 3⟩, 1, true⟩, ⟨⟨2, 4, 3, 3⟩, 0, false⟩, ⟨⟨2, 4, 2, 3⟩, 2, false⟩, ⟨⟨2, 4, 2, 2⟩, 3, false⟩, ⟨⟨2, 3, 2, 2⟩, 1, false⟩, ⟨⟨2, 2, 2, 2⟩, 1, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩], ⟨3, 3, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩], ⟨3, 3, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 1, true⟩, ⟨⟨3, 4, 2, 2⟩, 2, true⟩, ⟨⟨2, 4, 3, 2⟩, 0, false⟩], ⟨2, 4, 3, 2⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 1, true⟩, ⟨⟨2, 4, 2, 2⟩, 0, false⟩], ⟨2, 4, 2, 2⟩, 0, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 1, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 1, true⟩], ⟨2, 4, 2, 2⟩, 2, 3, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, true⟩, ⟨⟨3, 3, 3, 3⟩, 2, true⟩, ⟨⟨2, 3, 4, 3⟩, 0, false⟩, ⟨⟨2, 3, 4, 2⟩, 3, false⟩, ⟨⟨2, 2, 4, 2⟩, 1, false⟩, ⟨⟨2, 2, 3, 2⟩, 2, false⟩, ⟨⟨2, 2, 2, 2⟩, 2, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩], ⟨3, 3, 3, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨3, 3, 3, 2⟩, 2, true⟩, ⟨⟨2, 3, 4, 2⟩, 0, false⟩], ⟨2, 3, 4, 2⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, false⟩], ⟨2, 3, 3, 2⟩, 0, 2, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 2, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true)]),
  ([⟨⟨2, 2, 2, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, true⟩, ⟨⟨2, 2, 3, 3⟩, 0, true⟩, ⟨⟨3, 2, 3, 3⟩, 1, true⟩, ⟨⟨3, 3, 3, 3⟩, 3, true⟩, ⟨⟨2, 3, 3, 4⟩, 0, false⟩, ⟨⟨2, 2, 3, 4⟩, 1, false⟩, ⟨⟨2, 2, 2, 4⟩, 2, false⟩, ⟨⟨2, 2, 2, 3⟩, 3, false⟩, ⟨⟨2, 2, 2, 2⟩, 3, false⟩], [([], ⟨2, 2, 2, 2⟩, 2, 3, false), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩], ⟨2, 2, 3, 2⟩, 0, 3, false), ([], ⟨2, 2, 2, 2⟩, 0, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 2, true⟩], ⟨3, 2, 3, 2⟩, 1, 3, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩], ⟨3, 2, 2, 2⟩, 1, 2, false), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨3, 3, 3, 2⟩, 3, true⟩, ⟨⟨2, 3, 3, 3⟩, 0, false⟩], ⟨2, 3, 3, 3⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨3, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 0, false⟩], ⟨2, 3, 3, 2⟩, 0, 3, true), ([⟨⟨2, 2, 2, 2⟩, 0, true⟩, ⟨⟨3, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 0, false⟩], ⟨2, 3, 2, 2⟩, 0, 2, true), ([], ⟨2, 2, 2, 2⟩, 0, 1, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 3, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 3, 3⟩, 1, false⟩], ⟨2, 2, 3, 3⟩, 1, 3, true), ([⟨⟨2, 2, 2, 2⟩, 1, true⟩, ⟨⟨2, 3, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 1, false⟩], ⟨2, 2, 3, 2⟩, 1, 3, true), ([], ⟨2, 2, 2, 2⟩, 1, 2, true), ([⟨⟨2, 2, 2, 2⟩, 2, true⟩, ⟨⟨2, 2, 3, 2⟩, 3, true⟩, ⟨⟨2, 2, 2, 3⟩, 2, false⟩], ⟨2, 2, 2, 3⟩, 2, 3, true), ([], ⟨2, 2, 2, 2⟩, 2, 3, true)])
]

def front3WittenAnd49LassosOK : Bool :=
  let bufLocOK := Nat.beq (72 * 7712 * 25) (18 * 771200) && natLt 18 25
  let twinSpinodalOK := natLt (2 * 520) (57 * 19)
  let lassosOK := allTail (fun rec45 => match rec45 with | (gamma, ls) =>
    walkContinuous gamma && wordEq (freeReduce (expandLassos ls)) gamma) lassoRecords45
  bufLocOK && twinSpinodalOK && lassosOK

-- ============================================================================
-- Part 4: Attack Front 4 (`Theorems 5.1-5.2` — Check 1966 & Nielsen-Olesen Saddle)
-- ============================================================================

structure QuatS where
  w : SInt
  x : SInt
  y : SInt
  z : SInt

def qAdd (a b : QuatS) : QuatS :=
  ⟨sAdd a.w b.w, sAdd a.x b.x, sAdd a.y b.y, sAdd a.z b.z⟩

def qConj (a : QuatS) : QuatS :=
  ⟨a.w, sNeg a.x, sNeg a.y, sNeg a.z⟩

def qScale (c : SInt) (a : QuatS) : QuatS :=
  ⟨sMul c a.w, sMul c a.x, sMul c a.y, sMul c a.z⟩

def qMul (a b : QuatS) : QuatS :=
  ⟨sSub (sSub (sSub (sMul a.w b.w) (sMul a.x b.x)) (sMul a.y b.y)) (sMul a.z b.z),
   sSub (sAdd (sAdd (sMul a.w b.x) (sMul a.x b.w)) (sMul a.y b.z)) (sMul a.z b.y),
   sAdd (sAdd (sSub (sMul a.w b.y) (sMul a.x b.z)) (sMul a.y b.w)) (sMul a.z b.x),
   sAdd (sSub (sAdd (sMul a.w b.z) (sMul a.x b.y)) (sMul a.y b.x)) (sMul a.z b.w)⟩

structure JetS where
  j0 : QuatS
  j1 : QuatS
  j2 : QuatS

def jetConj (a : JetS) : JetS := ⟨qConj a.j0, qConj a.j1, qConj a.j2⟩

def jetMul (a b : JetS) : JetS :=
  let twoS := sOfNat 2
  ⟨qMul a.j0 b.j0,
   qAdd (qMul a.j0 b.j1) (qMul a.j1 b.j0),
   qAdd (qAdd (qMul a.j0 b.j2) (qScale twoS (qMul a.j1 b.j1))) (qMul a.j2 b.j0)⟩

def mkLinkJet (bg : QuatS) (u v : SInt) : JetS :=
  let nsq := sNeg (sAdd (sMul u u) (sMul v v))
  ⟨bg, qMul bg ⟨sOfNat 0, u, v, sOfNat 0⟩, qScale nsq bg⟩

def getSIntAt (xs : List SInt) (idx : Nat) : SInt :=
  let rec loop : List SInt → Nat → SInt
    | [], _ => sOfNat 0
    | x :: _, 0 => x
    | _ :: rest, k + 1 => loop rest k
  loop xs idx

def getSInt2D (mat : List (List SInt)) (r c : Nat) : SInt :=
  let rec loopR : List (List SInt) → Nat → List SInt
    | [], _ => []
    | row :: _, 0 => row
    | _ :: rest, k + 1 => loopR rest k
  getSIntAt (loopR mat r) c

def getCSAt (xs : List (SInt × SInt)) (idx : Nat) : SInt × SInt :=
  let rec loop : List (SInt × SInt) → Nat → SInt × SInt
    | [], _ => (sOfNat 1, sOfNat 0)
    | x :: _, 0 => x
    | _ :: rest, k + 1 => loop rest k
  loop xs idx

def buildPowCS (mMax : Nat) (cf sf : SInt) : List (SInt × SInt) :=
  let rec loop : Nat → SInt → SInt → List (SInt × SInt) → List (SInt × SInt)
    | 0, _, _, acc => revList acc
    | k + 1, cp, sp, acc =>
      let cn := sSub (sMul cp cf) (sMul sp sf)
      let sn := sAdd (sMul cp sf) (sMul sp cf)
      loop k cn sn ((cn, sn) :: acc)
  loop (mMax + 1) (sOfNat 1) (sOfNat 0) [(sOfNat 1, sOfNat 0)]

def buildPowNatS (mMax base : Nat) : List SInt :=
  let rec loop : Nat → Nat → List SInt → List SInt
    | 0, _, acc => revList acc
    | k + 1, cur, acc =>
      let nxt := cur * base
      loop k nxt (sOfNat nxt :: acc)
  loop mMax 1 [sOfNat 1]

def checkJetWitness (mBox sN sD : Nat) (is4D : Bool) (thrN thrD : Nat)
    (p1r p1i p2r p2i : List (List SInt)) : Bool :=
  let dS := sD * sD + sN * sN
  let cf := sOfNat (sD * sD - sN * sN)
  let sf := sOfNat (2 * sN * sD)
  let powCS := buildPowCS mBox cf sf
  let powDS2 := buildPowNatS mBox (dS * dS)
  let zeroS := sOfNat 0
  let bg1 : QuatS := ⟨sOfNat 1, zeroS, zeroS, zeroS⟩
  let jU1 (x1 x2 : Nat) : JetS :=
    if natLt 0 x1 && natLt x1 mBox && natLt 0 x2 && natLt x2 mBox then
      mkLinkJet bg1 (getSInt2D p1r x1 x2) (getSInt2D p1i x1 x2)
    else mkLinkJet bg1 zeroS zeroS
  let jU2 (x1 x2 : Nat) : JetS :=
    let cs := getCSAt powCS x1
    let bg2 : QuatS := ⟨cs.1, zeroS, zeroS, cs.2⟩
    if natLt 0 x1 && natLt x1 mBox && natLt 0 x2 && natLt x2 mBox then
      mkLinkJet bg2 (getSInt2D p2r x1 x2) (getSInt2D p2i x1 x2)
    else mkLinkJet bg2 zeroS zeroS
  let rec mkRange : Nat → List Nat → List Nat
    | 0, acc => acc
    | k + 1, acc => mkRange k (k :: acc)
  let gridAll := mkRange mBox []
  let gridInt := match gridAll with | [] => [] | _ :: tl => tl
  let normSq := foldlTail (fun acc1 x1 =>
    foldlTail (fun acc2 x2 =>
      let u1 := (getSInt2D p1r x1 x2).mag; let v1 := (getSInt2D p1i x1 x2).mag
      let u2 := (getSInt2D p2r x1 x2).mag; let v2 := (getSInt2D p2i x1 x2).mag
      acc2 + u1 * u1 + v1 * v1 + u2 * u2 + v2 * v2) gridInt acc1) gridInt 0
  let resPair := foldlTail (fun st1 x1 =>
    let wt := getSIntAt powDS2 (mBox - 1 - x1)
    foldlTail (fun st2 x2 =>
      let jUp := jetMul (jetMul (jU1 x1 x2) (jU2 (x1 + 1) x2)) (jetMul (jetConj (jU1 x1 (x2 + 1))) (jetConj (jU2 x1 x2)))
      let okNow := st2.1 && sEqZero jUp.j1.w
      (okNow, sAdd st2.2 (sMul wt (sNeg jUp.j2.w)))) gridAll st1) gridAll (true, zeroS)
  let allFirstZero := resPair.1
  let sumNegJ2 := resPair.2
  let denR := normSq * (dS ^ (2 * mBox - 1))
  if (!allFirstZero) || (!sumNegJ2.neg) || Nat.beq normSq 0 then false
  else
    let posAbs := sumNegJ2.mag
    if is4D then
      let kpN := 2 * 1571 * 1571
      let kpD := 250000 * mBox * mBox
      natLt ((kpN * thrD + thrN * kpD) * denR) (posAbs * kpD * thrD)
    else
      natLt (thrN * denR) (posAbs * thrD)

def bump2dM12s1_36OK : Bool :=
  checkJetWitness 12 1 36 false 89 1000
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 114, sNegOfNat 133, sNegOfNat 54, sOfNat 129, sOfNat 359, sOfNat 535, sOfNat 574, sOfNat 458, sOfNat 254, sOfNat 66, sNegOfNat 24],
    [sOfNat 0, sNegOfNat 129, sNegOfNat 196, sNegOfNat 112, sOfNat 127, sOfNat 433, sOfNat 663, sOfNat 696, sOfNat 522, sOfNat 242, sOfNat 5, sNegOfNat 82],
    [sOfNat 0, sNegOfNat 144, sNegOfNat 286, sNegOfNat 208, sOfNat 103, sOfNat 519, sOfNat 822, sOfNat 841, sOfNat 574, sOfNat 185, sNegOfNat 106, sNegOfNat 166],
    [sOfNat 0, sNegOfNat 152, sNegOfNat 382, sNegOfNat 328, sOfNat 56, sOfNat 595, sOfNat 977, sOfNat 969, sOfNat 587, sOfNat 82, sNegOfNat 247, sNegOfNat 252],
    [sOfNat 0, sNegOfNat 147, sNegOfNat 458, sNegOfNat 449, sNegOfNat 15, sOfNat 633, sOfNat 1086, sOfNat 1045, sOfNat 552, sNegOfNat 50, sNegOfNat 383, sNegOfNat 311],
    [sOfNat 0, sNegOfNat 129, sNegOfNat 490, sNegOfNat 546, sNegOfNat 105, sOfNat 610, sOfNat 1114, sOfNat 1047, sOfNat 474, sNegOfNat 178, sNegOfNat 476, sNegOfNat 323],
    [sOfNat 0, sNegOfNat 101, sNegOfNat 463, sNegOfNat 591, sNegOfNat 198, sOfNat 521, sOfNat 1044, sOfNat 970, sOfNat 372, sNegOfNat 271, sNegOfNat 502, sNegOfNat 283],
    [sOfNat 0, sNegOfNat 70, sNegOfNat 383, sNegOfNat 570, sNegOfNat 270, sOfNat 388, sOfNat 892, sOfNat 828, sOfNat 264, sNegOfNat 312, sNegOfNat 461, sNegOfNat 208],
    [sOfNat 0, sNegOfNat 44, sNegOfNat 276, sNegOfNat 492, sNegOfNat 302, sOfNat 246, sOfNat 700, sOfNat 655, sOfNat 166, sNegOfNat 307, sNegOfNat 375, sNegOfNat 124],
    [sOfNat 0, sNegOfNat 28, sNegOfNat 175, sNegOfNat 387, sNegOfNat 295, sOfNat 133, sOfNat 520, sOfNat 492, sOfNat 91, sNegOfNat 275, sNegOfNat 280, sNegOfNat 54],
    [sOfNat 0, sNegOfNat 25, sNegOfNat 109, sNegOfNat 303, sNegOfNat 273, sOfNat 66, sOfNat 397, sOfNat 381, sOfNat 47, sNegOfNat 242, sNegOfNat 210, sNegOfNat 11]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 6, sOfNat 180, sOfNat 342, sOfNat 432, sOfNat 388, sOfNat 202, sNegOfNat 60, sNegOfNat 286, sNegOfNat 385, sNegOfNat 335, sNegOfNat 184],
    [sOfNat 0, sOfNat 2, sOfNat 203, sOfNat 419, sOfNat 548, sOfNat 492, sOfNat 241, sNegOfNat 106, sNegOfNat 390, sNegOfNat 492, sNegOfNat 400, sNegOfNat 199],
    [sOfNat 0, sNegOfNat 15, sOfNat 209, sOfNat 503, sOfNat 695, sOfNat 627, sOfNat 283, sNegOfNat 184, sNegOfNat 541, sNegOfNat 631, sNegOfNat 464, sNegOfNat 194],
    [sOfNat 0, sNegOfNat 44, sOfNat 183, sOfNat 565, sOfNat 837, sOfNat 762, sOfNat 314, sNegOfNat 284, sNegOfNat 706, sNegOfNat 755, sNegOfNat 489, sNegOfNat 153],
    [sOfNat 0, sNegOfNat 77, sOfNat 121, sOfNat 578, sOfNat 936, sOfNat 869, sOfNat 331, sNegOfNat 379, sNegOfNat 842, sNegOfNat 828, sNegOfNat 458, sNegOfNat 77],
    [sOfNat 0, sNegOfNat 108, sOfNat 29, sOfNat 524, sOfNat 960, sOfNat 921, sOfNat 337, sNegOfNat 440, sNegOfNat 909, sNegOfNat 824, sNegOfNat 370, sOfNat 13],
    [sOfNat 0, sNegOfNat 128, sNegOfNat 71, sOfNat 408, sOfNat 892, sOfNat 903, sOfNat 332, sNegOfNat 446, sNegOfNat 886, sNegOfNat 739, sNegOfNat 249, sOfNat 93],
    [sOfNat 0, sNegOfNat 136, sNegOfNat 152, sOfNat 258, sOfNat 745, sOfNat 815, sOfNat 315, sNegOfNat 400, sNegOfNat 782, sNegOfNat 596, sNegOfNat 124, sOfNat 141],
    [sOfNat 0, sNegOfNat 133, sNegOfNat 192, sOfNat 115, sOfNat 560, sOfNat 679, sOfNat 282, sNegOfNat 325, sNegOfNat 633, sNegOfNat 434, sNegOfNat 21, sOfNat 154],
    [sOfNat 0, sNegOfNat 123, sNegOfNat 191, sOfNat 10, sOfNat 388, sOfNat 534, sOfNat 239, sNegOfNat 250, sNegOfNat 485, sNegOfNat 292, sOfNat 47, sOfNat 140],
    [sOfNat 0, sNegOfNat 114, sNegOfNat 171, sNegOfNat 46, sOfNat 272, sOfNat 427, sOfNat 204, sNegOfNat 197, sNegOfNat 381, sNegOfNat 200, sOfNat 79, sOfNat 119]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 113, sOfNat 122, sOfNat 120, sOfNat 98, sOfNat 57, sOfNat 2, sNegOfNat 53, sNegOfNat 95, sNegOfNat 119, sNegOfNat 127, sNegOfNat 127],
    [sOfNat 0, sOfNat 212, sOfNat 287, sOfNat 348, sOfNat 330, sOfNat 202, sNegOfNat 6, sNegOfNat 214, sNegOfNat 341, sNegOfNat 354, sNegOfNat 285, sNegOfNat 203],
    [sOfNat 0, sOfNat 274, sOfNat 423, sOfNat 550, sOfNat 531, sOfNat 306, sNegOfNat 58, sNegOfNat 403, sNegOfNat 580, sNegOfNat 544, sNegOfNat 373, sNegOfNat 200],
    [sOfNat 0, sOfNat 278, sOfNat 518, sOfNat 724, sOfNat 703, sOfNat 374, sNegOfNat 147, sNegOfNat 607, sNegOfNat 792, sNegOfNat 663, sNegOfNat 368, sNegOfNat 103],
    [sOfNat 0, sOfNat 218, sOfNat 558, sOfNat 852, sOfNat 834, sOfNat 405, sNegOfNat 256, sNegOfNat 794, sNegOfNat 938, sNegOfNat 684, sNegOfNat 267, sOfNat 62],
    [sOfNat 0, sOfNat 104, sOfNat 537, sOfNat 913, sOfNat 905, sOfNat 399, sNegOfNat 357, sNegOfNat 919, sNegOfNat 982, sNegOfNat 601, sNegOfNat 96, sOfNat 239],
    [sOfNat 0, sNegOfNat 37, sOfNat 459, sOfNat 893, sOfNat 900, sOfNat 363, sNegOfNat 420, sNegOfNat 946, sNegOfNat 913, sNegOfNat 438, sOfNat 88, sOfNat 364],
    [sOfNat 0, sNegOfNat 161, sOfNat 343, sOfNat 792, sOfNat 817, sOfNat 306, sNegOfNat 425, sNegOfNat 869, sNegOfNat 752, sNegOfNat 248, sOfNat 227, sOfNat 397],
    [sOfNat 0, sNegOfNat 229, sOfNat 221, sOfNat 629, sOfNat 667, sOfNat 235, sNegOfNat 375, sNegOfNat 707, sNegOfNat 544, sNegOfNat 85, sOfNat 283, sOfNat 341],
    [sOfNat 0, sNegOfNat 219, sOfNat 119, sOfNat 433, sOfNat 471, sOfNat 157, sNegOfNat 283, sNegOfNat 495, sNegOfNat 335, sOfNat 15, sOfNat 252, sOfNat 230],
    [sOfNat 0, sNegOfNat 135, sOfNat 50, sOfNat 224, sOfNat 249, sOfNat 77, sNegOfNat 159, sNegOfNat 260, sNegOfNat 153, sOfNat 42, sOfNat 150, sOfNat 108]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 7, sNegOfNat 29, sNegOfNat 66, sNegOfNat 107, sNegOfNat 141, sNegOfNat 154, sNegOfNat 145, sNegOfNat 117, sNegOfNat 81, sNegOfNat 50, sNegOfNat 33],
    [sOfNat 0, sOfNat 120, sOfNat 61, sNegOfNat 65, sNegOfNat 241, sNegOfNat 398, sNegOfNat 462, sNegOfNat 397, sNegOfNat 237, sNegOfNat 59, sOfNat 66, sOfNat 119],
    [sOfNat 0, sOfNat 243, sOfNat 159, sNegOfNat 55, sNegOfNat 363, sNegOfNat 634, sNegOfNat 724, sNegOfNat 577, sNegOfNat 273, sOfNat 36, sOfNat 225, sOfNat 277],
    [sOfNat 0, sOfNat 367, sOfNat 273, sNegOfNat 23, sNegOfNat 466, sNegOfNat 843, sNegOfNat 935, sNegOfNat 679, sNegOfNat 221, sOfNat 197, sOfNat 401, sOfNat 403],
    [sOfNat 0, sOfNat 478, sOfNat 396, sOfNat 30, sNegOfNat 536, sNegOfNat 1001, sNegOfNat 1071, sNegOfNat 692, sNegOfNat 94, sOfNat 385, sOfNat 548, sOfNat 450],
    [sOfNat 0, sOfNat 555, sOfNat 509, sOfNat 98, sNegOfNat 559, sNegOfNat 1080, sNegOfNat 1111, sNegOfNat 621, sOfNat 70, sOfNat 548, sOfNat 617, sOfNat 394],
    [sOfNat 0, sOfNat 575, sOfNat 582, sOfNat 167, sNegOfNat 526, sNegOfNat 1059, sNegOfNat 1047, sNegOfNat 489, sOfNat 224, sOfNat 636, sOfNat 586, sOfNat 254],
    [sOfNat 0, sOfNat 529, sOfNat 592, sOfNat 216, sNegOfNat 444, sNegOfNat 942, sNegOfNat 895, sNegOfNat 332, sOfNat 322, sOfNat 625, sOfNat 470, sOfNat 84],
    [sOfNat 0, sOfNat 426, sOfNat 528, sOfNat 226, sNegOfNat 334, sNegOfNat 751, sNegOfNat 686, sNegOfNat 188, sOfNat 344, sOfNat 526, sOfNat 314, sNegOfNat 51],
    [sOfNat 0, sOfNat 292, sOfNat 397, sOfNat 189, sNegOfNat 219, sNegOfNat 520, sNegOfNat 457, sNegOfNat 80, sOfNat 289, sOfNat 370, sOfNat 166, sNegOfNat 111],
    [sOfNat 0, sOfNat 150, sOfNat 217, sOfNat 110, sNegOfNat 111, sNegOfNat 272, sNegOfNat 229, sNegOfNat 18, sOfNat 172, sOfNat 190, sOfNat 59, sNegOfNat 88]
  ]

def bump2dM12s1_18OK : Bool :=
  checkJetWitness 12 1 18 false 22 100
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 44, sNegOfNat 67, sNegOfNat 234, sNegOfNat 253, sNegOfNat 3, sOfNat 308, sOfNat 338, sOfNat 59, sNegOfNat 213, sNegOfNat 245, sNegOfNat 112],
    [sOfNat 0, sOfNat 67, sNegOfNat 34, sNegOfNat 321, sNegOfNat 421, sNegOfNat 41, sOfNat 485, sOfNat 527, sOfNat 49, sNegOfNat 361, sNegOfNat 333, sNegOfNat 95],
    [sOfNat 0, sOfNat 97, sOfNat 73, sNegOfNat 379, sNegOfNat 664, sNegOfNat 135, sOfNat 718, sOfNat 765, sNegOfNat 26, sNegOfNat 583, sNegOfNat 393, sNegOfNat 13],
    [sOfNat 0, sOfNat 111, sOfNat 244, sNegOfNat 333, sNegOfNat 904, sNegOfNat 282, sOfNat 934, sOfNat 965, sNegOfNat 185, sNegOfNat 804, sNegOfNat 344, sOfNat 134],
    [sOfNat 0, sOfNat 88, sOfNat 408, sNegOfNat 160, sNegOfNat 1042, sNegOfNat 447, sOfNat 1062, sOfNat 1054, sNegOfNat 392, sNegOfNat 924, sNegOfNat 161, sOfNat 277],
    [sOfNat 0, sOfNat 31, sOfNat 469, sOfNat 82, sNegOfNat 1010, sNegOfNat 573, sOfNat 1050, sOfNat 998, sNegOfNat 564, sNegOfNat 876, sOfNat 84, sOfNat 327],
    [sOfNat 0, sNegOfNat 30, sOfNat 394, sOfNat 283, sNegOfNat 818, sNegOfNat 608, sOfNat 899, sOfNat 822, sNegOfNat 624, sNegOfNat 681, sOfNat 274, sOfNat 257],
    [sOfNat 0, sNegOfNat 67, sOfNat 238, sOfNat 363, sNegOfNat 553, sNegOfNat 537, sOfNat 665, sOfNat 589, sNegOfNat 558, sNegOfNat 428, sOfNat 337, sOfNat 125],
    [sOfNat 0, sNegOfNat 71, sOfNat 92, sOfNat 323, sNegOfNat 312, sNegOfNat 398, sOfNat 426, sOfNat 367, sNegOfNat 414, sNegOfNat 215, sOfNat 289, sOfNat 13],
    [sOfNat 0, sNegOfNat 58, sOfNat 7, sOfNat 227, sNegOfNat 151, sNegOfNat 252, sOfNat 242, sOfNat 203, sNegOfNat 265, sNegOfNat 85, sOfNat 197, sNegOfNat 42],
    [sOfNat 0, sNegOfNat 46, sNegOfNat 21, sOfNat 150, sNegOfNat 74, sNegOfNat 155, sOfNat 138, sOfNat 115, sNegOfNat 166, sNegOfNat 29, sOfNat 127, sNegOfNat 53]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 38, sNegOfNat 140, sNegOfNat 69, sOfNat 175, sOfNat 346, sOfNat 200, sNegOfNat 156, sNegOfNat 353, sNegOfNat 236, sNegOfNat 8, sOfNat 82],
    [sOfNat 0, sNegOfNat 39, sNegOfNat 226, sNegOfNat 173, sOfNat 217, sOfNat 547, sOfNat 329, sNegOfNat 258, sNegOfNat 546, sNegOfNat 294, sOfNat 75, sOfNat 159],
    [sOfNat 0, sNegOfNat 15, sNegOfNat 314, sNegOfNat 363, sOfNat 209, sOfNat 808, sOfNat 510, sNegOfNat 419, sNegOfNat 794, sNegOfNat 294, sOfNat 244, sOfNat 245],
    [sOfNat 0, sOfNat 36, sNegOfNat 329, sNegOfNat 590, sOfNat 105, sOfNat 1042, sOfNat 689, sNegOfNat 610, sNegOfNat 1007, sNegOfNat 178, sOfNat 457, sOfNat 267],
    [sOfNat 0, sOfNat 93, sNegOfNat 225, sNegOfNat 757, sNegOfNat 86, sOfNat 1160, sOfNat 810, sNegOfNat 774, sNegOfNat 1094, sOfNat 45, sOfNat 615, sOfNat 179],
    [sOfNat 0, sOfNat 124, sNegOfNat 32, sNegOfNat 777, sNegOfNat 298, sOfNat 1110, sOfNat 833, sNegOfNat 847, sNegOfNat 1014, sOfNat 287, sOfNat 627, sOfNat 12],
    [sOfNat 0, sOfNat 113, sOfNat 152, sNegOfNat 636, sNegOfNat 440, sOfNat 911, sOfNat 749, sNegOfNat 792, sNegOfNat 800, sOfNat 440, sOfNat 488, sNegOfNat 137],
    [sOfNat 0, sOfNat 73, sOfNat 241, sNegOfNat 411, sNegOfNat 460, sOfNat 640, sOfNat 585, sNegOfNat 632, sNegOfNat 537, sOfNat 457, sOfNat 281, sNegOfNat 195],
    [sOfNat 0, sOfNat 30, sOfNat 225, sNegOfNat 204, sNegOfNat 376, sOfNat 388, sOfNat 395, sNegOfNat 432, sNegOfNat 307, sOfNat 369, sOfNat 105, sNegOfNat 166],
    [sOfNat 0, sOfNat 5, sOfNat 155, sNegOfNat 74, sNegOfNat 255, sOfNat 208, sOfNat 233, sNegOfNat 259, sNegOfNat 155, sOfNat 250, sOfNat 5, sNegOfNat 101],
    [sOfNat 0, sNegOfNat 1, sOfNat 95, sNegOfNat 17, sNegOfNat 166, sOfNat 115, sOfNat 136, sNegOfNat 153, sNegOfNat 82, sOfNat 165, sNegOfNat 30, sNegOfNat 52]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 42, sNegOfNat 22, sOfNat 27, sOfNat 71, sOfNat 60, sNegOfNat 6, sNegOfNat 69, sNegOfNat 76, sNegOfNat 33, sOfNat 15, sOfNat 37],
    [sOfNat 0, sNegOfNat 172, sNegOfNat 145, sOfNat 66, sOfNat 313, sOfNat 284, sNegOfNat 57, sNegOfNat 341, sNegOfNat 276, sNegOfNat 6, sOfNat 161, sOfNat 159],
    [sOfNat 0, sNegOfNat 284, sNegOfNat 297, sOfNat 82, sOfNat 574, sOfNat 500, sNegOfNat 184, sNegOfNat 656, sNegOfNat 393, sOfNat 147, sOfNat 341, sOfNat 209],
    [sOfNat 0, sNegOfNat 339, sNegOfNat 477, sOfNat 43, sOfNat 830, sOfNat 695, sNegOfNat 390, sNegOfNat 970, sNegOfNat 362, sOfNat 418, sOfNat 468, sOfNat 108],
    [sOfNat 0, sNegOfNat 291, sNegOfNat 639, sNegOfNat 58, sOfNat 1018, sOfNat 819, sNegOfNat 634, sNegOfNat 1172, sNegOfNat 145, sOfNat 701, sOfNat 422, sNegOfNat 129],
    [sOfNat 0, sNegOfNat 140, sNegOfNat 716, sNegOfNat 192, sOfNat 1080, sOfNat 833, sNegOfNat 833, sNegOfNat 1167, sOfNat 185, sOfNat 834, sOfNat 182, sNegOfNat 344],
    [sOfNat 0, sOfNat 51, sNegOfNat 669, sNegOfNat 304, sOfNat 995, sOfNat 734, sNegOfNat 902, sNegOfNat 956, sOfNat 471, sOfNat 732, sNegOfNat 120, sNegOfNat 376],
    [sOfNat 0, sOfNat 193, sNegOfNat 523, sNegOfNat 345, sOfNat 798, sOfNat 557, sNegOfNat 816, sNegOfNat 635, sOfNat 583, sOfNat 466, sNegOfNat 311, sNegOfNat 224],
    [sOfNat 0, sOfNat 235, sNegOfNat 344, sNegOfNat 302, sOfNat 557, sOfNat 358, sNegOfNat 617, sNegOfNat 333, sOfNat 512, sOfNat 193, sNegOfNat 323, sNegOfNat 32],
    [sOfNat 0, sOfNat 191, sNegOfNat 191, sNegOfNat 207, sOfNat 334, sOfNat 188, sNegOfNat 384, sNegOfNat 130, sOfNat 341, sOfNat 25, sNegOfNat 218, sOfNat 71],
    [sOfNat 0, sOfNat 103, sNegOfNat 83, sNegOfNat 100, sOfNat 155, sOfNat 70, sNegOfNat 179, sNegOfNat 30, sOfNat 162, sNegOfNat 28, sNegOfNat 96, sOfNat 66]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 40, sOfNat 64, sOfNat 68, sOfNat 24, sNegOfNat 45, sNegOfNat 76, sNegOfNat 39, sOfNat 31, sOfNat 74, sOfNat 75, sOfNat 59],
    [sOfNat 0, sOfNat 11, sOfNat 175, sOfNat 278, sOfNat 115, sNegOfNat 228, sNegOfNat 371, sNegOfNat 137, sOfNat 194, sOfNat 283, sOfNat 144, sNegOfNat 1],
    [sOfNat 0, sNegOfNat 64, sOfNat 256, sOfNat 502, sOfNat 208, sNegOfNat 457, sNegOfNat 674, sNegOfNat 143, sOfNat 448, sOfNat 459, sOfNat 97, sNegOfNat 150],
    [sOfNat 0, sNegOfNat 204, sOfNat 269, sOfNat 727, sOfNat 318, sNegOfNat 710, sNegOfNat 946, sNegOfNat 18, sOfNat 761, sOfNat 517, sNegOfNat 98, sNegOfNat 321],
    [sOfNat 0, sNegOfNat 370, sOfNat 186, sOfNat 896, sOfNat 427, sNegOfNat 928, sNegOfNat 1101, sOfNat 230, sOfNat 1013, sOfNat 374, sNegOfNat 370, sNegOfNat 369],
    [sOfNat 0, sNegOfNat 483, sOfNat 27, sOfNat 949, sOfNat 504, sNegOfNat 1042, sNegOfNat 1081, sOfNat 514, sOfNat 1070, sOfNat 61, sNegOfNat 556, sNegOfNat 212],
    [sOfNat 0, sNegOfNat 483, sNegOfNat 143, sOfNat 865, sOfNat 517, sNegOfNat 1010, sNegOfNat 896, sOfNat 704, sOfNat 893, sNegOfNat 263, sNegOfNat 532, sOfNat 52],
    [sOfNat 0, sNegOfNat 375, sNegOfNat 250, sOfNat 680, sOfNat 454, sNegOfNat 846, sNegOfNat 625, sOfNat 719, sOfNat 577, sNegOfNat 437, sNegOfNat 334, sOfNat 237],
    [sOfNat 0, sNegOfNat 226, sNegOfNat 263, sOfNat 462, sOfNat 336, sNegOfNat 610, sNegOfNat 360, sOfNat 581, sOfNat 275, sNegOfNat 420, sNegOfNat 109, sOfNat 251],
    [sOfNat 0, sNegOfNat 104, sNegOfNat 200, sOfNat 270, sOfNat 202, sNegOfNat 372, sNegOfNat 165, sOfNat 374, sOfNat 81, sNegOfNat 286, sOfNat 26, sOfNat 155],
    [sOfNat 0, sNegOfNat 36, sNegOfNat 104, sOfNat 124, sOfNat 87, sNegOfNat 173, sNegOfNat 52, sOfNat 176, sOfNat 2, sNegOfNat 134, sOfNat 50, sOfNat 54]
  ]

def dir4dM8s9_100OK : Bool :=
  checkJetWitness 8 9 100 true 28 1000
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 121, sNegOfNat 511, sNegOfNat 90, sOfNat 810, sOfNat 894, sOfNat 131, sNegOfNat 285],
    [sOfNat 0, sNegOfNat 91, sNegOfNat 798, sNegOfNat 353, sOfNat 1119, sOfNat 1191, sNegOfNat 110, sNegOfNat 537],
    [sOfNat 0, sOfNat 43, sNegOfNat 942, sNegOfNat 739, sOfNat 1336, sOfNat 1334, sNegOfNat 539, sNegOfNat 674],
    [sOfNat 0, sOfNat 200, sNegOfNat 759, sNegOfNat 1046, sOfNat 1324, sOfNat 1203, sNegOfNat 917, sNegOfNat 502],
    [sOfNat 0, sOfNat 265, sNegOfNat 363, sNegOfNat 1088, sOfNat 1084, sOfNat 867, sNegOfNat 1003, sNegOfNat 139],
    [sOfNat 0, sOfNat 226, sNegOfNat 31, sNegOfNat 868, sOfNat 736, sOfNat 501, sNegOfNat 797, sOfNat 134],
    [sOfNat 0, sOfNat 170, sOfNat 97, sNegOfNat 591, sOfNat 456, sOfNat 261, sNegOfNat 530, sOfNat 208]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 158, sOfNat 249, sOfNat 859, sOfNat 599, sNegOfNat 382, sNegOfNat 757, sNegOfNat 328],
    [sOfNat 0, sNegOfNat 245, sOfNat 84, sOfNat 1172, sOfNat 895, sNegOfNat 672, sNegOfNat 1045, sNegOfNat 203],
    [sOfNat 0, sNegOfNat 297, sNegOfNat 295, sOfNat 1317, sOfNat 1159, sNegOfNat 1018, sNegOfNat 1153, sOfNat 139],
    [sOfNat 0, sNegOfNat 231, sNegOfNat 677, sOfNat 1150, sOfNat 1245, sNegOfNat 1230, sNegOfNat 925, sOfNat 494],
    [sOfNat 0, sNegOfNat 82, sNegOfNat 799, sOfNat 762, sOfNat 1104, sNegOfNat 1183, sNegOfNat 488, sOfNat 591],
    [sOfNat 0, sOfNat 34, sNegOfNat 631, sOfNat 370, sOfNat 811, sNegOfNat 916, sNegOfNat 107, sOfNat 421],
    [sOfNat 0, sOfNat 59, sNegOfNat 392, sOfNat 139, sOfNat 539, sNegOfNat 627, sOfNat 70, sOfNat 213]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 135, sOfNat 258, sOfNat 235, sNegOfNat 16, sNegOfNat 241, sNegOfNat 244, sNegOfNat 151],
    [sOfNat 0, sOfNat 50, sOfNat 734, sOfNat 764, sNegOfNat 275, sNegOfNat 906, sNegOfNat 419, sOfNat 142],
    [sOfNat 0, sNegOfNat 178, sOfNat 1054, sOfNat 1098, sNegOfNat 740, sNegOfNat 1351, sNegOfNat 98, sOfNat 593],
    [sOfNat 0, sNegOfNat 500, sOfNat 1128, sOfNat 1199, sNegOfNat 1196, sNegOfNat 1308, sOfNat 539, sOfNat 697],
    [sOfNat 0, sNegOfNat 709, sOfNat 957, sOfNat 1050, sNegOfNat 1377, sNegOfNat 795, sOfNat 945, sOfNat 267],
    [sOfNat 0, sNegOfNat 661, sOfNat 654, sOfNat 718, sNegOfNat 1165, sNegOfNat 199, sOfNat 810, sNegOfNat 201],
    [sOfNat 0, sNegOfNat 391, sOfNat 336, sOfNat 334, sNegOfNat 662, sOfNat 98, sOfNat 374, sNegOfNat 257]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 147, sOfNat 44, sNegOfNat 194, sNegOfNat 316, sNegOfNat 169, sOfNat 45, sOfNat 131],
    [sOfNat 0, sOfNat 564, sOfNat 330, sNegOfNat 643, sNegOfNat 1009, sNegOfNat 164, sOfNat 532, sOfNat 417],
    [sOfNat 0, sOfNat 836, sOfNat 611, sNegOfNat 1049, sNegOfNat 1402, sOfNat 276, sOfNat 995, sOfNat 274],
    [sOfNat 0, sOfNat 848, sOfNat 846, sNegOfNat 1285, sNegOfNat 1387, sOfNat 898, sOfNat 1011, sNegOfNat 277],
    [sOfNat 0, sOfNat 609, sOfNat 916, sNegOfNat 1262, sNegOfNat 1007, sOfNat 1247, sOfNat 507, sNegOfNat 658],
    [sOfNat 0, sOfNat 298, sOfNat 756, sNegOfNat 991, sNegOfNat 502, sOfNat 1087, sNegOfNat 53, sNegOfNat 511],
    [sOfNat 0, sOfNat 99, sOfNat 419, sNegOfNat 558, sNegOfNat 129, sOfNat 584, sNegOfNat 231, sNegOfNat 157]
  ]

def bump4dM12s1_18OK : Bool :=
  checkJetWitness 12 1 18 true 83 1000
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 44, sNegOfNat 67, sNegOfNat 234, sNegOfNat 253, sNegOfNat 3, sOfNat 308, sOfNat 338, sOfNat 59, sNegOfNat 213, sNegOfNat 245, sNegOfNat 112],
    [sOfNat 0, sOfNat 67, sNegOfNat 34, sNegOfNat 321, sNegOfNat 421, sNegOfNat 41, sOfNat 485, sOfNat 527, sOfNat 49, sNegOfNat 361, sNegOfNat 333, sNegOfNat 95],
    [sOfNat 0, sOfNat 97, sOfNat 73, sNegOfNat 379, sNegOfNat 664, sNegOfNat 135, sOfNat 718, sOfNat 765, sNegOfNat 26, sNegOfNat 583, sNegOfNat 393, sNegOfNat 13],
    [sOfNat 0, sOfNat 111, sOfNat 244, sNegOfNat 333, sNegOfNat 904, sNegOfNat 282, sOfNat 934, sOfNat 965, sNegOfNat 185, sNegOfNat 804, sNegOfNat 344, sOfNat 134],
    [sOfNat 0, sOfNat 88, sOfNat 408, sNegOfNat 160, sNegOfNat 1042, sNegOfNat 447, sOfNat 1062, sOfNat 1054, sNegOfNat 392, sNegOfNat 924, sNegOfNat 161, sOfNat 277],
    [sOfNat 0, sOfNat 31, sOfNat 469, sOfNat 82, sNegOfNat 1010, sNegOfNat 573, sOfNat 1050, sOfNat 998, sNegOfNat 564, sNegOfNat 876, sOfNat 84, sOfNat 327],
    [sOfNat 0, sNegOfNat 30, sOfNat 394, sOfNat 283, sNegOfNat 818, sNegOfNat 608, sOfNat 899, sOfNat 822, sNegOfNat 624, sNegOfNat 681, sOfNat 274, sOfNat 257],
    [sOfNat 0, sNegOfNat 67, sOfNat 238, sOfNat 363, sNegOfNat 553, sNegOfNat 537, sOfNat 665, sOfNat 589, sNegOfNat 558, sNegOfNat 428, sOfNat 337, sOfNat 125],
    [sOfNat 0, sNegOfNat 71, sOfNat 92, sOfNat 323, sNegOfNat 312, sNegOfNat 398, sOfNat 426, sOfNat 367, sNegOfNat 414, sNegOfNat 215, sOfNat 289, sOfNat 13],
    [sOfNat 0, sNegOfNat 58, sOfNat 7, sOfNat 227, sNegOfNat 151, sNegOfNat 252, sOfNat 242, sOfNat 203, sNegOfNat 265, sNegOfNat 85, sOfNat 197, sNegOfNat 42],
    [sOfNat 0, sNegOfNat 46, sNegOfNat 21, sOfNat 150, sNegOfNat 74, sNegOfNat 155, sOfNat 138, sOfNat 115, sNegOfNat 166, sNegOfNat 29, sOfNat 127, sNegOfNat 53]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 38, sNegOfNat 140, sNegOfNat 69, sOfNat 175, sOfNat 346, sOfNat 200, sNegOfNat 156, sNegOfNat 353, sNegOfNat 236, sNegOfNat 8, sOfNat 82],
    [sOfNat 0, sNegOfNat 39, sNegOfNat 226, sNegOfNat 173, sOfNat 217, sOfNat 547, sOfNat 329, sNegOfNat 258, sNegOfNat 546, sNegOfNat 294, sOfNat 75, sOfNat 159],
    [sOfNat 0, sNegOfNat 15, sNegOfNat 314, sNegOfNat 363, sOfNat 209, sOfNat 808, sOfNat 510, sNegOfNat 419, sNegOfNat 794, sNegOfNat 294, sOfNat 244, sOfNat 245],
    [sOfNat 0, sOfNat 36, sNegOfNat 329, sNegOfNat 590, sOfNat 105, sOfNat 1042, sOfNat 689, sNegOfNat 610, sNegOfNat 1007, sNegOfNat 178, sOfNat 457, sOfNat 267],
    [sOfNat 0, sOfNat 93, sNegOfNat 225, sNegOfNat 757, sNegOfNat 86, sOfNat 1160, sOfNat 810, sNegOfNat 774, sNegOfNat 1094, sOfNat 45, sOfNat 615, sOfNat 179],
    [sOfNat 0, sOfNat 124, sNegOfNat 32, sNegOfNat 777, sNegOfNat 298, sOfNat 1110, sOfNat 833, sNegOfNat 847, sNegOfNat 1014, sOfNat 287, sOfNat 627, sOfNat 12],
    [sOfNat 0, sOfNat 113, sOfNat 152, sNegOfNat 636, sNegOfNat 440, sOfNat 911, sOfNat 749, sNegOfNat 792, sNegOfNat 800, sOfNat 440, sOfNat 488, sNegOfNat 137],
    [sOfNat 0, sOfNat 73, sOfNat 241, sNegOfNat 411, sNegOfNat 460, sOfNat 640, sOfNat 585, sNegOfNat 632, sNegOfNat 537, sOfNat 457, sOfNat 281, sNegOfNat 195],
    [sOfNat 0, sOfNat 30, sOfNat 225, sNegOfNat 204, sNegOfNat 376, sOfNat 388, sOfNat 395, sNegOfNat 432, sNegOfNat 307, sOfNat 369, sOfNat 105, sNegOfNat 166],
    [sOfNat 0, sOfNat 5, sOfNat 155, sNegOfNat 74, sNegOfNat 255, sOfNat 208, sOfNat 233, sNegOfNat 259, sNegOfNat 155, sOfNat 250, sOfNat 5, sNegOfNat 101],
    [sOfNat 0, sNegOfNat 1, sOfNat 95, sNegOfNat 17, sNegOfNat 166, sOfNat 115, sOfNat 136, sNegOfNat 153, sNegOfNat 82, sOfNat 165, sNegOfNat 30, sNegOfNat 52]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sNegOfNat 42, sNegOfNat 22, sOfNat 27, sOfNat 71, sOfNat 60, sNegOfNat 6, sNegOfNat 69, sNegOfNat 76, sNegOfNat 33, sOfNat 15, sOfNat 37],
    [sOfNat 0, sNegOfNat 172, sNegOfNat 145, sOfNat 66, sOfNat 313, sOfNat 284, sNegOfNat 57, sNegOfNat 341, sNegOfNat 276, sNegOfNat 6, sOfNat 161, sOfNat 159],
    [sOfNat 0, sNegOfNat 284, sNegOfNat 297, sOfNat 82, sOfNat 574, sOfNat 500, sNegOfNat 184, sNegOfNat 656, sNegOfNat 393, sOfNat 147, sOfNat 341, sOfNat 209],
    [sOfNat 0, sNegOfNat 339, sNegOfNat 477, sOfNat 43, sOfNat 830, sOfNat 695, sNegOfNat 390, sNegOfNat 970, sNegOfNat 362, sOfNat 418, sOfNat 468, sOfNat 108],
    [sOfNat 0, sNegOfNat 291, sNegOfNat 639, sNegOfNat 58, sOfNat 1018, sOfNat 819, sNegOfNat 634, sNegOfNat 1172, sNegOfNat 145, sOfNat 701, sOfNat 422, sNegOfNat 129],
    [sOfNat 0, sNegOfNat 140, sNegOfNat 716, sNegOfNat 192, sOfNat 1080, sOfNat 833, sNegOfNat 833, sNegOfNat 1167, sOfNat 185, sOfNat 834, sOfNat 182, sNegOfNat 344],
    [sOfNat 0, sOfNat 51, sNegOfNat 669, sNegOfNat 304, sOfNat 995, sOfNat 734, sNegOfNat 902, sNegOfNat 956, sOfNat 471, sOfNat 732, sNegOfNat 120, sNegOfNat 376],
    [sOfNat 0, sOfNat 193, sNegOfNat 523, sNegOfNat 345, sOfNat 798, sOfNat 557, sNegOfNat 816, sNegOfNat 635, sOfNat 583, sOfNat 466, sNegOfNat 311, sNegOfNat 224],
    [sOfNat 0, sOfNat 235, sNegOfNat 344, sNegOfNat 302, sOfNat 557, sOfNat 358, sNegOfNat 617, sNegOfNat 333, sOfNat 512, sOfNat 193, sNegOfNat 323, sNegOfNat 32],
    [sOfNat 0, sOfNat 191, sNegOfNat 191, sNegOfNat 207, sOfNat 334, sOfNat 188, sNegOfNat 384, sNegOfNat 130, sOfNat 341, sOfNat 25, sNegOfNat 218, sOfNat 71],
    [sOfNat 0, sOfNat 103, sNegOfNat 83, sNegOfNat 100, sOfNat 155, sOfNat 70, sNegOfNat 179, sNegOfNat 30, sOfNat 162, sNegOfNat 28, sNegOfNat 96, sOfNat 66]
  ]
  [
    [sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0, sOfNat 0],
    [sOfNat 0, sOfNat 40, sOfNat 64, sOfNat 68, sOfNat 24, sNegOfNat 45, sNegOfNat 76, sNegOfNat 39, sOfNat 31, sOfNat 74, sOfNat 75, sOfNat 59],
    [sOfNat 0, sOfNat 11, sOfNat 175, sOfNat 278, sOfNat 115, sNegOfNat 228, sNegOfNat 371, sNegOfNat 137, sOfNat 194, sOfNat 283, sOfNat 144, sNegOfNat 1],
    [sOfNat 0, sNegOfNat 64, sOfNat 256, sOfNat 502, sOfNat 208, sNegOfNat 457, sNegOfNat 674, sNegOfNat 143, sOfNat 448, sOfNat 459, sOfNat 97, sNegOfNat 150],
    [sOfNat 0, sNegOfNat 204, sOfNat 269, sOfNat 727, sOfNat 318, sNegOfNat 710, sNegOfNat 946, sNegOfNat 18, sOfNat 761, sOfNat 517, sNegOfNat 98, sNegOfNat 321],
    [sOfNat 0, sNegOfNat 370, sOfNat 186, sOfNat 896, sOfNat 427, sNegOfNat 928, sNegOfNat 1101, sOfNat 230, sOfNat 1013, sOfNat 374, sNegOfNat 370, sNegOfNat 369],
    [sOfNat 0, sNegOfNat 483, sOfNat 27, sOfNat 949, sOfNat 504, sNegOfNat 1042, sNegOfNat 1081, sOfNat 514, sOfNat 1070, sOfNat 61, sNegOfNat 556, sNegOfNat 212],
    [sOfNat 0, sNegOfNat 483, sNegOfNat 143, sOfNat 865, sOfNat 517, sNegOfNat 1010, sNegOfNat 896, sOfNat 704, sOfNat 893, sNegOfNat 263, sNegOfNat 532, sOfNat 52],
    [sOfNat 0, sNegOfNat 375, sNegOfNat 250, sOfNat 680, sOfNat 454, sNegOfNat 846, sNegOfNat 625, sOfNat 719, sOfNat 577, sNegOfNat 437, sNegOfNat 334, sOfNat 237],
    [sOfNat 0, sNegOfNat 226, sNegOfNat 263, sOfNat 462, sOfNat 336, sNegOfNat 610, sNegOfNat 360, sOfNat 581, sOfNat 275, sNegOfNat 420, sNegOfNat 109, sOfNat 251],
    [sOfNat 0, sNegOfNat 104, sNegOfNat 200, sOfNat 270, sOfNat 202, sNegOfNat 372, sNegOfNat 165, sOfNat 374, sOfNat 81, sNegOfNat 286, sOfNat 26, sOfNat 155],
    [sOfNat 0, sNegOfNat 36, sNegOfNat 104, sOfNat 124, sOfNat 87, sNegOfNat 173, sNegOfNat 52, sOfNat 176, sOfNat 2, sNegOfNat 134, sOfNat 50, sOfNat 54]
  ]

def allEllSubintervals : List (Nat × Nat × Nat × Nat × Nat × Nat × Nat) := [
  (12, 8, 1, 9, 1, 8429, 10000),
  (12, 9, 1, 10, 1, 1873, 2000),
  (12, 10, 1, 11, 1, 10301, 10000),
  (12, 11, 1, 12, 1, 5619, 5000),
  (9, 27, 4, 15, 2, 3579, 5000),
  (9, 15, 2, 33, 4, 3937, 5000),
  (9, 33, 4, 9, 1, 8589, 10000)
]

def checkAllEllSubivsOK : Bool :=
  let d15 := 10 ^ 15
  let pi2_15 := ceilDiv (1571 * 1571 * d15) 250000
  allTail (fun sv => match sv with | (rm, aloN, aloD, ahiN, ahiD, sqN, sqD) =>
    let sqOK := Nat.ble (sqD * sqD * ahiN * ahiN * (2 * rm * rm + 15)) (sqN * sqN * 240 * rm * rm * ahiD * ahiD)
    let fmax15 := ceilDiv (ahiN * d15) (ahiD * rm * rm)
    let sr15 := ceilDiv (pi2_15 * aloD) (2 * aloN) + ceilDiv ((ahiN ^ 3) * d15) ((ahiD ^ 3) * 60 * rm * rm)
    let sfLb15 := d15 - ceilDiv (fmax15 * fmax15) (6 * d15)
    let brSub15 := 4 * ceilDiv (fmax15 * (ceilDiv (ahiN * d15) (ahiD * 60) + ceilDiv fmax15 4)) d15
    let negSbp15 := (2 * sfLb15 * (d15 - brSub15)) / d15
    let posSi15 := ceilDiv (2 * ahiN * d15) (15 * ahiD) + ceilDiv (pi2_15 * aloD) (2 * aloN) + ceilDiv pi2_15 (2 * rm)
    let cPiLb15 := d15 - ceilDiv pi2_15 (2 * rm * rm)
    let imPos15 := (((cPiLb15 * cPiLb15) / d15) + cPiLb15) / 2
    let imNeg15 := ceilDiv pi2_15 (4 * rm * rm) + ceilDiv (2 * fmax15 * sqN) sqD
    let imLb15 := imPos15 - imNeg15
    let zeemanNeg15 := (2 * sfLb15 * imLb15) / d15
    sqOK && natLt brSub15 d15 && natLt imNeg15 imPos15 &&
    natLt (sr15 + posSi15 + d15 / 10) (negSbp15 + zeemanNeg15)) allEllSubintervals

def front4Check1966AndNielsenOlesenOK : Bool :=
  let check1966OK := natLt (35 * 3) 216 && natLt 9 (2 * 8) && natLt (9 * 27) (64 * 4)
  check1966OK && bump2dM12s1_36OK && bump2dM12s1_18OK && dir4dM8s9_100OK && bump4dM12s1_18OK && checkAllEllSubivsOK

-- ============================================================================
-- Component & Master Certificate Theorems
-- ============================================================================

theorem front1_exit_and_row1912_closure_cert : front1ExitAndRow1912ClosureOK = true := by
  decide +kernel

theorem front2_lc2_star_rg_entry_cert : front2Lc2StarRgEntryOK = true := by
  decide +kernel

theorem front3_witten_and_49_lassos_cert : front3WittenAnd49LassosOK = true := by
  decide +kernel

theorem front4_check1966_and_nielsen_olesen_cert : front4Check1966AndNielsenOlesenOK = true := by
  decide +kernel

structure AllCruxAttackCerts : Prop where
  front1 : front1ExitAndRow1912ClosureOK = true
  front2 : front2Lc2StarRgEntryOK = true
  front3 : front3WittenAnd49LassosOK = true
  front4 : front4Check1966AndNielsenOlesenOK = true

theorem crux_attack_master_certificate : AllCruxAttackCerts where
  front1 := front1_exit_and_row1912_closure_cert
  front2 := front2_lc2_star_rg_entry_cert
  front3 := front3_witten_and_49_lassos_cert
  front4 := front4_check1966_and_nielsen_olesen_cert

end CruxAttackAgy

#print axioms CruxAttackAgy.front1_exit_and_row1912_closure_cert
#print axioms CruxAttackAgy.front2_lc2_star_rg_entry_cert
#print axioms CruxAttackAgy.front3_witten_and_49_lassos_cert
#print axioms CruxAttackAgy.front4_check1966_and_nielsen_olesen_cert
#print axioms CruxAttackAgy.crux_attack_master_certificate

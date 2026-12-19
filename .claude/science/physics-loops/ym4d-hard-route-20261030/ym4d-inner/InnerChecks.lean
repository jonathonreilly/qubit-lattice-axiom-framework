import Init

namespace InnerChecks

-- These closed computations concern the scalar arithmetic in the note.
-- The graph, Haar, spectral, analytic and polymer arguments are written proofs.

set_option maxRecDepth 10000
set_option maxHeartbeats 12000000

theorem smallProfiles :
    512 * (1 * 3 * 5 * 7 * 9) = 21 * (4 * 6 * 8 * 10 * 12) ∧
    2 * 16 + 2 * 4 = 40 ∧ 40 * 512 = 5 * 2 ^ 12 ∧
    40 * 1152 = 5 * 2 ^ 8 * 6 ^ 2 ∧
    3 * 13 ^ 4 < 5 * 12 ^ 4 ∧ 5 * 91 * 25 ^ 2 < 6 * 67 * 27 ^ 2 ∧
    2 ^ 6 = 4 * 16 ∧ 16 ^ 2 = 256 ∧ 4 ^ 3 * 3 ^ 2 > 2 ^ 2 * 5 ^ 3 ∧
    5 ^ 6 * 250 < 6 ^ 6 * 99 := by decide

theorem markedGeometry :
    14 * 4 * (6 * 12 + 192 * 2 + 12 * 2) = 26880 ∧
    14 * (36 * 40 * 2 + 24 * 15) = 45360 ∧
    14 * (40 * 12 * 2 + 6 * 64 * 2) = 24192 ∧
    14 * (48 + 408 + 12) = 6552 ∧
    26880 + 45360 + 24192 + 6552 = 102984 ∧
    6 * 5 ^ 8 + 16 * (5 * 5 ^ 4 * 24 + 4 * 5 ^ 3 * 4 +
      3 * 5 ^ 2 * 360 + 2 * 5 * 5114 + 110000) = 6585990 := by decide

theorem spectralMoments :
    (1764 : Int) - 1512 * 6 + 408 * 70 - 36 * 1166 + 23814 = 3090 ∧
    (841 : Nat) ^ 2 + 42 * 25 ^ 2 - 18 * 841 * 25 = 355081 ∧
    (3090 * 1296 - 690 ^ 2) * 625 ^ 2 * 25000 < 211 * 1296 * 355081 ^ 2 ∧
    (361 : Int) ^ 2 * 25 - (841 - 250) * 361 * 16 + 25 * 25 * 16 ^ 2 > 0 ∧
    (25 * 1296 : Int) * (4 - 6250 + 15625 * 6 - 6250 * 70 + 875 * 1166 -
      50 * 23814 - (1764 * 6 - 1512 * 70 + 408 * 1166 - 36 * 23814)) +
      841 * 1296 * 3090 + (900 - 841) * 690 ^ 2 < 61201 * 25 * 1296 := by decide

abbrev spectralBelow (k cap : Nat) : Prop :=
  (4 + 2 * 5 ^ k) * 1296 * 25000 * 16 ^ k + (25 ^ k + 1) * 25000 * 16 ^ k +
    211 * 1296 * (361 ^ k + 5 ^ k * 16 ^ k) < cap * 1296 * 25000 * 16 ^ k

theorem spectralCaps :
    spectralBelow 6 1340000 ∧ spectralBelow 7 30000000 ∧
    spectralBelow 8 690000000 ∧ spectralBelow 9 15800000000 ∧
    spectralBelow 10 365000000000 ∧ spectralBelow 11 8400000000000 := by decide

-- A grid has x equal to p over q and alpha equal to h over j.
structure Grid where
  p : Nat
  q : Nat
  h : Nat
  j : Nat

def left : Grid := ⟨19512553, 100000000, 7489, 7500⟩
def right : Grid := ⟨19512554, 100000000, 7489, 7500⟩
def fixedPrice : Grid := ⟨1561, 8000, 7489, 7500⟩
def dense : Grid := ⟨39, 200, 1, 1⟩

abbrev Coeffs := List (Nat × Nat)

def ordinary : Coeffs :=
  [(4, 4), (6, 168), (8, 1428), (10, 61201), (12, 1340000), (14, 30000000),
   (16, 690000000), (18, 15800000000), (20, 365000000000), (22, 8400000000000)]

def neutral : Coeffs := [(6, 24), (8, 4), (10, 360), (12, 5114), (14, 110000)]
def marked : Coeffs := [(4, 4), (8, 712), (10, 24481), (12, 447000), (14, 3219896)]

def collision (r : Nat) (terms : Coeffs) : Nat :=
  6 * 5 ^ r + 16 * terms.foldl (fun (acc : Nat) (term : Nat × Nat) =>
    let gap : Nat := r - term.1 / 2
    acc + gap * 5 ^ (gap - 1) * term.2) 0

theorem collisions :
    collision 12 ordinary = 219315546593750 ∧ collision 8 neutral = 6585990 ∧
    4 * 804974 = 3219896 ∧ 7500 * 33 = (7500 - 7489) * 22500 ∧
    360 * (17 * 36 + 7 * 25 + 10 * 36) = 1147 * 360 := by decide

def wp (g : Grid) : Nat := 25 * g.p ^ 2
def td (g : Grid) : Nat := g.j * g.q ^ 6 - g.h * (wp g) ^ 3
def tn (g : Grid) : Nat := g.j * g.q ^ 2 * (g.q ^ 4 + wp g * g.q ^ 2 + (wp g) ^ 2)
def etn (g : Grid) : Nat :=
  g.j * (2 * wp g * g.q ^ 4 + 4 * (wp g) ^ 2 * g.q ^ 2) * td g +
    6 * g.h * (wp g) ^ 3 * tn g

def monomial (g : Grid) (n : Nat) : Nat := g.p ^ n * g.q ^ (24 - n)
def commonDen (g : Grid) : Nat := g.q ^ 24 * (td g) ^ 2

def series (g : Grid) (slope : Bool) (terms : Coeffs) (n cap : Nat) : Nat :=
  let front : Nat := terms.foldl (fun (acc : Nat) (term : Nat × Nat) =>
    acc + term.2 * monomial g term.1 * (if slope then term.1 else 1)) 0
  let tail : Nat := if slope then n * tn g * td g + etn g else tn g * td g
  front * (td g) ^ 2 + cap * monomial g n * tail

def sMass (g : Grid) (slope : Bool) : Nat :=
  2 * series g slope ordinary 24 219315546593750

def zMass (g : Grid) (slope : Bool) : Nat := 2 * series g slope neutral 16 6585990
def hMass (g : Grid) (slope : Bool) : Nat := series g slope marked 16 (4 * 6585990)

def uMass (g : Grid) (slope : Bool) : Nat :=
  sMass g slope - 48 * monomial g 6 * (td g) ^ 2 * (if slope then 6 else 1)

def blockDen (g : Grid) : Nat := commonDen g - 2 * uMass g false
def pNum (g : Grid) : Nat := zMass g false * blockDen g + uMass g false * hMass g false
def pDen (g : Grid) : Nat := commonDen g * blockDen g

def epNum (g : Grid) : Nat :=
  1147 * (zMass g true * (blockDen g) ^ 2 + uMass g true * hMass g false * commonDen g +
    uMass g false * hMass g true * blockDen g)
def epDen (g : Grid) : Nat := 360 * pDen g * blockDen g

abbrev inside (num den units lower : Nat) : Prop :=
  lower * den < units * num ∧ units * num < (lower + 1) * den

abbrev inputsPositive (g : Grid) : Prop :=
  g.h * (wp g) ^ 3 < g.j * g.q ^ 6 ∧ 2 * uMass g false < commonDen g

theorem leftPrice :
    inputsPositive left ∧ inside (sMass left false) (commonDen left) (10 ^ 9) 164999518 ∧
    inside (zMass left false) (commonDen left) (10 ^ 9) 3977376 ∧
    inside (hMass left false) (commonDen left) (10 ^ 9) 13382605 ∧
    inside (uMass left false) (commonDen left) (10 ^ 9) 162350251 ∧
    inside (pNum left) (pDen left) (10 ^ 9) 7194718 ∧
    inside (epNum left) (epDen left) (10 ^ 9) 999994833 := by decide

theorem rightPrice :
    inputsPositive right ∧ inside (sMass right false) (commonDen right) (10 ^ 9) 164999834 ∧
    inside (zMass right false) (commonDen right) (10 ^ 9) 3977381 ∧
    inside (hMass right false) (commonDen right) (10 ^ 9) 13382616 ∧
    inside (uMass right false) (commonDen right) (10 ^ 9) 162350566 ∧
    inside (pNum right) (pDen right) (10 ^ 9) 7194734 ∧
    inside (epNum right) (epDen right) (10 ^ 9) 1000000516 := by decide

abbrev Fr := Nat × Nat

def fp (a b : Fr) : Fr := (a.1 * b.2 + b.1 * a.2, a.2 * b.2)
def fm (a b : Fr) : Fr := (a.1 * b.2 - b.1 * a.2, a.2 * b.2)
def ft (a b : Fr) : Fr := (a.1 * b.1, a.2 * b.2)
def fq (a b : Fr) : Fr := (a.1 * b.2, a.2 * b.1)
def pw (a : Fr) (n : Nat) : Fr := (a.1 ^ n, a.2 ^ n)
abbrev flt (a b : Fr) : Prop := a.1 * b.2 < b.1 * a.2

def fac (n : Nat) : Nat :=
  (List.range n).foldl (fun (acc : Nat) (j : Nat) => acc * (j + 1)) 1

def expLo (v : Fr) : Fr :=
  fm (fp (1, 1) (fp (ft (pw v 2) (1, 2)) (ft (pw v 4) (1, 24))))
    (fp v (fp (ft (pw v 3) (1, 6)) (ft (pw v 5) (1, 120))))

def expHi (v : Fr) : Fr := fp (expLo v) (ft (pw v 6) (1, 720))

def bessTerm (n j : Nat) (t : Fr) : Fr :=
  ft (pw t j) (fac n, fac j * fac (n + j))

def bessLo (n : Nat) (t : Fr) : Fr :=
  ([0, 1, 2, 3, 4, 5] : List Nat).foldl
    (fun (acc : Fr) (j : Nat) => fp acc (bessTerm n j t)) (0, 1)

def bessHi (n : Nat) (t : Fr) : Fr :=
  fp (bessLo n t) (fq (bessTerm n 6 t) (fm (1, 1) (ft t (1, 7 * (n + 7)))))

def rBound (beta : Fr) (upper : Bool) : Fr :=
  let t : Fr := ft (pw beta 2) (1, 4)
  let nr : Fr := if upper then bessHi 2 t else bessLo 2 t
  let dr : Fr := if upper then bessLo 1 t else bessHi 1 t
  ft (ft beta (1, 4)) (fq nr dr)

def fixedCharge : Fr := (1147 * 71939, 360 * 10 ^ 7)
def cubicLo (v : Fr) : Fr := fm (fp (1, 1) (ft (pw v 2) (1, 2))) (fp v (ft (pw v 3) (1, 6)))

theorem fixedEndpoint :
    inputsPositive fixedPrice ∧ 10 ^ 9 * pNum fixedPrice < 7193871 * pDen fixedPrice ∧
    flt (190703487, 10 ^ 9) (ft (1561, 8000) (cubicLo fixedCharge)) ∧
    flt (rBound (782008, 10 ^ 6) true) (190703454, 10 ^ 9) := by decide

theorem endpoint :
    flt (190703500, 10 ^ 9)
      (ft (19512553, 10 ^ 8) (expLo (1147 * 7194735, 360 * 10 ^ 9))) ∧
    flt (ft (19512554, 10 ^ 8) (expHi (1147 * 7194718, 360 * 10 ^ 9)))
      (190703521, 10 ^ 9) ∧
    flt (rBound (782008, 10 ^ 6) true) (190703420, 10 ^ 9) ∧
    flt (190703651, 10 ^ 9) (rBound (782009, 10 ^ 6) false) ∧
    flt (190703521, 10 ^ 9) (15, 77) ∧
    flt (rBound (4, 5) true) (194872, 10 ^ 6) := by decide

def denseCharge : Fr := (7123, 200000)
def denseExp : Fr :=
  fp (fp (1, 1) denseCharge)
    (fq (pw denseCharge 2) (ft (2, 1) (fm (1, 1) (ft denseCharge (1, 3)))))

theorem targetSector :
    inputsPositive dense ∧ 10 ^ 6 * pNum dense < 7036 * pDen dense ∧
    flt (pw (154, 225) 3) (pw (9652, 10000) 32) ∧
    flt (ft (ft (194872, 10 ^ 6) (9652, 10000)) denseExp) (39, 200) ∧
    flt (194872, 10 ^ 6) (ft (1, 5) (fm (1, 1) (17 * 1391, 10 * 100000))) ∧
    flt (fq (4, 1) (fm (1, 1) (ft (9, 4) (pw (2, 15) 6)))) (4001, 1000) ∧
    684171 + 704000 < 1390000 := by decide

end InnerChecks

#print axioms InnerChecks.smallProfiles
#print axioms InnerChecks.markedGeometry
#print axioms InnerChecks.spectralMoments
#print axioms InnerChecks.spectralCaps
#print axioms InnerChecks.collisions
#print axioms InnerChecks.leftPrice
#print axioms InnerChecks.rightPrice
#print axioms InnerChecks.fixedEndpoint
#print axioms InnerChecks.endpoint
#print axioms InnerChecks.targetSector

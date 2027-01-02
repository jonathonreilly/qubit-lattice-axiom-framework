import Init

namespace Row2500

-- The integer specialization of the crossed identity.
-- U, V, W stand for x times the three values of kappa.
theorem crossedTriangle (g18 g81 g12 g21 g28 g82 U V W : Int)
    (c18 : g18 - g81 = 8*U-W)
    (c12 : g12 - g21 = 2*U-V)
    (c28 : g28 - g82 = 8*V-2*W) :
    (g18-g28) + (g21-g81) - (g12-g82) = 6*U-7*V+W := by
  omega
#print axioms crossedTriangle

theorem opening (a b c d u : Int)
    (h1 : a-c ≤ b-a) (h2 : c-d ≤ b-c) (h3 : d ≤ b-d)
    (h4 : 8*(b-a) ≤ u) :
    a ≤ 7*(b-a) ∧ 256*a ≤ 224*u := by
  omega
#print axioms opening

theorem twoDrops (u v w large early late middle : Int)
    (c : early + late - middle = 6*u - 7*v + w)
    (h : 2*v ≤ u) (hw : 0 ≤ w) (hm : 0 ≤ middle)
    (ho : large ≤ 224*u) :
    5*u ≤ 2*(early+late) ∧ 5*large ≤ 448*(early+late) := by
  omega
#print axioms twoDrops

theorem shapeFactors :
    2^3 = 8 ∧ 2^4 = 16 ∧ 4^4 = 256 ∧ 1*2*4 = 8 ∧
    (2*1, 2*2, 2*4) = (2, 4, 8) ∧ 32*4 = 128 := by
  decide
#print axioms shapeFactors

theorem rankLoss (r : Nat) (h : 1 ≤ r) :
    2 * (1+r+r^2+r^3) * (1+r) ≤ 16 * r^4 := by
  have h1 : r ≤ r^2 := by simpa [Nat.pow_two] using Nat.mul_le_mul_left r h
  have h2 : r^2 ≤ r^3 := by
    rw [show r^3 = r^2*r from Nat.pow_succ r 2]
    simpa using Nat.mul_le_mul_left (r^2) h
  have h3 : 1+r+r^2+r^3 ≤ 4*r^3 := by omega
  have h4 : 1+r ≤ 2*r := by omega
  calc
    _ ≤ 2 * (4*r^3) * (2*r) :=
      Nat.mul_le_mul (Nat.mul_le_mul_left 2 h3) h4
    _ = 16 * r^4 := by
      rw [show r^4 = r^3*r from Nat.pow_succ r 3]
      rw [show (16 : Nat) = 2 * 4 * 2 by decide]
      simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
#print axioms rankLoss

-- lambda = 1/n in (18), taking n large enough for the first
-- inequality too.  Clear denominators in the second one.
theorem interpolationSlack (n : Nat) (hn : 136 ≤ n) :
    16*n ≤ 32 * (n-4-4*16) := by
  omega
#print axioms interpolationSlack

def pref (a : Nat → Nat) : Nat → Nat
  | 0 => 0
  | j+1 => pref a j + a j

theorem shiftedEvents (large bad paid : Nat → Nat)
    (cover : ∀ j, large j ≤ bad j + bad (j+1) + paid j) (J : Nat) :
    pref large J + bad 0 ≤ 2 * pref bad J + bad J + pref paid J := by
  induction J with
  | zero => simp [pref]
  | succ j ih =>
    have hc := cover j
    simp only [pref]
    omega
#print axioms shiftedEvents

theorem variation (b decr : Nat → Nat) (cap : Nat)
    (step : ∀ j, b (j+1) + decr j ≤ b j + cap) (J : Nat) :
    b J + pref decr J ≤ b 0 + J*cap := by
  induction J with
  | zero => simp [pref]
  | succ j ih =>
    have hs := step j
    rw [pref, Nat.succ_mul]
    omega
#print axioms variation

theorem compression (n L D k : Nat)
    (h : D ≤ L*(n+1)) (r : L ≤ k*(n+1)*(n+1)) :
    D ≤ k*(n+1)^3 := by
  refine Nat.le_trans h ?_
  have h' := Nat.mul_le_mul_right (n+1) r
  simpa only [Nat.pow_succ, Nat.pow_zero, Nat.mul_one, Nat.one_mul,
              Nat.mul_assoc] using h'
#print axioms compression

-- x stands for e, y for the upper endpoint t_i^(-4).
-- Common denominators are cleared in the window and entropy tests.
theorem densityWindows (x y : Int) (h : y < 16*x) (h' : x ≤ y) :
    y ≤ 24*x ∧ 5*x ≤ 8*y ∧ 32*x ≤ 48*x-y := by
  omega
#print axioms densityWindows

theorem separation (u v y : Int)
    (h : u ≤ y) (h' : y < 16*v) (h'' : 8^2*v ≤ 4*u) : False := by
  omega
#print axioms separation

theorem densityFactors :
    4 * 16 = 8^2 ∧ 16^3 = 8^4 ∧ 4 * 4 * 4 = 64 ∧
    2 * 4^3 = 128 ∧ 2 * 3 = 6 := by
  decide
#print axioms densityFactors

-- In the joint expansion take lambda = 1/4096 and w = 128 n.
theorem arraySlack :
    4 * (4*128) ≤ 4096 ∧
    4 * 16 * 4096 ≤ 128 * (4096-4) ∧
    3*4 + 1+1 ≤ 4*4 ∧ 2+1 = 3 ∧ 1+8 = 9 ∧ 2*2 = 4 := by
  decide
#print axioms arraySlack

theorem subsetThreshold (n h b expensive : Nat)
    (h2 : 2*(h*n) ≤ 2*(b*expensive) + h * (n-expensive)) :
    h*n ≤ 2*(b*expensive) := by
  have h3 : h * (n-expensive) ≤ h*n :=
    Nat.mul_le_mul_left h (Nat.sub_le n expensive)
  omega
#print axioms subsetThreshold

theorem informationTail (p q e : Nat)
    (hd : 2*q ≤ p) (ht : p ≤ q+e) : p ≤ 2*e := by
  omega
#print axioms informationTail

theorem twoEndpoints (a b : Nat → Nat)
    (h : ∀ j, a (j+2) ≤ b j) (J : Nat) :
    pref a (J+2) ≤ pref b J + a 0 + a 1 := by
  induction J with
  | zero => simp [pref]
  | succ j ih =>
    have hh := h j
    change pref a (j+2) + a (j+2) ≤ pref b j + b j + a 0 + a 1
    omega
#print axioms twoEndpoints

theorem thermalFactors :
    2*2*2^3 = 32 ∧ 2*8-1 = 15 ∧ 2*(2*8-4) = 3*8 ∧
    2^2 = 4 ∧ 2^4 = 16 ∧ 3+1 = 4 ∧ 4+1 = 5 := by
  decide
#print axioms thermalFactors

-- Integer specialization of subtraction with an absolute ceiling in (37).
theorem paidPart (total seen ceiling : Nat) (hs : seen ≤ total)
    (hb : seen ≤ ceiling) :
    total - seen ≤ total ∧ total ≤ total - seen + ceiling := by
  omega
#print axioms paidPart

end Row2500

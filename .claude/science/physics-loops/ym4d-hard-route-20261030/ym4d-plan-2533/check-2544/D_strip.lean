import Std
/-! Part D: INPUT (19), the abstract strip step, by weighted squares instead of total variation.
The conclusion `P^2 + (1-J)^2 ≤ 1` is stronger than INPUT's `P^2 ≤ 2J`. -/
set_option autoImplicit false
namespace Check2544
open Lean.Grind Std
section Field
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

def sq (a : Nat → R) : Nat → R | 0 => a 0^2 | m+1 => sq a m + a (m+1)^2
def nb (a : Nat → R) : Nat → R | 0 => 0 | m+1 => nb a m + a m*a (m+1)

theorem halfLine (a : Nat → R) (ρ : R) (m : Nat) :
    2*ρ*nb a m + a 0^2 + ρ^2*a m^2 ≤ (1+ρ^2)*sq a m := by
  induction m with
  | zero => simp only [nb, sq]; grind
  | succ m ih =>
    have := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (a (m+1) - ρ*a m)
    simp only [nb, sq]; grind
#print axioms halfLine

/-- The optimisation over `ρ`, in the two numbers `P = a_0^2` and `c = 1-J`. -/
theorem optimise (P c : R) (hP : 0 ≤ P) (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (key : ∀ ρ : R, 0 ≤ ρ → ρ ≤ 1 → 2*ρ*c ≤ (1+ρ^2) - (1-ρ^2)*P) : P^2 + c^2 ≤ 1 := by
  have hpos : 0 < 1 + P := by grind
  have hne : 1 + P ≠ 0 := by grind
  have hinv : 0 < (1 + P)⁻¹ := (Field.IsOrdered.inv_pos_iff).2 hpos
  obtain ⟨ρ, hρ⟩ : ∃ ρ, ρ = c*(1 + P)⁻¹ := ⟨_, rfl⟩
  have e : ρ*(1+P) = c := by
    rw [hρ, Semiring.mul_assoc, CommRing.mul_comm (1+P)⁻¹, Field.mul_inv_cancel hne, Semiring.mul_one]
  have h0 : 0 ≤ ρ := by rw [hρ]; exact OrderedRing.mul_nonneg hc0 (by grind)
  have h1 : ρ ≤ 1 := by
    false_or_by_contra
    have := OrderedRing.mul_lt_mul_of_pos_right (show 1 < ρ by grind) hpos
    grind
  have k := key ρ h0 h1
  clear key hρ hinv hne
  have e2 : ρ^2*(1+P) = ρ*c := by rw [← e]; grind
  have k1 : ρ*c ≤ 1 - P := by grind
  have k2 := OrderedRing.mul_le_mul_of_nonneg_left k1 (show 0 ≤ 1 + P by grind)
  have e3 : (1+P)*(ρ*c) = c^2 := by
    have : (1+P)*(ρ*c) = (ρ*(1+P))*c := by grind
    rw [this, e]; grind
  grind
#print axioms optimise

/-- `a`, `b`: block norms to the right and left of the chosen strip (`b 0 = a 0`); `c = 1-J` is the translation
overlap, bounded by neighbouring blocks plus the mass outside the blocks used. -/
theorem stripBound (a b : Nat → R) (m : Nat) (c : R) (hab : b 0 = a 0) (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (mass : sq a m + sq b m - a 0^2 ≤ 1)
    (overlap : c ≤ nb a m + nb b m + (1 - (sq a m + sq b m - a 0^2))) :
    (a 0^2)^2 + c^2 ≤ 1 := by
  apply optimise (a 0^2) c OrderedRing.sq_nonneg hc0 hc1
  intro ρ h0 _
  have h1 := halfLine a ρ m
  have h2 := halfLine b ρ m
  rw [hab] at h2
  have n0 := @OrderedRing.sq_nonneg R _ _ _ _ _ _ ρ
  have n1 := OrderedRing.mul_nonneg n0 (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (a m))
  have n2 := OrderedRing.mul_nonneg n0 (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (b m))
  have h3 := OrderedRing.mul_le_mul_of_nonneg_left overlap (show 0 ≤ 2*ρ by grind)
  have h4 := OrderedRing.mul_nonneg (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (1-ρ))
    (show 0 ≤ 1 - (sq a m + sq b m - a 0^2) by grind)
  generalize a 0^2 = P at *
  generalize sq a m = Sa at *
  generalize sq b m = Sb at *
  generalize nb a m = Na at *
  generalize nb b m = Nb at *
  generalize ρ^2*a m^2 = za at *
  generalize ρ^2*b m^2 = zb at *
  grind
#print axioms stripBound

/-- INPUT's form follows for every sign of the overlap: `P^2 ≤ 2J`, `J = 1-c`, `P ≤ 1`. -/
theorem inputForm (P c : R) (hP0 : 0 ≤ P) (hP : P ≤ 1) (h : 0 ≤ c → P^2 + c^2 ≤ 1) : P^2 ≤ 2*(1-c) := by
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left hP hP0
  by_cases hc : 0 ≤ c
  · have := h hc
    have := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (1-c)
    grind
  · grind
#print axioms inputForm

/-- INPUT line 295-304, its own route: neighbour differences and sums. -/
theorem neighbourSum (x y : R) : (x+y)^2 ≤ 2*x^2 + 2*y^2 := by
  have := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (x-y); grind
#print axioms neighbourSum
end Field
end Check2544

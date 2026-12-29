import Mathlib

/-! Ordered quadratic term and the cubic remainder in a product.
s is the individual quadratic term, z the signed linear term. -/
namespace Collective
noncomputable section

variable {I R : Type*} [NormedRing R]

def second (z s : I → R) : List I → R
  | [] => 0
  | i :: p => s i + z i * (p.map z).sum + second z s p

def lengthSum (z : I → R) (p : List I) := (p.map fun i => ‖z i‖).sum

theorem secondBounds (z s : I → R) (hs : ∀ i, ‖s i‖ ≤ ‖z i‖^2/2) (p : List I) :
    ‖(p.map z).sum‖ ≤ lengthSum z p ∧ ‖second z s p‖ ≤ (lengthSum z p)^2/2 := by
  induction p with
  | nil => simp [second, lengthSum]
  | cons i p ih =>
    rw [second]
    simp only [List.map_cons, List.sum_cons]
    change _ ≤ ‖z i‖ + lengthSum z p ∧ _ ≤ (‖z i‖ + lengthSum z p)^2/2
    refine ⟨(norm_add_le _ _).trans (add_le_add le_rfl ih.1), ?_⟩
    have h := (norm_mul_le (z i) (p.map z).sum).trans
      (mul_le_mul_of_nonneg_left ih.1 (norm_nonneg _))
    refine (norm_add_le _ _).trans ?_
    exact (add_le_add ((norm_add_le _ _).trans (add_le_add (hs i) h))
      ih.2).trans_eq (by ring)

/-- The bound uses the product order even when factors do not
commute. It is global if the individual bounds are global. -/
theorem cubicError (u z s : I → R)
    (hu : ∀ i, ‖u i‖ ≤ 1)
    (hs : ∀ i, ‖s i‖ ≤ ‖z i‖^2/2)
    (first : ∀ i, ‖u i-1‖ ≤ ‖z i‖)
    (two : ∀ i, ‖u i-1-z i‖ ≤ ‖z i‖^2/2)
    (three : ∀ i, ‖u i-1-z i-s i‖ ≤ ‖z i‖^3/6)
    (p : List I) :
    ‖(p.map u).prod - 1 - (p.map z).sum - second z s p‖ ≤ (lengthSum z p)^3/6 := by
  induction p with
  | nil => simp [second, lengthSum]
  | cons i p ih =>
    let P := (p.map u).prod
    let Z := (p.map z).sum
    let Q := second z s p
    let L := lengthSum z p
    have h := secondBounds z s hs p
    have a := (norm_mul_le (u i) (P-1-Z-Q)).trans
      (mul_le_mul (hu i) ih (norm_nonneg _) zero_le_one)
    have b := (norm_mul_le (u i-1-z i) Z).trans
      (mul_le_mul (two i) h.1 (norm_nonneg _) (by positivity))
    have c := (norm_mul_le (u i-1) Q).trans
      (mul_le_mul (first i) h.2 (norm_nonneg _) (norm_nonneg _))
    have id : u i*P - 1 - (z i+Z) - (s i+z i*Z+Q) =
        u i*(P-1-Z-Q) + (u i-1-z i-s i) + (u i-1-z i)*Z + (u i-1)*Q := by
      noncomm_ring
    change ‖u i*P - 1 - (z i+Z) - (s i+z i*Z+Q)‖ ≤ (‖z i‖+L)^3/6
    rw [id]
    have d := (norm_add_le _ _).trans (add_le_add a (three i))
    have e := (norm_add_le _ _).trans (add_le_add d b)
    refine (norm_add_le _ _).trans ((add_le_add e c).trans_eq ?_)
    unfold L
    ring

#print axioms secondBounds
#print axioms cubicError
end
end Collective

import WilsonShearSharp

/-! Even at arbitrarily small separation-to-period ratio the
comparison estimates allow the dimension-four reading to diverge.
The decay parameter varies with the separation. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
variable {N t B : ℕ} [NeZero N] (p : 0 < t)

theorem no_uniform_eight (C : ℝ) (ratio low : ℕ) :
    ∃ (t B : ℕ) (_ : NeZero (2*B)), 0 < t ∧ low ≤ t ∧ t ≤ B ∧ ratio*t ≤ B ∧
      (∀ f : Coeff (2*B), 0 ≤ cov t f f ∧ cov t f f ≤ 4 * ∑ z, ∑ x, ∑ y, f z x y ^ 2) ∧
      (∀ f : ℕ → ZMod (2*B) → ℝ, 0 ≤ ∑ x ∈ Ioo 0 B, ∑ y ∈ Ioo 0 B,
        -K t (-(x:ZMod (2*B))) (y:ZMod (2*B)) * line t (f x) (f y)) ∧
      (∀ f : ZMod (2*B) → ℝ, ∀ x : ZMod (2*B),
        ∑ y, |K t x y * line t f f| ≤ 2 * line t f f) ∧
      C < (t:ℝ)^8 * -cov t (box t (0:ZMod (2*B))) (box t t) := by
  obtain ⟨n,h⟩ := exists_nat_gt (16*C)
  let t := n + low + 1
  let B := ratio*t + t
  have p : 0 < t := by unfold t; omega
  have b : t ≤ B := by unfold B; omega
  have : NeZero (2*B) := ⟨by omega⟩
  refine ⟨t,B,this,p,by unfold t; omega,b,by unfold B; omega,operator p,gram p rfl,absolute p,?_⟩
  have v : 16*C < (t:ℝ) := h.trans_le (Nat.cast_le.mpr (by unfold t; omega))
  have a : 1 ≤ (t:ℝ) := by exact_mod_cast p
  have r : (t:ℝ) ≤ (t:ℝ)^4 := le_self_pow₀ a (by decide)
  have k := mul_le_mul_of_nonneg_left (sharp p (by omega : t < 2*B)) (by positivity : 0 ≤ (t:ℝ)^4)
  linarith only [k,r,v]

#print axioms no_uniform_eight
end ObliqueWilson.Time.Shear.Comparison

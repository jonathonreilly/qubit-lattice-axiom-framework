import WilsonSliceScaled

/-!
Take a shift of 2j sites. The short and long marked paths are
exactly two applications of the same j-step operator apart.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split
variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier] (w : Shift N) (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)
  {ρ : ℝ} {j : ℕ} (hρ : 0 < ρ) (hs : w.a + 2*j = w.b)

def pair (j : ℕ) : Paths w.inner.depth ct β :=
  balance β w.inner.depth ct (ρ^j)⁻¹ (by positivity)

theorem finish (j : ℕ) :
    profile ct β w.inner ρ j false 0 = (pair w ct β hρ j).L := by
  simp only [profile,raw_zero,insert_one,pow_zero,div_one,pair,balance,inv_inv]

theorem finish_mark (j : ℕ) :
    profile ct β w.inner ρ j true 0 = (pair w ct β hρ j).L * w.common ct β := by
  simp only [profile,raw_zero,insert_mark,pow_zero,div_one,pair,balance,inv_inv,
    smul_mul_assoc,Shift.common]

include hs

omit [NeZero N] in
theorem enough : space w.inner (2*j) := by
  have r := w.outer.right
  simp only [space,Shift.inner,Shift.outer] at *
  omega

theorem middle (q : Bool) :
    profile ct β w.inner ρ j q (2*j) =
      (ρ^j)⁻¹ • lowerPath ct β w.inner.b w.outer q := by
  have e : extend w.inner (2*j) (enough w hs) = w.outer := by
    simp only [extend,Shift.inner,Shift.outer,Slab.mk.injEq,true_and]
    omega
  rw [profile,raw_eq ct β w.inner q (enough w hs),e]
  congr 1
  rw [two_mul,pow_add]
  field_simp

include s cy

theorem start :
    profile ct β w.inner ρ j false (2*j) = (pair w ct β hρ j).S := by
  rw [middle w ct β hs,outer_one w ct s cy]
  rfl

theorem start_mark :
    profile ct β w.inner ρ j true (2*j) = (pair w ct β hρ j).S * w.twin ct β := by
  rw [middle w ct β hs,outer_mark w ct s cy]
  simp only [pair,balance,smul_mul_assoc]

def ladder (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (p : 0 < j)
    {r : ℕ} (h : space w.inner ((r+2)*j)) :
    Ladder β r ((pair w ct β hρ j).S*w.twin ct β) ((pair w ct β hρ j).L*w.common ct β)
      (profile ct β w.inner ρ j false ((r+2)*j)) := by
  refine ladder_of_map (walk ct β w.inner ρ j) (self ct s cy β w.inner j)
    (profile ct β w.inner ρ j true ((r+2)*j)) (profile_abs ct β w.inner j hρ tr _) ?_ ?_
  · rw [Nat.add_mul,Nat.add_comm (r*j)] at h ⊢
    rw [iterate ct s cy β w.inner j hρ p true _ _ h,start_mark w ct s cy β hρ hs]
  · have a := iterate ct s cy β w.inner j hρ p true (r+2) 0 (by simpa)
    rw [Nat.zero_add] at a
    rw [a,finish_mark w ct β hρ]

#print axioms start
#print axioms finish
#print axioms ladder
end ObliqueWilson.Time.Transfer

import Products

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {ι : Type} [Fintype ι]
    {δ r b : ℝ} {σ : TupleFunctional} {X : PositiveSpan}

/-- Two limits with different uniformities. Spacing is fixed before
the array, separation afterwards. Both precede the phase and coefficients. -/
theorem four_ages (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (X : PositiveSpan) (k : ℕ) (hd : 0 < δ) :
    ∀ᶠ D : ℝ in atTop, ∀ (I : Type) [Fintype I] (s : I → Site), Function.Injective s →
      ∀ᶠ n in atTop, ∀ x, ∀ z : Vec I, ‖z‖ = 1 → ∀ i : Fin 4,
        let W := mix (products (array s D (moved X)) n) z
        |Phase.energy (A.comp x) W (k+i.val) - sqLag (A.comp x) X (k+i.val)| < δ := by
  filter_upwards [replica_error hs ha X (half_pos hd)] with D hD
  intro I inst s hi
  let Y := array s D (moved X)
  have ht := eventually_all.mpr (fun i : Fin 4 =>
    product_error hs ha Y (k+i.val) (half_pos hd))
  filter_upwards [ht] with n hn
  intro x z hz i
  exact (abs_sub_le _ _ _).trans_lt ((add_lt_add (hn i x z hz)
    (hD I s hi x _ z hz)).trans_eq (add_halves δ))

theorem perturb {d e : ℕ → ℝ} {k : ℕ}
    (hb : b ≤ diff d (k+1) - r * diff d k) (hr : 0 ≤ r) (hu : r ≤ 1)
    (he : ∀ i : Fin 4, |e (k+i.val) - d (k+i.val)| < b/16) :
    b/2 < diff e (k+1) - r * diff e k := by
  have h₀ := abs_lt.mp (show |e k - d k| < b/16 from he 0)
  have h₁ := abs_lt.mp (show |e (k+1) - d (k+1)| < b/16 from he 1)
  have h₂ := abs_lt.mp (show |e (k+2) - d (k+2)| < b/16 from he 2)
  have h₃ := abs_lt.mp (show |e (k+3) - d (k+3)| < b/16 from he 3)
  have h' : 0 < b := by linarith only [h₀.1,h₀.2]
  have hh : r * (diff e k - diff d k) ≤ b/4 := by
    apply le_trans _ (mul_le_of_le_one_left (by positivity : 0 ≤ b/4) hu)
    apply mul_le_mul_of_nonneg_left _ hr
    unfold diff
    linarith only [h₀.2,h₁.1,h₂.2]
  have hi : diff d (k+1) - diff e (k+1) < b/4 := by
    unfold diff
    linarith! only [h₁.1,h₂.2,h₃.1]
  linarith only [hh,hi,hb]

theorem at_age (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hr : 0 ≤ r) (hu : r ≤ 1) {k : ℕ} (hb : 0 < b)
    (h : ∀ x, b ≤ signal (A.comp x) r X k) :
    ∀ᶠ D : ℝ in atTop, ∀ (I : Type) [Fintype I] (s : I → Site), Function.Injective s →
      ∀ᶠ n in atTop, ∀ x, ∀ z : Vec I, ‖z‖ = 1 →
        b/2 < Phase.defect (A.comp x) r (mix (products (array s D (moved X)) n) z) k := by
  filter_upwards [four_ages hs ha X k (show 0 < b/16 by positivity)] with D hD
  intro I inst s hi
  filter_upwards [hD I s hi] with n hn
  intro x z hz
  let W := mix (products (array s D (moved X)) n) z
  have he : obs (A.comp x) W = diff (Phase.energy (A.comp x) W) := by
    ext i
    simp only [obs,stencil,map_add,map_sub,Complex.add_re,Complex.sub_re,Phase.energy,diff,two_mul]
  rw [Phase.defect,he]
  exact perturb (h x) hr hu (hn x z hz)

theorem persist (hs : HasUniqueVacuum σ) (hr : 0 < r) {k : ℕ}
    (h : b ≤ Phase.defect σ r X k) (t : ℕ) :
    b * r^t ≤ Phase.defect σ r X (k+t) := by
  have hm := Phase.increasing hr (Phase.obs_curved hs X r) (Nat.le_add_right k t)
  change Phase.defect σ r X k / r^k ≤ Phase.defect σ r X (k+t) / r^(k+t) at hm
  rw [pow_add,← div_div,div_right_comm (Phase.defect _ _ _ (k+t)),
    div_le_div_iff_of_pos_right (pow_pos hr k)] at hm
  exact (le_div_iff₀ (pow_pos hr t)).mp (h.trans hm)

#print axioms four_ages
#print axioms perturb
#print axioms at_age
#print axioms persist
end
end Paired

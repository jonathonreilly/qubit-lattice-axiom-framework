import Thermal.LiftBlockSwap

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {β : ℝ} {k : ℕ} {A : Plaquettes N} {U V : Config N}
variable {f g : Config N → ℝ}

def blockPenalty (β : ℝ) (k : ℕ) (A : Plaquettes N) (U : Config N) :=
  ∑ p ∈ A, defectPenalty β k p U

theorem block_penalty_nonneg (β : ℝ) (k : ℕ) (A : Plaquettes N) (U : Config N) :
    0 ≤ blockPenalty β k A U :=
  Finset.sum_nonneg fun _ _ => penalty_nonneg ..

theorem block_outside {p : Site N × Plane} (hp : p ∈ A) (hu : U ∉ liftRegion β k p) :
    1 ≤ blockPenalty β k A U :=
  (penalty_outside hu).trans (Finset.single_le_sum (f := fun q => defectPenalty β k q U)
    (fun _ _ => penalty_nonneg ..) hp)

theorem block_cost (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1)
    (hg : seesOutside k A g) (hg' : ∀ X, |g X| ≤ 1)
    (h : ∀ p ∈ A, traceMatch k p U V) (c : BitLink N) :
    |∑ a, blockTerm β f g c (liftBy a U) (liftBy a V)| ≤ ∑ a,
      density β (liftBy a U) * density β (liftBy c (liftBy a V)) *
        (2*blockPenalty β k A (liftBy a U) + 2*blockPenalty β k A (liftBy c (liftBy a V))) := by
  by_cases hc : ∀ p ∈ A, ¬longFlux k p c
  · rw [block_cancel β hk hn hf hg h hc,abs_zero]
    exact Finset.sum_nonneg fun _ _ =>
      mul_nonneg (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)
        (add_nonneg (mul_nonneg (by norm_num) (block_penalty_nonneg ..))
          (mul_nonneg (by norm_num) (block_penalty_nonneg ..)))
  push Not at hc
  obtain ⟨p,hp,hc⟩ := hc
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun a _ => ?_)
  let X := liftBy a U
  let Y := liftBy c (liftBy a V)
  have hd : 0 < density β X * density β Y := mul_pos (Real.exp_pos _) (Real.exp_pos _)
  rw [blockTerm,abs_mul,abs_of_pos hd,abs_mul]
  refine mul_le_mul_of_nonneg_left ((mul_le_of_le_one_right (abs_nonneg _) (hg' X)).trans
    ((abs_sub _ _).trans ((add_le_add (hf' X) (hf' Y)).trans ?_))) hd.le
  by_cases hu : X ∈ liftRegion β k p
  · have hv : Y ∉ liftRegion β k p := long_mismatch hb hk (trace_lift (h p hp) a) hc hu
    linarith only [block_outside hp hv,block_penalty_nonneg β k A X]
  linarith only [block_outside hp hu,block_penalty_nonneg β k A Y]

theorem block_sum (β : ℝ) (f g : Config N → ℝ) (U V : Config N) :
    (∑ c, ∑ a, blockTerm β f g c (liftBy a U) (liftBy a V)) =
      liftMass β U * liftMass β V *
        (liftMean β (fun X => f X*g X) U - liftMean β f V * liftMean β g U) := by
  rw [Finset.sum_comm]
  simp only [blockTerm,lift_twice]
  calc
    _ = ∑ a, ∑ b, density β (liftBy a U) * density β (liftBy b V) *
        ((f (liftBy a U) - f (liftBy b V)) * g (liftBy a U)) := by
      refine Finset.sum_congr rfl fun a _ => ?_
      exact Equiv.sum_comp (Equiv.addRight a) (fun b => density β (liftBy a U) *
        density β (liftBy b V) * ((f (liftBy a U) - f (liftBy b V)) * g (liftBy a U)))
    _ = (∑ a, density β (liftBy a U) * (f (liftBy a U) * g (liftBy a U))) * liftMass β V -
        (∑ a, density β (liftBy a U) * g (liftBy a U)) *
          (∑ b, density β (liftBy b V) * f (liftBy b V)) := by
      simp only [liftMass,Finset.sum_mul_sum,← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      ring
    _ = _ := by
      have hu := lift_mass_pos β U
      have hv := lift_mass_pos β V
      unfold liftMean
      field_simp

theorem block_compare (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1)
    (hg : seesOutside k A g) (hg' : ∀ X, |g X| ≤ 1)
    (h : ∀ p ∈ A, traceMatch k p U V) :
    |liftMean β (fun X => f X*g X) U - liftMean β f V * liftMean β g U| ≤
      2*liftMean β (blockPenalty β k A) U + 2*liftMean β (blockPenalty β k A) V := by
  have he := (Finset.abs_sum_le_sum_abs _ _).trans
    (Finset.sum_le_sum (s := Finset.univ) (fun c _ => block_cost hb hk hn hf hf' hg hg' h c))
  let r := blockPenalty β k A
  have h₁ (X : Config N) : liftMean β (fun W => 2*r W) X = 2*liftMean β r X := by
    simp only [liftMean,mul_left_comm (density β _) (2:ℝ),← Finset.mul_sum,mul_div_assoc]
  have h₂ (X : Config N) : liftMean β (fun W => -(2*r W)) X = -(2*liftMean β r X) := by
    rw [← h₁]
    simp only [liftMean,mul_neg,Finset.sum_neg_distrib,neg_div]
  have eq := lift_cross_sum β (fun W => 2*r W) (fun W => -(2*r W)) U V
  simp only [sub_neg_eq_add,h₁,h₂] at eq
  dsimp only [r] at eq
  have hp := mul_pos (lift_mass_pos β U) (lift_mass_pos β V)
  rw [block_sum,abs_mul,abs_of_pos hp,eq] at he
  exact le_of_mul_le_mul_left he hp

#print axioms block_penalty_nonneg
#print axioms block_outside
#print axioms block_cost
#print axioms block_sum
#print axioms block_compare
end
end GapChain.Thermal

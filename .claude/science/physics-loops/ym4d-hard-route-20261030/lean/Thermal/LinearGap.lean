import Thermal.WindingVariance
import Thermal.ConcreteGap

/-! A winding variational upper bound linear in side length. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section
variable {L : ℕ} {β q : ℝ}

theorem path_short (hb : 0 < β) (hL : 32*(L:ℝ) ≤ β) :
    0 ≤ pathError β L ∧ β * pathError β L ≤ 32*(L:ℝ) := by
  let x := (16:ℝ)/β
  have hx : 0 ≤ x := by unfold x; positivity
  have ht : (L:ℝ)*x ≤ 1/2 := by
    unfold x
    rw [← mul_div_assoc,div_le_iff₀ hb]
    linarith
  have hp := pow_le_pow_left₀ (by positivity : 0 ≤ x+1) (Real.add_one_le_exp x) L
  rw [add_comm,← Real.exp_nat_mul] at hp
  have he := hp.trans (Real.exp_bound_div_one_sub_of_interval (by positivity) (by linarith))
  have ha : (1+x)^L ≤ 1+2*(L:ℝ)*x := by
    apply he.trans
    rw [div_le_iff₀ (by linarith : 0 < 1 - (L:ℝ)*x)]
    linarith only [mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ (L:ℝ)*x)]
  refine ⟨sub_nonneg.mpr (one_le_pow₀ (by linarith : 1 ≤ 1+x)),?_⟩
  have hu : pathError β L ≤ 2*(L:ℝ)*x := by change (1+x)^L-1 ≤ _; linarith
  refine (mul_le_mul_of_nonneg_left hu hb.le).trans_eq ?_
  unfold x
  field_simp
  ring

theorem linear_price (hL : 3 ≤ L) (hb : 0 < β) (hl : 32*(L:ℝ) ≤ β) (hu : q < 1)
    {u : C(Slice (cube L),ℝ)} (h : OddBound β q u) :
    β*(1-q) ≤ 9216*(L:ℝ) := by
  let x : Vertex (cube L) := fun i => ⟨0,by fin_cases i <;> exact (by omega : 0 < L)⟩
  have hs (p) : ∃ b, ∀ v, wordTest p x (seam (cube L) b * v) = -wordTest p x v := by
    obtain ⟨i,hi⟩ := word_shift p x
    exact ⟨axisFlip i,hi⟩
  have hh := (family_lower hb.le hu h Finset.univ (fun p => wordTest p x) hs
    (d := 5) (fun v => word_mass (windingData x v))).trans (winding_change hb x h.nonneg)
  obtain ⟨hp,hm⟩ := path_short hb hl
  have hd : 1-q ≤ 288 * pathError β L := by
    apply le_of_mul_le_mul_right _ h.mass
    apply le_of_mul_le_mul_right _ (norm_pos_iff.mpr (transfer_ne_zero β (cube L)))
    linarith only [hh,mul_le_mul_of_nonneg_left (form_le β u) hp]
  linarith only [mul_le_mul_of_nonneg_left hd hb.le,hm]

theorem linear_ratio (hL : 3 ≤ L) (hb : 0 < β) {r : ℝ} (hr : 0 < r)
    (hk : 9216 * (L:ℝ) * (1+r) ≤ β*r) :
    ∃ i, Real.exp (-r) < ((torusData β hb).spectrum (cube L)).ratio i := by
  have hl : 32*(L:ℝ) ≤ β := by
    apply le_of_mul_le_mul_right _ hr
    linarith only [hk,show 0 ≤ (L:ℝ)*r by positivity,Nat.cast_nonneg (α := ℝ) L]
  exact ratio_of_price hL hb hr hk (fun _ hq _ => linear_price hL hb hl hq)

theorem linear_gap (hL : 3 ≤ L) (hb : 0 < β) {r : ℝ} (hr : 0 < r)
    (hk : 9216 * (L:ℝ) * (1+r) ≤ β*r) :
    0 < ((torusData β hb).spectrum (cube L)).gap ∧
      ((torusData β hb).spectrum (cube L)).gap < (r:EReal) :=
  gap_of_ratio ⟨hL,hL,hL⟩ hb (linear_ratio hL hb hr hk)

#print axioms path_short
#print axioms linear_price
#print axioms linear_ratio
#print axioms linear_gap
end
end GapChain.Thermal

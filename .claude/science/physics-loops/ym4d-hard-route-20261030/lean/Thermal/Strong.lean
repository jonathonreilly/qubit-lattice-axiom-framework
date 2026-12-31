import Thermal.CubeMoment
import Thermal.GaugeUpper

/-! A uniform lattice gap from the unmodified SU(2) Wilson kernel
on one spatial cube of side six. The rate is in lattice units. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem edge_six : Fintype.card (Edge (cube 6)) = 648 := by
  unfold Edge Vertex
  rw [Fintype.card_prod,Fintype.card_pi]
  simp only [Fintype.card_fin,Fin.prod_univ_three]
  rfl

theorem small_exp {β : ℝ} (hβ : 0 < β) (hu : β ≤ 1/80) :
    Real.exp (3*β^2*Fintype.card (Edge (cube 6))) ≤ 7/5 := by
  rw [edge_six]
  let x := 3*β^2*(648:ℝ)/2
  have hl : 0 ≤ x := by unfold x; positivity
  have hh : x ≤ 243/1600 := by
    unfold x
    linarith only [pow_le_pow_left₀ hβ.le hu 2]
  have he : Real.exp x ≤ 1600/1357 := by
    apply (Real.exp_bound_div_one_sub_of_interval hl (by linarith)).trans
    rw [div_le_iff₀ (by linarith)]
    linarith
  push_cast
  rw [show 3*β^2*648 = x + x by unfold x; ring,Real.exp_add,← sq]
  exact (pow_le_pow_left₀ (Real.exp_pos _).le he 2).trans (by norm_num)

theorem strong_seed {β : ℝ} (hβ : 0 < β) (hu : β ≤ 1/80) :
    (torusData β hβ).seed 3 ≤ 1/210 := by
  have hv : (cube 6).Valid := ⟨by decide,by decide,by decide⟩
  have he : ∀ i, 2 ∣ spatialSides (cube 6) i ∧ 2 ≤ spatialSides (cube 6) i := by
    decide +kernel
  have hm : 0 < minor β (cube 6) := Real.exp_pos _
  apply close_trace hβ hv (show 0 ≤ 7/6 * minor β (cube 6) by positivity)
  intro u v
  have hp : 0 ≤ halfWeight β (cube 6) u * halfWeight β (cube 6) v :=
    mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  have hl := (gauge_bounds hβ hv u v).1
  have hx := (thermal_upper β he u v).trans
    (mul_le_mul_of_nonneg_right (small_exp hβ hu) (mul_nonneg hm.le hp))
  rw [abs_le]
  constructor <;> linarith only [hl,hx]

theorem strong_gap {β : ℝ} (hβ : 0 < β) (hu : β ≤ 1/80) {L : ℕ} (hL : 6 ≤ L) :
    0 < Real.log (5/3) / 3 ∧
    ((Real.log (5/3) / 3 : ℝ) : EReal) ≤ ((torusData β hβ).spectrum (cube L)).gap := by
  have hh := (strong_seed hβ hu).trans (by norm_num : (1:ℝ)/210 ≤ 1/150)
  refine ⟨div_pos (Real.log_pos (by norm_num)) (by norm_num),?_⟩
  simpa only [Nat.cast_ofNat] using
    lattice (torusData β hβ) (n := 3) (L := L) (by decide) hh hL

theorem strong_decay {β : ℝ} (hβ : 0 < β) (hu : β ≤ 1/80) (k : ℕ) :
    90*(torusData β hβ).seed (2^k*3) ≤ (3/5:ℝ)^(2^k) :=
  powers _ (n := 3) (by decide) ((strong_seed hβ hu).trans (by norm_num)) k

#print axioms edge_six
#print axioms small_exp
#print axioms strong_seed
#print axioms strong_gap
#print axioms strong_decay
end
end GapChain.Thermal

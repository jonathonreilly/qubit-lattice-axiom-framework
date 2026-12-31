import Thermal.GaugeMean
import Thermal.WilsonCount
import Thermal.RankBound

/-! Quantitative separation on each valid periodic Wilson box.
The rate here depends exponentially on the spatial volume. -/

namespace GapChain.Thermal
open MeasureTheory Wilson Wilson.Assembly Kernel
noncomputable section

def fraction (m : ℝ) := 2*m/(1+m)

theorem balanced {k m u v : ℝ} (hm : 0 < m) (hl : m*(u*v) ≤ k) (hh : k ≤ u*v) :
    |k - fraction m * u * v| ≤ (1 - fraction m) * k := by
  have hp : 0 < 1+m := by positivity
  unfold fraction
  rw [abs_le]
  constructor
  · field_simp
    linarith only [hl]
  · field_simp
    linarith only [mul_le_mul_of_nonneg_left hh hm.le]

theorem fraction_bounds {β : ℝ} (hβ : 0 < β) (R : Box) :
    0 < fraction (minor β R) ∧ fraction (minor β R) ≤ 1 := by
  have hp : 0 < minor β R := Real.exp_pos _
  have hm : minor β R ≤ 1 := Real.exp_le_one_iff.mpr
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hβ.le) (Nat.cast_nonneg _))
  unfold fraction
  exact ⟨by positivity,(div_le_iff₀ (by positivity)).mpr (by linarith)⟩

theorem finite_ratio {β : ℝ} (hβ : 0 < β) {R : Box} (hR : R.Valid) (i : ℕ) :
    ((torusData β hβ).spectrum R).ratio i ≤ 1 - fraction (minor β R) := by
  obtain ⟨hc,hu⟩ := fraction_bounds hβ R
  have hp : MemLp (halfWeight β R) 2 (sliceHaar R) :=
    (halfWeight β R).continuous.memLp_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hl (u v : Slice R) := gauge_bounds hβ hR u v
  obtain ⟨Q,hQ⟩ := hyperplane hp (transferKernel_memLp β R)
    (fun z => (transferKernel_pos β R z).le) (sub_nonneg.mpr hu)
    (fun u v => balanced (Real.exp_pos _) (hl u v).1 (hl u v).2)
    (transfer β R) (transfer_apply β R)
  rw [torusData_spectrum β hβ R hR]
  obtain ⟨ht,⟨t,he,hen⟩,_⟩ := (transfer_boxSpectrum β hβ R hR).choose_spec
  exact ratio_bound (transfer_compact β R) (transfer_positive hβ.le R)
    (sub_nonneg.mpr hu) (sub_lt_self _ hc) hQ ht he hen i

theorem finite_below {β : ℝ} (hβ : 0 < β) {R : Box} (hR : R.Valid) :
    Below ((torusData β hβ).spectrum R) (fraction (minor β R)) := by
  intro i
  exact (finite_ratio hβ hR i).trans (by linarith [Real.add_one_le_exp (-fraction (minor β R))])

theorem finite_rank {β : ℝ} (hβ : 0 < β) {L s : ℕ} (hL : 3 ≤ L) (hs : 3 ≤ s)
    (hu : 18*β*(L:ℝ)^3 + Real.log 2 ≤ fraction (minor β (cube L)) * ((s:ℝ)-3)) :
    RankBound ((torusData β hβ).spectrum (cube L)) s := by
  have hv : (cube L).Valid := ⟨hL,hL,hL⟩
  apply rank_of_half hs
  refine (extend_trace le_rfl hs (finite_below hβ hv)).trans ?_
  have hh := third_trace hβ hL
  refine (mul_le_mul_of_nonneg_right ((le_add_of_nonneg_left zero_le_one).trans hh)
    (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,one_div,← Real.exp_log (by norm_num : (0:ℝ) < 2),← Real.exp_neg,
    Real.exp_le_exp]
  push_cast
  linarith

#print axioms balanced
#print axioms fraction_bounds
#print axioms finite_ratio
#print axioms finite_below
#print axioms finite_rank
end
end GapChain.Thermal

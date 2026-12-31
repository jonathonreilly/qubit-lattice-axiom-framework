import WilsonShearDrop
import WilsonShearEdge

/-! With a nonzero shear law, support in the physical energy set,
relative matching, and the physical charge hypotheses, the ratio
test is also necessary. No assertion here that Wilson passes it. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

theorem uniform_drop (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) (gap : Gap A) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, drops L n j := by
  obtain ⟨δ,hδ,g⟩ := gap.2
  have edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z :=
    support.mono fun z hz => g _ hz
  have lim : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [adj,lim.eventually_gt_atTop (512/δ)] with j hj big
  obtain ⟨w,hw,h₀,h₁⟩ := hj
  have a := (div_lt_iff₀ hδ).mp big
  have strict : 512 * M K (R (j+1)) < M K (R j) := by
    have h := rate K live edge (R_pos j)
    rw [neg_mul,Real.exp_neg,inv_mul_eq_div] at h
    have b : 512 < exp (R j * δ) := by linarith only [a,Real.add_one_le_exp (R j*δ)]
    rw [R_succ]
    exact (mul_lt_mul_of_pos_right b (M_pos K live (show 0 < 2*R j from
      mul_pos (by norm_num) (R_pos j)))).trans_le
        (by rw [mul_comm]; exact (le_div_iff₀ (exp_pos _)).mp h)
  have r : 256*((j:ℝ)+2) * M K (R (j+1)) < ((j:ℝ)+1) * M K (R j) := by
    linarith only [strict,mul_lt_mul_of_pos_left strict (show 0 < (j:ℝ)+1 by positivity),
      mul_nonneg (Nat.cast_nonneg j) (M_pos K live (R_pos (j+1))).le]
  filter_upwards [(h₁.const_mul _).eventually_lt (h₀.const_mul _) r] with n h
  by_contra! bad
  have a' := lt_of_not_ge bad
  linarith only [h,mul_le_mul_of_nonneg_left a'.le (hw n)]

include P in
theorem gap_iff_test (hd : 6 ≤ D)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) :
    Gap A ↔ Test L :=
  ⟨fun gap => (uniform_drop K L live adj support gap).mono fun _ h => h.frequently,
    gap_of_test P K L hd curl adj⟩

#print axioms uniform_drop
#print axioms gap_iff_test
end ObliqueWilson.Time.Shear.Smear

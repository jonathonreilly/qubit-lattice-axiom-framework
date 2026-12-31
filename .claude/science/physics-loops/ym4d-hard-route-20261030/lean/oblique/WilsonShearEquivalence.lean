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

theorem strict_drop (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) (gap : Gap A) (C : ℝ) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, C * raw L n (j+1) < raw L n j := by
  obtain ⟨δ,hδ,g⟩ := gap.2
  have edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z :=
    support.mono fun _ hz => g _ hz
  have lim : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [adj,lim.eventually_gt_atTop (C/δ)] with j hj big
  obtain ⟨w,hw,h₀,h₁⟩ := hj
  have b : C < exp (R j * δ) := by
    linarith only [(div_lt_iff₀ hδ).mp big,Real.add_one_le_exp (R j*δ)]
  have h := rate K live edge (R_pos j)
  rw [neg_mul,Real.exp_neg,inv_mul_eq_div,← R_succ] at h
  have a : C * M K (R (j+1)) < M K (R j) := by
    refine (mul_lt_mul_of_pos_right b (M_pos K live (R_pos _))).trans_le ?_
    rw [mul_comm]
    exact (le_div_iff₀ (exp_pos _)).mp h
  filter_upwards [(h₁.const_mul _).eventually_lt h₀ a] with n hn
  apply lt_of_mul_lt_mul_left _ (hw n)
  linarith only [hn]

theorem uniform_drop (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) (gap : Gap A) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, drops L n j := by
  filter_upwards [strict_drop K L live adj support gap 512] with j hj
  filter_upwards [hj] with n hn
  have a : 0 ≤ raw L n (j+1) := mul_nonneg (sq_nonneg _) (abs_nonneg _)
  unfold drops
  linarith only [mul_lt_mul_of_pos_left hn (show 0 < (j:ℝ)+1 by positivity),
    mul_nonneg (Nat.cast_nonneg j) a]

include P in
theorem gap_iff_test (hd : 6 ≤ D)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) :
    Gap A ↔ Test L :=
  ⟨fun gap => (uniform_drop K L live adj support gap).mono fun _ h => h.frequently,
    gap_of_test P K L hd curl adj⟩

#print axioms strict_drop
#print axioms uniform_drop
#print axioms gap_iff_test
end ObliqueWilson.Time.Shear.Smear

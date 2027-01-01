import RadiusLawEdge

/-! The energy threshold at every real rate for a nonzero extracted profile and its own scalar spectral law. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real
variable (μ : Weights) {u : ℝ → ℝ}

def produces (u : ℝ → ℝ) := ∀ t : ℝ, 0 < t → u (1+t) = CurlRay.heat (source μ) (log t)

variable (rep : produces μ u) {m : ℝ}
include rep

theorem from_decay (d : Decay u m) : ∀ᵐ x ∂mass μ, m ≤ energy x := by
  apply lower μ m (C:=exp m * u 2)
  apply Eventually.frequently
  filter_upwards [eventually_gt_atTop 1] with t a
  rw [← rep _ (one_pos.trans a)]
  have v := d.shift 1 (fun _ => 1) (fun _ => 1) (fun _ => by norm_num) 0 (t-1)
    le_rfl (sub_nonneg.mpr a.le)
  simp only [form,Fin.sum_univ_one,one_mul,zero_add,add_zero,one_add_one_eq_two,
    show 2+(t-1) = 1+t by ring] at v
  have d := mul_le_mul_of_nonneg_left v (exp_pos m).le
  rwa [← mul_assoc,← exp_add,show m+(t-1)*m=t*m by ring] at d

theorem to_scalar (e : ∀ᵐ x ∂mass μ, m ≤ energy x) :
    ∃ᶠ t : ℝ in atTop, exp (t*m) * u t ≤ exp m * (∫ _x, (1:ℝ) ∂mass μ) := by
  apply Eventually.frequently
  filter_upwards [eventually_gt_atTop 1] with t a
  have v := mul_le_mul_of_nonneg_left (upper μ m e (sub_pos.mpr a)) (exp_pos m).le
  rwa [← rep _ (sub_pos.mpr a),add_sub_cancel,← mul_assoc,← exp_add,
    show m+(t-1)*m=t*m by ring] at v

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {φ : ℕ → ℕ} (i : StrictMono φ) (l : realizes L φ u)
include i l

theorem edge_iff (z : 0 < u 2) : (∀ᵐ x ∂mass μ, m ≤ energy x) ↔ Decay u m := by
  refine ⟨fun e => ?_,from_decay μ rep⟩
  exact ⟨fun _ t => all_live L i l (by norm_num) z t,fun _ a => regular L i l a,
    fun _ c _ a _ t => (quadratic L c a i l t t).1,
    fun _ c _ a _ _ t h => sparse_shift L i l c a (to_scalar μ rep e) t h⟩

#print axioms from_decay
#print axioms to_scalar
#print axioms edge_iff
end ObliqueWilson.Time.Staple.Radius.Channel.Law

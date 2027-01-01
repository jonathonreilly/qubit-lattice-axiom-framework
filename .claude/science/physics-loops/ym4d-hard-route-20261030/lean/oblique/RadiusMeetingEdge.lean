import RadiusMeetingHeat

/-! Identify the exact measured edge by comparisons at arbitrarily late physical times. The lower and upper comparisons can use different times. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def compares (u : ℝ → ℝ) :=
  (∃ A : ℝ, 0 < A ∧ ∃ᶠ t : ℝ in atTop, (p.u t).V ≤ A * u t) ∧
  (∃ B : ℝ, 0 < B ∧ ∃ᶠ t : ℝ in atTop, u t ≤ B * (p.u t).V)

variable {u : ℝ → ℝ} {m : ℝ}

theorem measured (link : ∃ A : ℝ, 0 < A ∧ ∃ᶠ t : ℝ in atTop, (p.u t).V ≤ A * u t)
    (d : Decay u m) : FaceEdge.Edge p m := by
  obtain ⟨A,h,e⟩ := link
  apply measured_of_sparse p (C:=A * (exp (2*m) * u 2))
  refine (e.and_eventually (eventually_ge_atTop 2)).mono fun t w => ?_
  have k := d.shift 1 (fun _ => 1) (fun _ => 1) (fun _ => by norm_num)
    0 (t-2) le_rfl (sub_nonneg.mpr w.2)
  simp only [form,Fin.sum_univ_one,one_mul,zero_add,add_zero,one_add_one_eq_two,add_sub_cancel] at k
  have z := mul_le_mul_of_nonneg_left k (exp_pos (2*m)).le
  rw [← mul_assoc,← exp_add,show 2*m+(t-2)*m=t*m by ring] at z
  apply (mul_le_mul_of_nonneg_left w.1 (exp_pos (t*m)).le).trans
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left z h.le

theorem exact_rate {φ : ℕ → ℕ} (inc : StrictMono φ) (lim : realizes L φ u)
    (pos : ∀ t, 0 < t → 0 < (p.u t).V) (link : compares p u) :
    FaceEdge.Edge p m ↔ Decay u m := by
  refine ⟨?_,measured p link.1⟩
  intro edge
  obtain ⟨A,h,e⟩ := link.1
  obtain ⟨t,v,a⟩ := (e.and_eventually (eventually_gt_atTop 1)).exists
  have z := pos_of_mul_pos_right ((pos t (one_pos.trans a)).trans_le v) h.le
  obtain ⟨B,b,g⟩ := link.2
  have r : ∃ᶠ x : ℝ in atTop, exp (x*m) * u x ≤ B * (exp m * (p.u 1).V) := by
    refine (g.and_eventually (eventually_gt_atTop 1)).mono fun x w => ?_
    apply (mul_le_mul_of_nonneg_left w.1 (exp_pos _).le).trans
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (measured_budget p edge w.2) b.le
  exact ⟨fun _ j => all_live L inc lim a z j,fun _ j => regular L inc lim j,
    fun _ c _ hs _ j => (quadratic L c hs inc lim j j).1,
    fun _ c _ hs _ _ j k => sparse_shift L inc lim c hs r j k⟩

#print axioms measured
#print axioms exact_rate
end Channel
end ObliqueWilson.Time.Staple.Radius

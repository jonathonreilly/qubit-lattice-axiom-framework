import RadiusMeetingTest

/-! Only the late drop remains to check once a positive matched heat law is available. Retain the entire tested rate on the selected subsequence. -/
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


theorem select_drop {m : ℝ} (h : late L m id) :
    ∃ φ, StrictMono φ ∧ (∃ u : ℝ → ℝ, realizes L φ u) ∧ late L m φ := by
  have k (j : ℕ) : ∃ n, j ≤ n ∧ ∃ k, j ≤ k ∧ passes L m n k :=
    frequently_atTop.mp (h j) j
  choose a b e using k
  have t : Tendsto a atTop atTop := tendsto_atTop_mono b tendsto_id
  obtain ⟨σ,s,d⟩ := strictMono_subseq_of_tendsto_atTop t
  obtain ⟨ψ,i,u,l⟩ := along L _ d
  refine ⟨_,d.comp i,⟨u,l⟩,fun j => Eventually.frequently ?_⟩
  filter_upwards [(s.comp i).tendsto_atTop.eventually_ge_atTop j] with n r
  obtain ⟨k,o,c⟩ := e (σ (ψ n))
  exact ⟨k,r.trans o,c⟩

variable (g : Averages.Local p L) (v : ∀ t, 0 < t → 0 < (p.u t).V)
include g v

theorem edge_of_drop {m : ℝ} (mp : 0 ≤ m) (test : late L m id) : FaceEdge.Edge p m := by
  obtain ⟨φ,i,⟨u,l⟩,r⟩ := select_drop L test
  have link := from_local L p g (v _ one_pos) i l
  apply (exact_rate L p i l v link).mpr
  have e := dyadic_eq L p g (v _ one_pos) i l 1 (by norm_num [R])
  have z := v _ (R_pos 1)
  rw [e] at z
  exact ⟨fun _ t => all_live L i l (by norm_num [R] : 1 < R 1)
    (pos_of_mul_pos_right z (v _ one_pos).le) t,fun _ a => regular L i l a,
    fun _ c _ a _ t => (quadratic L c a i l t t).1,
    fun _ c _ a _ _ t y => shift_bound L i l mp (Or.inr r) c a t y⟩

theorem drop_of_edge {m s : ℝ} (edge : FaceEdge.Edge p m) (slack : s < m) (k : ℕ)
    (kp : 1 ≤ k) : ∀ᶠ n in atTop, passes L s n k := by
  by_contra h
  have f : ∃ᶠ n in atTop, ¬ passes L s n k := by simpa [Filter.Frequently] using h
  obtain ⟨ρ,r,w⟩ := Nat.exists_strictMono_subsequence (frequently_atTop'.mp f)
  obtain ⟨ψ,i,u,l⟩ := along L ρ r
  have link := from_local L p g (v _ one_pos) (r.comp i) l
  have d := (exact_rate L p (r.comp i) l v link).mp edge
  obtain ⟨n,e⟩ := (eventual_pass L (r.comp i) l (d.pos _ (by norm_num))
    (decay_scalar d) slack k kp).exists
  exact w (ψ n) e

#print axioms select_drop
#print axioms edge_of_drop
#print axioms drop_of_edge
end Channel
end ObliqueWilson.Time.Staple.Radius

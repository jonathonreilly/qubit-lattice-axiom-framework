import RadiusChannelDense

/-! Every Wilson mesh has a subsequence with a common limit at every physical time above one. The subsequence works with any converging choice of integer positions. -/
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

open Averages

def realizes (φ : ℕ → ℕ) (u : ℝ → ℝ) :=
  ∀ t : ℝ, 1 < t → ∀ a : ℕ → ℕ, AtTime L a t →
    Tendsto (fun n => value L (φ n) (a (φ n))) atTop (𝓝 (u t))

variable {φ : ℕ → ℕ} (inc : StrictMono φ) {t : ℝ} (ht : 1 < t)
include inc ht

theorem every_time (dense : rationals L φ) :
    ∃ d, Tendsto (fun n => reading L (φ n) t) atTop (𝓝 d) := by
  apply cauchySeq_tendsto_of_complete
  refine Metric.cauchySeq_iff.mpr fun ε ep => ?_
  obtain ⟨q,hq,b⟩ := approximate L ht (show 0 < ε/4 by positivity)
  obtain ⟨d,r⟩ := dense q hq
  have z : ∀ᶠ n in atTop, dist (reading L (φ n) t) d < ε/2 := by
    filter_upwards [inc.tendsto_atTop.eventually b,
      Metric.tendsto_nhds.mp r (ε/4) (by positivity)] with n a c
    exact (dist_triangle _ (reading L (φ n) q) _).trans_lt (by linarith only [a,c])
  obtain ⟨N,h⟩ := eventually_atTop.mp z
  refine ⟨N,fun m l n k => ?_⟩
  apply (dist_triangle _ d _).trans_lt
  rw [dist_comm d]
  linarith only [h m l,h n k]

theorem any_clock {d : ℝ} (k : Tendsto (fun n => reading L (φ n) t) atTop (𝓝 d))
    {a : ℕ → ℕ} (p : AtTime L a t) :
    Tendsto (fun n => value L (φ n) (a (φ n))) atTop (𝓝 d) := by
  refine Metric.tendsto_nhds.mpr fun ε ep => ?_
  obtain ⟨x,y,h,u,v,w⟩ := window L t ht (half_pos ep)
  have z : ∀ᶠ n in atTop, dist (value L n (a n)) (reading L n t) < ε/2 := by
    filter_upwards [w,at_window L h u v p,at_window L h u v (clock L (one_pos.trans ht))]
      with n e l r
    exact e _ _ l.1 l.2 r.1 r.2
  filter_upwards [inc.tendsto_atTop.eventually z,Metric.tendsto_nhds.mp k _ (half_pos ep)]
    with n e g
  exact (dist_triangle _ (reading L (φ n) t) _).trans_lt (by linarith only [e,g])

omit inc ht in
theorem extract : ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ u : ℝ → ℝ, realizes L φ u := by
  obtain ⟨ψ,s,h⟩ := diagonal L
  have a (x : ℝ) : ∃ d, 1 < x → Tendsto (fun n => reading L (ψ n) x) atTop (𝓝 d) := by
    by_cases k : 1 < x
    · obtain ⟨d,l⟩ := every_time L s k h
      exact ⟨d,fun _ => l⟩
    exact ⟨0,fun l => (k l).elim⟩
  choose u e using a
  exact ⟨ψ,s,u,fun t p _ w => any_clock L s p (e _ p) w⟩

#print axioms every_time
#print axioms any_clock
#print axioms extract
end Channel
end ObliqueWilson.Time.Staple.Radius

import RadiusChannelLimit

/-! Every extracted profile is continuous and decreasing in the weak sense above time one, with values in the unit interval. -/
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
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

omit inc in
theorem converges {t : ℝ} (h : 1 < t) :
    Tendsto (fun n => reading L (φ n) t) atTop (𝓝 (u t)) :=
  lim t h _ (clock L (one_pos.trans h))

theorem range_limit {t : ℝ} (h : 1 < t) : 0 ≤ u t ∧ u t ≤ 1 := by
  have e := inc.tendsto_atTop.eventually (unit_bound L h)
  have l := converges L lim h
  exact ⟨ge_of_tendsto l (e.mono fun _ w => w.1),le_of_tendsto l (e.mono fun _ w => w.2)⟩

theorem decreases {x y : ℝ} (hx : 1 < x) (xy : x ≤ y) : u y ≤ u x := by
  rcases xy.eq_or_lt with a|a
  · rw [a]
  apply le_of_tendsto_of_tendsto (converges L lim (hx.trans a)) (converges L lim hx)
  refine inc.tendsto_atTop.eventually (p:=fun n => reading L n y ≤ reading L n x) ?_
  have xp := one_pos.trans hx
  have yp := xp.trans a
  filter_upwards [L.fits 1 one_pos,earlier L (clock L one_pos) (clock L xp) hx,
    earlier L (clock L xp) (clock L yp) a,L.fits y yp] with n p r t b
  exact down L (le_trans (by decide) p.1) r.le t.le b.2

theorem regular {t : ℝ} (ht : 1 < t) : ContinuousAt u t := by
  refine Metric.continuousAt_iff.mpr fun ε ep => ?_
  obtain ⟨x,y,h,a,b,w⟩ := window L t ht (half_pos ep)
  refine ⟨min (t-x) (y-t),lt_min (by linarith) (by linarith),fun s hs => ?_⟩
  rw [Real.dist_eq,abs_lt] at hs
  have xs : x < s := by linarith [min_le_left (t-x) (y-t)]
  have sy : s < y := by linarith [min_le_right (t-x) (y-t)]
  apply lt_of_le_of_lt _ (half_lt_self ep)
  apply le_of_tendsto ((converges L lim (h.trans xs)).dist (converges L lim ht))
  have z : ∀ᶠ n in atTop, dist (reading L n s) (reading L n t) ≤ ε/2 := by
    filter_upwards [w,at_window L h xs sy (clock L (by linarith : 0 < s)),
      at_window L h a b (clock L (one_pos.trans ht))] with n e l r
    exact (e _ _ l.1 l.2 r.1 r.2).le
  exact inc.tendsto_atTop.eventually z

#print axioms converges
#print axioms range_limit
#print axioms decreases
#print axioms regular
end Channel
end ObliqueWilson.Time.Staple.Radius

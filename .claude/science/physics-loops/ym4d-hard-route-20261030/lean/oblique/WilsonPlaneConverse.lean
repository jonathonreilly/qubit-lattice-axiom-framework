import WilsonPlaneHistory

/-! A gap implies asymptotically full saturation of the upper
bound if the far-wall loss tends to zero on each fixed grid. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (matchAxis : matched p G u l w)
variable (sup : supported p A) (space : ∀ m, ∀ᶠ i in l, room (u i) (m+1))
  (exactPlane : ∀ m, Tendsto (fun i => w i^2 * missed (u i) ct m) l (nhds 0))
include sup matchAxis space exactPlane s cy

theorem saturates (g : Gap A) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, w i^2 * shortfall (u i) ct m < ε := by
  have b := (Regular.weighted p g sup).const_mul 2359296
  rw [mul_zero] at b
  obtain ⟨j,t⟩ := eventually_atTop.mp (b.eventually (gt_mem_nhds ep))
  filter_upwards [eventually_ge_atTop (j+3)] with m h
  obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  have a := (((matchAxis k).const_mul ((256:ℝ)^k)).const_mul 2359296).add (exactPlane (k+1))
  rw [add_zero] at a
  filter_upwards [space (k+1),a.eventually (gt_mem_nhds (t k (by omega)))] with i fit u'
  exact (shortfall_upper _ ct s cy (w i) (by omega) fit).trans_lt u'

theorem all_late (g : Gap A) (r : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, listTest P ct (u i) (w i) m r := by
  have hp := factor_pos 8
  have v : 0 < (1024:ℝ)^r * factor 8 := by positivity
  filter_upwards [past_passes P p u l w matchAxis sup g r,
    saturates p ct s cy u l w matchAxis sup space exactPlane g (div_pos (floor_pos P) v)]
    with m a b
  filter_upwards [space m,a,b] with i e x y
  refine ⟨e,x,?_⟩
  rw [← mul_assoc]
  exact ((lt_div_iff₀' v).mp y).le

#print axioms saturates
#print axioms all_late
end ObliqueWilson.Time.Curvature

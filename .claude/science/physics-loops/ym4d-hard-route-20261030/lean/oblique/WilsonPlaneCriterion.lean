import WilsonPlaneIterated

/-! Conditional criterion on the enlarged Wilson boxes. All
continuum data, spectral support and matching remain assumptions.
No continuum existence assertion occurs in this result. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
open Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (grow : ∀ᶠ i in l, 1 < (u i).L) (bp : ∀ᶠ i in l, 0 < (u i).beta)
variable (sup : supported p A)
  (matchAxis : matched p G (boxes u) (l.curry atTop) (fun a => w a.1))

include hd curl matchAxis

theorem box_floor {m r : ℕ} (hm : 3 ≤ m)
    (test : ∃ᶠ i in l, ∃ᶠ j : ℕ in atTop,
      listTest P ct (enlarge (u i) j) (w i) m r) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (8+m+r)) ≤ e := by
  apply energy_floor P hd p curl ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    (boxes u) (l.curry atTop) (fun a => w a.1) (r:=r) hm (fun k _ => matchAxis k)
  exact (frequently_curry_iff _).mpr test

include sup grow bp in
theorem box_iff [l.NeBot] (r : ℕ) :
    Gap A ↔ ∃ m ≥ 3, ∃ᶠ i in l, ∃ᶠ j : ℕ in atTop,
      listTest P ct (enlarge (u i) j) (w i) m r := by
  constructor
  · intro g
    obtain ⟨m,h,a⟩ := ((eventually_ge_atTop 3).and
      (box_passes P p u l w grow bp sup matchAxis g r)).exists
    exact ⟨m,h,(a.mono fun _ v => v.frequently).frequently⟩
  rintro ⟨m,h,a⟩
  have t := R_pos (8+m+r)
  exact ⟨A.excited,1/(4*R (8+m+r)),by positivity,
    box_floor P hd p curl u l w matchAxis h a⟩

#print axioms box_floor
#print axioms box_iff
end ObliqueWilson.Time.Curvature

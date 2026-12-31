import WilsonPlaneGridPrice

/-! The conditional list criterion needs only trials of finite
spatial extent at each cutoff. The radius can depend on the
cutoff. All continuum hypotheses and the test remain open. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave ObliqueWilson.Time.Dyadic Curvature Response
open StressCharge Wave.Band.Transverse
attribute [local instance] Response.countable Response.prob

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (grow : ∀ᶠ i in l, 1 < (u i).L) (bp : ∀ᶠ i in l, 0 < (u i).beta)
  (sup : supported p A)
  (matchAxis : matched p G (boxes u) (l.curry atTop) (fun a => w a.1))

include sup grow bp matchAxis in
theorem late (g : Gap A) (r : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ᶠ q : ℕ in atTop, ∀ᶠ j : ℕ in atTop,
      passes P (enlarge (u i) j) (w i) q m r := by
  let C := 1024^r * Band.Transverse.factor 8
  have hp := factor_pos 8
  have v : 0 < C := by unfold C; positivity
  have e : 0 < floorW P / (2*C) := div_pos (floor_pos P) (by positivity)
  filter_upwards [box_passes P p u l w grow bp sup matchAxis g r,
    box_saturation p u l w grow bp sup matchAxis g e] with m a b
  filter_upwards [a,b,grow,bp] with i x y z t
  filter_upwards [uniform_price (u i) (w i) m z t e] with q price
  filter_upwards [x,y,price] with j s jh h
  refine ⟨s.1,s.2.1,?_⟩
  have u' := (lt_div_iff₀' (by positivity : 0 < 2*C)).mp jh
  have v' := (lt_div_iff₀' (by positivity : 0 < 2*C)).mp h.2
  rw [← mul_assoc]
  change C * _ ≤ _
  linarith only [u',v']

include hd curl matchAxis in
theorem threshold {m r : ℕ} (hm : 3 ≤ m)
    (test : ∃ᶠ i in l, ∃ q, ∃ᶠ j : ℕ in atTop,
      passes P (enlarge (u i) j) (w i) q m r) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (8+m+r)) ≤ e := by
  apply box_floor P hd p curl u l w matchAxis (r:=r) hm
  refine test.mono fun i h => ?_
  obtain ⟨q,z⟩ := h
  exact z.mono fun j a => suffices_for_list _ _ _ P a

include hd curl matchAxis sup grow bp in
theorem finite_patch_iff [l.NeBot] (r : ℕ) :
    Gap A ↔ ∃ m ≥ 3, ∃ᶠ i in l, ∃ q, ∃ᶠ j : ℕ in atTop,
      passes P (enlarge (u i) j) (w i) q m r := by
  constructor
  · intro g
    obtain ⟨m,h,a⟩ := ((eventually_ge_atTop 3).and (late P p u l w grow bp sup matchAxis g r)).exists
    exact ⟨m,h,(a.mono fun i v => v.exists.imp fun _ t => t.frequently).frequently⟩
  rintro ⟨m,h,a⟩
  have t := R_pos (8+m+r)
  exact ⟨A.excited,1/(4*R (8+m+r)),by positivity,
    threshold P hd p curl u l w matchAxis h a⟩

#print axioms late
#print axioms threshold
#print axioms finite_patch_iff
end ObliqueWilson.Time.LocalTrial

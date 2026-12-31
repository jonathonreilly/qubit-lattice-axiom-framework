import WilsonSliceCurvatureRate

/-!
Conditional gap test on a single time plane. Test a finite list
before taking the cutoff limit. Its length need not work uniformly
in the size of the surplus. Matching and continuum data are assumed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter StressCharge
namespace ObliqueWilson.Time.Curvature
open Fold Wave Wave.Band.Transverse ObliqueWilson.Time.Dyadic

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι)

def passes (G : GaugeModel) :=
  ∃ᶠ L : ℝ in atTop, ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    room (u i) (m+1) ∧ surplus (u i) G L m

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (w : ι → ℝ) (matchAxis : matched p G u l w)

include ct s cy P hd curl matchAxis

theorem gap (test : passes u l G) : Gap A := by
  by_contra low
  obtain ⟨ε,ep,r⟩ := Dyadic.obstruction P hd p curl u l w matchAxis low
  obtain ⟨L,lists,lp,big⟩ := (test.and_eventually
    ((eventually_gt_atTop 0).and (eventually_ge_atTop (constant / ε)))).exists
  obtain ⟨j,start⟩ := eventually_atTop.mp r
  obtain ⟨k,large⟩ := exists_nat_gt L
  obtain ⟨m,cuts,hm,jm,km⟩ := (lists.and_eventually ((eventually_ge_atTop 2).and
    ((eventually_ge_atTop j).and (eventually_ge_atTop k)))).exists
  obtain ⟨i,⟨ok,a⟩,tooLarge⟩ := (cuts.and_eventually (start (m+1) (by omega))).exists
  have lim := rate (u i) ct s cy ok hm lp.le (large.le.trans (by exact_mod_cast km)) a
  have nn : 0 ≤ entry (u i) G 0 0 := by
    rw [← match_entry,pow_zero]
    exact (falling (u i) ct s cy ok (n:=1) le_rfl (Nat.le_add_left 1 _)).1
  have key : constant * (m:ℝ) ≤ L * ε * ((m:ℝ)+1) :=
    mul_le_mul ((div_le_iff₀ ep).mp big) (le_add_of_nonneg_right zero_le_one)
      (by positivity) (mul_nonneg lp.le ep.le)
  rw [Nat.cast_succ] at tooLarge
  linarith only [lim,mul_le_mul_of_nonneg_right key nn,mul_lt_mul_of_pos_left tooLarge lp]

#print axioms gap
end ObliqueWilson.Time.Curvature

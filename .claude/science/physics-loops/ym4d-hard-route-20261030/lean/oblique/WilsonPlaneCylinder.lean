import WilsonPlaneInduction

/-! Uniform thermodynamic recovery at every fixed lattice depth.
The volume threshold can depend on the reader, depth, β and scale.
No estimate on the growth of this threshold is used. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Filter
variable (β : ℝ) (bp : 0 < β) {t k : ℕ}

theorem self_given {N : ℕ} [NeZero N] (B : Region N) (f : Obs G N) (b : B.reads f) :
    B.given ct β f = f := by
  simpa only [one_mul,fixed_one] using pull ct β B 1 f b

theorem start_at_wall : clear β 5 := by
  intro R ε ep
  apply Eventually.of_forall
  intro q N _ per L l op fit S h f u
  have r : (Strip.one N 5).reads f := by
    intro U V
    apply agrees u
    rintro ⟨x,i⟩ e
    have a := (h _ e).1.antisymm (h _ e).2
    have v := (Strip.has 5 x).mpr a.symm
    unfold Region.has at v
    simp [fetch,sew,v]
    rfl
  have z := (Strip.one N 5).reads_mono (both L) (one_in L l) r
  rw [extra,remainder,LinearMap.sub_apply,self_given β _ _ z,self_given β _ _ r,sub_self]
  simpa [energyOf] using ep.le

include bp

theorem fixed_lag (ht : 5 ≤ t) : clear β t := by
  induction t, ht using Nat.le_induction with
  | base => exact start_at_wall β
  | succ t g ih =>
    apply clear_of_all
    intro n
    induction n with
    | zero => exact initial_control β ih
    | succ n a => exact remove_one β bp (by omega) a

theorem recover (ht : 5 ≤ t) (R : Reader ℝ) (w : ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ L : Slab N, L.a = 5 → L.opposed →
      ∀ (S : Finset (Link N)), inRange t S → ∀ f : Obs G N, R.uses S f →
        w^2 * energyOf β ((both L).given ct β f - (Strip.one N 5).given ct β f) < ε := by
  have p : 0 < 2*(w^2+1) := by positivity
  filter_upwards [eventually_ge_atTop (t+1),fixed_lag β bp ht R (div_pos ep p)] with q k a
  intro N _ per L l op S h f u
  obtain ⟨H,e,v⟩ := per
  have m := op
  unfold Slab.opposed at m
  have b := (le_div_iff₀ p).mp (a ⟨H,e,v⟩ L l op (by omega) S h f u)
  have z : 0 ≤ extra L β f := (Wave.square (law G N β)).pos _
  change w^2 * extra L β f < ε
  linarith only [b,z,ep]

#print axioms start_at_wall
#print axioms fixed_lag
#print axioms recover
end ObliqueWilson.Time.Cylinder

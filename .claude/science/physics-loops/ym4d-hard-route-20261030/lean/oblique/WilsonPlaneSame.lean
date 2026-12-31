import WilsonPlaneReflect

/-! The two endpoints of the future interval capture the full norm
of the aligned prediction. This uses the marked test identities. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact
open Curvature
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
variable {H a b : ℕ} (per : N = 2*H) (x : Ready H a) (y : Ready H b)

def ends (N : ℕ) [NeZero N] (H : ℕ) := times N (fun i => i=0 ∨ i=H)

theorem at_ends (z : Site N) : (ends N H).has z ↔ (z 2).val = 0 ∨ (z 2).val = H :=
  at_time _ _

theorem ends_in : (ends N H).sub (future N H) := by
  intro z h
  rw [at_ends] at h
  rw [in_future]
  omega

theorem aligned_ends : (ends N H).reads (aligned per x ct β) := by
  intro U V
  apply predict_layer (cut per x).depth ct β (by decide)
  intro z hz
  rw [Slab.wall] at hz
  simp only [cut] at hz
  have i : (ends N H).has (-Time.point a+z) := by
    rw [at_ends,Pi.add_apply,Pi.neg_apply,Time.point,Pi.single_eq_same,
      ← ZMod.natCast_zmod_val (z 2)]
    rcases hz with h|h
    · simp [h]
    · simp [h,Nat.cast_add,show -(a:ZMod N)+(↑H+↑a)=↑H by abel,ZMod.val_natCast,
        Nat.mod_eq_of_lt (show H < N by unfold Ready at x; omega)]
  simp [Fold.move,sew,show (ends N H).k _ = true from i]

include per x y in
theorem ends_norm :
    energyOf β ((ends N H).given ct β (difference ct N a b)) =
      corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) := by
  let μ := law G N β
  let u := aligned per x ct β
  let v := aligned per y ct β
  let w := (ends N H).given ct β (difference ct N a b)
  have e (g : Obs G N) (h : (ends N H).reads g) : test μ g w = test μ g (u-v) := by
    have b' := (ends N H).reads_mono _ ends_in h
    rw [show test μ g w = _ from project_test _ _ ct β (difference ct N a b) _ h,
      map_sub,aligned_test ct β per x b',aligned_test ct β per y b',difference,map_sub]
  have k : (ends N H).reads (u-v) :=
    Diagram.sub_reads (aligned_ends β per x) (aligned_ends β per y)
  change test μ w w = _
  rw [e w (project_kept _ _ _ _ _),symmetry,e (u-v) k,
    map_sub,symmetry μ (u-v) u,symmetry μ (u-v) v,map_sub,map_sub,symmetry μ v u]
  simp only [μ,u,v,gram per _ _ ct β (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),
    corr,two_mul]
  ring

#print axioms aligned_ends
#print axioms ends_norm
end ObliqueWilson.Time.Cylinder

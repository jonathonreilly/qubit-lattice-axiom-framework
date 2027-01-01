import RadiusEnvelope

/-! First average the finite difference, then take the absolute
value and condition on a smaller region omitting the changed site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

def signal (A B : Region N) (v : Obs G N) :=
  B.given ct β |A.given ct β (Screen.jump β p i v)|

theorem nonnegative (A : Region N) (g : Obs G N) (U) : 0 ≤ A.given ct β |g| U := by
  have h := Information.Junction.le_given ct β A (-|g|) (B:=0)
    (fun V => neg_nonpos.mpr (abs_nonneg (g V))) U
  rw [map_neg,ContinuousMap.neg_apply] at h
  exact neg_nonpos.mp h

theorem readout {A B : Region N} (sub : B.sub A) (out : ¬ B.has p.val.1)
    (v : Obs G N) {δ : ℝ} (pos : 0 < δ) :
    ∃ h : Obs G N, A.reads h ∧
      Q β (signal β p i A B v) ≤
        6*(2*bil β h (Screen.jump β p i v) - diagonal β p i h) + δ := by
  let g := A.given ct β (Screen.jump β p i v)
  let e := B.given ct β |g|
  let x := ∫ U, e U ∂law G N β
  have z : ∀ U, 0 ≤ e U := nonnegative β B g
  have y : 0 ≤ x := integral_nonneg z
  let ε := δ/(2*x+1)
  have ep : 0 < ε := by unfold ε; positivity
  have eq : ε*(2*x+1) = δ := div_mul_cancel₀ _ (by positivity)
  let l := signed g e ε ep
  have b : B.reads e := project_kept _ _ ct β _
  have a : A.reads l := signed_reads ep (project_kept _ _ ct β _) (B.reads_mono _ sub b)
  have d : Response.outside p e := outside_kept p _ _ b (Bool.eq_false_iff.mpr out)
  have t := envelope β p i d (signed_le ep g z)
  have k : bil β e |g| = Q β e := (project_test _ _ ct β |g| e b).symm
  have m : bil β l g = bil β l (Screen.jump β p i v) := project_test _ _ ct β _ _ a
  have w : Q β e ≤ bil β l g + ε*x := k.symm.le.trans (signed_lower β ep g z)
  rw [m] at w
  refine ⟨(1/6:ℝ) • l,fun U V => congrArg (fun r : ℝ => (1/6:ℝ)*r) (a U V),?_⟩
  rw [Columns.sym,map_smul,smul_eq_mul,Columns.sym,scale_diagonal]
  change Q β e ≤ _
  change diagonal β p i l ≤ 6*Q β e at t
  linarith only [w,t,eq,ep]

#print axioms nonnegative
#print axioms readout
end Spatial
end ObliqueWilson.Time.Staple.Radius

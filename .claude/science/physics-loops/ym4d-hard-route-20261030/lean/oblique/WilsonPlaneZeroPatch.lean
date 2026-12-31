import WilsonPlaneMarkRange

/-! An admissible gauge-invariant trial based only on the
spatial window at time zero. The mean uses the finite Wilson law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]
open Curvature

def zeroPatch (N q : ℕ) [NeZero N] :=
  mask (fun x : Site N => (x 2).val = 0 ∧ withinRange (3*q+3) x)
    (fun x => by rw [flip_range]; rfl)

theorem member (q : ℕ) (x : Site N) :
    (zeroPatch N q).has x ↔ (x 2).val = 0 ∧ withinRange (3*q+3) x := by
  simp only [zeroPatch,in_mask]

variable (β : ℝ) (q a b : ℕ)

def trialAt (N : ℕ) [NeZero N] (q a b : ℕ) :=
  (zeroPatch N q).given ct β (difference ct N a b)

theorem admissible :
    (zeroPatch N q).reads (trialAt β N q a b) ∧ Band.invariant (trialAt β N q a b) ∧
    Curvature.wall (trialAt β N q a b) := by
  have e : (zeroPatch N q).reads (trialAt β N q a b) := project_kept _ _ _ _ _
  refine ⟨e,(zeroPatch N q).preserves_gauge ct β (su_cyclic 2 (by decide))
    (Cylinder.invariant _ _),?_⟩
  intro U V h
  apply Band.same_kept _ e
  intro x hx
  exact h x (ZMod.val_injective _ (((member _ _).mp hx).1.trans ZMod.val_zero.symm))

theorem captured :
    evidence β (trialAt β N q a b) a b = energyOf β (trialAt β N q a b) := by
  let g := trialAt β N q a b
  have e : test (law G N β) g g = read β g a - read β g b := by
    change test (law G N β) g ((zeroPatch N q).given ct β (difference ct N a b)) = _
    rw [← pair_project ct β _ g (admissible β q a b).1,difference,map_sub]
    rfl
  rw [evidence,← e]
  change energyOf β g ^ 2 / energyOf β g = energyOf β g
  by_cases z : energyOf β g = 0
  · simp [z]
  field_simp

theorem reposition (fit : 5 < N) (x : Site N) :
    (zeroPatch N q).has x ↔ (window N q).has (Time.point 5 + x) := by
  have e : withinRange (3*q+3) (Time.point 5 + x) ↔ withinRange (3*q+3) x := by
    unfold withinRange
    apply forall_congr'
    intro i
    apply forall_congr'
    intro u
    simp only [Time.point,Pi.add_apply,Pi.single_eq_of_ne u,zero_add]
  rw [member,window,patch_at,e,offset x 0 (by omega),add_zero]

#print axioms admissible
#print axioms captured
#print axioms reposition
end ObliqueWilson.Time.LocalTrial

import RadiusShiftedForm

/-! Two reflection inequalities cover every integer
time between the two contact regions. Keep the zero case
in the squared inequality. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B i j a b : ℕ} (per : N = 2*B) (bp : 0 ≤ β) (inv : Band.invariant f)
  (h : f ∈ oddSlab)

include per h in
theorem site_mid (li : 4 ≤ i) (ui : i+4 ≤ B) (lj : 4 ≤ j) (uj : j+4 ≤ B) :
    V β f (i+j)^2 ≤ V β f (2*i) * V β f (2*j) := by
  have lo : 4 ≤ B-4 := by omega
  have hi : B-4+4 ≤ B := by omega
  have p := Orbit.cs β (predictAt β per lo hi f i) (predictAt β per lo hi f j)
  change bil β _ _ ^ 2 ≤ Q β _ * Q β _ at p
  rwa [Shear.gram β per lo hi h li (by omega) lj (by omega),
    Shear.diagonal β per lo hi h li (by omega),Shear.diagonal β per lo hi h lj (by omega)] at p

include per bp inv h

theorem link_mid (li : 1 ≤ i) (ui : i+3 ≤ B) (lj : 1 ≤ j) (uj : j+3 ≤ B) :
    V β f (i+j+1)^2 ≤ V β f (2*i+1) * V β f (2*j+1) := by
  rw [mul_comm]
  apply Orbit.quad (odd_sign β per bp inv h lj uj)
  intro z
  linarith only [pair_form β per bp inv h li ui lj uj z]

theorem sign_all (lo : 8 ≤ a) (hi : a+8 ≤ N) : 0 ≤ V β f a := by
  rcases (show a=2*(a/2) ∨ a=2*(a/2)+1 by omega) with e|e
  · rw [e]
    exact Smear.pos β per (by omega) (by omega) h
  rw [e]
  exact odd_sign β per bp inv h (by omega) (by omega)

theorem midpoint (lo : 8 ≤ a) (le : a ≤ b) (hi : 2*b+8 ≤ N+a) :
    V β f b ^ 2 ≤ V β f a * V β f (2*b-a) := by
  let i := a/2
  let j := (2*b-a)/2
  rcases (show a=2*i ∨ a=2*i+1 by unfold i; omega) with e|e
  · convert site_mid β per h (i:=i) (j:=j) (by omega) (by omega) (by unfold j; omega)
      (by unfold j; omega) using 1 <;> congr 2 <;> omega
  convert link_mid β per bp inv h (i:=i) (j:=j) (by omega) (by omega) (by unfold j; omega)
    (by unfold j; omega) using 1 <;> congr 2 <;> omega

#print axioms site_mid
#print axioms link_mid
#print axioms sign_all
#print axioms midpoint
end LinkMirror
end ObliqueWilson.Time.Staple.Radius

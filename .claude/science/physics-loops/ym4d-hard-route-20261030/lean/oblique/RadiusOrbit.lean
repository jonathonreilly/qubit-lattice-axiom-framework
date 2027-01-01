import RadiusSlope

/-! For arbitrarily many turns the field differs at just one
site. The log density has bounded curvature along that orbit
at the angle chosen by Response.choose. -/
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

def heightAt (U : Field G N) := -(β * action G U)

theorem curvature (hn : 2 ≤ N) (U : Field G N) :
    2*heightAt β U ≤ heightAt β (rot β p i U) +
      heightAt β (rot β p (Screen.reverse i) U) + 1 := by
  let d := Response.choose β
  have e : Response.scale β * (1-d.x) = 1 := by
    rw [show 1-d.x = 1/Response.scale β by change 1-(1-1/Response.scale β)=_; ring,
      mul_div_cancel₀ _ (Response.scale_pos _).ne']
  have a : |β| * (640*(1-d.x)) ≤ 1 := by
    unfold Response.scale at e
    linarith only [e,d.hi]
  have m := mul_le_mul_of_nonneg_left (Response.action_cost d p i.1.castSucc hn i.2 i.2 U)
    (abs_nonneg β)
  rw [← abs_mul] at m
  have b := (le_abs_self _).trans (m.trans a)
  change β*(action G (rot β p i U) + action G (rot β p (Screen.reverse i) U) -
    2*action G U) ≤ 1 at b
  unfold heightAt
  linarith only [b]

theorem nearby (U V : Field G N) (e : Local.agreeOff p.val.1 U V) :
    heightAt β V - heightAt β U ≤ 160*|β| := by
  have t : Local.put p.val.1 U V = V := by
    funext x
    by_cases h : x = p.val.1
    · simp [Local.put,h]
    simp [Local.put,h,e x h]
  have h := mul_le_mul_of_nonneg_left (Local.delta_max (G:=G) (su_bound 2 (by decide))
    p.val.1 U V) (abs_nonneg β)
  rw [← abs_mul,Local.delta,t] at h
  unfold heightAt
  linarith only [(le_abs_self _).trans h]

def limitAt (β : ℝ) := Real.exp (Real.sqrt (320*|β|))

theorem ceiling (hn : 2 ≤ N) (U : Field G N) : rel β p i U ≤ limitAt β := by
  let W := fun k : ℕ => (rot β p (Screen.reverse i))^[k] U
  let a := fun k : ℕ => heightAt β (W k)
  have step (k : ℕ) : W (k+1) = rot β p (Screen.reverse i) (W k) :=
    Function.iterate_succ_apply' _ _ _
  have eq (k : ℕ) : Local.agreeOff p.val.1 U (W k) := by
    induction k with
    | zero => exact fun _ _ => rfl
    | succ k ih =>
      rw [step]
      exact fun x h => (ih x h).trans (unchanged _ _ _ _ _ _ x h)
  have c (k : ℕ) : 2*a (k+1) ≤ a k + a (k+2) + 1 := by
    have t := curvature β p (Screen.reverse i) hn (W (k+1))
    have b : rot β p i (W (k+1)) = W k := by
      rw [step]
      simpa only [reverse_twice] using unrot β p (Screen.reverse i) (W k)
    rw [reverse_twice,b,← step,add_comm (heightAt β (W (k+1+1)))] at t
    exact t
  have h := Spatial.bound a c (fun k => nearby β p U (W k) (eq k))
  rw [show 2*(160*|β|)=320*|β| by ring] at h
  simp only [rel,ContinuousMap.coe_mk,weight,← Real.exp_sub,limitAt]
  apply Real.exp_monotone
  change heightAt β (rot β p (Screen.reverse i) U) - heightAt β U ≤ _ at h
  unfold heightAt at h
  linarith only [h]

#print axioms curvature
#print axioms nearby
#print axioms ceiling
end Spatial
end ObliqueWilson.Time.Staple.Radius

import RadiusOffer

/-! All intermediate translations are supported on a fixed
set of sites. The range of the action on this set controls
the cost of pulling back individual differences. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

def onSet (D : Finset (Site N)) (R : Field G N) := ∀ x ∉ D, R x = 1

variable {D : Finset (Site N)} {R S : Field G N}

omit [NeZero N] in
theorem on_mul (r : onSet D R) (s : onSet D S) : onSet D (R*S) := by
  intro x h
  simp [r x h,s x h]

theorem action (D : Finset (Site N)) (U V : Field G N)
    (e : ∀ x ∉ D, U x = V x) :
    heightAt β V - heightAt β U ≤ 160*|β| * D.card := by
  induction D using Finset.induction_on generalizing U with
  | empty =>
    rw [show U = V from funext fun x => e x (notMem_empty _),sub_self,card_empty,
      Nat.cast_zero,mul_zero]
  | @insert x D m ih =>
    let W := Local.put x U V
    have a : heightAt β W - heightAt β U ≤ 160*|β| := by
      let p : Face N := ⟨(x,0,1),show (0 : Fin 4) < 1 by decide⟩
      exact nearby β p U W (Local.put_off _ _ _)
    have b (y) (n : y ∉ D) : W y = V y := by
      by_cases c : y = x
      · simp [W,Local.put,c]
      simp [W,Local.put,c,e y (by simp [c,n])]
    rw [card_insert_of_notMem m,Nat.cast_add,Nat.cast_one]
    linarith only [a,ih W b]

def price (D : Finset (Site N)) := Real.exp (160*|β| * D.card)

omit [NeZero N] in
theorem price_pos : 0 < price β D := Real.exp_pos _

theorem left_int (R : Field G N) (f : Field G N → ℝ) :
    (∫ U, f (R*U) ∂base G N) = ∫ U, f U ∂base G N := by
  have e : Fold.vary R 1 = (fun U => R*U) := by funext U x k; simp [vary,Fold.gauge]
  have h := Fold.vary_int R 1 f
  rwa [e] at h

theorem shift (r : onSet D R) (v : Obs G N) :
    Q β (left R v) ≤ price β D * Q β v := by
  let w := weight (G:=G) (N:=N) β
  let c := price β D
  have h (U : Field G N) : w U ≤ c * w (R*U) := by
    have m := action β D (R*U) U (by intro x k; simp [r x k])
    unfold heightAt at m
    unfold c price w weight
    rw [← Real.exp_add,Real.exp_le_exp]
    linarith only [m]
  let μ := base G N
  have t := integral_mono
    (integrable μ ((weight_cont ct β).mul ((left R v).continuous.mul (left R v).continuous)))
    ((integrable μ (((weight_cont ct β).mul (v.continuous.mul v.continuous)).comp
      (continuous_const.mul continuous_id : Continuous (fun U => R*U)))).const_mul c)
    (fun U => show w U * (v (R*U)*v (R*U)) ≤ c * (w (R*U) * (v (R*U)*v (R*U))) by
      rw [← mul_assoc c]; exact mul_le_mul_of_nonneg_right (h U) (mul_self_nonneg _))
  rw [integral_const_mul] at t
  change _ ≤ c * ∫ U, w (R*U) * (v (R*U)*v (R*U)) ∂base G N at t
  rw [left_int R (fun U => w U * (v U * v U))] at t
  change (∫ U, left R v U * left R v U ∂law G N β) ≤
    c * ∫ U, v U * v U ∂law G N β
  rw [law_int ct,law_int ct,← mul_div_assoc]
  exact div_le_div_of_nonneg_right t (integral_nonneg fun _ => (Real.exp_pos _).le)

#print axioms on_mul
#print axioms action
#print axioms price_pos
#print axioms left_int
#print axioms shift
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius

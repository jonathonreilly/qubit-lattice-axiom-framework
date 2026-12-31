import WilsonSliceOrder

/-!
Averaging the likelihood ratio before forming the acceptance
probability can only improve the one-move lower bound.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Tilt
open Fold Wave Information Response Response.Screen
attribute [local instance] Response.countable Response.prob

theorem tangent {r m : ℝ} (a : 0 < r) (b : 0 < m) (x y : ℝ) :
    r/(1+r)*(x-y)*(x-y) ≤ (m*(y-x))^2/(m*(1+m)) +
      (r-m)*((x-y)^2/(1+m)^2) := by
  field_simp
  linarith only [sq_nonneg ((r-m)*(x-y))]

variable {N : ℕ} [NeZero N] (β : ℝ) (A : Region N) (p : Face N) (i : Move)

theorem payoff_int :
    Integrable (fun U => cov β A p i U^2 / (density β A p i U * (1+density β A p i U)))
      (law G N β) := by
  apply Information.integrable
  have h := (density β A p i).continuous
  exact ((cov β A p i).continuous.pow 2).div (h.mul (continuous_const.add h))
    (by intro U; have := positive β A p i U; positivity)

theorem improvement (v : A.has p.val.1) (out : outside p (src ct N)) :
    localEnergy β p i (mean β A) / 2 ≤ payoff β A p i := by
  let μ := law G N β
  let m := density β A p i
  let r := rel β p (reverse i)
  let f := mean β A
  let j := Screen.jump β p i f
  let g : Obs G N := ⟨fun U => (j U)^2/(1+m U)^2,(j.continuous.pow 2).div
    ((continuous_const.add m.continuous).pow 2)
    (fun U => pow_ne_zero 2 (add_pos one_pos (positive β A p i U)).ne')⟩
  have km : A.reads m := project_kept _ _ _ _ _
  have kj : A.reads j := by
    intro U V
    change f (A.join U V) - f (rot β p i (A.join U V)) = f U - f (rot β p i U)
    rw [commute β A p i v]
    exact congrArg₂ (· - ·) (reads β A U V) (reads β A _ _)
  have kg : A.reads g := by
    intro U V
    simp only [g,ContinuousMap.coe_mk,kj U V,km U V]
  have z : (∫ U, (r-m) U * g U ∂μ) = 0 := by
    change test μ g (r-m) = 0
    rw [map_sub,show test μ g m = test μ g r from project_test A.d A.k ct β r g kg,sub_self]
  rw [payoff]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  rw [← add_zero (∫ U, _ / _ ∂μ),← z,← integral_add (payoff_int β A p i) (mul_int μ (r-m) g)]
  apply integral_mono (mul_int μ j (flux β p i f)) ((payoff_int β A p i).add (mul_int μ (r-m) g))
  intro U
  change j U * flux β p i f U ≤ cov β A p i U ^ 2 / (m U * (1+m U)) + (r U-m U)*g U
  rw [response β A p i v out,mul_comm (j U)]
  exact tangent (rel_pos β p (reverse i) U) (positive β A p i U) (f U) (f (rot β p i U))

#print axioms tangent
#print axioms improvement
end ObliqueWilson.Time.Tilt

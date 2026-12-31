import WilsonSliceTilt

/-!
The local response gives a dimensionless fraction of the prediction
that must be lost. Average with the marginal density of the region.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Tilt
open Fold Wave Information Response Response.Screen
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ) (A B : Region N) (p : Face N) (i : Move)

theorem energy_nn : 0 ≤ size β A := (Wave.square _).pos _

theorem loss (sub : B.sub A) :
    energyOf β (mean β A - mean β B) = size β A - size β B := by
  apply split_norm
  have r := reads β B
  exact (project_test A.d A.k ct β (src ct N) (mean β B) (B.reads_mono A sub r)).trans
    (project_test B.d B.k ct β (src ct N) (mean β B) r).symm

def payoff := (∫ U, cov β A p i U ^ 2 /
  (density β A p i U * (1+density β A p i U)) ∂law G N β) / 2

theorem payoff_nn : 0 ≤ payoff β A p i := by
  apply div_nonneg _ (by norm_num)
  apply integral_nonneg
  intro U
  have := positive β A p i U
  positivity

variable (visible : A.has p.val.1)
include visible

theorem tilt_average (f : Obs G N) (k : A.reads f) :
    test (law G N β) (moved β p i f) (density β A p i) = ∫ U, f U ∂law G N β := by
  have u : A.reads (moved β p i f) := by
    intro U V
    change f (rot β p i (A.join U V)) = _
    rw [commute β A p i visible]
    exact k _ _
  rw [density,Region.given,project_test _ _ _ _ _ _ u]
  change (∫ U, rel β p (reverse i) U * f (rot β p i U) ∂law G N β) = _
  rw [law_int ct,law_int ct]
  simp_rw [← mul_assoc,weight_change]
  exact congrArg (· / Split.Z G N β) (haar_twist (choose β) p i.1.castSucc i.2 i.2
    (fun U => weight β U * f U))

omit visible in
theorem scalar {r : ℝ} (pos : 0 < r) (x y z : ℝ) :
    (r*(y-x))^2/(r*(1+r)) ≤ (x-z)*(x-z) + r*((y-z)*(y-z)) := by
  rw [div_le_iff₀ (by positivity)]
  linarith only [mul_nonneg pos.le (sq_nonneg ((x-z)+r*(y-z)))]

theorem gain (sub : B.sub A) (gone : ¬ B.has p.val.1) (out : outside p (src ct N)) :
    payoff β A p i ≤ size β A - size β B := by
  let μ := law G N β
  let f := mean β A
  let g := mean β B
  let v := (f-g)*(f-g)
  let r := density β A p i
  have k : A.reads v := by
    intro U V
    simp only [v,f,g,ContinuousMap.mul_apply,ContinuousMap.sub_apply,reads β A U V,
      B.reads_mono A sub (reads β B) U V]
  have eg (U) : g (rot β p i U) = g U :=
    (outside_kept p B.d B.k (reads β B) (Bool.eq_false_iff.mpr gone) U _
      (unchanged (choose β) p i.1.castSucc i.2 i.2 U)).symm
  have h : Integrable (fun U => cov β A p i U ^ 2 / (r U * (1+r U))) μ := by
    apply Information.integrable
    exact ((cov β A p i).continuous.pow 2).div
      (r.continuous.mul (continuous_const.add r.continuous))
      (fun U => by have a : 0 < r U := positive β A p i U; positivity)
  have t : (∫ U, v U + r U * moved β p i v U ∂μ) =
      (size β A - size β B) * 2 := by
    rw [integral_add (Information.integrable μ v.continuous) (mul_int μ _ _)]
    change (∫ U, v U ∂μ) + test μ (moved β p i v) r = _
    rw [tilt_average β A p i visible v k,← loss β A B sub,mul_two]
    rfl
  rw [payoff,div_le_iff₀ (by norm_num : (0:ℝ) < 2),← t]
  apply integral_mono h ((Information.integrable μ v.continuous).add
    (mul_int μ r (moved β p i v)))
  intro U
  simp only [Pi.add_apply,v,moved,ContinuousMap.coe_mk,ContinuousMap.mul_apply,
    ContinuousMap.sub_apply,eg,response β A p i visible out]
  exact scalar (positive β A p i U) _ _ _

#print axioms loss
#print axioms tilt_average
#print axioms gain
end ObliqueWilson.Time.Tilt

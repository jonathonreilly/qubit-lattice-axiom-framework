import WilsonPlaneExponential

/-!
A finite sum of translates of the Wilson exponential approximates
the weighted trace. The set of translates and coefficients can be
chosen independently of the lattice and exterior field.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response
variable (β : ℝ) {ι : Type} [Fintype ι] (x : ι → SU) (u : ι → ℝ)

def reading (y : SU) := ∑ i, u i * kernel β (x i) y

def extend {X : Type} (a : ι → X) (b : X) : Option ι → X
  | none => b
  | some i => a i

theorem increment (y : SU) (c : ℝ) :
    distance β (extend x y) (extend u c) =
      distance β x u - 2*c*(target β y - reading β x u y) + c^2 * Real.exp β := by
  have a : kernel β y y = Real.exp β := by
    unfold kernel inner τ G
    rw [inv_mul_cancel,reTrace]
    change Real.exp (β * ((1 : Matrix (Fin 2) (Fin 2) ℂ) 0 0).re) = _
    simp
  have b (z : SU) : kernel β y z = kernel β z y := by unfold kernel; rw [symmetric]
  have e : (∑ j, c * u j * kernel β y (x j)) = c * reading β x u y := by
    rw [reading,mul_sum]
    exact sum_congr rfl (fun i _ => by rw [b (x i),mul_assoc])
  have f : (∑ i, u i * c * kernel β (x i) y) = c * reading β x u y := by
    rw [reading,mul_sum]
    exact sum_congr rfl (fun i _ => by ring)
  simp only [distance,Fintype.sum_option,extend,a,sum_add_distrib,e,f]
  ring

def values : Set ℝ := {a | ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
  distance β v c = a}

variable (bp : 0 < β)
include bp

theorem dense {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
      ∀ y, |target β y - reading β v c y| ≤ ε := by
  have b : BddBelow (values β) := by
    refine ⟨0,?_⟩
    rintro a ⟨ι,i,v,c,rfl⟩
    exact nonnegative β v c bp
  have z : (values β).Nonempty :=
    ⟨_,Unit,inferInstance,(fun _ => 1),(fun _ => 0),rfl⟩
  have p : 0 < Real.exp β := Real.exp_pos _
  obtain ⟨a,⟨ι,i,v,c,rfl⟩,k⟩ := exists_lt_of_csInf_lt z
    (lt_add_of_pos_right (sInf (values β)) (show 0 < ε^2/Real.exp β by positivity))
  refine ⟨ι,i,v,c,fun y => ?_⟩
  let d := target β y - reading β v c y
  have r := csInf_le b (show distance β (extend v y) (extend c (d/Real.exp β)) ∈
    values β from ⟨_,inferInstance,_,_,rfl⟩)
  rw [increment] at r
  have u : d^2 / Real.exp β < ε^2 / Real.exp β := by
    have e : 2*(d / Real.exp β)*d - (d / Real.exp β)^2 * Real.exp β = d^2 / Real.exp β := by
      field_simp
      ring
    unfold d at *
    linarith only [e,k,r]
  exact le_of_sq_le_sq (by rw [sq_abs]; exact ((div_lt_div_iff_of_pos_right p).mp u).le) ep.le

def shifted (r t : SU) := Real.exp (β*(τ (r*t)-τ t))

theorem divide {ε : ℝ} (ep : 0 < ε) (v : ι → SU) (c : ι → ℝ)
    (h : ∀ t, |target β t - reading β v c t| ≤ ε * Real.exp (-β)) (t : SU) :
    |τ t - ∑ i, c i * shifted β (v i)⁻¹ t| ≤ ε := by
  have b : Real.exp (-β) ≤ Real.exp (β*τ t) := by
    apply Real.exp_monotone
    have d : -1 ≤ τ t := (abs_le.mp (su_bound 2 (by decide) t)).1
    linarith only [mul_le_mul_of_nonneg_left d bp.le]
  have e : (∑ i, c i * shifted β (v i)⁻¹ t) = reading β v c t / Real.exp (β*τ t) := by
    simp only [reading,shifted,mul_sub,Real.exp_sub,kernel,inner,sum_div,mul_div_assoc]
  rw [e]
  nth_rw 1 [← mul_div_cancel_right₀ (τ t) (Real.exp_pos (β*τ t)).ne']
  rw [← sub_div,abs_div,
    abs_of_pos (Real.exp_pos _),div_le_iff₀ (Real.exp_pos _)]
  exact (h t).trans (mul_le_mul_of_nonneg_left b ep.le)

theorem approximate_trace {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (r : ι → SU) (c : ι → ℝ),
      ∀ t, |τ t - ∑ i, c i * shifted β (r i) t| ≤ ε := by
  obtain ⟨ι,a,v,c,h⟩ := dense β bp (mul_pos ep (Real.exp_pos (-β)))
  exact ⟨ι,a,(fun i => (v i)⁻¹),c,divide β bp ep v c h⟩

#print axioms increment
#print axioms divide
#print axioms dense
#print axioms approximate_trace
end ObliqueWilson.Time.TraceApprox

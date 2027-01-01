import RadiusConjugate

/-! Products of two SU(2) elements of prescribed trace.
The possible normalized traces fill an interval. This also
works at the half turn where the trace vanishes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Matrix
namespace ObliqueWilson.Time.Staple.Radius.Spatial.Spin
open Response Overlap.Two

theorem trace_inv (t : SU) : τ (t⁻¹) = τ t := by
  unfold τ G
  rw [reTrace,reTrace]
  change (t.valᴴ 0 0).re = _
  simp

theorem trace_conj (s g : SU) : τ (g⁻¹*s*g) = τ s := by
  rw [mul_assoc,Response.cyc,mul_assoc,mul_inv_cancel,mul_one]

variable {x c : ℝ} (lo : 0 ≤ x) (hi : x < 1)
include lo hi

theorem realize (h : 2*x^2-1 ≤ c) (u : c ≤ 1) :
    ∃ a b : SU, τ a = x ∧ τ b = x ∧ τ (a*b) = c := by
  let y := Real.sqrt (1-x^2)
  have p : 0 < y := Real.sqrt_pos.2 (by nlinarith)
  have sq : y^2 = 1-x^2 := Real.sq_sqrt (by nlinarith)
  let z := (x^2-c)/y
  have m : z*y = x^2-c := div_mul_cancel₀ _ p.ne'
  have l : -y ≤ z := le_of_mul_le_mul_right (by linarith only [u,sq,m]) p
  have r : z ≤ y := le_of_mul_le_mul_right (by linarith only [h,sq,m]) p
  let w := Real.sqrt (1-x^2-z^2)
  have ww : w^2 = 1-x^2-z^2 := Real.sq_sqrt (by nlinarith only [l,r,sq])
  let a := make ((x:ℂ)+y*Complex.I) 0 (by simp [Complex.mul_re,Complex.mul_im,sq])
  let b := make ((x:ℂ)+z*Complex.I) w
    (by simp [Complex.mul_re,Complex.mul_im,ww])
  refine ⟨a,b,?_,?_,?_⟩
  · simp [τ,G,reTrace,a,make,Complex.mul_re]
  · simp [τ,G,reTrace,b,make,Complex.mul_re]
  unfold τ G
  rw [reTrace]
  change ((a.val*b.val) 0 0).re = c
  simp [a,b,make,Matrix.mul_apply,Fin.sum_univ_two,Complex.mul_re,Complex.mul_im]
  linarith only [m]

theorem pair (t : SU) (h : 2*x^2-1 ≤ τ t) :
    ∃ a b : SU, τ a = x ∧ τ b = x ∧ t = a*b := by
  obtain ⟨a,b,l,r,e⟩ := realize lo hi h (abs_le.mp (su_bound 2 (by decide) t)).2
  rcases equal (a*b) t e with m|⟨g,m⟩
  · exact ⟨b⁻¹,a⁻¹,by rw [trace_inv,r],by rw [trace_inv,l],by rw [m,_root_.mul_inv_rev]⟩
  exact ⟨g⁻¹*a*g,g⁻¹*b*g,by rw [trace_conj,l],by rw [trace_conj,r],by rw [m]; group⟩

#print axioms trace_inv
#print axioms trace_conj
#print axioms realize
#print axioms pair
end ObliqueWilson.Time.Staple.Radius.Spatial.Spin

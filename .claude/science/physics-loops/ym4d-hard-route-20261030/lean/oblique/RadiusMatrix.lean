import RadiusDirect

/-! An SU(2) matrix minus the inverse of another has the
quaternion block form. A nonzero block of this form is a
positive scalar multiple of an SU(2) matrix. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Matrix
namespace ObliqueWilson.Time.Staple.Radius.Spatial.Spin
open Response Overlap.Two

def block (a b : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![a,b; -star b,star a]

theorem shape (t : SU) : t.val = block (t.val 0 0) (t.val 0 1) := by
  have l : star t.val * t.val = 1 := t.property.1.1
  have h := mul_adjugate t.val
  have u : t.val.det = 1 := t.property.2
  rw [u,one_smul] at h
  have e : star t.val = adjugate t.val := by
    calc
      _ = star t.val * (t.val * adjugate t.val) := by rw [h,mul_one]
      _ = _ := by rw [← mul_assoc,l,one_mul]
  have a := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 0) e
  have b := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 1 0) e
  simp [adjugate_fin_two] at a b
  ext i j
  fin_cases i <;> fin_cases j <;> simp [block,a,b]

theorem normalize (a b : ℂ) (ne : block a b ≠ 0) :
    ∃ g : SU, ∃ r : ℂ, r ≠ 0 ∧ g.val = r • block a b := by
  let m := a.re^2+a.im^2+b.re^2+b.im^2
  have pos : 0 < m := by
    by_contra! e
    unfold m at e
    have x : a = 0 := by apply Complex.ext <;> simp <;> nlinarith
    have y : b = 0 := by apply Complex.ext <;> simp <;> nlinarith
    apply ne
    ext i j
    fin_cases i <;> fin_cases j <;> simp [block,x,y]
  let r := (Real.sqrt m)⁻¹
  have rp : 0 < r := by unfold r; positivity
  have sq : r^2*m = 1 := by
    unfold r
    rw [inv_pow,Real.sq_sqrt pos.le,inv_mul_cancel₀ pos.ne']
  have t : ((r:ℂ)*a).re^2+((r:ℂ)*a).im^2+
      ((r:ℂ)*b).re^2+((r:ℂ)*b).im^2 = 1 := by
    simp only [Complex.mul_re,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,zero_mul,
      sub_zero,add_zero]
    unfold m at sq
    linarith only [sq]
  refine ⟨make _ _ t,r,by exact_mod_cast rp.ne',?_⟩
  ext i j
  fin_cases i <;> fin_cases j <;> simp [block,make,mul_comm]

#print axioms shape
#print axioms normalize
end ObliqueWilson.Time.Staple.Radius.Spatial.Spin

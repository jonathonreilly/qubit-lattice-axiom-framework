import WilsonTimeWeak

/-!
Use the entry bound on a unitary matrix for multiplication.
The constants below sacrifice powers of the rank for simplicity.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Pressure.Grid

abbrev SU (r : ℕ) := Matrix.specialUnitaryGroup (Fin r) ℂ
variable {r : ℕ}

def nearId (x : SU r) (a : ℝ) :=
  ∀ i j : Fin r, ‖x.val i j - (1 : SU r).val i j‖ ≤ a

theorem entry (x : SU r) (i j : Fin r) : ‖x.val i j‖ ≤ 1 :=
  entry_norm_bound_of_unitary x.property.1 i j

theorem shift (u x y : SU r) {a : ℝ} (h : ∀ i j, ‖x.val i j - y.val i j‖ ≤ a)
    (i j : Fin r) : ‖(u*x).val i j - (u*y).val i j‖ ≤ r*a := by
  change ‖(u.val*x.val) i j - (u.val*y.val) i j‖ ≤ _
  rw [Matrix.mul_apply,Matrix.mul_apply,← sum_sub_distrib]
  refine (norm_sum_le _ _).trans ?_
  have one (k) : ‖u.val i k*x.val k j - u.val i k*y.val k j‖ ≤ a := by
    rw [← mul_sub,norm_mul]
    exact (mul_le_of_le_one_left (norm_nonneg _) (entry u i k)).trans (h k j)
  exact (sum_le_sum fun k _ => one k).trans_eq (by simp)

theorem product {x y : SU r} {a b : ℝ} (h : nearId x a) (k : nearId y b) :
    nearId (x*y) (r*b+a) := by
  intro i j
  have s := shift x y 1 k i j
  rw [mul_one] at s
  exact (norm_sub_le_norm_sub_add_norm_sub _ (x.val i j) _).trans (add_le_add s (h i j))

theorem trace {a : ℝ} (hr : 2 ≤ r) {x : SU r} (h : nearId x a) :
    1 - (specialUnitary r hr).normalizedRealTrace x ≤ a := by
  have rp : 0 < (r:ℝ) := by exact_mod_cast (show 0 < r by omega)
  have k (i : Fin r) : 1 - (x.val i i).re ≤ a := by
    have t := (Complex.abs_re_le_norm _).trans (h i i)
    change |(x.val i i - (1 : Matrix (Fin r) (Fin r) ℂ) i i).re| ≤ a at t
    rw [Matrix.one_apply_eq,Complex.sub_re,Complex.one_re] at t
    linarith only [(abs_le.mp t).1]
  have t := sum_le_sum (s := univ) (fun i _ => k i)
  rw [sum_sub_distrib,sum_const,sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul,
    nsmul_eq_mul,mul_one] at t
  change 1 - x.val.trace.re / (r:ℝ) ≤ a
  rw [Matrix.trace,Complex.re_sum]
  simp only [Matrix.diag_apply]
  field_simp
  linarith only [t]

def region (r : ℕ) (a : ℝ) : Set (SU r) :=
  {x | ∀ i j, ‖x.val i j - (1 : SU r).val i j‖ < a ∧
    ‖(x⁻¹).val i j - (1 : SU r).val i j‖ < a}

theorem opened (r : ℕ) (a : ℝ) : IsOpen (region r a) := by
  unfold region
  simp only [Set.ofPred_forall]
  apply isOpen_iInter_of_finite
  intro i
  apply isOpen_iInter_of_finite
  intro j
  have f : Continuous (fun x : SU r => ‖x.val i j - (1 : SU r).val i j‖) :=
    ((continuous_subtype_val.matrix_elem i j).sub continuous_const).norm
  have g : Continuous (fun x : SU r => ‖(x⁻¹).val i j - (1 : SU r).val i j‖) :=
    f.comp (show Continuous (fun x : SU r => x⁻¹) from
      (Continuous.matrix_conjTranspose continuous_subtype_val).subtype_mk fun U => (U⁻¹).2)
  exact (isOpen_lt f (continuous_const (y := a))).inter (isOpen_lt g continuous_const)

theorem contains {a : ℝ} (h : 0 < a) : 1 ∈ region r a := by simp [region,h]

theorem four (hr : 2 ≤ r) (a : ℝ) :
    small (specialUnitary r hr) (region r a) ((1+3*r)*a) := by
  have n (x : SU r) (hx : x ∈ region r a) : nearId x a := fun i j => (hx i j).1.le
  have v (x : SU r) (hx : x ∈ region r a) : nearId x⁻¹ a := fun i j => (hx i j).2.le
  intro x hx y hy z hz w hw
  have p := product (product (product (n x hx) (n y hy)) (v z hz)) (v w hw)
  exact (trace hr p).trans_eq (by ring)

#print axioms shift
#print axioms product
#print axioms trace
#print axioms opened
#print axioms four
end ObliqueWilson.Time.Pressure.Grid

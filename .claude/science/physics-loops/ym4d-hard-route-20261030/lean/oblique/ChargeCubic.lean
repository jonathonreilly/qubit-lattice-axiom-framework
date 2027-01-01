import ChargeLayer

/-! A polynomial separating low and high energies. Composing the cubic
keeps the whole real interval [0,1] invariant. Each composition keeps
the upper half in the upper half, but damps sufficiently small moments. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {a b t c : ℝ} {x y : H} {g : RealVec4 → ℂ}

def cubic (a : ℝ) := 3*a^2 - 2*a^3

theorem stable (ha : a ∈ Set.Icc (0:ℝ) 1) : cubic a ∈ Set.Icc (0:ℝ) 1 := by
  obtain ⟨l,u⟩ := ha
  constructor
  · rw [cubic,show 3*a^2-2*a^3 = a^2*(3-2*a) by ring]
    exact mul_nonneg (sq_nonneg _) (by linarith)
  · rw [cubic,show 3*a^2-2*a^3 = 1 - (1-a)^2*(1+2*a) by ring]
    exact sub_le_self _ (mul_nonneg (sq_nonneg _) (by linarith))

theorem upper (ha : 1/2 ≤ a) (h : a ≤ 1) : a ≤ cubic a := by
  rw [cubic,show 3*a^2-2*a^3 = a + a*(1-a)*(2*a-1) by ring]
  exact le_add_of_nonneg_right (mul_nonneg (mul_nonneg (by linarith) (by linarith))
    (by linarith))

def poly (t : ℝ) : ℕ → RealVec4 → ℝ
  | 0 => kernel t
  | j+1 => fun p => cubic (poly t j p)

def test (t : ℝ) (j : ℕ) (p : RealVec4) : ℂ := poly t j p

theorem test_meas (t : ℝ) (j : ℕ) : Measurable (test t j) := by
  have h : Continuous (poly t j) := by
    induction j with
    | zero => rw [poly]; unfold kernel; fun_prop
    | succ j ih => rw [poly]; unfold cubic; fun_prop
  exact (Complex.continuous_ofReal.comp h).measurable

theorem test_range (ht : 0 < t) (j : ℕ) (p : RealVec4) :
    poly t j p ∈ Set.Icc (0:ℝ) 1 := by
  induction j with
  | zero =>
    refine ⟨(Real.exp_pos _).le,Real.exp_le_one_iff.mpr ?_⟩
    exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr ht.le) (abs_nonneg _)
  | succ j ih => exact stable ih

theorem test_low (ht : 0 < t) (h : t*b ≤ 1/2) (j : ℕ)
    {p : RealVec4} (hp : p ∈ (low b).1) : 1/2 ≤ poly t j p := by
  induction j with
  | zero =>
    apply le_trans _ (Real.add_one_le_exp (-t * |p 0|))
    linarith [mul_le_mul_of_nonneg_left (show |p 0| ≤ b from hp) ht.le]
  | succ j ih => exact ih.trans (upper ih (test_range ht j p).2)

theorem test_one (ht : 0 < t) (j : ℕ) (p : RealVec4) : ‖test t j p‖ ≤ 1 := by
  have h := test_range ht j p
  rw [test,Complex.norm_real,Real.norm_of_nonneg h.1]
  exact h.2

theorem test_bound (ht : 0 < t) (j : ℕ) : IsBddMeasurableFun (test t j) :=
  ⟨test_meas _ _,1,test_one ht j⟩

theorem test_rec (t : ℝ) (j : ℕ) (p : RealVec4) :
    test t (j+1) p = 3 * test t j p ^ 2 + (-2) * test t j p ^ 3 := by
  simp only [test,poly,cubic]
  push_cast
  ring

#print axioms test_range
#print axioms test_low
#print axioms test_bound
#print axioms test_rec
end StressCharge.Wightman

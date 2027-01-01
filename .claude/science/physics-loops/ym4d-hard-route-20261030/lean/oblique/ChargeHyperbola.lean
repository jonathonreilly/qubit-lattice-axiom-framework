import ChargeSeparation

/-! Translation on a complex hyperbola in one spatial direction. The
two nonnegative light-cone coordinates are extended off the forward
cone to keep multipliers bounded where the spectral measure is zero. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus

def longitudinal (p : RealVec4) : ℝ := max (-|p 0|) (min (p 1) |p 0|)

theorem axis_bound (p : RealVec4) : |longitudinal p| ≤ |p 0| := by
  rw [abs_le]
  exact ⟨le_max_left _ _,max_le (neg_le_self (abs_nonneg _)) (min_le_right _ _)⟩

theorem on_cone {p : RealVec4} (h : p ∈ closedFutureCone) :
    |p 0| = p 0 ∧ longitudinal p = p 1 := by
  have t : spaceNorm (spacePart p) ≤ p 0 := sub_nonneg.mp h
  have a := (Real.sqrt_nonneg _).trans t
  have b : |p 1| ≤ p 0 := by
    have q : p 1 ^ 2 ≤ ∑ i : Fin 3, spacePart p i ^ 2 :=
      Finset.single_le_sum (f := fun i => spacePart p i ^ 2)
        (fun _ _ => sq_nonneg _) (Finset.mem_univ 0)
    exact (by simpa only [spaceNorm,Real.sqrt_sq_eq_abs] using Real.sqrt_le_sqrt q :
      |p 1| ≤ spaceNorm (spacePart p)).trans t
  rw [longitudinal,abs_of_nonneg a,min_eq_left (abs_le.mp b).2,max_eq_right (abs_le.mp b).1]
  exact ⟨rfl,rfl⟩

def hyper (s : ℝ) (z : ℂ) (p : RealVec4) :=
  Complex.exp (Complex.I * ↑(s/2:ℝ) *
    (z * ↑(|p 0| - longitudinal p) - z⁻¹ * ↑(|p 0| + longitudinal p)))

def slope (z : ℂ) (p : RealVec4) : ℝ :=
  (‖z‖ * (|p 0| - longitudinal p) + ‖z‖⁻¹ * (|p 0| + longitudinal p))/2

theorem slope_pos (z : ℂ) (p : RealVec4) : 0 ≤ slope z p := by
  obtain ⟨l,u⟩ := abs_le.mp (axis_bound p)
  have a : 0 ≤ |p 0| + longitudinal p := by linarith
  have b := sub_nonneg.mpr u
  unfold slope
  positivity

theorem edge_slope {z : ℂ} (h : Edge z) (p : RealVec4) :
    |p 0|/8 ≤ slope z p ∧ slope z p ≤ 8*|p 0| := by
  obtain ⟨l,u⟩ := abs_le.mp (axis_bound p)
  unfold slope
  rcases h with h|h <;> rw [h] <;> constructor <;> linarith

theorem hyper_norm (s : ℝ) (z : ℂ) (p : RealVec4) :
    ‖hyper s z p‖ = Real.exp (-s * angle z * slope z p) := by
  by_cases h : z = 0
  · simp [h,hyper,angle]
  have r := norm_pos_iff.mpr h
  rw [hyper,Complex.norm_exp]
  congr 1
  simp only [Complex.mul_re,Complex.mul_im,Complex.sub_im,Complex.I_re,Complex.I_im,
    Complex.ofReal_re,Complex.ofReal_im,zero_mul,one_mul,sub_zero,
    Complex.inv_im,Complex.normSq_eq_norm_sq,slope,angle]
  field_simp
  ring

theorem at_i (s : ℝ) (p : RealVec4) :
    hyper s Complex.I p = ↑(kernel s p) ∧
    hyper s (-Complex.I) p = ↑(Real.exp (s*|p 0|)) := by
  simp only [hyper,kernel,Complex.ofReal_exp,Complex.inv_I,inv_neg,neg_neg]
  push_cast
  constructor <;> congr 1 <;> ring_nf <;> simp [Complex.I_sq]

#print axioms on_cone
#print axioms edge_slope
#print axioms hyper_norm
#print axioms at_i
end StressCharge.Wightman

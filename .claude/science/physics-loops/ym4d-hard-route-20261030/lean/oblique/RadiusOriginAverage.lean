import RadiusPressurePowers

/-! Left translate one specified link, and average the translated scalar weight while fixing the other factors. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

attribute [local instance] haar_prob
abbrev Edge (N : ℕ) := Site N × Fin 4

def actAt (e : Edge N) (t : G.Carrier) (U : Field G N) : Field G N :=
  fun y i => if (y,i) = e then t * U y i else U y i

omit [NeZero N] in
theorem actAt_cont (e : Edge N) : Continuous (Function.uncurry (actAt e)) := by
  apply continuous_pi
  intro y
  apply continuous_pi
  intro i
  by_cases h : (y,i) = e <;> simp only [Function.uncurry,actAt,h,↓reduceIte] <;> fun_prop

theorem actAt_int (e : Edge N) (t : G.Carrier) (f : Field G N → ℝ) :
    (∫ U, f (actAt e t U) ∂base G N) = ∫ U, f U ∂base G N := by
  let R : Field G N := fun x i => if (x,i) = e then t else 1
  have h : actAt e t = vary (G:=G) R 1 := by
    funext U x i
    simp [vary,Fold.gauge,actAt,R,ite_mul]
  rw [h]
  exact vary_int (G:=G) R 1 f

theorem right_one (x : G.Carrier) :
    (∫ t, oneWeight β (t*x) ∂haar G) = I β := by
  have h (t : G.Carrier) : oneWeight β (t*x) = oneWeight β (x*t) := by
    rw [oneWeight,oneWeight,defect,defect,su_cyclic 2 (by decide)]
  simp_rw [h]
  exact left_one β x

theorem average_step {f h : Field G N → ℝ} (c : Continuous f) (e : Edge N)
    (g : Field G N → G.Carrier)
    (a : ∀ U t, f (actAt e t U) = oneWeight β (t*g U) * h U) :
    (∫ U, f U ∂base G N) = I β * ∫ U, h U ∂base G N := by
  let F := fun t U => f (actAt e t U)
  have b : Continuous (Function.uncurry F) := c.comp (actAt_cont e)
  have s := integral_integral_swap (μ:=haar G) (ν:=base G N) (f:=F)
    (b.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  have r (U) : (∫ t, F t U ∂haar G) = I β * h U := by
    unfold F
    simp_rw [a]
    rw [integral_mul_const,right_one]
  have k (t) : (∫ U, F t U ∂base G N) = ∫ U, f U ∂base G N := actAt_int e t f
  simp only [k,r,integral_const,probReal_univ,one_smul,integral_const_mul] at s
  exact s


#print axioms actAt_cont
#print axioms actAt_int
#print axioms right_one
#print axioms average_step
end Line
end ObliqueWilson.Time.Staple.Radius

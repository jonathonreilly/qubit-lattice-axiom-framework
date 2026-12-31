import WilsonPlaneHalves
import WilsonFourth

/-!
The cost of changing a prediction can use its two input second
moments instead of a pointwise bound on the observable.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

theorem point {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (x t : ℝ) :
    2*(p*x-q*x)*t ≤ (p*(Real.log p - Real.log q)-p+q)*t^2 + 2*(p*(x*x)+q*(x*x)) := by
  have a := Real.sq_sqrt hp.le
  have b := Real.sq_sqrt hq.le
  have c : (Real.sqrt p + Real.sqrt q)^2 ≤ 2*(p+q) := by
    linarith only [a,b,sq_nonneg (Real.sqrt p-Real.sqrt q)]
  linarith only [sq_nonneg ((Real.sqrt p-Real.sqrt q)*t-(Real.sqrt p+Real.sqrt q)*x),
    mul_le_mul_of_nonneg_right c (sq_nonneg x),
    mul_le_mul_of_nonneg_right (hellinger hp hq) (sq_nonneg t),
    congrArg (fun z => z*x*t) a,congrArg (fun z => z*x*t) b]

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [OpensMeasurableSpace X] (ν : Measure X) [IsFiniteMeasure ν]
  (p q : X → ℝ) (cp : Continuous p) (cq : Continuous q)
  (hp : ∀ y, 0 < p y) (hq : ∀ y, 0 < q y)
  (np : ∫ y, p y ∂ν = 1) (nq : ∫ y, q y ∂ν = 1)

include cp cq hp hq np nq

theorem nonneg :
    0 ≤ ∫ y, p y * (Real.log (p y) - Real.log (q y)) ∂ν := by
  have h := cp.mul ((cp.log fun y => (hp y).ne').sub (cq.log fun y => (hq y).ne'))
  have a := integral_mono ((integrable ν cp).sub' (integrable ν cq)) (integrable ν h)
    (fun y => show p y - q y ≤ p y * (Real.log (p y) - Real.log (q y)) by
      linarith only [hellinger (hp y) (hq y),sq_nonneg (Real.sqrt (p y)-Real.sqrt (q y))])
  rw [integral_sub (integrable ν cp) (integrable ν cq),np,nq,sub_self] at a
  exact a

theorem comparison (x : X → ℝ) (cx : Continuous x) :
    ((∫ y, p y*x y ∂ν) - ∫ y, q y*x y ∂ν)^2 ≤
      (∫ y, p y * (Real.log (p y) - Real.log (q y)) ∂ν) *
        (2*((∫ y, p y*(x y*x y) ∂ν) + ∫ y, q y*(x y*x y) ∂ν)) := by
  apply Orbit.quad (nonneg ν p q cp cq hp hq np nq)
  intro t
  have v := integrable ν (cp.mul ((cp.log fun y => (hp y).ne').sub (cq.log fun y => (hq y).ne')))
  have a := integrable ν (cp.mul cx)
  have b := integrable ν (cq.mul cx)
  have s := integrable ν (cp.mul (cx.mul cx))
  have z := integrable ν (cq.mul (cx.mul cx))
  have g := (((a.sub' b).const_mul 2).mul_const t)
  have j := (((v.sub' (integrable ν cp)).add (integrable ν cq)).mul_const (t^2))
  have k := ((s.add z).const_mul 2)
  have y := integral_mono g (j.add k) (fun i => point (hp i) (hq i) (x i) t)
  simp only [Pi.add_apply] at y j k
  rw [integral_add j k,integral_mul_const,integral_mul_const,integral_const_mul,
    integral_const_mul,integral_sub a b,integral_add s z,
    integral_add (v.sub' (integrable ν cp)) (integrable ν cq),integral_sub v (integrable ν cp),
    np,nq] at y
  simp only [Pi.mul_apply,Pi.sub_apply] at y
  linarith only [y]

#print axioms point
#print axioms nonneg
#print axioms comparison
end ObliqueWilson.Time.SlabEnergy

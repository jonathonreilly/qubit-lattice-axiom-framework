import WilsonTimeAngular

/-!
The three signed tests can be smooth functions supported inside
a compact annulus. Their combined heat weight has positive integral.
-/
noncomputable section
open MeasureTheory Filter Topology
open scoped ContDiff
namespace ObliqueWilson.Time.Angular

def Test (f : X → ℝ) :=
  ContDiff ℝ ∞ f ∧ HasCompactSupport f ∧
    ∀ x, f x ≠ 0 → 1/4 < S x ∧ S x < 1

structure Window where
  f : X → ℝ
  admissible : Test f
  nonneg : ∀ x, 0 ≤ f x
  peak : f center = 1

theorem smooth : ContDiff ℝ ∞ S := by unfold S; fun_prop

theorem cofactor (i : Fin 3) : ContDiff ℝ ∞ (fun x => c x i) := by
  have g (j : Fin 3) : ContDiff ℝ ∞ (fun x => p x j) := by unfold p u; fun_prop
  have l (j : Fin 3) : ContDiff ℝ ∞ (fun x => d x j) := by
    exact smooth.mul (smooth.sub (by unfold w; fun_prop))
  fin_cases i
  · exact ((g 1).mul (l 2)).sub ((g 2).mul (l 1))
  · exact ((g 2).mul (l 0)).sub ((g 0).mul (l 2))
  · exact ((g 0).mul (l 1)).sub ((g 1).mul (l 0))

theorem determinant : ContDiff ℝ ∞ D := by
  unfold D
  exact ContDiff.sum fun i _ => cofactor i

theorem exists_window : Nonempty Window := by
  have a : 1/4 < S center := by rw [key.1]; norm_num
  have b : S center < 1 := by rw [key.1]; norm_num
  have h : {x | 1/4 < S x ∧ S x < 1} ∈ 𝓝 center :=
    smooth.continuous.continuousAt.preimage_mem_nhds (Ioo_mem_nhds a b)
  obtain ⟨r,rp,h⟩ := Metric.mem_nhds_iff.mp h
  let g : ContDiffBump center := ⟨r/2,r,by positivity,by linarith⟩
  refine ⟨⟨g,⟨g.contDiff,g.hasCompactSupport,?_⟩,fun _ => g.nonneg,?_⟩⟩
  · intro x xg
    have u : x ∈ Function.support g := xg
    rw [g.support_eq] at u
    exact h u
  exact g.one_of_mem_closedBall (Metric.mem_closedBall_self g.rIn_pos.le)

variable (L : Window)

def test (i : Fin 3) (x : X) := L.f x * coeff x i
def weight (x : X) := L.f x * D x^2
def mass := ∫ x, weight L x

theorem admissible (i : Fin 3) : Test (test L i) := by
  refine ⟨L.admissible.1.mul (determinant.neg.mul (cofactor i)),
    L.admissible.2.1.mul_right,?_⟩
  exact fun x h => L.admissible.2.2 x (left_ne_zero_of_mul h)

theorem cont : Continuous (weight L) :=
  L.admissible.1.continuous.mul (determinant.continuous.pow 2)

theorem finite : Integrable (weight L) :=
  (cont L).integrable_of_hasCompactSupport L.admissible.2.1.mul_right

theorem nonnegative (x : X) : 0 ≤ weight L x := mul_nonneg (L.nonneg x) (sq_nonneg _)

theorem positive : 0 < mass L :=
  integral_pos_of_integrable_nonneg_nonzero (x:=center) (cont L) (finite L) (nonnegative L)
    (by rw [weight,L.peak,one_mul]; exact pow_ne_zero _ key.2)

#print axioms exists_window
#print axioms admissible
#print axioms positive
end ObliqueWilson.Time.Angular

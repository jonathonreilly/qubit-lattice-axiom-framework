import ObliqueTrace
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-!
A bound for a translated ring of pairs X. Each X may be signed.
There is no independence assumption. Only the upper tail is truncated.
-/
noncomputable section
open Real MeasureTheory
open scoped RealInnerProductSpace
namespace Oblique

variable {m : ℕ}

theorem one_factor {x : ℝ} (h : x ≤ 1/2) :
    exp (-x - 2*x^2) ≤ 1-x := by
  have p : 0 < 1-x := by linarith
  rw [show -x - 2*x^2 = -(x+2*x^2) by ring,exp_neg,
    inv_le_iff_one_le_mul₀ (exp_pos _)]
  have b := mul_le_mul_of_nonneg_left (add_one_le_exp (x+2*x^2)) p.le
  linarith only [b, mul_nonneg (sq_nonneg x) (show 0 ≤ 1-2*x by linarith)]

def cost (s x : ℝ) := -(s*x) - 2*(s*x)^2

def tilt {Ω : Type*} (X : Fin m → Ω → ℝ) (s : ℝ) (ω : Ω) :=
  ∏ i, (1-s*X i ω)

theorem tangent_ring {Ω : Type*} (X : Fin m → Ω → ℝ) (s a : ℝ) (ω : Ω)
    (h : ∀ i, s*X i ω ≤ 1/2) :
    exp a * ((∑ i, cost s (X i ω)) - a + 1) ≤ tilt X s ω := by
  refine (mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos a).le).trans ?_
  rw [← exp_add,add_sub_cancel,exp_sum]
  exact Finset.prod_le_prod (fun _ _ => (exp_pos _).le) (fun i _ => one_factor (h i))

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {s u v : ℝ} {X : Fin m → Ω → ℝ}

structure RingLaw (μ : Measure Ω) (X : Fin m → Ω → ℝ) (s u v : ℝ) : Prop where
  mean : ∀ i, ∫ ω, X i ω ∂μ = u
  second : ∀ i, ∫ ω, X i ω ^ 2 ∂μ = v
  finite : ∀ i, Integrable (X i) μ
  square : ∀ i, Integrable (fun ω => X i ω ^ 2) μ
  product : Integrable (tilt X s) μ
  cap : ∀ᵐ ω ∂μ, ∀ i, s*X i ω ≤ 1/2

theorem lower (h : RingLaw μ X s u v) :
    exp (m * (-(s*u) - 2*s^2*v)) ≤ ∫ ω, tilt X s ω ∂μ := by
  let a : ℝ := m * (-(s*u) - 2*s^2*v)
  let Y (i : Fin m) (ω : Ω) := cost s (X i ω)
  have yc (i : Fin m) : Y i =
      fun ω => -(s * X i ω) - 2*s^2 * (X i ω ^ 2) := by
    funext ω
    unfold Y cost
    ring
  have fi (i : Fin m) : Integrable (Y i) μ := by
    rw [yc]
    exact ((h.finite i).const_mul _).neg.sub ((h.square i).const_mul _)
  have ey (i : Fin m) : ∫ ω, Y i ω ∂μ = -(s*u) - 2*s^2*v := by
    rw [yc, integral_sub (f := fun ω => -(s * X i ω))
        ((h.finite i).const_mul s).neg ((h.square i).const_mul (2*s^2)),
        integral_neg,integral_const_mul,integral_const_mul,h.mean,h.second]
  have ff : Integrable (fun ω => ∑ i, Y i ω) μ :=
    integrable_finsetSum _ (fun i _ => fi i)
  have sum : ∫ ω, ∑ i, Y i ω ∂μ = a := by
    rw [integral_finsetSum _ (fun i _ => fi i)]
    simp [ey,a]
    ring
  have b := integral_mono_ae
    (((ff.sub (integrable_const a)).add (integrable_const 1)).const_mul (exp a))
    h.product (h.cap.mono fun ω hw => tangent_ring X s a ω hw)
  simp only [Pi.add_apply, Pi.sub_apply] at b
  rw [integral_const_mul,integral_add (f := fun ω => (∑ i, Y i ω) - a)
      (ff.sub (integrable_const a)) (integrable_const (1:ℝ)),
      integral_sub ff (integrable_const a),sum] at b
  simpa [a] using b

/-- The two inputs equating cyclic integrals to spectral sums are
separate from the sign estimate. R and Q are in straight partition units. -/
theorem reflected {I K J H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (T : Block I H m) (B : Block K H m) (f : HilbertBasis J ℝ H)
    (hs : 0 ≤ s) (law : RingLaw μ X s u v) (r : J → ℝ)
    (S : H → H) (iso : ∀ x, ‖S x‖ = ‖x‖)
    (eig : ∀ j, T.op (f j) - s • B.op (f j) = r j • f j)
    (sew : HasSum (fun j => r j ^ m * ⟪f j,S (f j)⟫) (∫ ω, tilt X s ω ∂μ))
    {R Q : ℝ} (bare : T.tr ≤ R) (marked : B.tr ≤ Q) :
    -(m:ℝ)*s*u ≤ log (R + s^m * Q) + 2*m*s^2*v := by
  have b := (lower law).trans ((trace_bound T B f hs r S iso eig sew).trans
    (add_le_add bare (mul_le_mul_of_nonneg_left marked (pow_nonneg hs _))))
  have p := lt_of_lt_of_le (exp_pos _) b
  linarith only [(le_log_iff_exp_le p).mpr b]

#print axioms one_factor
#print axioms lower
#print axioms reflected
end Oblique

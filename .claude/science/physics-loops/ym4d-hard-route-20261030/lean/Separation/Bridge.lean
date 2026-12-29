import Reflection
import Threshold
import Weights

/-! The test uses only the finitely many correlations in reading k and
one separated diagonal comparison. In this file n denotes a power,
N+1 denotes the half period. -/

open MeasureTheory Filter Topology Set
namespace Separation
noncomputable section

variable {N : ℕ → ℕ} {F V : ℕ → ℕ → ℝ} {f : ℕ → ℝ} {B D : ℝ}

theorem Polar.mirrors {n : ℕ} {v c : ℕ → ℝ}
    (h : Polar n (rest v) (rest c)) : Mirrors v c (n+1) := by
  have a : |c (n+1)| ≤ v (n+1) := h.test 0 n (by omega)
  refine ⟨(abs_nonneg _).trans a, ?_, ?_⟩
  · intro i hi e
    cases n with
    | zero => omega
    | succ n =>
      have eq : i = n+1 := by omega
      subst i
      exact h.dec n le_rfl
  · intro i hi hin
    cases i with
    | zero => omega
    | succ i => exact h.test 1 i (by omega)

theorem finiteUpper (size : Tendsto N atTop atTop)
    (hp : ∀ᶠ j in atTop, Polar (N j) (rest (V j)) (rest (F j)) ∧ V j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i)))
    (hl : Tendsto (axial f) atTop (𝓝 D)) (k : ℕ) :
    D ≤ reading k f + 2*B/4^k := by
  have ns : Tendsto (fun j => N j + 1) atTop atTop := by
    refine tendsto_atTop.2 fun k => ?_
    filter_upwards [size.eventually (eventually_ge_atTop k)] with j hj
    exact hj.trans (Nat.le_succ _)
  have mm := movingLimit (W := V) (B := B) ns
    (hp.mono fun j hj => ⟨hj.1.mirrors,hj.2⟩) h hl
  have rf : Tendsto (fun j => reading k (F j)) atTop (𝓝 (reading k f)) :=
    (h 0).sub (fastLimit k (F := fun j => rest (F j)) (f := rest f) (fun i => h (i+1)))
  have bound : (4:ℝ)^k * |D - reading k f| ≤ 2*B := by
    apply le_of_tendsto ((mm.sub rf).abs.const_mul ((4:ℝ)^k))
    filter_upwards [hp,size.eventually (eventually_ge_atTop k)] with j hj hn
    exact (accelerated hj.1 k hn).trans (by linarith [hj.2])
  have x : D - reading k f ≤ 2*B/4^k := by
    refine (le_abs_self _).trans ((le_div_iff₀ (by positivity : 0 < (4:ℝ)^k)).mpr ?_)
    rwa [mul_comm]
  linarith

theorem finiteTest (μ : Measure ℝ) [IsLocallyFiniteMeasure μ]
    {W : ℝ → ℝ} {Spec : Set ℝ} {A C p z ε : ℝ} {l d n k : ℕ}
    (hA : 0 ≤ A) (hp : 1 ≤ p) (hz : 1 ≤ z) (he : 0 < ε)
    (hc : C ≤ ε*z) (hn : 8*(l+1)+1+d ≤ n)
    (vt : VT W Spec n ε)
    (growth : ∀ E, 0 < E → W E ≤ C * (1+E)^d)
    (shell : ∀ E, 0 < E → W E ≤ A * E^6 * light μ E)
    (hi : Integrable (kernel p (z^(2*l))) μ)
    (primary : (∫ s, kernel p (z^(2*l)) s ∂μ) ≤ z^(2*l) * D)
    (size : Tendsto N atTop atTop)
    (polar : ∀ᶠ j in atTop, Polar (N j) (rest (V j)) (rest (F j)) ∧ V j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i)))
    (hl : Tendsto (axial f) atTop (𝓝 D))
    (test : A * z^(4*l+2) * Real.exp (1+z^(2*l)*p) *
      (reading k f + 2*B/4^k) ≤ ε * p^4) :
    ∀ E ∈ Spec, 0 < E → (2*z^(l+1))⁻¹ ≤ E := by
  apply oneScale μ hA hp hz he hc hn vt growth shell hi primary
  have z0 : 0 < z := by linarith
  exact (mul_le_mul_of_nonneg_left (finiteUpper size polar h hl k) (by positivity)).trans test

#print axioms finiteUpper
#print axioms finiteTest
end
end Separation

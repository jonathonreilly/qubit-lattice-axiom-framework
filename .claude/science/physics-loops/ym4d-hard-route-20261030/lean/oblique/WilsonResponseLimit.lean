import WilsonResponsePath

/-! Decay of the relative second moment estimate with varying coupling. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave
open Filter Topology

def lengthRatio (β : ℝ) (n : ℕ) := ((n / 25 : ℕ) : ℝ) / (3 * scale β ^ 2)

theorem exponential (β : ℝ) (n : ℕ) :
    factor β ^ (n / 25) ≤ Real.exp (-lengthRatio β n) := by
  have h := scale_pos β
  have e : gapStep β = 1/scale β := by change 1-(1-1/scale β) = _; ring
  have a : factor β ≤ Real.exp (-(1/(3*scale β^2))) := by
    rw [factor,e]
    apply le_trans _ (Real.add_one_le_exp _)
    field_simp
    linarith
  apply (pow_le_pow_left₀ (factor_bounds β).1 a (n/25)).trans_eq
  rw [← Real.exp_nat_mul,lengthRatio]
  congr 1
  ring

theorem attenuation {ι : Type*} {l : Filter ι} {β : ι → ℝ} {n : ι → ℕ}
    (bound : Tendsto (fun i => lengthRatio (β i) (n i)) l atTop) :
    Tendsto (fun i => factor (β i) ^ (n i / 25)) l (𝓝 0) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    (Real.tendsto_exp_atBot.comp (tendsto_neg_atTop_atBot.comp bound))
    (fun i => pow_nonneg (factor_bounds (β i)).1 _) (fun i => exponential (β i) (n i))

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def relative (f g : Obs G N) :=
  test (law G N β) f g ^ 2 / (test (law G N β) f f * test (law G N β) g g)

theorem unit_bound (hn : 2 ≤ N) (xs : List (Site N)) (B : C(Field G N, SU))
    (g : Obs G N) (simple : xs.Nodup)
    (back : ∀ x ∈ xs, ∀ U V, Local.agreeOff x U V → B U = B V)
    (out : ∀ x ∈ xs, ∀ U V, Local.agreeOff x U V → g U = g V) :
    0 ≤ relative β (word xs B) g ∧ relative β (word xs B) g ≤ factor β ^ (xs.length / 25) := by
  let μ := law G N β
  let f := word xs B
  have z := mul_nonneg (show 0 ≤ test μ f f from (Wave.square μ).pos _)
    (show 0 ≤ test μ g g from (Wave.square μ).pos _)
  refine ⟨div_nonneg (sq_nonneg _) z,?_⟩
  unfold relative
  rcases z.eq_or_lt with h|h
  · change _ / (test μ f f * test μ g g) ≤ _
    rw [← h,div_zero]
    exact pow_nonneg (factor_bounds β).1 _
  apply (div_le_iff₀ h).mpr
  have v := perimeter β hn xs B g simple back out
  rw [symmetry _ (word xs B) g]
  simp only [sq] at v ⊢
  exact v

theorem limit {ι : Type*} {l : Filter ι} (n : ι → ℕ) [∀ i, NeZero (n i)]
    (hn : ∀ i, 2 ≤ n i) (b : ι → ℝ) (xs : ∀ i, List (Site (n i)))
    (B : ∀ i, C(Field G (n i), SU)) (g : ∀ i, Obs G (n i))
    (simple : ∀ i, (xs i).Nodup)
    (back : ∀ i, ∀ x ∈ xs i, ∀ U V, Local.agreeOff x U V → B i U = B i V)
    (out : ∀ i, ∀ x ∈ xs i, ∀ U V, Local.agreeOff x U V → g i U = g i V)
    (growth : Tendsto (fun i => lengthRatio (b i) (xs i).length) l atTop) :
    Tendsto (fun i => relative (b i) (word (xs i) (B i)) (g i)) l (𝓝 0) := by
  have a (i) := unit_bound (b i) (hn i) (xs i) (B i) (g i) (simple i) (back i) (out i)
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    (attenuation (n := fun i => (xs i).length) growth) (fun i => (a i).1) (fun i => (a i).2)

#print axioms exponential
#print axioms attenuation
#print axioms unit_bound
#print axioms limit
end ObliqueWilson.Response

import Split
import Sphere
import Weights

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I] {σ : TupleFunctional}
    {p : IsPosSemidef (reflectionForm σ)} {X : PositiveSpan} {k : ℕ}
    {F : I → PositiveSpan} {d : I → ℕ} {u v : ℝ}

def balance (σ : TupleFunctional) (X : PositiveSpan) (k : ℕ) (d : I → ℕ)
    (F : I → PositiveSpan) (u v : ℝ) (z : I → ℂ) :=
  u * blockEnergy σ F k z + v * coeffWeight d (energy σ X k) z

def MarginOn (σ : TupleFunctional) (X : PositiveSpan) (k : ℕ) (d : I → ℕ)
    (F : I → PositiveSpan) (u v : ℝ) :=
  ∀ z, z ≠ 0 → 0 < balance σ X k d F u v z

theorem balance_scale (hr : HasReconstruction σ p) (z : I → ℂ) (c : ℂ) :
    balance σ X k d F u v (c • z) = ‖c‖^2 * balance σ X k d F u v z := by
  rw [balance,balance,block_scale hr,weight_scale]
  ring

theorem balance_drop (hr : HasReconstruction σ p) (hx : 0 < energy σ X k)
    (hb : MarginOn σ X k d F u v) (z : Bool × I → ℂ) (hz : z ≠ 0) :
    0 < u * splitEnergy σ F X k z + v * coeffWeight (raise d) (energy σ X k) z := by
  have hn (a : I → ℂ) : 0 ≤ balance σ X k d F u v a := by
    by_cases ha : a = 0
    · simp [ha,balance,zero_block hr,weight_zero]
    exact (hb a ha).le
  have hh : 0 < balance σ X k d F u v (corner false z) +
      balance σ X k d F u v (corner true z) * energy σ X k := by
    rcases corner_ne hz with h | h
    · exact add_pos_of_pos_of_nonneg (hb _ h) (mul_nonneg (hn _) hx.le)
    exact add_pos_of_nonneg_of_pos (hn _) (mul_pos (hb _ h) hx)
  unfold balance at hh
  rw [splitEnergy,weight_eq]
  linarith only [hh]

theorem next_margin {S : CumulantFamily} {A : DecompositionData} {C : SystemsWithFiveBounds.LimitConstants}
    {b : ∀ x, IsPosSemidef (reflectionForm (A.comp x))}
    (ha : A.IsCanonical (centredOf S)) (hr : ∀ x, HasReconstruction (A.comp x) (b x))
    (hc : ∀ x, SystemsWithFiveBounds.InverseSquareClustering C (A.comp x))
    (hX : ∀ x, ⟪vacuum (A.comp x) (b x),posClass (A.comp x) (b x) X⟫_ℂ = 0)
    (hp : ∀ x, 0 < energy (A.comp x) X k)
    (hb : ∀ x, MarginOn (A.comp x) X k d F u v) :
    ∀ᶠ n in atTop, ∀ x, MarginOn (A.comp x) X k (raise d) (extendFamily F X n) u v := by
  have := ha.compact
  have := ha.metrizable
  let f (n) (x) := balance (A.comp x) X k (raise d) (extendFamily F X n) u v
  have hn := stable_positive Set.univ isClosed_univ (fun _ _ _ => Set.mem_univ _) f
    (fun _ x c z => balance_scale (hr x) z c) (by
      intro x a _ hz m hm y hy w hw
      have he : Tendsto (fun n => energy (A.comp (y n)) X k) atTop (𝓝 (energy (A.comp x) X k)) :=
        ((Complex.continuous_re.comp (barycenter ha (pair X k)).1).tendsto x).comp hy
      exact ⟨_,balance_drop (hr x) (hp x) (hb x) a hz,
        ((split_limit ha hr hc hX F k hm hy hw).const_mul u).add
          ((weight_limit (raise d) he hw).const_mul v)⟩)
  filter_upwards [hn] with n h x a
  exact h x a (Set.mem_univ _)

#print axioms balance_scale
#print axioms balance_drop
#print axioms next_margin
end
end Phase

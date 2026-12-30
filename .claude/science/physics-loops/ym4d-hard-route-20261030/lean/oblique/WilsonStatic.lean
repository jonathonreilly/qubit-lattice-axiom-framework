import WilsonWeakest
import WilsonLogSum

/-!
A static bound. The right hand side uses the fourth moment of
the original prediction and squared positive parts of functions
of the responses alone.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)
variable [IsProbabilityMeasure (law G N β)]

def deficit (K : ℕ → Bool) (b j : ℕ) : Obs G N :=
  let a := weakest d ct β symm K b (2*(j+2)+1)
  ⟨fun U => max 0 (2*(j:ℝ)+4 - ((j:ℝ)+4)^2/32 * (a U * a U)),
    continuous_const.max (continuous_const.sub
      (continuous_const.mul (a.continuous.mul a.continuous)))⟩

def weightAt (K : ℕ → Bool) (b j : ℕ) :=
  let r := deficit d ct β symm K b j
  test (law G N β) r r

def premium (K : ℕ → Bool) (b j : ℕ) :=
  let f := evolve d ct β b j
  test (law G N β) (f*f) (deficit d ct β symm K b j)

theorem premium_sq (K : ℕ → Bool) (b j : ℕ) :
    (premium d ct β symm K b j)^2 ≤
      fourth β (source d ct β b) * weightAt d ct β symm K b j := by
  exact (cs β _ _).trans (mul_le_mul_of_nonneg_right (fourth_evolve d ct β b j)
    ((square _).pos _))

theorem initial (b : ℕ) : (corr d ct β b 0)^2 ≤ fourth β (source d ct β b) := by
  let f := source d ct β b
  let μ := law G N β
  have a : test μ (f*f) 1 = corr d ct β b 0 := by
    simp only [corr,moment,pow_zero,Module.End.one_apply]
    change (∫ U, 1 * (f U * f U) ∂μ) = ∫ U, f U * f U ∂μ
    simp
  have e : test μ 1 1 = 1 := by
    change (∫ _ : Field G N, (1:ℝ) * 1 ∂law G N β) = 1
    simp
  have c := cs β (f*f) 1
  rw [a,e,mul_one] at c
  exact c

include h

theorem cost_step (j : ℕ) :
    ((j:ℝ)+4)^2 * corr d ct β b (2*(j+1)) ≤
      (j:ℝ)^2 * corr d ct β b (2*j) + 4 * premium d ct β symm K b j := by
  let μ := law G N β
  let f := evolve d ct β b j
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let r := deficit d ct β symm K b j
  have left : (2*(j:ℝ)+4) * test μ f f - ((j:ℝ)+4)^2/32 * test μ (a*a*f) f ≤
      premium d ct β symm K b j := by
    rw [symmetry μ (a*a*f) f,← smul_eq_mul (2*(j:ℝ)+4),← smul_eq_mul (((j:ℝ)+4)^2/32),
      ← map_smul,← map_smul,← map_sub]
    unfold premium
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    have e : 2*(j:ℝ)+4 - ((j:ℝ)+4)^2/32 * (a U * a U) ≤ r U := le_max_right _ _
    simp only [ContinuousMap.mul_apply,ContinuousMap.smul_apply,ContinuousMap.sub_apply,smul_eq_mul]
    linarith only [mul_le_mul_of_nonneg_right e (sq_nonneg (f U))]
  have p : test μ f f = corr d ct β b (2*j) := by
    rw [two_mul]; exact corr_pair d ct β b h.pos j j
  rw [p] at left
  have v := step d ct β h symm j
  dsimp only at v
  linarith only [left,mul_le_mul_of_nonneg_left v (sq_nonneg ((j:ℝ)+4))]

theorem static_bound (m : ℕ) (mp : 0 < m) :
    (∑ j ∈ range (4^m), count 4 j * corr d ct β b j)^2 ≤
      4096^2 * m * fourth β (source d ct β b) *
        (1 + ∑ j ∈ range (4^m), ((j:ℝ)+4)^5 * weightAt d ct β symm K b j) :=
  static_sum _ _ _ m mp ((square _).pos _) (corr_nn d ct β b h.pos) (corr_anti d ct β b h.pos)
    (initial d ct β b) (cost_step d ct β h symm) (fun _ => (square _).pos _)
    (premium_sq d ct β symm K b)

#print axioms cost_step
#print axioms static_bound
end Orbit
end ObliqueWilson.Wave

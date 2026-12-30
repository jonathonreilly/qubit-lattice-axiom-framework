import WilsonAggregate

/-!
Tail test without an update count in the bound. A field gets charged
up to its last failure of a cut estimate. The eighth moment of any
continuous majorant of this index suffices.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

variable {K : ℕ → Bool} {b : ℕ} (symm : SymmTrace G)

/-- The increment at step j can be positive only if some cut among
the first 2j+5 has a small margin. T is a continuous upper bound
on j+4 in this case. -/
def covers (K : ℕ → Bool) (b n : ℕ) (T : Obs G N) : Prop :=
  ∀ U, ∀ j < n, T U < (j:ℝ)+4 → ∀ i ≤ 2*j+4,
    64 ≤ ((j:ℝ)+4) * (1 - q d β K b i U ^ 2)^2

private theorem sum_before (r : ℕ → ℝ) (n : ℕ) (t : ℝ) (tp : 0 ≤ t)
    (upper : ∀ j < n, r j ≤ 2*((j:ℝ)+4)^3)
    (stop : ∀ j < n, t < (j:ℝ)+4 → r j = 0) :
    (∑ j ∈ range n, r j) ≤ 2*t^4 := by
  have step (k : ℕ) (hk : k ≤ n) :
      (∑ j ∈ range k, r j) ≤ 2 * min t ((k:ℝ)+3)^4 := by
    induction k with
    | zero => simp only [sum_range_zero]; positivity
    | succ k ih =>
      rw [sum_range_succ,Nat.cast_succ,show (k:ℝ)+1+3 = k+4 by ring]
      have old := ih (by omega)
      rcases lt_or_ge t ((k:ℝ)+4) with small|large
      · rw [stop k hk small,add_zero,min_eq_left small.le]
        exact old.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀
          (le_min tp (by positivity)) (min_le_left _ _) 4) (by norm_num))
      · rw [min_eq_right large]
        rw [min_eq_right (show (k:ℝ)+3 ≤ t by linarith)] at old
        linarith only [old,upper k hk,Nat.cast_nonneg (α := ℝ) k,
          sq_nonneg (k:ℝ),show 0 ≤ (k:ℝ)^3 by positivity]
  exact (step n le_rfl).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (le_min tp (by positivity)) (min_le_left _ _) 4) (by norm_num))

omit [SecondCountableTopology G.Carrier] in
private theorem margin_sq (U : Field G N) (j k : ℕ) (l : 64 ≤ (j:ℝ)+4)
    (a : ∀ i < k, 64 ≤ ((j:ℝ)+4) * (1 - q d β K b i U ^ 2)^2) :
    64 ≤ ((j:ℝ)+4) * margin d β K b k U ^ 2 := by
  induction k with
  | zero => simpa [margin] using l
  | succ k ih =>
    simp only [margin]
    rcases le_total (margin d β K b k U) (1 - q d β K b k U ^ 2) with p|p
    · rw [min_eq_left p]; exact ih fun i hi => a i (by omega)
    · rw [min_eq_right p]; exact a k (Nat.lt_succ_self k)

theorem total_le {n : ℕ} {T : Obs G N} (tp : ∀ U, 64 ≤ T U)
    (h : covers d β K b n T) (U : Field G N) :
    (∑ j ∈ range n, chargeAt d ct β symm K b j) U ≤ 2 * (T U)^4 := by
  rw [ContinuousMap.sum_apply]
  apply sum_before _ _ _ ((by norm_num : (0:ℝ) ≤ 64).trans (tp U))
  · intro j _
    let a := weakest d ct β symm K b (2*(j+2)+1) U
    let k := (j:ℝ)+4
    have kp : 0 ≤ k := by dsimp [k]; positivity
    have p : max 0 (2*(j:ℝ)+4 - k^2/32 * (a*a)) ≤ 2*k := by
      apply max_le (by positivity)
      have z : 0 ≤ k^2/32 * (a*a) := mul_nonneg (by positivity) (mul_self_nonneg _)
      dsimp only [k] at *
      linarith only [z]
    change k^2 * _ ≤ 2*k^3
    exact (mul_le_mul_of_nonneg_left p (sq_nonneg k)).trans (le_of_eq (by ring))
  · intro j hj small
    have a := margin_sq d β (K := K) (b := b) U j (2*(j+2)+1)
      ((tp U).trans small.le) (fun i hi => h U j hj small i (by omega))
    let z := margin d β K b (2*(j+2)+1) U
    have v : 2*(j:ℝ)+4 - ((j:ℝ)+4)^2/32 * (z*z) ≤ 0 := by
      unfold z
      linarith only [mul_le_mul_of_nonneg_left a (by positivity : 0 ≤ (j:ℝ)+4)]
    change ((j:ℝ)+4)^2 * max 0 (2*(j:ℝ)+4 - ((j:ℝ)+4)^2/32 * (z*z)) = 0
    rw [max_eq_left v,mul_zero]

variable [IsProbabilityMeasure (law G N β)]

theorem last_cost {n : ℕ} {T : Obs G N} (tp : ∀ U, 64 ≤ T U)
    (h : covers d β K b n T) :
    aggregate d ct β symm K b n ≤ 4 * ∫ U, T U ^ 8 ∂law G N β := by
  let μ := law G N β
  let s := ∑ j ∈ range n, chargeAt d ct β symm K b j
  let P := project d (walls b 0) ct β
  have eq : test μ (P s) (P s) = test μ (P s) s :=
    project_test d _ ct β s _ (project_kept d _ ct β _)
  have l : test μ (P s) (P s) ≤ test μ s s := min_square μ s (P s) eq.symm
  rw [aggregate,formAt,compress,pow_zero,one_mul,symmetry,← eq]
  apply l.trans
  rw [← integral_const_mul]
  apply integral_mono (mul_int μ s s) (((T.continuous.pow 8).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)).const_mul 4)
  intro U
  have sp : 0 ≤ s U := by
    unfold s
    rw [ContinuousMap.sum_apply]
    exact sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (le_max_left 0 _)
  have a := pow_le_pow_left₀ sp (total_le d ct β symm tp h U) 2
  change s U * s U ≤ 4 * T U ^ 8
  linarith only [a]

#print axioms total_le
#print axioms last_cost
end Orbit
end ObliqueWilson.Wave

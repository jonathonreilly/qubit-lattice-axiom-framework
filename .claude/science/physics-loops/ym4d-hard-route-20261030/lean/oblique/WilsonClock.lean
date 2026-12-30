import WilsonDrift

/-!
An array of multipliers is verified with one application of B=PQP
per multiplier and its square, independently of the source.
The final bill keeps the source inside the initial weighted norm.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

theorem pair_sum (c v : ℕ → ℝ) (cp : ∀ i, 0 ≤ c i) (anti : Antitone c)
    (n : ℕ) (vp : 0 ≤ v n)
    (step : ∀ j < n, count 4 j * c (2*j) + v (j+1) ≤ v j) :
    (∑ j ∈ range n, count 4 j * c j) ≤ 16 * v 0 := by
  have a (m : ℕ) (hm : m ≤ n) :
      (∑ j ∈ range (2*m), count 4 j * c j) + 16 * v m ≤ 16 * v 0 := by
    induction m with
    | zero => simp
    | succ m ih =>
      have e : count 4 (2*m) + count 4 (2*m+1) = 16 * count 4 m := by
        unfold count
        push_cast
        ring
      have l := mul_le_mul_of_nonneg_left
        (anti (show 2*m ≤ 2*m+1 by omega)) (count_nn 4 (2*m+1))
      rw [show 2*(m+1) = 2*m+1+1 by omega,sum_range_succ,sum_range_succ]
      linarith only [l,step m hm,ih (by omega),congrArg (fun x : ℝ => x*c (2*m)) e]
  have l : (∑ j ∈ range n, count 4 j * c j) ≤ ∑ j ∈ range (2*n), count 4 j * c j :=
    sum_le_sum_of_subset_of_nonneg (range_mono (by omega))
      (fun i _ _ => mul_nonneg (count_nn _ _) (cp _))
  exact l.trans ((le_add_of_nonneg_right (mul_nonneg (by norm_num) vp)).trans (a n le_rfl))

variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

def clock (K : ℕ → Bool) (b n : ℕ) (z : ℕ → Obs G N) : Prop :=
  ∀ j < n, Kept d (walls b 0) (z (j+1)) ∧
    (∀ U, z (j+1) (flip d (2*(j+2)*b) U) = z (j+1) U) ∧
    ∀ U, 16 * count 4 j + expense d ct β symm K b (j+2) (z (j+1)) U ≤ 16 * (z j U)^2

variable [IsProbabilityMeasure (law G N β)]

def weightedPower (b : ℕ) (z : Obs G N) (j : ℕ) :=
  let x := z * evolve d ct β b j
  test (law G N β) x x

include h

theorem account {n : ℕ} {z : ℕ → Obs G N} (ok : clock d ct β symm K b n z)
    (j : ℕ) (hj : j < n) :
    count 4 j * corr d ct β b (2*j) + weightedPower d ct β b (z (j+1)) (j+1) ≤
      weightedPower d ct β b (z j) j := by
  let μ := law G N β
  let g := evolve d ct β b j
  let r := expense d ct β symm K b (j+2) (z (j+1))
  let B := compress d ct β b 1
  obtain ⟨k,p,le⟩ := ok j hj
  have odd (U : Field G N) : g (flip d (2*(j+2)*b) U) = -g U := by
    rw [← show g (turn U) = -g U from evolve_odd d ct β symm b j U]
    apply evolve_inside d ct β h.pos j
    intro x hx
    exact if_pos (by rw [show 2*(j+2) = 4+2*j by omega]; exact hx)
  have a := drift d ct β h symm (g := g) (evolve_even d ct β h.pos j) k (j+2)
    (fun U => by simp only [ContinuousMap.mul_apply,p,odd,mul_neg])
  dsimp only at a
  have e : B g = evolve d ct β b (j+1) := by
    unfold B g
    rw [compress,pow_one,Module.End.mul_apply,fixed d ct β (evolve_even d ct β h.pos j)]
    simp only [evolve,pow_succ',Module.End.mul_apply]
  change 16 * test μ (z (j+1) * B g) (z (j+1) * B g) ≤ test μ (g*g) r at a
  rw [e] at a
  have c : test μ g g = corr d ct β b (2*j) := by
    rw [two_mul]; exact corr_pair d ct β b h.pos j j
  have u : test μ (g*g) 1 = test μ g g := by
    change (∫ U, 1 * (g U * g U) ∂μ) = ∫ U, g U * g U ∂μ
    simp
  have v : test μ (g*g) (z j * z j) = weightedPower d ct β b (z j) j := by
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply,g]
    ring
  have m : test μ (g*g) ((16 * count 4 j) • (1 : Obs G N) + r) ≤
      test μ (g*g) ((16:ℝ) • (z j * z j)) := by
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    apply mul_le_mul_of_nonneg_right _ (mul_self_nonneg (g U))
    simpa only [ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul,
      ContinuousMap.one_apply,mul_one,ContinuousMap.mul_apply,sq] using le U
  rw [map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul,u,c,v] at m
  change 16 * weightedPower d ct β b (z (j+1)) (j+1) ≤ test μ (g*g) r at a
  linarith only [a,m]

theorem clock_bound {n : ℕ} {z : ℕ → Obs G N} (ok : clock d ct β symm K b n z) :
    (∑ j ∈ range n, count 4 j * corr d ct β b j) ≤
      16 * weightedPower d ct β b (z 0) 0 :=
  pair_sum _ (fun j => weightedPower d ct β b (z j) j) (corr_nn d ct β b h.pos)
    (corr_anti d ct β b h.pos) n ((square _).pos _) (account d ct β h symm ok)

#print axioms pair_sum
#print axioms account
#print axioms clock_bound
end Orbit
end ObliqueWilson.Wave

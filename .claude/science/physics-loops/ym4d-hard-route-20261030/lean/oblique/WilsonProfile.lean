import WilsonIterate
import WilsonResistance
import WilsonWeighted

/-!
The fourth-order sum is controlled by second-power weights on
the local costs of moving the cut. Only the odd projection of
the current iterate enters the single-step inequality.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (b : ℕ)

def corr (j : ℕ) :=
  moment (sweep d ct β b) (source d ct β b) (test (law G N β) (source d ct β b)) j

theorem corr_eq (bp : 0 < b) (j : ℕ) :
    corr d ct β b j =
      moment (lazyStep (walk d ct β b) (backward d ct β b))
        (source d ct β b) (test (law G N β) (source d ct β b)) j := by
  rw [corr,moment,moment,sweeps d ct β b bp]

theorem corr_anti (bp : 0 < b) : Antitone (corr d ct β b) := by
  intro i j h
  rw [corr_eq d ct β b bp,corr_eq d ct β b bp]
  exact (inverse d ct β b).decreasing _ h

theorem corr_nn (bp : 0 < b) (j : ℕ) : 0 ≤ corr d ct β b j := by
  rw [corr_eq d ct β b bp,(inverse d ct β b).moment_sq]
  exact (square _).pos _

theorem corr_pair (bp : 0 < b) (j k : ℕ) :
    test (law G N β) (evolve d ct β b j) (evolve d ct β b k) = corr d ct β b (j+k) := by
  simp only [evolve,← sweeps d ct β b bp]
  rw [corr_eq d ct β b bp,moment,pow_add,Module.End.mul_apply]
  exact (inverse d ct β b).self.pow j _ _

variable {b} {K : ℕ → Bool} (h : Grid K b) (symm : SymmTrace G)

def price (K : ℕ → Bool) (b j : ℕ) :=
  resistance d ct β K b (evolve d ct β b j) (j+2+1)

include h symm in
theorem pay (j : ℕ) :
    ((j:ℝ)+4)^2 * corr d ct β b (2*(j+1)) ≤
      (j:ℝ)^2 * corr d ct β b (2*j) + 4 * price d ct β K b j := by
  let μ := law G N β
  let f := evolve d ct β b j
  let y := project d (walls b 1) ct β f
  have k := evolve_even d ct β h.pos j
  have q : test μ (f-y) (f-y) = test μ f (f - sweep d ct β b f) := energy d ct β k
  have step : sweep d ct β b f = evolve d ct β b (j+1) := by
    rw [evolve,pow_succ',Module.End.mul_apply]
    rfl
  have p : test μ f f = corr d ct β b (2*j) := by
    rw [two_mul]; exact corr_pair d ct β b h.pos j j
  have r : test μ f (evolve d ct β b (j+1)) = corr d ct β b (2*j+1) := by
    rw [two_mul,add_assoc]; exact corr_pair d ct β b h.pos j (j+1)
  rw [map_sub (test μ f),step,p,r] at q
  have a := one_step d ct β h k symm (evolve_odd d ct β symm b j)
    (j+2) y (project_kept d _ ct β _) (next_inside d ct β h.pos j) (((j:ℝ)+4)/2)
  dsimp only at a
  rw [q,p] at a
  have c := corr_anti d ct β b h.pos (show 2*j+1 ≤ 2*(j+1) by omega)
  unfold price
  linarith only [a,mul_le_mul_of_nonneg_left c (sq_nonneg ((j:ℝ)+4))]

def fees (K : ℕ → Bool) (b n : ℕ) :=
  81 * powerAt d β G (4*b) + 4 * ∑ j ∈ range n, ((j:ℝ)+4)^2 * price d ct β K b j

include h symm in
theorem weighted (n : ℕ) :
    ∑ j ∈ range n, count 4 j * corr d ct β b j ≤ 16 * fees d ct β K b n := by
  have e : corr d ct β b 0 = powerAt d β G (4*b) := by
    simp only [corr,moment,pow_zero,Module.End.one_apply,powerAt,sq]
    rfl
  rw [fees,← e]
  exact fourth_sum _ _ (corr_nn d ct β b h.pos) (corr_anti d ct β b h.pos) n
    (fun j _ => pay d ct β h symm j)

#print axioms corr_pair
#print axioms pay
#print axioms weighted
end ObliqueWilson.Wave

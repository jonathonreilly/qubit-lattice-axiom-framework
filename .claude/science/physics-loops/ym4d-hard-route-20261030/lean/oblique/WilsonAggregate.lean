import WilsonMaximal
import WilsonStatic

/-!
Apply the joint estimate to the actual loss at each Wilson update.
Project the total cost onto the even walls before squaring it.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable [IsProbabilityMeasure (law G N β)]

def chargeAt (symm : SymmTrace G) (K : ℕ → Bool) (b j : ℕ) : Obs G N :=
  ((j:ℝ)+4)^2 • deficit d ct β symm K b j

def aggregate (symm : SymmTrace G) (K : ℕ → Bool) (b n : ℕ) :=
  formAt d ct β b 0 (∑ j ∈ range n, chargeAt d ct β symm K b j)

variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)
include h

theorem charge_sq (n : ℕ) :
    (∑ j ∈ range n, ((j:ℝ)+4)^2 * premium d ct β symm K b j)^2 ≤
      4 * fourth β (source d ct β b) * aggregate d ct β symm K b n := by
  let r := chargeAt d ct β symm K b
  let f := source d ct β b
  let μ := law G N β
  have p (j) : 0 ≤ r j := by
    intro U
    exact mul_nonneg (sq_nonneg _) (le_max_left 0 _)
  have eq (j : ℕ) : compress d ct β b j f = evolve d ct β b j := by
    rw [compress,Module.End.mul_apply,fixed d ct β (source_even d ct β h.pos)]
    rfl
  have cost (j) : test μ (r j) (compress d ct β b j f * compress d ct β b j f) =
      ((j:ℝ)+4)^2 * premium d ct β symm K b j := by
    rw [eq,symmetry]
    exact map_smul (test μ _) _ _
  have a : (∑ j ∈ range n, test μ (r j) (compress d ct β b j f * compress d ct β b j f)) =
      ∑ j ∈ range n, ((j:ℝ)+4)^2 * premium d ct β symm K b j :=
    sum_congr rfl (fun j _ => cost j)
  rw [← a]
  exact maximal d ct β b f r p n

theorem joint_bound (n : ℕ) :
    (∑ j ∈ range n, count 4 j * corr d ct β b j)^2 ≤
      2048^2 * fourth β (source d ct β b) * (1 + aggregate d ct β symm K b n) := by
  let F := fourth β (source d ct β b)
  let C := aggregate d ct β symm K b n
  let x := corr d ct β b 0
  let y := ∑ j ∈ range n, ((j:ℝ)+4)^2 * premium d ct β symm K b j
  have fp : 0 ≤ F := (square _).pos _
  have cp : 0 ≤ C := compress_nn d ct β b 0 _
  have u : x^2 ≤ F := initial d ct β b
  have v : y^2 ≤ 4*F*C := charge_sq d ct β h symm n
  have l := fourth_sum _ _ (corr_nn d ct β b h.pos) (corr_anti d ct β b h.pos) n
    (fun j _ => cost_step d ct β h symm j)
  refine (pow_le_pow_left₀ (sum_nonneg fun i _ => mul_nonneg (count_nn 4 i)
    (corr_nn d ct β b h.pos i)) l 2).trans ?_
  change (16 * (81*x + 4*y))^2 ≤ 2048^2 * F * (1 + C)
  linarith only [u,v,fp,mul_nonneg fp cp,sq_nonneg (81*x - 4*y)]

#print axioms charge_sq
#print axioms joint_bound
end Orbit
end ObliqueWilson.Wave

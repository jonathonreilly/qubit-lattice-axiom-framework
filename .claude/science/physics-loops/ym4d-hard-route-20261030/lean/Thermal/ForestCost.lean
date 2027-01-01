import Thermal.GaugeForest
import Thermal.BoxInformation

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)}

theorem hide_append_down {s : List (Edge R)} (hs : pointsDown s) (l : List (Edge R))
    (hk : StrictAmp k) (hg : endGauge k) :
    hideAll (s ++ l) k = hideAll s k := by
  have he (p : PairFn (Slice R)) (u : List (Edge R)) :
      hideAll (u ++ l) p = hideAll l (hideAll u p) := by
    induction u generalizing p with
    | nil => rfl
    | cons _ _ ih => exact ih _
  rw [he]
  have hf (e : Edge R) : hidden e (hideAll s k) = hideAll s k := by
    apply ContinuousMap.ext
    rintro ⟨x,y⟩
    have ha (g : SU2) : hideAll s k (put e g (x,y)) = hideAll s k (x,y) :=
      (forest_constant hs hg x ((rotateLink e g)⁻¹*y)).trans (forest_constant hs hg x y).symm
    change √(∫ g, hideAll s k (put e g (x,y)) ^ 2 ∂linkHaar) = hideAll s k (x,y)
    simp only [ha,integral_const,probReal_univ,one_smul,
      Real.sqrt_sq (hide_positive s hk (x,y)).le]
  clear he
  induction l with
  | nil => rfl
  | cons e u ih => rw [hideAll,hf,ih]

theorem marginal_gauge (hk : StrictAmp k) (hg : endGauge k) :
    endGauge (lastWeight (marginal k)) := by
  intro x y g
  change marginal k (gaugeAction R (y,g)) = marginal k y
  have he : marginal k (gaugeAction R (y,g)) ^ 2 = marginal k y ^ 2 := by
    rw [marginal_square,marginal_square]
    exact integral_congr_ae (ae_of_all _ fun u => congrArg (fun a : ℝ => a^2) (hg u y g))
  exact (sq_eq_sq₀ (marginal_pos hk _).le (marginal_pos hk _).le).mp he

theorem forest_mutual {s : List (Edge R)} (hs : pointsDown s) (l : List (Edge R))
    (hk : StrictAmp k) (hg : endGauge k) :
    mutualCost (s ++ l) k = mutualCost s k := by
  have hp := last_pos (marginal_pos hk)
  rw [mutualCost,mutualCost,chain_identity _ hk hp,chain_identity _ hk hp,
    hide_append_down hs l hk hg,hide_append_down hs l hp (marginal_gauge hk hg)]

theorem forest_info (β : ℝ) (t : ℕ) {s : List (Edge R)} (hs : pointsDown s)
    (l : List (Edge R)) :
    boundaryInfo β t (s ++ l) = boundaryInfo β t s := by
  rw [boundaryInfo,boundaryInfo,forest_mutual hs l (cylinder_strict β R t)
    (cylinder_endGauge β R t)]

#print axioms hide_append_down
#print axioms marginal_gauge
#print axioms forest_mutual
#print axioms forest_info
end
end GapChain.Thermal

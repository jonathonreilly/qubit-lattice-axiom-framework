import Thermal.TurnKernel

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

theorem turn_put {S : Finset (Edge R)} {e : Edge R} (he : e ∉ S) (g h : SU2)
    (x y : Slice R) :
    put e h (x,turnLine S g * y) = (x,turnLine S g * (put e h (x,y)).2) := by
  refine Prod.ext rfl ?_
  funext j
  by_cases hj : j = e
  · subst j; simp [put,hideAt,rotateLink,turnLine,he]
  simp [put,hideAt,rotateLink,hj]

theorem hidden_mid {S : Finset (Edge R)} {e : Edge R} (he : e ∉ S)
    {g : SU2} {c : ℝ} (hc : 0 < c) {k : PairFn (Slice R)} (hk : StrictAmp k)
    (hm : midpointBound S g c k) : midpointBound S g c (hidden e k) := by
  intro x y
  apply le_of_sq_le_sq _ (mul_pos (mul_pos hc (hidden_pos e hk _)) (hidden_pos e hk _)).le
  rw [mul_pow,mul_pow,hidden_square,hidden_square,hidden_square]
  refine mean_mid (by unfold put; fun_prop) (by unfold put; fun_prop)
    (by unfold put; fun_prop) (fun _ => sq_pos_of_pos (hk _)) fun h => ?_
  rw [turn_put he,turn_put he,← mul_pow,← mul_pow]
  exact pow_le_pow_left₀ (sq_nonneg _) (hm x (put e h (x,y)).2) 2

theorem hide_mid {S : Finset (Edge R)} {s : List (Edge R)} (hs : ∀ e ∈ s, e ∉ S)
    {g : SU2} {c : ℝ} (hc : 0 < c) {k : PairFn (Slice R)} (hk : StrictAmp k)
    (hm : midpointBound S g c k) : midpointBound S g c (hideAll s k) := by
  induction s generalizing k with
  | nil => exact hm
  | cons e s ih =>
    exact ih (fun j hj => hs j (List.mem_cons_of_mem _ hj)) (hidden_pos e hk)
      (hidden_mid (hs e (List.mem_cons_self ..)) hc hk hm)

#print axioms turn_put
#print axioms hidden_mid
#print axioms hide_mid
end
end GapChain.Thermal

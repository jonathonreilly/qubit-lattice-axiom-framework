import Thermal.LiftBlockMean

/-! Compare ordinary covariances with both means evaluated afresh.
Only the replacement error is estimated. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {β : ℝ} {k : ℕ} {A B : Plaquettes N} {f g : C(Config N,ℝ)}

theorem block_joint_error (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1)
    (hg : seesBlock B g) (hg' : ∀ X, |g X| ≤ 1)
    (hs : ∀ p ∈ A, ∀ q ∈ B, ¬faceBox k p q) :
    |wilsonMean β (fun X => f X * g X) -
      wilsonMean β (fun X => localBlock β k A f X * localBlock β k B g X)| ≤
        wilsonMean β (blockBound β k A) +
          (wilsonMean β (blockBound β k A) / 2 + wilsonMean β (blockBound β k B) / 2) := by
  have ha := block_bound_cont β k A
  have hc := block_bound_cont β k B
  have ht : Continuous (fun X => f X * g X) := f.continuous.mul g.continuous
  rw [← mean_preserved β ht,← mean_half,← mean_half,
    ← mean_plus β (ha.div_const 2) (hc.div_const 2),
    ← mean_plus β ha (show Continuous (fun X => blockBound β k A X / 2 +
      blockBound β k B X / 2) from (ha.div_const 2).add (hc.div_const 2))]
  refine mean_diff β (lift_mean_cont β ht) ((local_block_cont ..).mul (local_block_cont ..))
    (ha.add ((ha.div_const 2).add (hc.div_const 2))) (fun X => ?_)
  refine (abs_sub_le _ (liftMean β f X * liftMean β g X) _).trans
    (add_le_add (conditional_bound hb hk hn hf hf' (outside_block hg hs) hg' X) ?_)
  exact (product_delta (local_block_bound β k A hf' X) (block_mean_bound β hg' X)).trans
    (add_le_add (local_block_error hb hk hn hf hf' X) (local_block_error hb hk hn hg hg' X))

theorem local_block_cov (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1)
    (hg : seesBlock B g) (hg' : ∀ X, |g X| ≤ 1)
    (hs : ∀ p ∈ A, ∀ q ∈ B, ¬faceBox k p q) :
    |wilsonCov β f g - wilsonCov β (localBlock β k A f) (localBlock β k B g)| ≤
      (2 * (A.card:ℝ) + B.card) * (8 * Real.exp (-(β*k/4))) := by
  have h₁ := block_joint_error hb hk hn hf hf' hg hg' hs
  have h₂ : |wilsonMean β f * wilsonMean β g -
      wilsonMean β (localBlock β k A f) * wilsonMean β (localBlock β k B g)| ≤
        wilsonMean β (blockBound β k A) / 2 + wilsonMean β (blockBound β k B) / 2 :=
    (product_delta (mean_bounded β (local_block_cont ..) (local_block_bound β k A hf'))
      (mean_bounded β g.continuous hg')).trans
      (add_le_add (block_mean_error hb hk hn hf hf') (block_mean_error hb hk hn hg hg'))
  rw [cov_means,cov_means,sub_sub_sub_comm]
  refine (abs_sub _ _).trans ((add_le_add h₁ h₂).trans ?_)
  linarith only [block_bound_mean hb k A hN,block_bound_mean hb k B hN]

theorem time_apart (i : Dir)
    (h : ∀ p ∈ A, ∀ q ∈ B, k ≤ cyclicGap (p.1 i) (q.1 i)) :
    ∀ p ∈ A, ∀ q ∈ B, ¬faceBox k p q :=
  fun p hp q hq he => not_lt.mpr (h p hp q hq) (he i)

#print axioms block_joint_error
#print axioms local_block_cov
#print axioms time_apart
end
end GapChain.Thermal

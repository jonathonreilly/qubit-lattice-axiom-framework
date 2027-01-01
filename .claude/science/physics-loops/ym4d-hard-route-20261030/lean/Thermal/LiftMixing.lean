import Thermal.LiftBlockCost

/-! Bound the absolute conditional covariance before averaging over
the background modulo signs. The envelope is independent of both tests. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {k : ℕ} {A : Plaquettes N} {f g : Config N → ℝ}

def conditionalCov (β : ℝ) (f g : Config N → ℝ) (U : Config N) :=
  liftMean β (fun X => f X * g X) U - liftMean β f U * liftMean β g U

def blockBound (β : ℝ) (k : ℕ) (A : Plaquettes N) (U : Config N) :=
  4 * liftMean β (blockPenalty β k A) U

theorem block_bound_nonneg (β : ℝ) (k : ℕ) (A : Plaquettes N) (U : Config N) :
    0 ≤ blockBound β k A U :=
  mul_nonneg (by norm_num) (div_nonneg
    (Finset.sum_nonneg fun _ _ =>
      mul_nonneg (Real.exp_pos _).le (block_penalty_nonneg ..)) (lift_mass_pos _ _).le)

theorem block_penalty_cont (β : ℝ) (k : ℕ) (A : Plaquettes N) :
    Continuous (blockPenalty β k A) :=
  continuous_finsetSum _ fun p _ => penalty_cont β k p

theorem block_bound_cont (β : ℝ) (k : ℕ) (A : Plaquettes N) :
    Continuous (blockBound β k A) :=
  continuous_const.mul (lift_mean_cont β (block_penalty_cont ..))

theorem block_bound_mean (hb : 64 ≤ β) (k : ℕ) (A : Plaquettes N)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) :
    wilsonMean β (blockBound β k A) ≤ A.card * (8 * Real.exp (-(β*k/4))) := by
  have hi (p : Site N × Plane) : Integrable (fun U => density β U * defectPenalty β k p U)
      (haar N) := ((Continuous.rexp (continuous_const.mul (continuous_action _))).mul
        (penalty_cont ..)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have he : wilsonMean β (blockBound β k A) =
      4 * wilsonMean β (liftMean β (blockPenalty β k A)) := by
    simp only [blockBound,wilsonMean,mul_left_comm (density β _) (4:ℝ),integral_const_mul,
      mul_div_assoc]
  rw [he,mean_preserved β (block_penalty_cont ..)]
  have hh : wilsonMean β (blockPenalty β k A) = ∑ p ∈ A, wilsonMean β (defectPenalty β k p) := by
    simp only [wilsonMean,blockPenalty,Finset.mul_sum]
    rw [integral_finsetSum _ (fun p _ => hi p),Finset.sum_div]
  rw [hh]
  refine (mul_le_mul_of_nonneg_left (Finset.sum_le_sum
    (fun p (_ : p ∈ A) => penalty_mean hb k p hN)) (by norm_num : (0:ℝ) ≤ 4)).trans ?_
  rw [Finset.sum_const,nsmul_eq_mul]
  exact le_of_eq (by ring)

theorem conditional_bound (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1)
    (hg : seesOutside k A g) (hg' : ∀ X, |g X| ≤ 1) (U : Config N) :
    |conditionalCov β f g U| ≤ blockBound β k A U := by
  have he := block_compare hb hk hn hf hf' hg hg'
    (U := U) (V := U) (fun _ _ _ _ => rfl)
  unfold conditionalCov blockBound
  linarith only [he]

theorem dominate_mean {F G : Config N → ℝ} (β : ℝ)
    (hf : Continuous F) (hg : Continuous G) (h : ∀ U, F U ≤ G U) :
    wilsonMean β F ≤ wilsonMean β G := by
  have hd : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  exact div_le_div_of_nonneg_right (integral_mono
    ((hd.mul hf).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((hd.mul hg).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun U => mul_le_mul_of_nonneg_left (h U) (Real.exp_pos _).le)) (partition_pos β N).le

theorem conditional_mixing (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (hf : seesBlock A f) (hf' : ∀ X, |f X| ≤ 1) (cf : Continuous f)
    (hg : seesOutside k A g) (hg' : ∀ X, |g X| ≤ 1) (cg : Continuous g) :
    wilsonMean β (fun U => |conditionalCov β f g U|) ≤
      A.card * (8 * Real.exp (-(β*k/4))) := by
  have hc : Continuous (conditionalCov β f g) := (lift_mean_cont β (cf.mul cg)).sub
    ((lift_mean_cont β cf).mul (lift_mean_cont β cg))
  exact (dominate_mean β hc.abs (block_bound_cont ..)
    (conditional_bound hb hk hn hf hf' hg hg')).trans (block_bound_mean hb k A hN)

#print axioms block_bound_nonneg
#print axioms block_penalty_cont
#print axioms block_bound_cont
#print axioms block_bound_mean
#print axioms conditional_bound
#print axioms dominate_mean
#print axioms conditional_mixing
end
end GapChain.Thermal

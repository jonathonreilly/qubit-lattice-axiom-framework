import Thermal.Marginal

/-! Stability under changes of a single final link. The factor
is independent of time, side and the number of hidden links. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {β : ℝ} {k : PairFn (Slice R)}

def LinkStable (β : ℝ) (k : PairFn (Slice R)) :=
  ∀ (e : Edge R) (x y v : Slice R), (∀ f, f ≠ e → v f = y f) →
    k (x,y) ≤ Real.exp (6*β) * k (x,v)

theorem temporal_last (e : Edge R) {y v : Slice R}
    (h : ∀ f, f ≠ e → v f = y f) (x : Slice R) :
    temporalAction (x,v) ≤ temporalAction (x,y) + 2 := by
  have he : ∑ f : Edge R, (if f = e then 2 else 0:ℝ) = 2 := by simp
  rw [temporalAction,temporalAction,← he,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun f _ => ?_
  by_cases hf : f = e
  · rw [if_pos hf]
    exact trace_move _ _
  · simp only [if_neg hf,add_zero,h f hf,le_refl]

theorem kernel_stable (hb : 0 ≤ β) : LinkStable β (transferKernel β R) := by
  intro e x y v h
  let a := gaugeAction R
  let w := halfWeight β R
  let b := temporal β R
  change (w x * w y * ∫ g, b (x,a (y,g)) ∂gaugeHaar R) ≤
    _ * (w x * w v * ∫ g, b (x,a (v,g)) ∂gaugeHaar R)
  rw [← integral_const_mul,← integral_const_mul,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun g => ?_
  have hg : ∀ f, f ≠ e → a (v,g) f = a (y,g) f :=
    fun f hf => by simp only [a,gaugeAction,ContinuousMap.coe_mk,h f hf]
  simp only [w,b,temporal,halfWeight,ContinuousMap.coe_mk,← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (spatial_single e h) hb,
    mul_le_mul_of_nonneg_left (temporal_last e hg x) hb]

theorem cylinder_stable (hb : 0 ≤ β) (t : ℕ) : LinkStable β (cylinder β R t) := by
  cases t with
  | zero => exact kernel_stable hb
  | succ t =>
    intro e x y v h
    rw [cylinder_succ,cylinder_succ,← integral_const_mul]
    refine integral_mono (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _))
      (Continuous.integrable_of_hasCompactSupport (by fun_prop)
        (HasCompactSupport.of_compactSpace _)) fun u => ?_
    exact (mul_le_mul_of_nonneg_left (kernel_stable hb e u y v h)
      (cylinder_pos β t x u)).trans_eq (by ring)

theorem marginal_stable (hk : StrictAmp k) (hs : LinkStable β k) :
    LinkStable β (lastWeight (marginal k)) := by
  intro e x y v h
  change marginal k y ≤ Real.exp (6*β) * marginal k v
  apply (sq_le_sq₀ (marginal_pos hk y).le (mul_pos (Real.exp_pos _) (marginal_pos hk v)).le).mp
  rw [mul_pow,marginal_square,marginal_square,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun u => ?_
  rw [← mul_pow]
  exact pow_le_pow_left₀ (hk _).le (hs e u y v h) _

theorem hidden_stable (f : Edge R) (hk : StrictAmp k) (hs : LinkStable β k) :
    LinkStable β (hidden f k) := by
  intro e x y v h
  apply (sq_le_sq₀ (hidden_pos f hk _).le (mul_pos (Real.exp_pos _) (hidden_pos f hk _)).le).mp
  rw [mul_pow,hidden_square,hidden_square,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by unfold put; fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun g => ?_
  rw [← mul_pow]
  exact pow_le_pow_left₀ (hk _).le
    (hs e x ((rotateLink f g)⁻¹*y) ((rotateLink f g)⁻¹*v)
      (fun i hi => by simp only [Pi.mul_apply,h i hi])) _

theorem hide_stable (s : List (Edge R)) (hk : StrictAmp k) (hs : LinkStable β k) :
    LinkStable β (hideAll s k) := by
  induction s generalizing k with
  | nil => exact hs
  | cons e s ih => exact ih (hidden_pos e hk) (hidden_stable e hk hs)

#print axioms temporal_last
#print axioms kernel_stable
#print axioms cylinder_stable
#print axioms marginal_stable
#print axioms hidden_stable
#print axioms hide_stable
end
end GapChain.Thermal

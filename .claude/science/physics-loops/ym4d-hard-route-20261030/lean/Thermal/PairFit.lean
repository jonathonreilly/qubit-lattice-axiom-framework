import Thermal.ReverseEnergy
import Thermal.LinkCeiling

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)} {β d : ℝ}

theorem front_stable (f : Edge R) (hk : StrictAmp k) (hs : LinkStable β k) :
    LinkStable β (front f k) := by
  intro e x y v h
  apply (sq_le_sq₀ (front_pos f hk _).le (mul_pos (Real.exp_pos _) (front_pos f hk _)).le).mp
  rw [mul_pow,front_square,front_square,← integral_const_mul]
  have hu := rotate_continuous f
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun g => ?_
  rw [← mul_pow]
  exact pow_le_pow_left₀ (hk _).le (hs e ((rotateLink f g)⁻¹*x) y v h) _

theorem twoEnds_stable (hk : StrictAmp k) (hs : LinkStable β k) (u v) :
    LinkStable β (twoEnds k u v) := by
  have hh (s : List (Edge R)) {a : PairFn (Slice R)} (ha : StrictAmp a) (ht : LinkStable β a) :
      LinkStable β (omitFirst s a) := by
    induction s generalizing a with
    | nil => exact ht
    | cons f s ih => exact ih (front_pos f ha) (front_stable f ha ht)
  exact hh u (hide_positive v hk) (hide_stable v hk hs)

theorem log_recoupled (hk : StrictAmp k) (f e : Edge R) :
    ampLog (recoupled f e k hk) (recoupled_pos f e hk) =
      ampLog (hidden e k) (hidden_pos e hk) +
      (ampLog (front f k) (front_pos f hk) -
        ampLog (hidden e (front f k)) (hidden_pos e (front_pos f hk))) := by
  ext z
  simp only [ampLog,recoupled,ContinuousMap.add_apply,ContinuousMap.sub_apply,ContinuousMap.coe_mk,
    Real.log_div (mul_pos (hidden_pos e hk z) (front_pos f hk z)).ne'
      (hidden_pos e (front_pos f hk) z).ne',
    Real.log_mul (hidden_pos e hk z).ne' (front_pos f hk z).ne']
  ring

theorem cost_fits (hb : 0 < β) (hk : StrictAmp k) (hs : LinkStable β k)
    {f e : Edge R} (h : pairCost f e k ≤ d * costMass k) :
    FitsPair k f e (4*(1+12*β)^2*d) := by
  let a := ampLog (hidden e k) (hidden_pos e hk)
  let b := ampLog (front f k) (front_pos f hk) -
    ampLog (hidden e (front f k)) (hidden_pos e (front_pos f hk))
  refine ⟨hk,a,b,?_,?_,?_⟩
  · intro g z
    simp only [a,ampLog,ContinuousMap.coe_mk,hidden_fixed e _ g z]
  · intro g z
    have hu : front f k (put f g z).swap = front f k z.swap := front_fixed f k g z
    have hv : hidden e (front f k) (put f g z).swap = hidden e (front f k) z.swap :=
      first_stays f e (front_fixed f k) g z
    simp only [b,reverseEnds,ContinuousMap.sub_apply,ampLog,ContinuousMap.coe_mk,hu,hv]
  have hm : costMass k = costMass (recoupled f e k hk) := by
    rw [← hidden_mass e k,← hidden_mass e (recoupled f e k hk),recoupled_end]
  have hp (z) : Real.log (recoupled f e k hk z) = Real.log (hidden e k z) +
      (Real.log (front f k z) - Real.log (hidden e (front f k) z)) :=
    DFunLike.congr_fun (log_recoupled hk f e) z
  rw [show a+b = _ from (log_recoupled hk f e).symm,mul_assoc]
  rw [pair_exact f e hk] at h
  refine le_trans (reverse_energy hk (recoupled_pos f e hk) hm
    (by positivity : 0 ≤ 12*β) ?_ ?_) (mul_le_mul_of_nonneg_left h (by positivity))
  all_goals
    intro z
    obtain ⟨h₁,h₂⟩ := hidden_log e hk hs z
    obtain ⟨h₃,h₄⟩ := hidden_log e (front_pos f hk) (front_stable f hk hs) z
    linarith only [hp z,h₁,h₂,h₃,h₄]

#print axioms front_stable
#print axioms twoEnds_stable
#print axioms log_recoupled
#print axioms cost_fits
end
end GapChain.Thermal

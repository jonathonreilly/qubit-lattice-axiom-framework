import Thermal.LiftCorrelation

/-! One face against any bounded continuous test unaffected by
flipping a short connected component at that face. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {k : ℕ} {p : Site N × Plane} {g : Config N → ℝ} {β : ℝ}

def remoteTest (p : Site N × Plane) (k : ℕ) (g : Config N → ℝ) :=
  ∀ z : BitLink N, linkedBy (cubeMoves N) (fluxSupport z) → p ∈ fluxSupport z →
    (fluxSupport z).card < k → ∀ U, g (liftBy z U) = g U

def signError (β : ℝ) (p : Site N × Plane) (g : Config N → ℝ) (c : BitLink N) :=
  ∫ U, liftPair β c U * liftDiff p c U * g U ∂haar N

theorem remote_zero (hn : ∀ i, k ≤ N i) (h : remoteTest p k g)
    {c : BitLink N} (hc : ¬ longFlux k p c) (β : ℝ) : signError β p g c = 0 := by
  by_cases hp : p ∈ fluxSupport c
  · obtain ⟨s,hl,hp',hd,hs⟩ := maximal_cluster (cubeMoves N) (fluxSupport c) hp
    have hu : s.card < k := lt_of_not_ge fun he => hc ⟨s,hl,he,hp',hd⟩
    obtain ⟨z,hz⟩ := switch_component (c := c) (s := s) hs (fun i => hu.trans_le (hn i))
    have he : fluxSupport z = s := by
      ext r
      rw [support_mem,hz]
      by_cases hr : r ∈ s
      · rw [if_pos hr,← support_mem]
        exact iff_of_true (hd hr) hr
      simp [hr]
    subst s
    let f (U : Config N) := liftPair β c U * liftDiff p c U * g U
    have ha : (fun U => f (liftBy z U)) = fun U => -f U := by
      funext U
      simp only [f,lift_pair_switch β hd,liftDiff,lift_value,if_pos hp',if_pos hp,h z hl hp' hu]
      ring
    have hh := lift_integral z f
    rw [ha,integral_neg] at hh
    change (∫ U, f U ∂haar N) = 0
    linarith only [hh]
  have ht (U : Config N) : liftDiff p c U = 0 := by simp [liftDiff,lift_value,hp]
  simp [signError,ht]

theorem sign_error_integrable (β : ℝ) (p : Site N × Plane) (hg : Continuous g)
    (c : BitLink N) : Integrable (fun U => liftPair β c U * liftDiff p c U * g U) (haar N) :=
  (((lift_pair_cont β c).mul ((value_cont p).sub ((value_cont p).comp (lift_cont c)))).mul
    hg).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem sign_error_bound (hb : 64 ≤ β) (hn : ∀ i, k ≤ N i) (hg : Continuous g)
    (hg' : ∀ U, |g U| ≤ 1) (h : remoteTest p k g) (c : BitLink N) :
    |signError β p g c| ≤ 4 * ∫ U in (liftRegion β k p)ᶜ, liftPair β c U ∂haar N := by
  by_cases hc : longFlux k p c
  · have he : |signError β p g c| ≤ 2 * ∫ U, liftPair β c U ∂haar N := by
      rw [← integral_const_mul]
      refine (abs_integral_le_integral_abs).trans
        (integral_mono (sign_error_integrable β p hg c).abs
          ((lift_pair_integrable β c).const_mul 2) ?_)
      intro U
      dsimp only
      rw [abs_mul,abs_mul,abs_of_pos (lift_pair_pos _ _ _),mul_assoc,mul_comm 2]
      exact mul_le_mul_of_nonneg_left ((mul_le_mul (lift_diff_bound p c U)
        (hg' U) (abs_nonneg _) (by norm_num)).trans_eq (mul_one _))
        (lift_pair_pos _ _ _).le
    linarith only [he,lift_long_bound hb hc]
  rw [remote_zero hn h hc,abs_zero]
  exact mul_nonneg (by norm_num) (integral_nonneg fun _ => (lift_pair_pos _ _ _).le)

#print axioms remote_zero
#print axioms sign_error_integrable
#print axioms sign_error_bound
end
end GapChain.Thermal

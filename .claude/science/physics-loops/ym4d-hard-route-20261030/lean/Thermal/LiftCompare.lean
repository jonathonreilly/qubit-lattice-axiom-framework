import Thermal.LiftPenalty

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ} {U V : Config N}

def crossLoss (β : ℝ) (p : Site N × Plane) (c : BitLink N) (U V : Config N) :=
  density β U * density β (liftBy c V) * (faceValue p U - faceValue p (liftBy c V))

theorem cross_switch (β : ℝ) (h : traceMatch k p U V) {c z : BitLink N}
    (hz : fluxSupport z ⊆ fluxSupport c) (hx : ∀ q ∈ fluxSupport z, faceBox k p q)
    (hp : p ∈ fluxSupport z) :
    crossLoss β p c (liftBy z U) (liftBy z V) = -crossLoss β p c U V := by
  have hf (q : Site N × Plane) :
      (1 - plaquetteValue (liftBy z U) q) + (1 - plaquetteValue (liftBy c (liftBy z V)) q) =
      (1 - plaquetteValue U q) + (1 - plaquetteValue (liftBy c V) q) := by
    by_cases hq : q ∈ fluxSupport z
    · simp only [lift_value,if_pos hq,if_pos (hz hq),h q (hx q hq)]
      ring
    simp only [lift_value,if_neg hq]
  have he : action (liftBy z U) + action (liftBy c (liftBy z V)) =
      action U + action (liftBy c V) := by
    simp only [action_eq_geometric,← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun q _ => hf (x,q)
  simp only [crossLoss,density,← Real.exp_add,← mul_add,he,faceValue,lift_value,if_pos hp,
    if_pos (hz hp)]
  ring

theorem short_cross (β : ℝ) (hk : 0 < k) (hn : ∀ i, k ≤ N i) (h : traceMatch k p U V)
    {c : BitLink N} (hc : ¬ longFlux k p c) :
    ∑ a, crossLoss β p c (liftBy a U) (liftBy a V) = 0 := by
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
    let F (a : BitLink N) := crossLoss β p c (liftBy a U) (liftBy a V)
    have ha (a : BitLink N) : F (Equiv.addLeft z a) = -F a := by
      change crossLoss β p c (liftBy (z+a) U) (liftBy (z+a) V) = _
      rw [← lift_twice,← lift_twice]
      exact cross_switch β (trace_lift h a) hd (fun _ hq => linked_inside hl hp' hu.le hq) hp'
    have hh := Equiv.sum_comp (Equiv.addLeft z) F
    rw [Finset.sum_congr rfl (fun a _ => ha a),Finset.sum_neg_distrib] at hh
    change ∑ a, F a = 0
    linarith only [hh]
  refine Finset.sum_eq_zero fun a _ => ?_
  have he := trace_lift h a p (same_box hk p)
  rw [crossLoss,faceValue,faceValue,lift_value c,if_neg hp,he,sub_self,mul_zero]

theorem cross_bound (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (h : traceMatch k p U V) (c : BitLink N) :
    (∑ a, crossLoss β p c (liftBy a U) (liftBy a V)) ≤ ∑ a,
      density β (liftBy a U) * density β (liftBy c (liftBy a V)) *
        (2*defectPenalty β k p (liftBy a U) + 2*defectPenalty β k p (liftBy c (liftBy a V))) := by
  by_cases hc : longFlux k p c
  · refine Finset.sum_le_sum fun a _ => mul_le_mul_of_nonneg_left ?_
      (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)
    let X := liftBy a U
    let Y := liftBy c (liftBy a V)
    have hx : faceValue p X ≤ 1 := (abs_le.mp (value_bound X p)).2
    have hy : -1 ≤ faceValue p Y := (abs_le.mp (value_bound Y p)).1
    by_cases hu : X ∈ liftRegion β k p
    · have hv : Y ∉ liftRegion β k p := long_mismatch hb hk (trace_lift h a) hc hu
      linarith only [hx,hy,penalty_outside hv,penalty_nonneg β k p X]
    linarith only [hx,hy,penalty_outside hu,penalty_nonneg β k p Y]
  rw [short_cross β hk hn h hc]
  exact Finset.sum_nonneg fun _ _ =>
    mul_nonneg (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)
      (add_nonneg (mul_nonneg (by norm_num) (penalty_nonneg ..))
        (mul_nonneg (by norm_num) (penalty_nonneg ..)))

#print axioms cross_switch
#print axioms short_cross
#print axioms cross_bound
end
end GapChain.Thermal

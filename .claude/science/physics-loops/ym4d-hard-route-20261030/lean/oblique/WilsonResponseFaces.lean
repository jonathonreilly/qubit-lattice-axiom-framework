import WilsonResponseCorner

/-! Cancellation and second differences for the Wilson action. -/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Response
open Overlap.Two

variable {N : ℕ} (d : Step) (p : Face N) (j : Fin 4)

theorem back (a : Fin 4) (t : SU) (f : Bool → Bool → ℝ)
    (e : ∀ s u, f s u = τ ((leg d p j s u a)⁻¹ * t)) : Single d (τ t) f := by
  have h := one_leg d p j a t (fun s u => f (!s) (!u)) (by
    intro s u
    rw [e]
    unfold leg
    split_ifs <;> simp [inverse])
  have z := h.cancel
  simp only [Bool.not_true,Bool.not_false] at z
  refine ⟨by linarith only [z],fun s u => ?_⟩
  simpa only [Bool.not_not] using h.cost (!s) (!u)

theorem untouched {a : Fin 4} (e : a ≠ p.val.2.1 ∧ a ≠ p.val.2.2) (s u : Bool) :
    leg d p j s u a = 1 := by simp [leg,e.1,e.2]

theorem miss (hn : 2 ≤ N) (U : FieldN N) (q : Face N) (h : q ≠ p) :
    Single d (τ (loop q U)) (fun s u => τ (loop q (twist d p j s u U))) := by
  obtain ⟨⟨x,a,b⟩,ab⟩ := q
  change a < b at ab
  let A := U x a
  let B := U (x+Pi.single a 1) b
  let C := U (x+Pi.single b 1) a
  let D := U x b
  by_cases hx : x = p.val.1
  · have na : x+Pi.single a 1 ≠ p.val.1 := hx ▸ next_ne hn x a
    have nb : x+Pi.single b 1 ≠ p.val.1 := hx ▸ next_ne hn x b
    have alt : (b ≠ p.val.2.1 ∧ b ≠ p.val.2.2) ∨ (a ≠ p.val.2.1 ∧ a ≠ p.val.2.2) := by
      by_contra! e
      have t : p.val.2.1 < p.val.2.2 := p.property
      apply h
      apply Subtype.ext
      exact Prod.ext hx (Prod.ext (by simp only; omega) (by simp only; omega))
    rcases alt with k|k
    · apply one_leg d p j a
      intro s u
      simp only [loop,twist,Pi.mul_apply,moves,if_pos hx,if_neg na,if_neg nb,
        untouched d p j k,one_mul,mul_assoc]
    · apply back d p j b
      intro s u
      simp only [loop,twist,Pi.mul_apply,moves,if_pos hx,if_neg na,if_neg nb,
        untouched d p j k,one_mul,mul_inv_rev,← mul_assoc]
      rw [cyc]
      simp only [mul_assoc]
  by_cases ha : x+Pi.single a 1 = p.val.1
  · have hb : x+Pi.single b 1 ≠ p.val.1 := fun k => two_ne hn x ab (ha.trans k.symm)
    change Single d (τ (A * B * C⁻¹ * D⁻¹)) _
    rw [show τ (A*B*C⁻¹*D⁻¹) = τ (B*C⁻¹*D⁻¹*A) by
      rw [cyc _ A]; simp only [mul_assoc]]
    apply one_leg d p j b
    intro s u
    simp only [loop,twist,Pi.mul_apply,moves,if_neg hx,if_pos ha,if_neg hb,one_mul]
    change τ (A * (leg d p j s u b * B) * C⁻¹ * D⁻¹) = _
    rw [← mul_assoc _ _ A,cyc _ A]
    simp only [mul_assoc]
  by_cases hb : x+Pi.single b 1 = p.val.1
  · change Single d (τ (A * B * C⁻¹ * D⁻¹)) _
    rw [cyc _ D⁻¹]
    apply back d p j a
    intro s u
    simp only [loop,twist,Pi.mul_apply,moves,if_neg hx,if_neg ha,if_pos hb,one_mul]
    change τ (A * B * (leg d p j s u a * C)⁻¹ * D⁻¹) = _
    rw [cyc _ D⁻¹,mul_inv_rev]
    simp only [← mul_assoc]
    rw [cyc _ (leg d p j s u a)⁻¹]
    simp only [mul_assoc]
  simp only [loop,twist,Pi.mul_apply,moves,if_neg hx,if_neg ha,if_neg hb,one_mul]
  exact fixed d _

theorem change (hn : 2 ≤ N) (U : FieldN N) (q : Face N) :
    let f := fun s u => energy G (twist d p j s u U) q
    f true true - f true false - (f false true - f false false) =
      if q = p then -(4*d.y^2 * coord (loop p U) j) else 0 := by
  simp only [energy_eq]
  split
  · subst q
    simp only [hit d p j hn]
    linarith only [mixed d j (loop p U)]
  · next h => linarith only [(miss d p j hn U q h).cancel]

theorem face_cost (hn : 2 ≤ N) (s u : Bool) (U : FieldN N) (q : Face N) :
    |energy G (twist d p j s u U) q + energy G (twist d p j (!s) (!u) U) q -
      2*energy G U q| ≤ 8*(1-d.x) := by
  simp only [energy_eq]
  rw [show ∀ a b c : ℝ, 1-a+(1-b)-2*(1-c)=2*c-a-b from fun a b c => by ring]
  by_cases h : q = p
  · subst q
    simp only [hit d p j hn]
    exact both_cost d j s u _
  exact (miss d p j hn U q h).cost s u

open Local in
theorem action_cost [NeZero N] (hn : 2 ≤ N) (s u : Bool) (U : FieldN N) :
    |action G (twist d p j s u U) + action G (twist d p j (!s) (!u) U) -
      2*action G U| ≤ 640*(1-d.x) := by
  let f := fun q => energy G (twist d p j s u U) q +
    energy G (twist d p j (!s) (!u) U) q - 2*energy G U q
  have e : ∑ q ∈ affected p.val.1, f q = ∑ q, f q := by
    apply sum_subset (filter_subset _ _)
    intro q h ne
    have k : q.val.1 ∉ src p.val.1 := fun a => ne (mem_filter.mpr ⟨h,a⟩)
    unfold f
    rw [← far_face _ q k (unchanged d p j s u U),
        ← far_face _ q k (unchanged d p j (!s) (!u) U)]
    ring
  unfold action
  rw [← sum_add_distrib,mul_sum,← sum_sub_distrib,← e]
  apply (abs_sum_le_sum_abs _ _).trans
  apply (sum_le_sum (fun q _ => face_cost d p j hn s u U q)).trans
  rw [sum_const,nsmul_eq_mul]
  have a : ((affected p.val.1).card : ℝ) ≤ 80 := by exact_mod_cast count_affected _
  linarith only [mul_le_mul_of_nonneg_right a (sub_nonneg.mpr d.hi)]

#print axioms change
#print axioms face_cost
#print axioms action_cost
#print axioms back
#print axioms miss
end ObliqueWilson.Response

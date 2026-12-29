import Rich

open Set
open scoped ContDiff
open YangMills YangMills.Construction
open SeparatedTuples LimitTheorem SystemsWithFiveBounds

namespace Excitation

theorem compare {b t u v p q : ℝ} (hu : 0 < u)
    (ht : t ≤ 1/3) (hp : u = b * (1+p)) (hq : v = b * (1+q))
    (hl : 1/2 * (1-t)^4 ≤ 1+q) (hl' : 1/2 * (1-t)^4 ≤ 1+p)
    (hb : 1+p ≤ 3/2 * (1+t)^4) (hn : 0 ≤ t) :
    u ≤ 48 * v := by
  have lo : 1/2 * (2/3:ℝ)^4 ≤ 1/2 * (1-t)^4 :=
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by norm_num) (by linarith) _) (by norm_num)
  have hi : 3/2 * (1+t)^4 ≤ 3/2 * (4/3:ℝ)^4 :=
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by linarith) (by linarith) _) (by norm_num)
  have hpos : 0 < 1+p := lt_of_lt_of_le (by norm_num) (lo.trans hl')
  have hm : 0 < b := pos_of_mul_pos_left (hp ▸ hu : 0 < b * (1+p)) hpos.le
  rw [hp,hq,mul_left_comm 48]
  apply mul_le_mul_of_nonneg_left _ hm.le
  linarith only [hb.trans hi,lo.trans hl]

theorem eval_pair {θ d : ℝ} {η : ℝ → ℝ} {σ : TupleFunctional}
    (h : TwoPointLawHolds θ d η σ) {s : ℝ} (hs : s ∈ Ioc (0:ℝ) d)
    (X : TestSpaces.SepTupleOfCard 2) (hc : ∀ i, ContDiff ℝ 1 (X.val i))
    (hf : (X.val 0, X.val 1) ∈ TestFunctions.separatedPairsR4 s θ) :
    SatisfiesTwoPointLaw η s (connectedFn σ X) (X.val 0) (X.val 1) := by
  obtain ⟨Y,hY,hv⟩ := h s hs _ _ hf (hc 0) (hc 1)
  have heq : Y = X := by
    apply Subtype.ext
    rw [hY]
    funext i
    fin_cases i <;> rfl
  rwa [heq] at hv

/-- No exceptional phases. This statement is restricted to the specified
short-distance pair class, and has no large-distance conclusion. -/
theorem positive_pairs {S : CumulantFamily} (h : Rich S)
    {θ : ℝ} (hθ : θ ∈ Ioc (0:ℝ) 1) :
    ∃ d : ℝ, 0 < d ∧ ∀ s ∈ Ioc (0:ℝ) d, ∀ X : TestSpaces.SepTupleOfCard 2,
      (∀ i, ContDiff ℝ 1 (X.val i)) →
      (X.val 0, X.val 1) ∈ TestFunctions.separatedPairsR4 s θ →
      0 < S 2 le_rfl X ∧ ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
        ∀ ξ, S 2 le_rfl X ≤ 48 * connectedFn (A.comp ξ) X := by
  obtain ⟨C,_,hc⟩ := h.2.2
  obtain ⟨d,η,hd,he,hl,ha⟩ := hc θ hθ
  refine ⟨d,hd,fun s hs X hx hf => ?_⟩
  have hpos := hl.twoPoint_pos s hs X hf
  refine ⟨hpos,fun A hA ξ => ?_⟩
  obtain ⟨p,hp,hp₁,hp₂⟩ := eval_pair hl.twoPointLaw hs X hx hf
  rw [hl.cumulants_eq _ le_rfl X] at hp
  obtain ⟨q,hq,hq₁,_⟩ := eval_pair (ha A hA ξ).twoPointLaw hs X hx hf
  exact compare hpos (he s hs).2 hp hq hq₁ hp₁ hp₂ (he s hs).1

#print axioms compare
#print axioms eval_pair
#print axioms positive_pairs
end Excitation

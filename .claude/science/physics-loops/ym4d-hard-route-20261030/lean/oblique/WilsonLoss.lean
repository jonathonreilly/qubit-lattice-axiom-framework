import WilsonFold

/-!
The price of retaining more links than necessary. Two different masks
and two different lists of cuts may be compared in a common Wilson law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) {K L : ℕ → Bool}

theorem Kept.mono {f : Field G N → ℝ} (h : Kept d K f)
    (sub : ∀ i, K i → L i) : Kept d L f := by
  intro U V
  have e : sew d K (sew d L U V) V = sew d K U V := by
    funext x
    cases b : K (d.r x)
    · simp [sew,b]
    · simp [sew,b,sub _ b]
  rw [← h (sew d L U V) V,e,h]

variable [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (β : ℝ)

include ct symm in
theorem factors_odd {s : Finset ℕ} {i : ℕ} (hi : i ∈ s) (hk : K i) (U : Field G N) :
    factors d K β s (flip d i U) = - factors d K β s U := by
  have e : (model d K ct symm β).t i U = flip d i U := by
    change shift d K i U = _
    rw [shift,if_pos hk]
  rw [← e]
  exact (model d K ct symm β).product_neg hi U

include ct symm in
theorem cross {s t : Finset ℕ} {f : Field G N → ℝ}
    (hf : Continuous f) (hk : Kept d K f)
    (eligible : ∀ i ∈ s, K i)
    (odd : ∀ i ∈ s, ∀ U, f (flip d i U) = - f U)
    (sub : ∀ i, K i → L i) (incl : t ⊆ s) :
    (∫ U, f U ^ 2 * factors d K β s U ∂law G N β) =
    ∫ U, (f U * factors d K β s U) * (f U * factors d L β t U) ∂law G N β := by
  let g := fun U => f U ^ 2 * factors d K β s U
  have cg : Continuous g := (hf.pow 2).mul (factors_cont d K ct symm β s)
  have kg : Kept d K g := by
    intro U V
    dsimp only [g]
    rw [hk U V,factors_keep d K β s U V]
  have og (i : ℕ) (h : i ∈ t) (U : Field G N) : g (flip d i U) = -g U := by
    dsimp only [g]
    rw [odd i (incl h), factors_odd d ct symm β (incl h) (eligible i (incl h))]
    ring
  have c := fold_int d L ct symm β cg (Kept.mono d kg sub)
    (fun i hi => sub _ (eligible i (incl hi))) og
  refine c.trans ?_
  apply integral_congr_ae
  filter_upwards with U
  unfold g
  ring

/- Holding fewer layers and using more cuts can be done together.
The decrease is exactly a mean squared difference. -/
include ct symm in
theorem loss {s t : Finset ℕ} {f : Field G N → ℝ}
    (hf : Continuous f) (hk : Kept d K f)
    (eligible : ∀ i ∈ s, K i)
    (odd : ∀ i ∈ s, ∀ U, f (flip d i U) = - f U)
    (sub : ∀ i, K i → L i) (incl : t ⊆ s) :
    (∫ U, (f U * factors d L β t U)^2 ∂law G N β) =
    (∫ U, (f U * factors d K β s U)^2 ∂law G N β) +
    ∫ U, (f U * factors d L β t U - f U * factors d K β s U)^2 ∂law G N β := by
  let a := fun U => f U * factors d K β s U
  let b := fun U => f U * factors d L β t U
  have ca : Continuous a := hf.mul (factors_cont d K ct symm β s)
  have cb : Continuous b := hf.mul (factors_cont d L ct symm β t)
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have int (u : Field G N → ℝ) (hu : Continuous u) : Integrable u (law G N β) :=
    hu.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have ha : (∫ U, a U * a U ∂law G N β) = ∫ U, a U * b U ∂law G N β :=
    (cross d ct symm β hf hk eligible odd (fun _ h => h) (Finset.Subset.refl s)).symm.trans
      (cross d ct symm β hf hk eligible odd sub incl)
  have he : (fun U => (b U - a U)^2) =
      (fun U => b U^2 + a U * a U - 2 * (a U * b U)) := by funext U; ring
  change (∫ U, b U^2 ∂law G N β) = (∫ U, a U^2 ∂law G N β) +
    ∫ U, (b U - a U)^2 ∂law G N β
  have h₁ := int (fun U => b U^2) (cb.pow 2)
  have h₂ := int (fun U => a U * a U) (ca.mul ca)
  have h₃ := int (fun U => 2 * (a U * b U)) (continuous_const.mul (ca.mul cb))
  have hs : Integrable (fun U => b U^2 + a U * a U) (law G N β) := h₁.add h₂
  rw [he,integral_sub hs h₃,integral_add h₁ h₂,integral_const_mul,
    show (fun U => a U^2) = (fun U => a U * a U) by funext U; rw [sq]]
  linarith only [ha]

#print axioms factors_odd
#print axioms cross
#print axioms loss
end ObliqueWilson.Fold

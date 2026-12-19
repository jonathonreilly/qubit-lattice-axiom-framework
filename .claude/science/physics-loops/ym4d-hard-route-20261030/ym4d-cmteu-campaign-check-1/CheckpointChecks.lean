import GapChain.CampaignAbstract

open Filter
open scoped Topology
open GapChain.Campaign

namespace Row2352

/-- The two transport assumptions split one endpoint estimate at any ordered intermediate level. -/
theorem split_iff {G : ℝ → ℕ → ℝ} {L n : ℕ} {S m t : ℝ} (ht : t ≤ m) (hm : m ≤ S) :
    (CrossOn G L n S m ∧ CrossOn G L n m t) ↔ CrossOn G L n S t := by
  constructor
  · rintro ⟨W, B⟩
    exact CrossOn.trans W B
  · rintro ⟨d, b₀, hd, h⟩
    constructor
    · refine ⟨d, b₀, hd, ?_⟩
      filter_upwards [h] with K hK b b' hb hbb' hu
      exact (hK b b' hb hbb' hu).trans ht
    · refine ⟨d, b₀, hd, ?_⟩
      filter_upwards [h] with K hK b b' hb hbb' hu
      exact hK b b' hb hbb' (hu.trans hm)

/-- A constant defect can falsify W while satisfying B for lack of an upper endpoint. -/
theorem constant_iff {L n : ℕ} {q u v : ℝ} :
    CrossOn (fun _ _ => q) L n u v ↔ (q ≤ u → q ≤ v) := by
  constructor
  · rintro ⟨d, b₀, _, h⟩
    obtain ⟨K, hK⟩ := h.exists
    exact hK b₀ (b₀ + d) le_rfl le_rfl
  · intro h
    exact ⟨0, 0, le_rfl, Filter.Eventually.of_forall fun _ _ _ _ _ => h⟩

/-- A failing physical comparator must supply both ends on the same lattice, arbitrarily late. -/
theorem not_cross_iff {G : ℝ → ℕ → ℝ} {L n : ℕ} {u v : ℝ} :
    ¬ CrossOn G L n u v ↔
      ∀ d : ℝ, 0 ≤ d → ∀ b₀ : ℝ, ∃ᶠ K : ℕ in atTop,
        ∃ b b' : ℝ, b₀ ≤ b ∧ b + d ≤ b' ∧
          G b' (n * L ^ K) ≤ u ∧ v < G b (n * L ^ K) := by
  classical
  constructor
  · intro hn d hd b₀
    by_contra hbad
    have hno := not_frequently.mp hbad
    apply hn
    refine ⟨d, b₀, hd, ?_⟩
    filter_upwards [hno] with K hK b b' hb hbb' hu
    by_contra h
    exact hK ⟨b, b', hb, hbb', hu, lt_of_not_ge h⟩
  · rintro h ⟨d, b₀, hd, hX⟩
    obtain ⟨K, bad, good⟩ := ((h d hd b₀).and_eventually hX).exists
    obtain ⟨b, b', hb, hbb', hu, hv⟩ := bad
    exact (not_lt_of_ge (good b b' hb hbb' hu)) hv

/-- In the campaign's massive free-field coordinate with unit mass, the normalized slope is one. -/
theorem unit_mass_fails_F {ℓ : ℝ} (hℓ : 0 < ℓ) :
    ¬ AFOn (fun k : ℕ => (k : ℝ) * ℓ) ℓ (11 / (3 * Real.pi ^ 2)) := by
  intro h
  have ratio : ∀ᶠ k : ℕ in atTop, (k : ℝ) * ℓ / ((k : ℝ) * ℓ) = 1 := by
    filter_upwards [eventually_ge_atTop (1 : ℕ)] with k hk
    have hk' : 0 < k := by omega
    have hpos : 0 < (k : ℝ) := by exact_mod_cast hk'
    exact div_self (mul_pos hpos hℓ).ne'
  have hOne : Tendsto (fun k : ℕ => (k : ℝ) * ℓ / ((k : ℝ) * ℓ)) atTop (𝓝 1) :=
    (tendsto_congr' ratio).mpr tendsto_const_nhds
  have heq := tendsto_nhds_unique hOne h
  have hlt : (11 : ℝ) / (3 * Real.pi ^ 2) < 1 := by
    apply (div_lt_one (by positivity)).2
    nlinarith [Real.pi_gt_three, sq_nonneg (Real.pi - 3)]
  exact hlt.ne heq.symm

end Row2352

#print axioms Row2352.split_iff
#print axioms Row2352.constant_iff
#print axioms Row2352.not_cross_iff
#print axioms Row2352.unit_mass_fails_F

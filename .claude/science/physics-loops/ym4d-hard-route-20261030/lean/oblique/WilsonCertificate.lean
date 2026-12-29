import WilsonOptimum

/-!
Pointwise witnesses for the sign of a finite Wilson expectation.
The constraints are separate Haar averages on individual layers.
The witnesses may depend on the whole field. Existence by itself
does not supply a uniform construction or complexity estimate.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) [NeZero N]
  [SecondCountableTopology G.Carrier] {f : Field G N → ℝ}

def beyond := univ.sup d.r + 1

omit [SecondCountableTopology G.Carrier] in
theorem end_average (U : Field G N) :
    marginal d (tailMask (beyond d)) f U = ∫ W, f W ∂base G N := by
  have e (V : Field G N) : sew d (tailMask (beyond d)) U V = V := by
    funext x
    have a : d.r x < beyond d := Nat.lt_succ_of_le (le_sup (f := d.r) (mem_univ x))
    simp [sew,tailMask,not_le.mpr a]
  simp only [marginal,e]

theorem certify_base (hc : Continuous f) :
    0 ≤ (∫ U, f U ∂base G N) ↔
      ∃ H : Trial d G (beyond d), ∀ U, H.sumAt U ≤ f U := by
  constructor
  · intro h
    obtain ⟨H,eq⟩ := telescope_current d (beyond d) f hc
    refine ⟨H,fun U => ?_⟩
    rw [eq,end_average]
    exact sub_le_self _ h
  · rintro ⟨H,b⟩
    have a : (∫ U, H.sumAt U ∂base G N) = 0 := by
      simpa only [mul_one] using H.orthogonal (f := fun _ => 1) continuous_const
        (by intro _ _; rfl)
    rw [← a]
    exact integral_mono
      (H.sum_cont.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
      (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)) b

variable (ct : Continuous G.normalizedRealTrace) (β : ℝ)

include ct in
/-- Positive normalization removes the partition function completely. -/
theorem certify (hc : Continuous f) :
    0 ≤ (∫ U, f U ∂law G N β) ↔
      ∃ H : Trial d G (beyond d), ∀ U, H.sumAt U ≤ weight β U * f U := by
  have hw := weight_cont (N := N) ct β
  have hp : 0 < ∫ U : Field G N, weight β U ∂base G N := by
    apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le)
      (hw.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))).mpr
    change 0 < base G N (Function.support (weight β))
    rw [show Function.support (weight (G := G) (N := N) β) = Set.univ from
      Set.eq_univ_of_forall (fun _ => (Real.exp_pos _).ne'),measure_univ]
    exact zero_lt_one
  rw [law_int ct,le_div_iff₀ hp,zero_mul]
  exact certify_base d ((weight_cont ct β).mul hc)

#print axioms end_average
#print axioms certify_base
#print axioms certify
end ObliqueWilson.Fold

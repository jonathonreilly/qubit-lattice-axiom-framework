import WilsonStarPin

/-!
The existing one-site update preserves the exact conditional
average at every exterior configuration. This pointwise fact
also applies at the specially chosen flat exterior data.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Local.Star
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (i : Site N) (β : ℝ)
  {f : Field G N → ℝ}

include ct in
theorem sandwich (hf : Continuous f) {a b : ℝ} (lo : ∀ V, a ≤ f V) (hi : ∀ V, f V ≤ b)
    (U : Field G N) : a ≤ avg i β f U ∧ avg i β f U ≤ b := by
  let μ := base G N
  have p := partition_pos ct i β U
  have c : Continuous (fun V => put i U V) :=
    (put_cont i).comp (continuous_const.prodMk continuous_id)
  have w := ((weight_cont ct β).comp c).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have m := (((weight_cont ct β).comp c).mul (hf.comp c)).integrable_of_hasCompactSupport
    (μ := μ) (HasCompactSupport.of_compactSpace _)
  rw [avg,le_div_iff₀ p,div_le_iff₀ p,mul_comm a,mul_comm b,
    ← integral_mul_const,← integral_mul_const]
  exact ⟨integral_mono (w.mul_const a) m (fun V =>
      mul_le_mul_of_nonneg_left (lo _) (Real.exp_pos _).le),
    integral_mono m (w.mul_const b) (fun V =>
      mul_le_mul_of_nonneg_left (hi _) (Real.exp_pos _).le)⟩

include ct in
theorem oscillation (hf : Continuous f) {c : Site N → ℝ} (o : Osc f c)
    (U V : Field G N) :
    avg i β f U - avg i β f V ≤ ∑ x, c x := by
  let m := ∑ x, c x
  have l (X Y) : f X - f Y ≤ m := (le_abs_self _).trans (o.total X Y)
  have a (X) : avg i β f U ≤ f X + m := by
    apply (sandwich ct i β hf (a := f X-m) _ _ U).2
    · exact fun Y => by linarith only [l X Y]
    · exact fun Y => by linarith only [l Y X]
  have b : avg i β f U - m ≤ avg i β f V := by
    apply (sandwich ct i β hf _ (b := f V+m) _ V).1
    · exact fun Y => by linarith only [a Y]
    · exact fun Y => by linarith only [l Y V]
  change _ ≤ m
  linarith only [b]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem last_put (U V W : Field G N) : put i (put i U V) W = put i U W := by
  funext j
  by_cases h : j = i <;> simp [put,h]

omit [SecondCountableTopology G.Carrier] in
theorem agree_balance (U V W : Field G N) :
    weight β (put i U V) * addMove i β f (put i U V) W =
      -(weight β (put i U W) * addMove i β f (put i U W) V) := by
  have h : weight β (put i U V) * accept i β (put i U V) W =
      weight β (put i U W) * accept i β (put i U W) V := by
    simp only [weight,accept,delta,last_put,← Real.exp_add]
    congr 1
    ring
  simp only [addMove,last_put,← mul_assoc,h]
  ring

include ct in
theorem preserved (hf : Continuous f) (U : Field G N) :
    avg i β (update i β f) U = avg i β f U := by
  let μ := base G N
  let F := fun V W => weight β (put i U V) * addMove i β f (put i U V) W
  have c : Continuous (fun V => put i U V) :=
    (put_cont i).comp (continuous_const.prodMk continuous_id)
  have x : Continuous (fun v : Field G N × Field G N => put i U v.1) := c.comp continuous_fst
  have y := (add_cont i β ct hf).comp (x.prodMk continuous_snd)
  have h : Continuous (Function.uncurry F) := ((weight_cont ct β).comp x).mul y
  have j := h.integrable_of_hasCompactSupport (μ := μ.prod μ) (HasCompactSupport.of_compactSpace _)
  have z : (∫ V, ∫ W, F V W ∂μ ∂μ) = 0 := by
    have a := integral_integral_swap j
    have e (W V) : F V W = -F W V := agree_balance i β U V W
    have b : (∫ W, ∫ V, F V W ∂μ ∂μ) = -(∫ W, ∫ V, F W V ∂μ ∂μ) := by
      rw [← integral_neg]
      apply integral_congr_ae
      filter_upwards with W
      rw [← integral_neg]
      exact integral_congr_ae (Filter.Eventually.of_forall (fun V => e W V))
    linarith only [a.trans b]
  have g (V) : weight β (put i U V) * update i β f (put i U V) =
      weight β (put i U V) * f (put i U V) + ∫ W, F V W ∂μ := by
    rw [update,mul_add,← integral_const_mul]
  have a : Integrable (fun V => weight β (put i U V) * f (put i U V)) μ :=
    (((weight_cont ct β).comp c).mul (hf.comp c)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have b : Integrable (fun V => ∫ W, F V W ∂μ) μ := j.integral_prod_left
  unfold avg
  simp_rw [g]
  rw [integral_add a b,z,add_zero]

#print axioms oscillation
#print axioms agree_balance
#print axioms preserved
end ObliqueWilson.Local.Star

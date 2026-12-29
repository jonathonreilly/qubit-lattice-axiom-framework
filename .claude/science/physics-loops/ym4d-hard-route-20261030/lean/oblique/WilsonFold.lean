import WilsonMarginal
import WilsonParity
import WilsonDepth

/-!
Factors on a single Wilson torus. Unretained depths may be arbitrarily
numerous between two cuts. No replacement of the straight period.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) (K : ℕ → Bool)

def shift (i : ℕ) : Field G N → Field G N := if K i then flip d i else id

theorem commute_sew (i : ℕ) (U V : Field G N) :
    shift d K i (sew d K U V) = sew d K (shift d K i U) (shift d K i V) := by
  unfold shift
  split
  · funext x a
    by_cases h : d.r x ≤ i <;> cases k : K (d.r x) <;> simp [sew,flip,turn,h,k,d.stable]
  · rfl

theorem mark_keep {x : Site N}
    (kept : ∀ k, d.r x ≤ k+2 → k ≤ d.r x + 2 → K k) :
    Kept d K (mark G x) := by
  intro U V
  apply local_mark d
  intro y a b
  simp only [sew,kept _ a b,↓reduceIte]

variable [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (β : ℝ)

omit [SecondCountableTopology G.Carrier] in
theorem weight_cont (ct : Continuous G.normalizedRealTrace) (β : ℝ) :
    Continuous (weight (G := G) (N := N) β) := by
  unfold weight action
  exact Real.continuous_exp.comp
    (continuous_const.mul (continuous_finsetSum _ fun p _ => face_cont G ct p))

def model (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (β : ℝ) :
    Parity.Model (base G N) where
  w := marginal d K (weight β)
  pos := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _)
  cont := marginal_cont d K (weight_cont ct β)
  t := shift d K
  tc i := by unfold shift; split; exact flip_cont _ _; exact continuous_id
  inv i U := by unfold shift; split; exact flip_flip _ _ _; rfl
  pres i := by unfold shift; split; exact flip_pres _ _; exact MeasurePreserving.id _
  mixed := by
    intro i j ne U
    cases a : K i <;> cases b : K j <;> simp only [shift,a,b,Bool.false_eq_true,↓reduceIte,id_eq]
    · exact mul_comm _ _
    · rcases ne.lt_or_gt with h|h
      · exact marginal_flat d K symm h b β U
      · rw [flip_comm,mul_comm (marginal _ _ _ (flip d i U))]
        exact marginal_flat d K symm h a β U

def response (β : ℝ) (i : ℕ) (U : Field G N) :=
  let m := marginal d K (weight β)
  (m U - m (shift d K i U)) / (m U + m (shift d K i U))

def factors (β : ℝ) (s : Finset ℕ) (U : Field G N) := ∏ i ∈ s, response d K β i U

omit [SecondCountableTopology G.Carrier] in
theorem factors_keep (s : Finset ℕ) : Kept d K (factors (G := G) d K β s) := by
  intro U V
  have h := marginal_kept (G := G) d K (weight β)
  unfold Kept at h
  simp only [factors,response,commute_sew,h]

include ct symm in
theorem factors_cont (s : Finset ℕ) : Continuous (factors (G := G) d K β s) :=
  (model d K ct symm β).product_cont s

include ct symm in
theorem response_lt (i : ℕ) (U : Field G N) : |response d K β i U| < 1 :=
  (model d K ct symm β).q_lt i U

include ct in
theorem law_int (f : Field G N → ℝ) :
    (∫ U, f U ∂law G N β) =
    (∫ U, weight β U * f U ∂base G N) / ∫ U, weight β U ∂base G N := by
  let Z := ∫ U, weight β U ∂base G N
  let w := fun U : Field G N => ENNReal.ofReal (weight β U / Z)
  have hp : 0 ≤ Z := integral_nonneg fun _ => (Real.exp_pos _).le
  have hw : Measurable w := ((weight_cont ct β).div_const Z).measurable.ennreal_ofReal
  change (∫ U, f U ∂(base G N).withDensity w) = _
  rw [integral_withDensity_eq_integral_toReal_smul hw
      (ae_of_all _ (fun _ => ENNReal.ofReal_lt_top)) f,← integral_div]
  apply integral_congr_ae
  filter_upwards with U
  rw [show (w U).toReal = weight β U / Z from
    ENNReal.toReal_ofReal (div_nonneg (Real.exp_pos _).le hp),smul_eq_mul,div_mul_eq_mul_div]

include ct symm in
theorem fold_int {f : Field G N → ℝ} {s : Finset ℕ}
    (hf : Continuous f) (hk : Kept d K f) (cuts : ∀ i ∈ s, K i)
    (odd : ∀ i ∈ s, ∀ U, f (flip d i U) = -f U) :
    (∫ U, f U ∂law G N β) = ∫ U, f U * factors d K β s U ∂law G N β := by
  have ha : Kept d K (fun U => f U * factors d K β s U) := by
    intro U V
    dsimp only
    rw [hk U V, factors_keep d K β s U V]
  rw [law_int ct,law_int ct,← marginal_int d K (weight_cont ct β) hf hk,
    ← marginal_int d K (f := fun U => f U * factors d K β s U)
      (weight_cont ct β) (hf.mul (factors_cont d K ct symm β s)) ha]
  congr 1
  apply (model d K ct symm β).extract s f hf
  intro i hi U
  change f (shift d K i U) = _
  rw [shift, if_pos (cuts i hi),odd i hi]

#print axioms model
#print axioms response_lt
#print axioms fold_int
end ObliqueWilson.Fold

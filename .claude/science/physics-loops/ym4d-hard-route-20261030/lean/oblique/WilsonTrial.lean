import WilsonPair

/-!
A trial field changes the mark by terms of zero conditional mean
on one interior layer at a time. The best mean square is attained.
The trial space uses no unknown continuum object.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) [NeZero N]
  [SecondCountableTopology G.Carrier] {f g : Field G N → ℝ}

def exceptAt (i k : ℕ) := decide (k ≠ i)

theorem average_sub (K : ℕ → Bool) (hf : Continuous f) (hg : Continuous g) (U : Field G N) :
    marginal d K (fun W => f W - g W) U = marginal d K f U - marginal d K g U := by
  have c : Continuous (sew (G := G) d K U) :=
    (sew_cont d K).comp (continuous_const.prodMk continuous_id)
  exact integral_sub
    ((hf.comp c).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((hg.comp c).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))

omit [SecondCountableTopology G.Carrier] in
theorem average_kept (K : ℕ → Bool) (hf : Kept d K f) (U : Field G N) :
    marginal d K f U = f U := by
  unfold marginal
  simp only [hf U]
  simp

/-- Integrating on a new layer advances the tail by one. -/
theorem average_next (i : ℕ) (hf : Continuous f) (U : Field G N) :
    marginal d (exceptAt i) (marginal d (tailMask i) f) U =
    marginal d (tailMask (i+1)) f U := by
  have e (V W : Field G N) : sew d (tailMask i) (sew d (exceptAt i) U V) W =
      sew d (tailMask (i+1)) U (sew d (tailMask i) V W) := by
    funext x
    rcases lt_trichotomy (d.r x) i with h|h|h
    · simp [sew,tailMask,show ¬i ≤ d.r x by omega,show ¬i+1 ≤ d.r x by omega]
    · simp [sew,tailMask,exceptAt,h]
    · simp [sew,tailMask,exceptAt,h.ne',h.le,h]
  let a := fun V => f (sew d (tailMask (i+1)) U V)
  have ca : Continuous a :=
    hf.comp ((sew_cont d _).comp (continuous_const.prodMk continuous_id))
  have one := marginal_int d (tailMask i) ca (f := fun _ => 1) continuous_const
    (by intro _ _; rfl)
  simp only [mul_one,marginal,a] at one
  simp only [marginal,e]
  exact one

variable (β : ℝ)

/-- The zero-mean constraint is a Haar integral over just layer i.
The current includes the weight. -/
structure Trial (G : GaugeModel) (r : ℕ) where
  h : ℕ → Field G N → ℝ
  cont : ∀ i, Continuous (h i)
  zero : ∀ i < r, ∀ U, marginal d (exceptAt i) (h i) U = 0

variable {d} {r : ℕ} (H : Trial d G r)

def Trial.sumAt (U : Field G N) := ∑ i ∈ range r, H.h i U

def Trial.field (β : ℝ) (U : Field G N) := mark G 0 U - H.sumAt U / weight β U

def Trial.normSq (β : ℝ) := ∫ U, (H.field β U)^2 ∂law G N β

variable (ct : Continuous G.normalizedRealTrace)

omit [SecondCountableTopology G.Carrier] in
theorem Trial.sum_cont : Continuous H.sumAt :=
  continuous_finsetSum _ fun i _ => H.cont i

omit [SecondCountableTopology G.Carrier] in
include ct in
theorem Trial.field_cont : Continuous (H.field β) :=
  (mark_cont ct 0).sub (H.sum_cont.div (weight_cont ct β) (fun _ => (Real.exp_pos _).ne'))

theorem Trial.orthogonal (hf : Continuous f) (keep : Kept d (tailMask r) f) :
    (∫ U, H.sumAt U * f U ∂base G N) = 0 := by
  have int (i : ℕ) : Integrable (fun U => H.h i U * f U) (base G N) :=
    ((H.cont i).mul hf).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  simp only [Trial.sumAt,sum_mul]
  rw [integral_finsetSum _ (fun i _ => int i)]
  apply sum_eq_zero
  intro i hi
  have l := mem_range.mp hi
  have k : Kept d (exceptAt i) f := by
    refine Kept.mono d keep ?_
    simp only [tailMask,exceptAt,decide_eq_true_eq]
    intro j h
    omega
  rw [← marginal_int d (exceptAt i) (H.cont i) hf k]
  simp [H.zero i l]

include ct in
theorem Trial.test (hf : Continuous f) (keep : Kept d (tailMask r) f) :
    (∫ U, H.field β U * f U ∂law G N β) = ∫ U, predict d β r U * f U ∂law G N β := by
  rw [← test_prediction d ct β r hf keep,law_int ct,law_int ct]
  have e (U : Field G N) : weight β U * (H.field β U * f U) =
      weight β U * (mark G 0 U * f U) - H.sumAt U * f U := by
    have a : weight β U ≠ 0 := (Real.exp_pos _).ne'
    rw [Trial.field,sub_mul,mul_sub,← mul_assoc (weight β U) (_ / _),mul_div_cancel₀ _ a]
  simp_rw [e]
  have h₁ : Integrable (fun U => weight β U * (mark G 0 U * f U)) (base G N) :=
    ((weight_cont ct β).mul ((mark_cont ct _).mul hf)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h₂ : Integrable (fun U => H.sumAt U * f U) (base G N) :=
    (H.sum_cont.mul hf).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [integral_sub h₁ h₂,H.orthogonal hf keep,sub_zero]

include ct in
theorem Trial.bound : powerAt d β G r ≤ H.normSq β := by
  have hp := predict_cont d ct β r
  have hf := H.field_cont β ct
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  let a := H.field β
  let b := predict (G := G) d β r
  have ia : Integrable (fun U => a U^2) (law G N β) :=
    (hf.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have ib : Integrable (fun U => b U^2) (law G N β) :=
    (hp.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have ic : Integrable (fun U => a U * b U) (law G N β) :=
    (hf.mul hp).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e : (∫ U, a U * b U ∂law G N β) = ∫ U, b U^2 ∂law G N β := by
    simp only [sq]
    exact H.test β ct hp (predict_keep d β r)
  have hs : Integrable (fun U => a U^2 + b U^2) (law G N β) := ia.add ib
  have l := integral_mono (ic.const_mul 2) hs
    (show (fun U => 2 * (a U * b U)) ≤ (fun U => a U^2 + b U^2) from fun U => by
      dsimp only
      nlinarith [sq_nonneg (a U - b U)])
  rw [integral_const_mul,integral_add ia ib,e] at l
  change (∫ U, b U^2 ∂law G N β) ≤ ∫ U, a U^2 ∂law G N β
  linarith

#print axioms average_next
#print axioms Trial.test
#print axioms Trial.bound
end ObliqueWilson.Fold

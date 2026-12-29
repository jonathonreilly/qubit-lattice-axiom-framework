import WilsonPredict

/-!
The squared prediction at a larger layer is bounded by the local
squared response, averaged against the earlier squared prediction.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N)
  [NeZero N] [SecondCountableTopology G.Carrier]

omit [SecondCountableTopology G.Carrier] in
include d in
private theorem turn_int (g : Field G N → ℝ) :
    (∫ U, g (turn U) ∂base G N) = ∫ U, g U ∂base G N := by
  let i := Finset.univ.sup d.r
  have e : flip (G := G) d i = turn := by
    funext U x
    exact if_pos (Finset.le_sup (f := d.r) (Finset.mem_univ x))
  have p := flip_pres (G := G) d i
  rw [e] at p
  let a : Field G N ≃ᵐ Field G N :=
    ⟨⟨turn,turn,turn_turn,turn_turn⟩,p.measurable,p.measurable⟩
  have ha : MeasurePreserving a (base G N) (base G N) := p
  exact ha.integral_comp' g

variable (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (β : ℝ)

omit [SecondCountableTopology G.Carrier] in
include symm in
theorem predict_turn (r : ℕ) (U : Field G N) :
    predict d β r (turn U) = -predict d β r U := by
  have e (V : Field G N) :
      sew d (tailMask r) (turn U) (turn V) = turn (sew d (tailMask r) U V) := by
    funext x a
    cases h : tailMask r (d.r x) <;> simp [sew,turn,d.stable,h]
  have w (V : Field G N) : weight β (turn V) = weight β V := by
    have h := action_block symm (turn V)
    have l := action_block symm V
    have k (p : Face N) : block (turn V) p = block V p := by
      rw [block,turn_turn,block,add_comm]
    simp_rw [k] at h
    unfold weight
    rw [show action G (turn V) = action G V by linarith]
  unfold predict marginal
  rw [← turn_int d (fun V => weight β (sew d (tailMask r) (turn U) V) *
      mark G 0 (sew d (tailMask r) (turn U) V)),
    ← turn_int d (fun V => weight β (sew d (tailMask r) (turn U) V))]
  simp only [e,w,turn_mark,mul_neg,integral_neg,neg_div]

def screen (r R k : ℕ) := decide (k = r ∨ k = R)

def powerAt (G : GaugeModel) (r : ℕ) :=
  ∫ U, (predict d β r U)^2 ∂law G N β

def paidAt (G : GaugeModel) (r R : ℕ) :=
  ∫ U, (predict d β r U * response d (screen r R) β r U)^2 ∂law G N β

include ct symm in
theorem step_cross {r R : ℕ} (hr : 2 < r) (h : r < R) :
    powerAt d β G R = ∫ U, predict d β R U *
      (predict d β r U * response d (screen r R) β r U) ∂law G N β := by
  let f := fun U : Field G N => predict d β r U * predict d β R U
  have k (a : ℕ) (ha : 2 < a) (ka : screen r R a) :
      Kept d (screen r R) (predict (G := G) d β a) := by
    intro U V
    apply predict_layer d ct β ha
    intro x hx
    simp [sew,hx,ka]
  have k₁ := k r hr (by simp [screen])
  have k₂ := k R (by omega) (by simp [screen])
  have kept : Kept d (screen r R) f := by
    intro U V
    dsimp only [f]
    rw [k₁ U V,k₂ U V]
  have odd (i : ℕ) (hi : i ∈ ({r} : Finset ℕ)) (U : Field G N) :
      f (flip d i U) = -f U := by
    obtain rfl := Finset.mem_singleton.mp hi
    have a : predict d β i (flip d i U) = predict d β i (turn U) := by
      apply predict_layer d ct β hr
      intro x hx
      exact if_pos hx.le
    have b : predict d β R (flip d i U) = predict d β R U := by
      apply predict_layer d ct β (by omega)
      intro x hx
      exact if_neg (by omega)
    dsimp only [f]
    rw [a,b,predict_turn d symm,neg_mul]
  have kt : Kept d (tailMask r) (predict (G := G) d β R) := by
    apply Kept.mono d (predict_keep d β R)
    simp only [tailMask, decide_eq_true_eq]
    exact fun i hi => h.le.trans hi
  have cp := predict_cont d ct β
  unfold powerAt
  simp_rw [sq]
  rw [← test_prediction d ct β R (cp R) (predict_keep d β R),
      test_prediction d ct β r (cp R) kt]
  refine (fold_int d (screen r R) ct symm β (f := f) ((cp r).mul (cp R))
    kept (by simp [screen]) odd).trans ?_
  apply integral_congr_ae
  filter_upwards with U
  simp only [f,factors,Finset.prod_singleton]
  ring

include ct symm in
theorem step {r R : ℕ} (hr : 2 < r) (h : r < R) :
    powerAt d β G R ≤ paidAt d β G r R := by
  let a := fun U : Field G N => predict d β R U
  let b := fun U : Field G N => predict d β r U * response d (screen r R) β r U
  have ca : Continuous a := predict_cont d ct β R
  have cb : Continuous b :=
    (predict_cont d ct β r).mul ((model d (screen r R) ct symm β).q_cont r)
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have h₁ : Integrable (fun U => a U^2) (law G N β) :=
    (ca.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h₂ : Integrable (fun U => b U^2) (law G N β) :=
    (cb.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h₃ : Integrable (fun U => a U * b U) (law G N β) :=
    (ca.mul cb).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hs : Integrable (fun U => a U^2 + b U^2) (law G N β) := h₁.add h₂
  have i := integral_mono (h₃.const_mul (2:ℝ)) hs
    (show (fun U => 2 * (a U * b U)) ≤ (fun U => a U^2 + b U^2)
      from fun U => by dsimp; nlinarith [sq_nonneg (a U - b U)])
  rw [integral_const_mul,integral_add h₁ h₂] at i
  have z : (∫ U, a U^2 ∂law G N β) = ∫ U, a U * b U ∂law G N β :=
    step_cross d ct symm β hr h
  change (∫ U, a U^2 ∂law G N β) ≤ ∫ U, b U^2 ∂law G N β
  linarith only [i,z]

#print axioms predict_turn
#print axioms step_cross
#print axioms step
end ObliqueWilson.Fold

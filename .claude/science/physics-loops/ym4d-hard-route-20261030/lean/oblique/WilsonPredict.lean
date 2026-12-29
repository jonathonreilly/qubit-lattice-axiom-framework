import WilsonScore

/-!
The prediction of the origin mark from all link origins at depth ≥ r
is already determined by layer r itself. No choice of a conditional
expectation version is needed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold

variable {N : ℕ} {G : GaugeModel} (d : Depth N)
def tailMask (r k : ℕ) := decide (r ≤ k)

theorem block_same (T : ℕ → Prop) {A B : Field G N} (h : ∀ y, T (d.r y) → A y = B y)
    (x : Site N) (a b : Fin 4) (hab : a < b)
    (hx : T (d.r x)) (ha : T (d.r (x+Pi.single a 1))) (hb : T (d.r (x+Pi.single b 1))) :
    energy G A ⟨(x,a,b),hab⟩ = energy G B ⟨(x,a,b),hab⟩ := by
  simp only [energy,h _ hx,h _ ha,h _ hb]

variable [NeZero N]

/-- The interaction between the two open sides of a fixed layer
is zero at fixed separator values. -/
theorem additive {r : ℕ} {U U' : Field G N} (same : ∀ x, d.r x = r → U x = U' x)
    (V W : Field G N) :
    action G (sew d (tailMask r) U V) + action G (sew d (tailMask r) U' W) =
      action G (sew d (tailMask r) U' V) + action G (sew d (tailMask r) U W) := by
  have low (Y : Field G N) (y : Site N) (h : d.r y ≤ r) :
      sew d (tailMask r) U Y y = sew d (tailMask r) U' Y y := by
    rcases h.eq_or_lt with e|e
    · simp [sew,tailMask,e,same y e]
    · simp [sew,tailMask,not_le.mpr e]
  have high (A : Field G N) (y : Site N) (h : r ≤ d.r y) :
      sew d (tailMask r) A V y = sew d (tailMask r) A W y := by simp [sew,tailMask,h]
  unfold action
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  rintro ⟨⟨x,a,b⟩,hab⟩ _
  rcases inside_outside d r x a b with ⟨hx,ha,hb⟩|⟨hx,ha,hb⟩
  · rw [block_same d (· ≤ r) (low V) x a b hab hx ha hb,
      block_same d (· ≤ r) (low W) x a b hab hx ha hb]
  · rw [block_same d (r ≤ ·) (high U) x a b hab hx ha hb,
      block_same d (r ≤ ·) (high U') x a b hab hx ha hb, add_comm]

def predict (β : ℝ) (r : ℕ) (U : Field G N) :=
  marginal d (tailMask r) (fun Y => weight β Y * mark G 0 Y) U /
    marginal d (tailMask r) (weight β) U

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (β : ℝ)

include ct in
theorem predict_cont (r : ℕ) : Continuous (predict (G := G) d β r) :=
  (marginal_cont d _ ((weight_cont ct β).mul (mark_cont ct 0))).div
    (marginal_cont d _ (weight_cont ct β))
    (fun U => (marginal_pos d _ (weight_cont ct β) (fun _ => Real.exp_pos _) U).ne')

omit [SecondCountableTopology G.Carrier] in
theorem predict_keep (r : ℕ) : Kept d (tailMask r) (predict (G := G) d β r) := by
  intro U V
  rw [predict,marginal_kept _ _ _ U V,marginal_kept _ _ _ U V]
  rfl

include ct in
theorem test_prediction (r : ℕ) {f : Field G N → ℝ} (hf : Continuous f)
    (hk : Kept d (tailMask r) f) :
    (∫ U, mark G 0 U * f U ∂law G N β) = ∫ U, predict d β r U * f U ∂law G N β := by
  have kp : Kept d (tailMask r) (fun U => predict d β r U * f U) := by
    intro U V
    dsimp only
    rw [predict_keep d β r U V,hk U V]
  rw [law_int ct,law_int ct,← marginal_int d (tailMask r) (weight_cont ct β)
    (f := fun U => predict d β r U * f U) ((predict_cont d ct β r).mul hf) kp]
  congr 1
  simp_rw [← mul_assoc]
  rw [← marginal_int d (tailMask r) (w := fun Y => weight β Y * mark G 0 Y)
    ((weight_cont ct β).mul (mark_cont ct _)) hf hk]
  apply integral_congr_ae
  filter_upwards with U
  have p := marginal_pos d (tailMask r) (weight_cont ct β) (fun _ => Real.exp_pos _) U
  rw [predict,mul_div_cancel₀ _ p.ne']

include ct in
theorem predict_layer {r : ℕ} (hr : 2 < r) {U U' : Field G N}
    (same : ∀ x, d.r x = r → U x = U' x) :
    predict d β r U = predict d β r U' := by
  let w := fun (A Y : Field G N) => weight β (sew d (tailMask r) A Y)
  have pos (A Y : Field G N) : 0 < w A Y := Real.exp_pos _
  have mp (A : Field G N) : 0 < marginal d (tailMask r) (weight β) A :=
    marginal_pos d _ (weight_cont ct β) (fun _ => Real.exp_pos _) _
  let t := w U U / w U' U
  have scale (V : Field G N) : w U V = t * w U' V := by
    unfold t
    rw [div_mul_eq_mul_div,eq_div_iff (pos U' U).ne']
    unfold w weight
    rw [← Real.exp_add,← Real.exp_add,← mul_add,← mul_add,additive d same,add_comm (action G (sew d (tailMask r) U' V))]
  have center (A V : Field G N) : mark G 0 (sew d (tailMask r) A V) = mark G 0 V := by
    apply local_mark d
    intro y _ hy
    rw [d.origin] at hy
    simp [sew,tailMask,show ¬r ≤ d.r y by omega]
  let p := fun A => ∫ V, w A V * mark G 0 V ∂base G N
  have eq (A : Field G N) : predict d β r A = p A / marginal d (tailMask r) (weight β) A := by
    simp only [predict,marginal,center,p,w]
  have e : p U = t * p U' := by
    simp only [p,scale,mul_assoc,integral_const_mul]
  have z : marginal d (tailMask r) (weight β) U = t * marginal d (tailMask r) (weight β) U' := by
    change (∫ V, w U V ∂base G N) = t * ∫ V, w U' V ∂base G N
    simp only [scale,integral_const_mul]
  rw [eq,eq,div_eq_div_iff (mp U).ne' (mp U').ne',e,z]
  ring

#print axioms test_prediction
#print axioms predict_layer
end ObliqueWilson.Fold

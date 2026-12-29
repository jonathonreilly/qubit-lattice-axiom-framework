import WilsonStep

/-!
Prediction at both ends of the same mark pair. The estimate uses
a translated copy of the *same* prediction on the given torus.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold

variable {G : GaugeModel} {N : ℕ} (y : Site N)

def move (U : Field G N) : Field G N := fun x => U (y+x)

theorem move_cont : Continuous (move (G := G) y) := by unfold move; fun_prop

@[simp] theorem undo (U : Field G N) : move y (move (-y) U) = U := by
  funext x
  simp [move]

theorem translate_mark (U : Field G N) (x : Site N) : mark G x (move y U) = mark G (y+x) U := by
  simp only [mark,sides,atCorner,energy,move,← add_assoc,← add_sub_assoc]

variable [NeZero N]

theorem translate_action (U : Field G N) : action G (move y U) = action G U := by
  let f := fun (z : Site N) (p : Face N) => (⟨(z+p.val.1,p.val.2),p.property⟩ : Face N)
  let e : Equiv.Perm (Face N) :=
    ⟨f y,f (-y),fun p => by apply Subtype.ext; simp [f],
      fun p => by apply Subtype.ext; simp [f]⟩
  refine Eq.trans ?_ (Equiv.sum_comp e (energy G U))
  apply Finset.sum_congr rfl
  rintro ⟨⟨x,a,b⟩,h⟩ _
  change energy G (move y U) _ = energy G U ⟨(y+x,a,b),h⟩
  simp only [energy,move,add_assoc]

theorem move_pres : MeasurePreserving (move (G := G) y) (base G N) (base G N) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  let ν := Measure.pi fun _ : Fin 4 => haar G
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  exact measurePreserving_arrowCongr' (fun _ => ν) (fun _ => ν)
    (Equiv.addLeft y).symm (MeasurableEquiv.refl _) (fun _ => MeasurePreserving.id _)

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
include ct

theorem translate_int (f : Field G N → ℝ) :
    (∫ U, f (move y U) ∂law G N β) = ∫ U, f U ∂law G N β := by
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨move y,move (-y),fun U => by simpa using undo (-y) U,undo y⟩,
      (move_pres _).measurable,(move_pres _).measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := move_pres _
  rw [law_int ct,law_int ct,← hp.integral_comp' (fun U => weight β U * f U)]
  simp only [e,MeasurableEquiv.coe_mk,Equiv.coe_fn_mk,weight,translate_action]

variable (d : Depth N)

theorem projected_pair {r : ℕ} (hr : 2 < r)
    (far : r + 2 ≤ d.r y)
    (split : ∀ x, d.r x = r → r ≤ d.r (-y+x)) :
    pair G β y = ∫ U, predict d β r U * predict d β r (move y U) ∂law G N β := by
  have k : Kept d (tailMask r) (mark G y) := by
    apply mark_keep
    intro i hi _
    simp only [tailMask,decide_eq_true_eq]
    omega
  have h : Kept d (tailMask r) (fun U : Field G N => predict d β r (move (-y) U)) := by
    intro U V
    apply predict_layer d ct β hr
    intro x hx
    simp only [move,sew,tailMask,decide_eq_true_eq,split x hx,↓reduceIte]
  rw [pair,test_prediction d ct β r (mark_cont ct y) k,
    ← translate_int (-y) ct β (fun U => predict d β r U * mark G y U)]
  simp_rw [translate_mark,neg_add_cancel]
  rw [show (fun U => predict d β r (move (-y) U) * mark G 0 U) =
      (fun U => mark G 0 U * predict d β r (move (-y) U)) from funext fun _ => mul_comm _ _,
    test_prediction d ct β r (f := fun U => predict d β r (move (-y) U))
      ((predict_cont d ct β r).comp (move_cont (-y))) h]
  rw [← translate_int y ct β (fun U => predict d β r U * predict d β r (move (-y) U))]
  apply integral_congr_ae
  filter_upwards with U
  have inv : move (-y) (move y U) = U := by simpa using undo (-y) U
  rw [inv,mul_comm]

theorem pair_bound {r : ℕ} (hr : 2 < r)
    (far : r + 2 ≤ d.r y)
    (split : ∀ x, d.r x = r → r ≤ d.r (-y+x)) :
    |pair G β y| ≤ powerAt d β G r := by
  let a := predict (G := G) d β r
  let b := fun U => a (move y U)
  have ca : Continuous a := predict_cont d ct β r
  have cb : Continuous b := ca.comp (move_cont _)
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have ia : Integrable (fun U => a U ^ 2) (law G N β) :=
    (ca.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have ib : Integrable (fun U => b U ^ 2) (law G N β) :=
    (cb.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have ic : Integrable (fun U => a U * b U) (law G N β) :=
    (ca.mul cb).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have eq : (∫ U, b U^2 ∂law G N β) = ∫ U, a U^2 ∂law G N β :=
    translate_int y ct β (fun U => a U^2)
  have hs : Integrable (fun U => a U^2 + b U^2) (law G N β) := ia.add ib
  have l := integral_mono (ic.abs.const_mul 2) hs
    (show (fun U => 2 * |a U * b U|) ≤ (fun U => a U^2 + b U^2) from fun U => by
      dsimp
      rw [abs_mul]
      nlinarith [sq_nonneg (|a U| - |b U|),sq_abs (a U),sq_abs (b U)])
  rw [integral_const_mul,integral_add ia ib,eq] at l
  rw [projected_pair y ct β d hr far split]
  refine abs_integral_le_integral_abs.trans ?_
  change (∫ U, |a U * b U| ∂law G N β) ≤ ∫ U, a U^2 ∂law G N β
  linarith

#print axioms translate_int
#print axioms projected_pair
#print axioms pair_bound
end ObliqueWilson.Fold

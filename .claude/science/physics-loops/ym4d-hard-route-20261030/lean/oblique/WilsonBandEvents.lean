import WilsonBandL1
import WilsonThresholdSets

/-!
An annulus test stated only for probabilities of open events.
Both events change under the simultaneous axis exchange in the
sense that each is disjoint from its image. A lower bound for
their probability of disagreement forces prediction decay.
-/
noncomputable section
open Set MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (β : ℝ)

def event (K : ℕ → Bool) (A : Set (Field G N)) : Prop :=
  IsOpen A ∧ (∀ U V, sew d K U V ∈ A ↔ U ∈ A) ∧ ∀ U ∈ A, turn U ∉ A

def eventGap (G : GaugeModel) (r : ℕ → ℕ) (k : ℕ) : Prop :=
  let μ := law G N β
  ∀ A B : Set (Field G N), event d (mask r k 0) A → event d (mask r k 1) B →
    96 * μ.real A ≤ R k * μ.real ((A \ B) ∪ (B \ A))

def hit (f : Obs G N) (t : ℝ) := {U | t ∈ Ico 0 (f U)}

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem hit_event {K : ℕ → Bool} {f : Obs G N} (k : Kept d K f)
    (a : antisymmetric f) (t : ℝ) : event d K (hit f t) := by
  refine ⟨?_,?_,?_⟩
  · by_cases p : 0 ≤ t
    · have e : hit f t = {U | t < f U} := by ext; simp [hit,p]
      rw [e]
      exact isOpen_lt continuous_const f.continuous
    · have e : hit f t = ∅ := by ext; simp [hit,p]
      rw [e]
      exact isOpen_empty
  · intro U V
    simp only [hit,mem_ofPred_eq,k U V]
  · intro U h h'
    change 0 ≤ t ∧ t < f U at h
    change 0 ≤ t ∧ t < f (turn U) at h'
    rw [a U] at h'
    linarith only [h.1,h.2,h'.2]

theorem hit_ineq {r : ℕ → ℕ} {k : ℕ} (bound : eventGap d β G r k)
    (f g : Obs G N) (kf : Kept d (mask r k 0) f) (kg : Kept d (mask r k 1) g)
    (af : antisymmetric f) (ag : antisymmetric g) (t : ℝ) :
    96 * (∫ U, bit (f U) t ∂law G N β) ≤ R k * ∫ U, |bit (f U) t - bit (g U) t| ∂law G N β := by
  let A := hit f t
  let B := hit g t
  have a := hit_event d kf af t
  have b := hit_event d kg ag t
  have i : (fun U => bit (f U) t) = A.indicator (fun _ => (1:ℝ)) := by
    funext U
    simp only [A,hit,bit,indicator,mem_ofPred_eq]
  have e : (fun U => |bit (f U) t - bit (g U) t|) =
      ((A \ B) ∪ (B \ A)).indicator (fun _ => (1:ℝ)) := by
    funext U
    simp only [A,B,hit,bit,indicator,mem_union,mem_sdiff,mem_ofPred_eq]
    by_cases x : t ∈ Ico 0 (f U) <;> by_cases y : t ∈ Ico 0 (g U) <;> norm_num [x,y]
  have x : MeasurableSet A := a.1.measurableSet
  have y : MeasurableSet B := b.1.measurableSet
  rw [i,e]
  change 96 * (∫ U, A.indicator (1 : Field G N → ℝ) U ∂law G N β) ≤
    R k * ∫ U, ((A \ B) ∪ (B \ A)).indicator (1 : Field G N → ℝ) U ∂law G N β
  rw [integral_indicator_one x,integral_indicator_one ((x.diff y).union (y.diff x))]
  exact bound A B a b

theorem from_events [IsProbabilityMeasure (law G N β)] {r : ℕ → ℕ} {k : ℕ}
    (bound : eventGap d β G r k) : absoluteGap (G := G) d β r k := by
  intro f g kf kg af ag
  let μ := law G N β
  have a := positive_compare μ f g _ _ (hit_ineq d β bound f g kf kg af ag)
  have neg {K : ℕ → Bool} {u : Obs G N} (h : Kept d K u) : Kept d K (-u) :=
    fun U V => congrArg Neg.neg (h U V)
  have odd {u : Obs G N} (h : antisymmetric u) : antisymmetric (-u) :=
    fun U => congrArg Neg.neg (h U)
  have b := positive_compare μ (-f) (-g) _ _
    (hit_ineq d β bound _ _ (neg kf) (neg kg) (odd af) (odd ag))
  have p (u : Obs G N) : Continuous (fun U => max (u U) 0) := u.continuous.max continuous_const
  have i (u : Obs G N) := (p u).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have l (u v : Obs G N) : Integrable (fun U => |max (u U) 0 - max (v U) 0|) μ :=
    ((p u).sub (p v)).abs.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h := add_le_add a b
  rw [← mul_add,← mul_add,← integral_add (i f) (i (-f)),
    ← integral_add (l f g) (l (-f) (-g))] at h
  have e (x : ℝ) : max x 0 + max (-x) 0 = |x| := by
    rw [abs_eq_max_neg]
    grind
  have u (x y : ℝ) : |max x 0 - max y 0| + |max (-x) 0 - max (-y) 0| = |x-y| := by
    simp only [abs_eq_max_neg]
    grind
  simpa only [ContinuousMap.neg_apply,e,u] using h

#print axioms hit_event
#print axioms hit_ineq
#print axioms from_events
end ObliqueWilson.Wave.Band

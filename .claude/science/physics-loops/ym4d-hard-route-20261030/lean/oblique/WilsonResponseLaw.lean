import WilsonResponseFaces
import WilsonProject

/-!
Dual functions for finite changes of variables. Only the symmetric
second difference of the action enters their second moment.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

theorem countable : SecondCountableTopology G.Carrier :=
  TopologicalSpace.secondCountableTopology_induced SU (Fin 2 → Fin 2 → ℂ) (fun g => g.val)

theorem ct : Continuous G.normalizedRealTrace := su_cont 2 (by decide)

variable {N : ℕ} [NeZero N] (β : ℝ)
theorem prob : IsProbabilityMeasure (law G N β) := by
  have := countable
  exact probability G ct β

attribute [local instance] countable prob

variable (d : Step) (p : Face N) (j : Fin 4) (s u : Bool)

omit [NeZero N] in
theorem comp_cont : Continuous (fun U : Field G N => coord (loop p U) j) := by
  change Continuous (fun U : FieldN N => coord (loop p U) j)
  have : IsTopologicalGroup SU := G.topologicalGroup
  have c : Continuous (loop p) := by obtain ⟨⟨x,a,b⟩,h⟩ := p; unfold loop; dsimp only; fun_prop
  have a : Continuous (fun t : SU => coord t j) := by
    have h : (fun t : SU => coord t j) = (fun t => τ (axes j true * t)) := by
      funext t
      exact (evaluate t j true).symm
    rw [h]
    exact (show Continuous τ from ct).comp (continuous_const.mul continuous_id)
  exact a.comp c

def turn (U : Field G N) : Field G N := twist d p j s u U

omit [NeZero N] in
theorem turn_cont : Continuous (turn d p j s u) := twist_cont d p j s u

omit [NeZero N] in
@[simp] theorem cancel (U : Field G N) : turn d p j (!s) (!u) (turn d p j s u U) = U :=
  undo d p j s u U

theorem haar_twist (f : Field G N → ℝ) :
    (∫ U, f (turn d p j s u U) ∂base G N) = ∫ U, f U ∂base G N := by
  have h := vary_int (G := G) (moves d p j s u) 1 f
  have e : vary (G := G) (moves d p j s u) 1 = turn d p j s u := by
    funext U x a
    simp only [vary,Fold.gauge,Pi.one_apply,one_mul,inv_one,mul_one]
    rfl
  rwa [e] at h

def part : Obs G N :=
  ⟨fun U => let V := turn d p j (!s) (!u) U
            coord (loop p V) j * (weight β V / weight β U), by
    have c := turn_cont d p j (!s) (!u)
    exact ((comp_cont p j).comp c).mul (((weight_cont ct β).comp c).div
      (weight_cont ct β) (fun _ => (Real.exp_pos _).ne'))⟩

theorem transfer (f : Obs G N) :
    test (law G N β) (part β d p j s u) f =
      ∫ U, f (turn d p j s u U) * coord (loop p U) j ∂law G N β := by
  change (∫ U, f U * part β d p j s u U ∂law G N β) = _
  rw [law_int ct,law_int ct,← haar_twist d p j s u
    (fun U => weight β U * (f U * part β d p j s u U))]
  refine congrArg (fun r : ℝ => r / ∫ U, weight β U ∂base G N) ?_
  apply integral_congr_ae
  filter_upwards with U
  simp only [part,ContinuousMap.coe_mk,cancel]
  have hp : 0 < weight β (turn d p j s u U) := Real.exp_pos _
  field_simp

def price := Real.exp (|β| * (640*(1-d.x)))

theorem density (hn : 2 ≤ N) (U : Field G N) :
    weight β U * (weight β U / weight β (turn d p j s u U)) ≤
      price β d * weight β (turn d p j (!s) (!u) U) := by
  unfold weight price
  rw [← Real.exp_sub,← Real.exp_add,← Real.exp_add,Real.exp_le_exp]
  have h := mul_le_mul_of_nonneg_left (action_cost d p j hn s u U) (abs_nonneg β)
  rw [← abs_mul] at h
  unfold turn
  linarith only [(le_abs_self _).trans h]

theorem moment (hn : 2 ≤ N) :
    test (law G N β) (part β d p j s u) (part β d p j s u) ≤ price β d := by
  let w := fun U : Field G N => weight β U
  let a := part β d p j s u
  let T := turn d p j s u
  let S := turn d p j (!s) (!u)
  let g := fun U => a (T U) * coord (loop p U) j
  have c : Continuous w := weight_cont ct β
  have b : Continuous g := (a.continuous.comp (turn_cont _ _ _ _ _)).mul (comp_cont p j)
  have e (U : Field G N) : w U * g U ≤ price β d * w (S U) := by
    have q := abs_le.mp (bound (loop p U) j)
    have q' : coord (loop p U) j ^ 2 ≤ 1 := by nlinarith only [q.1,q.2]
    have h := density β d p j s u hn U
    apply le_trans _ h
    simp only [g,a,T,part,ContinuousMap.coe_mk,cancel,w]
    have k : 0 < weight β U := Real.exp_pos _
    have k' : 0 < weight β (turn d p j s u U) := Real.exp_pos _
    exact mul_le_mul_of_nonneg_left (by
      linarith only [mul_le_mul_of_nonneg_right q' (div_pos k k').le]) k.le
  have i := (c.mul b).integrable_of_hasCompactSupport (μ := base G N)
    (HasCompactSupport.of_compactSpace _)
  have z := integral_mono i (((c.comp (turn_cont d p j (!s) (!u))).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)).const_mul (price β d)) e
  simp only [Function.comp_apply] at z
  rw [integral_const_mul,haar_twist d p j (!s) (!u) w] at z
  rw [transfer,law_int ct]
  have wp : 0 < ∫ U, w U ∂base G N := by
    have wi := c.integrable_of_hasCompactSupport (μ := base G N) (HasCompactSupport.of_compactSpace _)
    apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le) wi).mpr
    change 0 < (base G N) (Function.support w)
    rw [show Function.support w = Set.univ from Set.eq_univ_of_forall
      (fun _ => (Real.exp_pos _).ne'),measure_univ]
    exact zero_lt_one
  exact (div_le_iff₀ wp).mpr z

#print axioms moment
#print axioms haar_twist
#print axioms transfer
#print axioms density
end ObliqueWilson.Response

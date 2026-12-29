import Positions

/-! The same test vector represents a translation in every reconstruction. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem span_rule (P : PositiveSpan → Prop)
    (hx : ∀ X : Upper, P (posTupleVec X)) (hz : P 0)
    (ha : ∀ X Y, P X → P Y → P (X+Y))
    (hs : ∀ (c : ℂ) X, P X → P (c • X)) (Z : PositiveSpan) : P Z := by
  rcases Z with ⟨F,hF⟩
  induction hF using Submodule.span_induction with
  | mem F hF =>
    obtain ⟨X,rfl⟩ := hF
    exact hx X
  | zero => exact hz
  | add F G hf hg ihf ihg => exact ha ⟨F,hf⟩ ⟨G,hg⟩ ihf ihg
  | smul c F hf ih => exact hs c ⟨F,hf⟩ ih

theorem shifted_test (a : Fin 3 → ℝ) (Z : PositiveSpan) :
    ∃ W : PositiveSpan, ∀ (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)),
      HasReconstruction σ hp →
      posClass σ hp W = spaceShift σ hp a (posClass σ hp Z) := by
  induction Z using span_rule with
  | hx X => exact ⟨posTupleVec (shifted X a),fun _ _ hr => vector_shifted hr X a⟩
  | hz => exact ⟨0,by intros; simp⟩
  | ha X Y hX hY =>
    obtain ⟨P,hP⟩ := hX
    obtain ⟨Q,hQ⟩ := hY
    exact ⟨P+Q,fun σ hp hr => by rw [map_add,hP σ hp hr,hQ σ hp hr,map_add,map_add]⟩
  | hs c X hX =>
    obtain ⟨P,hP⟩ := hX
    exact ⟨c • P,fun σ hp hr => by rw [map_smul,hP σ hp hr,map_smul,map_smul]⟩

def later (X : Upper) (t : ℝ≥0) : Upper :=
  ⟨push (translate ((t:ℝ) • timeBasisVec)) X.val, by
    intro f hf
    rw [push_translate_val,pushList_translate] at hf
    obtain ⟨g,hg,rfl⟩ := List.mem_map.mp hf
    intro y hy
    have h := X.property g hg (show y - (t:ℝ) • timeBasisVec ∈ tsupport g from
      tsupport_comp_subset_preimage g (continuous_id.sub continuous_const) hy)
    change 0 < y 3 - (t:ℝ) * timeBasisVec 3 at h
    have he : timeBasisVec 3 = 1 := by
      simp [timeBasisVec,PeriodicLattice.coordVec,TimeAxis.timeIdx]
    rw [he,mul_one] at h
    exact lt_of_le_of_lt t.coe_nonneg (sub_pos.mp h)⟩

theorem later_test (t : ℝ≥0) (Z : PositiveSpan) :
    ∃ W : PositiveSpan, ∀ (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)),
      HasReconstruction σ hp →
      posClass σ hp W = timeShift σ hp t (posClass σ hp Z) := by
  induction Z using span_rule with
  | hx X =>
    refine ⟨posTupleVec (later X t),fun σ hp hr => ?_⟩
    have he := hr.2.1.2.1 0 (posTupleVec (later X t))
    rw [(dynamics hr).zero, NNReal.coe_zero, zero_smul] at he
    rw [he, hr.2.1.2.1]
    have hid (Y : SepTuple) : push (SeparatedTuples.translate 0) Y = Y := by
      apply Subtype.ext
      rw [push_translate_val, pushList_translate]
      convert List.map_id Y.val using 2
      funext f u
      exact congrArg f (sub_zero u)
    simp only [posTupleVec,pushSpan_basisVec,hid,later]
  | hz => exact ⟨0,by intros; simp⟩
  | ha X Y hX hY =>
    obtain ⟨P,hP⟩ := hX
    obtain ⟨Q,hQ⟩ := hY
    exact ⟨P+Q,fun σ hp hr => by rw [map_add,hP σ hp hr,hQ σ hp hr,map_add,map_add]⟩
  | hs c X hX =>
    obtain ⟨P,hP⟩ := hX
    exact ⟨c • P,fun σ hp hr => by rw [map_smul,hP σ hp hr,map_smul,map_smul]⟩

def defect (σ : TupleFunctional) (r : ℝ) (Z : PositiveSpan) (k : ℕ) :=
  obs σ Z (k+1) - r * obs σ Z k

theorem age (r : ℝ) (k : ℕ) (Z : PositiveSpan) :
    ∃ W : PositiveSpan, ∀ σ, HasUniqueVacuum σ → defect σ r W 0 = defect σ r Z k := by
  obtain ⟨W,hW⟩ := later_test k Z
  refine ⟨W,fun σ hs => ?_⟩
  obtain ⟨hp,hr,_⟩ := hs
  have h (i : ℕ) : obs σ W i = obs σ Z (k+i) := by
    let T := timeShift σ hp
    have d := dynamics hr
    have hm (v) : move T (T k v) = T k (move T v) := by
      change T k v - T (1+1) (T k v) = T k (v - T (1+1) v)
      rw [map_sub,← d.add,add_comm,d.add]
    rw [readout hr,readout hr,orbit,orbit,hW σ hp hr,Nat.cast_add]
    change ‖T i (move T (T k _))‖^2 = ‖T (k+i) _‖^2
    rw [hm,← d.add,add_comm]
  simp only [defect,h,add_zero,zero_add]

#print axioms span_rule
#print axioms shifted_test
#print axioms later_test
#print axioms age
end
end Phase

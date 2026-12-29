import Fixed

/-! A fixed probe and fixed displacement at a given late rate. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {r d : ℝ}
    {X : PositiveSpan} {N : ℕ}

theorem positive_stride (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hd : 0 < d) (hz : ∀ x, Start X N d (A.comp x)) : 0 < N := by
  obtain ⟨x⟩ := inhabited ha
  obtain ⟨p,hr,_⟩ := Excitation.unique hs A ha x
  by_contra! h
  have hn : N = 0 := Nat.eq_zero_of_le_zero h
  have hu : space N = 0 := by ext i; fin_cases i <;> simp [hn,space]
  have he : obs (A.comp x) (iter N X 1) 1 = 0 := by
    rw [readout hr]
    change ‖Phase.pulse (A.comp x) p (iter N X 1) 1‖^2 = 0
    rw [pulse_iter hr N X 0,hu,hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,sub_self]
    simp
  linarith only [he,hd,(hz x).1,(hz x).2]

theorem later_all (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hr : 0 < r) (h : ∀ x, ∃ k, 0 < Phase.defect (A.comp x) r X k) :
    ∀ᶠ k in atTop, ∀ x, 0 < Phase.defect (A.comp x) r X k := by
  have := ha.compact
  let f x k := obs (A.comp x) X k / r^k
  have hc (k) : Continuous fun x => f x k := (average ha X k).1.div_const _
  have hv (x) (i : ℕ) : 2 * f x (i+1) ≤ f x i + f x (i+2) := by
    unfold f
    rw [pow_succ r (i+1),pow_succ r i]
    field_simp
    linarith only [Phase.obs_curved (Excitation.unique hs A ha x) X r i]
  have he (x) (i : ℕ) : f x i < f x (i+1) ↔ 0 < Phase.defect (A.comp x) r X i := by
    unfold f Phase.defect
    rw [pow_succ,← div_div,div_right_comm (obs _ _ (i+1)),
      div_lt_div_iff_of_pos_right (pow_pos hr i),lt_div_iff₀ hr,mul_comm,sub_pos]
  have hh (x) : ∃ i, f x i < f x (i+1) := by
    obtain ⟨i,hi⟩ := h x
    exact ⟨i,(he x i).mpr hi⟩
  filter_upwards [uniform_growth f hc hv hh] with k hk
  exact fun x => (he x k).mp (hk x)

theorem every_order (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hr : 0 < r) (hn : 0 < N) {k : ℕ} (h : ∀ x, 0 < Phase.defect (A.comp x) r X k)
    (m : ℕ) :
    ∀ᶠ t in atTop, ∀ x, 0 < Phase.defect (A.comp x) r (iter N X m) t := by
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  apply later_all hs ha hr
  intro x
  by_contra! bad
  exact (h x).not_ge ((threshold (Excitation.unique hs A ha x)
    (hc A ha x).clustering hr hn X m).mp bad k)

def Runs (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (a r : ℝ)
    (N : ℕ) (Z : PositiveSpan) :=
  (∀ H : ℕ, ∀ᶠ m in atTop,
    (∀ i : Fin H, ∀ x, Phase.defect (A.comp x) a (iter N Z m) (i.val+1) < 0) ∧
    ∀ᶠ j in atTop, ∀ i : Fin H, reading (F j) a (iter N Z m) (i.val+1) < 0) ∧
  ∀ m : ℕ, ∀ᶠ t in atTop,
    (∀ x, 0 < Phase.defect (A.comp x) r (iter N Z m) t) ∧
    ∀ᶠ j in atTop, 0 < reading (F j) r (iter N Z m) t

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem runs (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    (ha : A.IsCanonical (centredOf S)) (hd : 0 < d) (hz : ∀ x, Start X N d (A.comp x))
    {q : ℝ} (hq : Phase.Best A q) (hr : 0 < r) (hu : r < q) :
    ∃ Z, Runs A (values L M g₀ K v) (1 - 1 / expense N) r N Z := by
  obtain ⟨Z,δ,k,hδ,hZ,hk⟩ := fixed_test hs ha hd hz hq hr hu
  refine ⟨Z,fun H => ?_,fun m => ?_⟩
  · filter_upwards [finite_horizon hs ha hδ hZ H] with m hm
    refine ⟨hm,eventually_all.mpr (fun i => ?_)⟩
    have h := torus_sign hw ha (Z := iter N Z m) (r := 1 - 1 / expense N) (a := -1)
      (t := i.val+1) (fun x => by rw [neg_one_mul,neg_pos]; exact hm i x)
    simpa using h
  · filter_upwards [every_order hs ha hr (positive_stride hs ha hd hz) hk m] with t ht
    refine ⟨ht,?_⟩
    have h := torus_sign hw ha (Z := iter N Z m) (r := r) (a := 1) (t := t)
      (fun x => by rw [one_mul]; exact ht x)
    simpa using h

def RepeatedResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ (N : ℕ) (a q : ℝ), 0 < N ∧ 0 < a ∧ a < 1 ∧ Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        ∀ r : ℝ, 0 < r → r < q → ∃ Z, Runs A (values L M g₀ K v) a r N Z

theorem su2_repeated : FixedObservableLimit RepeatedResult := by
  obtain ⟨L₀,h⟩ := su2_windows
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,X,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨N,d,hd,hz,_⟩ := hx A ha
  obtain ⟨Y,hy⟩ := common_entry hs
  obtain ⟨q,hq⟩ := Phase.optimum ha (Excitation.unique hs A ha) (hy A ha)
  have hc : 1 < expense N := by unfold expense Momentum.costAt; linarith [Nat.cast_nonneg (α := ℝ) N]
  have hp := (constants N).1
  refine ⟨N,1 - 1 / expense N,q,positive_stride hs ha hd hz,sub_pos.mpr ?_,
    sub_lt_self _ (by positivity),hq,Phase.positive_iff hs ha hq,
    fun r hr hu => runs hw hs ha hd hz hq hr hu⟩
  rwa [div_lt_iff₀ hp,one_mul]

#print axioms positive_stride
#print axioms later_all
#print axioms every_order
#print axioms runs
#print axioms su2_repeated
end
end SpatialRank

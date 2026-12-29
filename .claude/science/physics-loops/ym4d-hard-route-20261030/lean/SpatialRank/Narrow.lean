import Moments

/-! At a fixed displacement, an unproved normalization change is needed
only for a small first difference. Failure of a gap would violate this
estimate in every fixed order, with one initial test. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {e : ℕ → ℕ → ℝ} {N : ℕ} {r δ : ℝ}

def massSum (N : ℕ) (f : ℕ → ℝ) (t : ℕ) :=
  ∑ i ∈ Finset.range (period N), f (t+i)

def Small (N : ℕ) (δ : ℝ) (f g : ℕ → ℝ) (t : ℕ) :=
  0 < g t ∧ g t < δ * f t ∧ expense N * g t < massSum N g t

theorem unnormalized (h : Estimates (expense N) e) (m t : ℕ) :
    massSum N (e (m+1)) t ≤ expense N * e m t := by
  have hc := (constants N).1
  calc
    _ ≤ ∑ i ∈ Finset.range (period N), expense N * (e m (t+i) - e m (t+(i+1))) :=
      Finset.sum_le_sum fun i _ => h.loss m (t+i)
    _ ≤ _ := by
      rw [← Finset.mul_sum,Finset.sum_range_sub' (fun i => e m (t+i)),Nat.add_zero]
      exact mul_le_mul_of_nonneg_left (sub_le_self _ (h.pos _ _)) hc.le

theorem normalized (h : Estimates (expense N) e) (m t : ℕ) (hl : e m t ≤ e (m+1) t) :
    massSum N (e (m+1)) t ≤ expense N * e (m+1) t :=
  (unnormalized h m t).trans (mul_le_mul_of_nonneg_left hl (constants N).1.le)

theorem narrow_at (h : Estimates (expense N) e) (hr : 0 < r) (hu : r ≤ 1)
    (hd : expense N * (1-r) ≤ δ) (hw : 1/2 < r^(period N)) (m : ℕ)
    (t : ℕ) (ht : r * e m t < e m (t+1))
    (hk : ∀ k ≥ t, r * e (m+1) k < e (m+1) (k+1)) :
    Small N δ (e m) (e (m+1)) t := by
  obtain ⟨hc,hp⟩ := constants N
  let g := e (m+1)
  have hg : 0 < g t := (mul_nonneg hr.le (h.pos (m+1) t)).trans_lt
    ((hk t le_rfl).trans_le (h.falls (m+1) t))
  have hl (j : ℕ) : r^j * g t ≤ g (t+j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [pow_succ',mul_assoc]
      exact (mul_le_mul_of_nonneg_left ih hr.le).trans (hk _ (Nat.le_add_right t j)).le
  refine ⟨hg,?_,?_⟩
  · linarith only [h.loss m t,mul_lt_mul_of_pos_left ht hc,
      mul_le_mul_of_nonneg_right hd (h.pos m t)]
  · calc
      _ < ∑ _i ∈ Finset.range (period N), 1/2 * g t := by
        rw [Finset.sum_const,Finset.card_range,nsmul_eq_mul,hp]
        change expense N * g t < _
        linarith only [mul_pos hc hg]
      _ ≤ _ := Finset.sum_le_sum fun i hi => le_trans
        (mul_le_mul_of_nonneg_right (hw.le.trans
          (pow_le_pow_of_le_one hr.le hu (Finset.mem_range.mp hi).le)) hg.le) (hl i)

theorem choose_factor (N : ℕ) (hd : 0 < δ) :
    ∃ r : ℝ, 0 < r ∧ r < 1 ∧ expense N * (1-r) ≤ δ ∧ 1/2 < r^(period N) := by
  have h : Tendsto (fun r : ℝ => r) (𝓝[<] 1) (𝓝 1) := tendsto_id.mono_left nhdsWithin_le_nhds
  have h₀ := (tendsto_const_nhds (x := (1:ℝ)) |>.sub h).const_mul (expense N)
  rw [sub_self,mul_zero] at h₀
  have h₁ := h.pow (period N)
  rw [one_pow] at h₁
  have hi : ∀ᶠ r : ℝ in 𝓝[<] 1, r < 1 := self_mem_nhdsWithin
  exact ((h.eventually_const_lt zero_lt_one).and (hi.and
    ((h₀.eventually_le_const hd).and (h₁.eventually_const_lt (by norm_num : (1:ℝ)/2 < 1))))).exists

variable {A : DecompositionData} {S : CumulantFamily} {X : PositiveSpan}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

def Low (N : ℕ) (δ : ℝ) (X : PositiveSpan) (m t : ℕ)
    (f : PositiveSpan → ℕ → ℝ) :=
  Small N δ (f (iter N X m)) (f (iter N X (m+1))) t

theorem pass_low (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {m t : ℕ} (h : Low N δ X m t (obs (centredOf S))) :
    ∀ᶠ j in atTop, Low N δ X m t (fun Z => diff (values L M g₀ K v j Z)) := by
  have h₀ := readout_limit hw (iter N X m) t
  have h₁ := readout_limit hw (iter N X (m+1)) t
  have h₂ := tendsto_finsetSum (Finset.range (period N)) (fun i _ =>
    readout_limit hw (iter N X (m+1)) (t+i))
  exact (h₁.eventually_const_lt h.1).and ((h₁.eventually_lt (h₀.const_mul δ) h.2.1).and
    ((h₁.const_mul (expense N)).eventually_lt h₂ h.2.2))

def Failure (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (N : ℕ) (δ : ℝ) :=
  ∃ X : PositiveSpan, ∀ m : ℕ, ∀ᶠ t in atTop,
    (∀ x, Low N δ X m t (obs (A.comp x))) ∧
    ∀ᶠ j in atTop, Low N δ X m t (fun Z => diff (F j Z))

theorem failure (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    (ha : A.IsCanonical (centredOf S)) {q : ℝ} (hq : Phase.Best A q)
    (hn : 0 < N) (hr : 0 < r) (hu : r < q)
    (hd : expense N * (1-r) ≤ δ) (hw' : 1/2 < r^(period N)) :
    Failure A (values L M g₀ K v) N δ := by
  obtain ⟨W,d,hp,h⟩ := Phase.below hs ha hq hr hu
  have hW := every_order hs ha hr hn (X := W) (k := 0) (fun x => hp.trans_le (h x))
  have h₁ := hu.le.trans hq.2.1
  have he (n t : ℕ) (ht : ∀ x, 0 < Phase.defect (A.comp x) r (iter N W n) t) :
      0 < Phase.defect (centredOf S) r (iter N W n) t := by
    have hh := positive_mean ha (a := 1) (r := r) (Z := iter N W n) (t := t)
      (fun x => by rw [one_mul]; exact ht x)
    simpa using hh
  refine ⟨W,fun m => ?_⟩
  obtain ⟨l,hl⟩ := eventually_atTop.mp (hW (m+1))
  filter_upwards [hW m,eventually_ge_atTop l] with t ht hlt
  constructor
  · intro x
    exact narrow_at (component hs ha x N W) hr h₁ hd hw' m t (sub_pos.mp (ht x))
      fun i hi => sub_pos.mp (hl i (hlt.trans hi) x)
  · apply pass_low hw
    exact narrow_at (mean_probe N W ha (fun x => component hs ha x N W)) hr h₁ hd hw' m t
      (sub_pos.mp (he _ _ ht)) fun i hi => sub_pos.mp (he _ _ (hl i (hlt.trans hi)))

#print axioms unnormalized
#print axioms normalized
#print axioms narrow_at
#print axioms choose_factor
#print axioms pass_low
#print axioms failure
end
end SpatialRank

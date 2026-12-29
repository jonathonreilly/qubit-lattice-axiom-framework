import Threshold

/-! Choose the test once for a specified late rate. Changing the early
horizon will change only its spatial difference order. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {A : DecompositionData} {S : CumulantFamily} {X : PositiveSpan}
    {N : ℕ} {d r : ℝ}

def gain (N : ℕ) (X : PositiveSpan) (σ : TupleFunctional) :=
  obs σ (iter N X 1) 1 - obs σ X 1

theorem gain_cts (ha : A.IsCanonical σ) (N : ℕ) (X : PositiveSpan) :
    Continuous fun x => gain N X (A.comp x) :=
  (average ha (iter N X 1) 1).1.sub (average ha X 1).1

theorem gain_scale (hr : HasReconstruction σ p) (b : ℝ) (N : ℕ) (X : PositiveSpan) :
    gain N ((b:ℂ) • X) σ = b^2 * gain N X σ := by
  have ht (W) : obs σ W 1 = ‖Phase.pulse σ p W 1‖^2 := readout hr W 1
  have he : Phase.pulse σ p (iter N ((b:ℂ) • X) 1) 1 =
      (b:ℂ) • Phase.pulse σ p (iter N X 1) 1 := by
    rw [pulse_iter hr N _ 0,pulse_iter hr N X 0]
    simp only [iter,Phase.pulse,map_smul,smul_sub]
  rw [gain,ht,ht,he,gain,ht,ht]
  simp only [Phase.pulse,map_smul,norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,
    sq_abs,mul_sub]

theorem joined_gain (hr : HasReconstruction σ p) (N : ℕ) (X Y : PositiveSpan) (n : ℕ) :
    gain N (joined X Y n) σ =
      obs σ (joined (iter N X 1) (iter N Y 1) n) 1 - obs σ (joined X Y n) 1 := by
  let U := spaceShift σ p
  have hu (a b : Point) (v : PhysicalSpace σ p) : U a (U b v) = U b (U a v) := by
    have h := hr.2.2.1.2.2.2.1
    unfold U
    rw [← mul_apply_eq_comp,← mul_apply_eq_comp,← h.map_add,← h.map_add,add_comm]
  have he : posClass σ p (iter N (joined X Y n) 1) =
      posClass σ p (joined (iter N X 1) (iter N Y 1) n) := by
    rw [iter_class hr N _ 0,show iter N (joined X Y n) 0 = joined X Y n from rfl]
    simp only [joined,map_add,shift_class hr]
    rw [iter_class hr N X 0,iter_class hr N Y 0]
    simp only [iter,map_sub]
    rw [show spaceShift σ p (space N) (spaceShift σ p (space n) (posClass σ p Y)) = _
      from hu (space N) (space n) (posClass σ p Y)]
    unfold U
    abel
  unfold gain
  simp only [readout hr,he]

theorem gain_limit (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (N : ℕ) (X Y : PositiveSpan) (x : ℕ → A.space) :
    Tendsto (fun n => gain N (joined X Y n) (A.comp (x n)) -
      (gain N X (A.comp (x n)) + gain N Y (A.comp (x n)))) atTop (𝓝 0) := by
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  let τ n := A.comp (x n)
  choose p hr _ using fun n => Excitation.unique hs A ha (x n)
  have he (P Q : PositiveSpan) : Tendsto (fun n => obs (τ n) (joined P Q n) 1 -
      (obs (τ n) P 1 + obs (τ n) Q 1)) atTop (𝓝 0) := by
    have ht := Phase.pulse_mix (σ := τ) (hp := p) hr (fun n => (hc A ha (x n)).clustering) P Q 1
    have h₁ := ((Complex.continuous_re.tendsto _).comp ht).const_mul (2:ℝ)
    rw [Complex.zero_re,mul_zero] at h₁
    exact h₁.congr fun n => (Phase.add_error (hr n) P Q _ n 1 (shift_class (hr n) _ _)).symm
  have h := (he (iter N X 1) (iter N Y 1)).sub (he X Y)
  rw [sub_zero] at h
  apply h.congr
  intro n
  rw [joined_gain (hr n)]
  unfold gain τ
  ring

theorem positive_gain (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (X Y : PositiveSpan) (h : ∀ x, 0 < gain N X (A.comp x) + gain N Y (A.comp x)) :
    ∀ᶠ n in atTop, ∀ x, 0 < gain N (joined X Y n) (A.comp x) := by
  have := ha.compact
  have := inhabited ha
  let f x := gain N X (A.comp x) + gain N Y (A.comp x)
  let g n x := gain N (joined X Y n) (A.comp x)
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty
    ((gain_cts ha N X).add (gain_cts ha N Y)).continuousOn
  choose x _ hx using fun n => isCompact_univ.exists_isMinOn Set.univ_nonempty
    (gain_cts ha N (joined X Y n)).continuousOn
  have hd := gain_limit hs ha N X Y x
  filter_upwards [hd.eventually_const_lt (neg_lt_zero.mpr (h u))] with n hn
  intro y
  have hl : f u ≤ f (x n) := hu (Set.mem_univ _)
  have hy : g n (x n) ≤ g n y := hx n (Set.mem_univ _)
  change -f u < g n (x n) - f (x n) at hn
  change 0 < g n y
  linarith only [hl,hy,hn]

theorem start_gain (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (h : ∀ x, 0 < gain N X (A.comp x)) :
    ∃ d : ℝ, 0 < d ∧ ∀ x, Start X N d (A.comp x) := by
  have := ha.compact
  have := inhabited ha
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty (gain_cts ha N X).continuousOn
  refine ⟨gain N X (A.comp u) / 3,div_pos (h u) (by norm_num),fun x => ?_⟩
  have hl : gain N X (A.comp u) ≤ gain N X (A.comp x) := hu (Set.mem_univ x)
  obtain ⟨p,hr,_⟩ := Excitation.unique hs A ha x
  let v := Phase.pulse (A.comp x) p X 1
  let U := spaceShift (A.comp x) p (space N)
  have hv : obs (A.comp x) X 1 = ‖v‖^2 := readout hr _ _
  have he : obs (A.comp x) (iter N X 1) 1 = ‖v - U v‖^2 := by
    rw [readout hr]
    exact congrArg (fun w => ‖w‖^2) (pulse_iter hr N X 0 1)
  have hb := pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le v (U v)) 2
  rw [show ‖U v‖ = ‖v‖ from shift_norm hr _ _] at hb
  have hd := h u
  unfold gain at hl
  unfold Start gain
  unfold gain at hd
  constructor <;> linarith only [hl,hv,he,hb,hd]

theorem fixed_test (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hd : 0 < d) (hz : ∀ x, Start X N d (A.comp x))
    {q : ℝ} (hq : Phase.Best A q) (hr : 0 < r) (hu : r < q) :
    ∃ (W : PositiveSpan) (δ : ℝ) (k : ℕ), 0 < δ ∧
      (∀ x, Start W N δ (A.comp x)) ∧ ∀ x, 0 < Phase.defect (A.comp x) r W k := by
  have := ha.compact
  have := inhabited ha
  obtain ⟨s,hrs,hsq⟩ := exists_between hu
  obtain ⟨Y,c,hc,hy⟩ := Phase.below hs ha hq (hr.trans hrs) hsq
  have hh (x) : -gain N X (A.comp x) < 0 := by
    unfold gain
    linarith only [hd,(hz x).2]
  obtain ⟨b,hb⟩ := (weigh (gain_cts ha N X).neg (gain_cts ha N Y).neg hh).exists
  let P := (b:ℂ) • X
  have h₀ (x) : 0 < gain N P (A.comp x) + gain N Y (A.comp x) := by
    obtain ⟨_,hp,_⟩ := Excitation.unique hs A ha x
    unfold P
    rw [gain_scale hp]
    have h' := hb x
    simp only [Pi.neg_apply] at h'
    linarith only [h']
  obtain ⟨k,hk⟩ := (late hs ha hr hrs hc P Y hy).exists
  have hl := joined_sign hs ha P Y 1 r k (fun x => by rw [one_mul]; exact hk x)
  obtain ⟨n,hn,hn'⟩ := ((positive_gain hs ha P Y h₀).and hl).exists
  obtain ⟨δ,hδ,hz'⟩ := start_gain hs ha hn
  exact ⟨joined P Y n,δ,k,hδ,hz',fun x => by simpa using hn' x⟩

#print axioms gain_cts
#print axioms gain_scale
#print axioms joined_gain
#print axioms gain_limit
#print axioms positive_gain
#print axioms start_gain
#print axioms fixed_test
end
end SpatialRank

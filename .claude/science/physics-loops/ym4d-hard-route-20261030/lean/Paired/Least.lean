import UniformGrid

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {I : Type} [Fintype I] {σ : TupleFunctional}
    {A : DecompositionData} {S : CumulantFamily} {r : ℝ} {Z : PositiveSpan}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem continuous_mix (σ : TupleFunctional) (Y : I → PositiveSpan) (r : ℝ) (k : ℕ) :
    Continuous fun z : Vec I => Phase.defect σ r (mix Y z) k := by
  have hv (i : I) : Continuous fun z : Vec I => z i := PiLp.continuous_apply 2 (fun _ => ℂ) i
  simp only [continuum,quad]
  apply Complex.continuous_re.comp
  refine continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ => ?_
  exact (Complex.continuous_conj.comp (hv i)).mul ((hv j).mul continuous_const)

theorem mean_scale (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (hr : 0 < r) {s : ℝ} (h : r < s) {i k : ℕ} (hi : i ≤ k) (Z : PositiveSpan) :
    Phase.defect σ s Z i / s^i ≤ Phase.defect σ r Z k / s^k := by
  have := ha.compact
  have := ha.isProb
  have ht := hr.trans h
  have hi' (a n) : Integrable (fun x => Phase.defect (A.comp x) a Z n) A.law :=
    (Phase.continuous_defect ha a Z n).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [← mean_defect ha,← mean_defect ha r Z k,← integral_div,← integral_div]
  apply integral_mono ((hi' s i).div_const _) ((hi' r k).div_const _)
  intro x
  have hn : 0 ≤ obs (A.comp x) Z k := by
    rw [← Phase.square (hs x)]
    exact sq_nonneg _
  exact (Phase.increasing ht (Phase.obs_curved (hs x) Z s) hi).trans
    (div_le_div_of_nonneg_right (sub_le_sub_left (mul_le_mul_of_nonneg_right h.le hn) _)
      (pow_pos ht k).le)

/-- The direction can be chosen after the cutoff. Allow a fixed positive
exponentially small slack at the target rate. -/
def Upper (F : ℕ → PositiveSpan → ℕ → ℝ) (Y : I → PositiveSpan) (r : ℝ) (k : ℕ) :=
  ∃ᶠ j in atTop, ∃ z : Vec I, ‖z‖ = 1 ∧ reading (F j) r (mix Y z) k ≤ r^k

theorem least (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hr : 0 < r) {Y : I → PositiveSpan} {k : ℕ} (h : Upper (values L M g₀ K v) Y r k) :
    ∃ z : Vec I, ‖z‖ = 1 ∧ Phase.defect (centredOf S) r (mix Y z) k ≤ 2 * r^k := by
  obtain ⟨j,⟨z,hz,hz'⟩,hj⟩ :=
    (Filter.Frequently.and_eventually h (all_coefficients hw Y r k (pow_pos hr k))).exists
  exact ⟨z,hz,by linarith only [hz',(abs_lt.mp (hj z hz)).1]⟩

/-- Use any s > r, so that the slack divided by s^k tends to zero.
A single subsequence of directions suffices for all s and ages. -/
theorem freeze (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hr : 0 < r)
    {Y : I → PositiveSpan} (h : ∃ᶠ k in atTop, Upper (values L M g₀ K v) Y r k) :
    ∃ z : Vec I, ‖z‖ = 1 ∧ ∀ k, Phase.defect (centredOf S) r (mix Y z) k ≤ 0 := by
  have h₀ (n : ℕ) : ∃ k ≥ n, ∃ z : Vec I, ‖z‖ = 1 ∧
      Phase.defect (centredOf S) r (mix Y z) k ≤ 2 * r^k := by
    obtain ⟨k,hk,hn⟩ := (h.and_eventually (eventually_ge_atTop n)).exists
    exact ⟨k,hn,least hw hr hk⟩
  choose k hk z hz hl using h₀
  obtain ⟨u,hu,f,hf,ht⟩ := (isCompact_sphere (0 : Vec I) 1).tendsto_subseq
    (x := z) (fun n => by simpa using hz n)
  have hk' : Tendsto k atTop atTop := tendsto_atTop_mono hk tendsto_id
  have hkf := hk'.comp hf.tendsto_atTop
  refine ⟨u,by simpa using hu,fun i => ?_⟩
  have main (s : ℝ) (h' : r < s) : Phase.defect (centredOf S) s (mix Y u) i ≤ 0 := by
    have hp := hr.trans h'
    have hb := (tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg hr.le hp.le)
      ((div_lt_one hp).mpr h')).comp hkf
    have hd := (((continuous_mix (centredOf S) Y s i).tendsto u).comp ht).div_const (s^i)
    suffices hh : Phase.defect (centredOf S) s (mix Y u) i / s^i ≤ 0 by
      simpa only [zero_mul] using (div_le_iff₀ (pow_pos hp i)).mp hh
    have hb' := hb.const_mul 2
    rw [mul_zero] at hb'
    apply le_of_tendsto_of_tendsto hd hb'
    filter_upwards [hkf.eventually (eventually_ge_atTop i)] with n hn
    refine (mean_scale ha (Excitation.unique hs A ha) hr h' hn (mix Y (z (f n)))).trans ?_
    refine (div_le_div_of_nonneg_right (hl (f n)) (pow_pos hp _).le).trans_eq ?_
    simp only [mul_div_assoc,← div_pow,Function.comp_apply]
  have hc : Tendsto (fun s : ℝ => Phase.defect (centredOf S) s (mix Y u) i)
      (𝓝[>] r) (𝓝 (Phase.defect (centredOf S) r (mix Y u) i)) := by
    have hc' : Continuous fun s : ℝ => Phase.defect (centredOf S) s (mix Y u) i := by
      unfold Phase.defect
      fun_prop
    exact (hc'.tendsto r).mono_left nhdsWithin_le_nhds
  have he : ∀ᶠ s in 𝓝[>] r, r < s := self_mem_nhdsWithin
  exact le_of_tendsto hc (he.mono main)

theorem from_rare (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (hr : 0 < r) {Z : PositiveSpan} (h : RareBound (obs σ Z) r) (x : A.space) (k : ℕ) :
    Phase.defect (A.comp x) r Z k ≤ 0 := by
  have := ha.compact
  have := ha.isProb
  let a (j : ℕ) (y : A.space) := obs (A.comp y) Z (k+j)
  apply sub_nonpos.mpr
  refine separate (μ := A.law) (a := a) hr ?_ (fun j => (average ha Z (k+j)).1) ?_ ?_ ?_ x
  · intro y s hys hz
    obtain ⟨u,hus,ho,hyu⟩ := mem_nhds_iff.mp hys
    have hy : y ∈ measureSupport A.law := by rw [ha.measureSupport_eq]; exact Set.mem_univ y
    exact hy ⟨u,⟨ho,measure_mono_null hus hz⟩,hyu⟩
  · intro j y
    unfold a
    rw [← Phase.square (hs y)]
    exact sq_nonneg _
  · intro y j
    simpa only [a,Nat.add_assoc] using Phase.obs_curved (hs y) Z r (k+j)
  · obtain ⟨B,hB⟩ := h
    refine ⟨r^k * B,frequently_atTop.mpr fun n => ?_⟩
    obtain ⟨i,hi,hn⟩ := (hB.and_eventually (eventually_ge_atTop (k+n))).exists
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le ((Nat.le_add_right k n).trans hn)
    refine ⟨j,Nat.le_of_add_le_add_left hn,?_⟩
    dsimp only [a]
    rw [(average ha Z _).2]
    exact hi.trans_eq (by rw [pow_add]; ring)

theorem mean_phase (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (hr : 0 < r) (h : ∀ i, Phase.defect σ r Z i ≤ 0) (x : A.space) (k : ℕ) :
    Phase.defect (A.comp x) r Z k ≤ 0 := by
  apply from_rare ha hs hr _ x k
  refine ⟨obs σ Z 0,Eventually.frequently (Eventually.of_forall fun j => ?_)⟩
  induction j with
  | zero => simp
  | succ j ih =>
    exact (sub_nonpos.mp (h j)).trans
      ((mul_le_mul_of_nonneg_left ih hr.le).trans_eq (by rw [pow_succ]; ring))

#print axioms continuous_mix
#print axioms mean_scale
#print axioms least
#print axioms freeze
#print axioms from_rare
#print axioms mean_phase
end
end Paired

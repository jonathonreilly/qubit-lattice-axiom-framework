import Ray

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {σ : TupleFunctional} {r m : ℝ}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

def Compare (F : ℕ → PositiveSpan → ℕ → ℝ) (X : PositiveSpan) (b n : ℕ) (a : ℝ) :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop,
    along (fun Z => diff (F j Z)) X b (n+1) ≤ a * along (fun Z => diff (F j Z)) X b n + ε

theorem compare_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (X : PositiveSpan) (b n : ℕ) (a : ℝ) :
    Compare (values L M g₀ K v) X b n a ↔
      along (obs (centredOf S)) X b (n+1) ≤ a * along (obs (centredOf S)) X b n := by
  have h (i : ℕ) :
      Tendsto (fun j => along (fun Z => diff (values L M g₀ K v j Z)) X b i)
        atTop (𝓝 (along (obs (centredOf S)) X b i)) := readout_limit hw _ _
  constructor
  · intro hc
    exact le_of_forall_pos_le_add fun ε he =>
      le_of_tendsto_of_tendsto_of_frequently (h (n+1)) (((h n).const_mul a).add_const ε) (hc ε he)
  · intro hc ε he
    have ht := (h (n+1)).sub ((h n).const_mul a)
    exact (ht.eventually_lt_const ((sub_nonpos.mpr hc).trans_lt he)).frequently.mono
      fun j hj => (sub_lt_iff_lt_add'.mp hj).le

theorem averaged (ha : A.IsCanonical σ) (X : PositiveSpan) (b n : ℕ) (a : ℝ)
    (h : ∀ x, along (obs (A.comp x)) X b (n+1) ≤ a * along (obs (A.comp x)) X b n) :
    along (obs σ) X b (n+1) ≤ a * along (obs σ) X b n := by
  have := ha.compact
  have := ha.isProb
  have hi (i) : Integrable (fun x => along (obs (A.comp x)) X b i) A.law :=
    (average ha (iter 1 X i) (b*i)).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hh := integral_mono (hi (n+1)) ((hi n).const_mul a) h
  unfold along at *
  rw [integral_const_mul,(average ha _ _).2,(average ha _ _).2] at hh
  exact hh

theorem wilson_upper (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (X : PositiveSpan) (b n : ℕ) :
    Compare (values L M g₀ K v) X b n (8 / ((b:ℝ)+2)) := by
  apply (compare_iff hw _ _ _ _).mpr
  apply averaged ha
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  intro x
  have hh := hp A ha x
  obtain ⟨p,hr,_⟩ := hh.reconstruction.conditions.2.2
  exact ray_upper hr (Momentum.cone hr (hh.reconstruction.energyBound p 0)) _ _ _

/-- A single crossing on an unbounded set of strides, depending on X. -/
def Strides (F : ℕ → PositiveSpan → ℕ → ℝ) (m : ℝ) :=
  ∀ X, ∃ᶠ b in atTop, ∃ n, Compare F X b n (4 * (Real.exp (-m)^2)^b)

theorem first_step (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (h : Strides (values L M g₀ K v) m) (X : PositiveSpan) :
    RareBound (obs (centredOf S) (iter 1 X 1)) (Real.exp (-m)^2) := by
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,hl,_⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨_,hr,_⟩ := hl.reconstruction.2.2
  refine ⟨4 * obs (centredOf S) X 0,(h X).mono fun b hb => ?_⟩
  obtain ⟨n,hn⟩ := hb
  let a := 4 * (Real.exp (-m)^2)^b
  let f := along (obs (centredOf S)) X b
  have ha : 0 < a := by unfold a; positivity
  have he : f (n+1) ≤ a * f n := (compare_iff hw _ _ _ _).mp hn
  have h₀ : Phase.slope a f 0 ≤ 0 := (Phase.increasing ha
    (ray_curve hr X b a) (Nat.zero_le n)).trans
    (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr he) (pow_pos ha _).le)
  have hf : f 1 ≤ a * f 0 := sub_nonpos.mp (by simpa [Phase.slope] using h₀)
  unfold f along at hf
  rw [mul_one,mul_zero] at hf
  change obs (centredOf S) (iter 1 X 1) b ≤ a * obs (centredOf S) X 0 at hf
  exact hf.trans_eq (by unfold a; ring)

theorem strides_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m) :
    Strides (values L M g₀ K v) m ↔ ∀ x, HasMassGap (A.comp x) m := by
  have hu := Excitation.unique hs A ha
  constructor
  · intro h x
    apply (Phase.step_iff (hu x) hm).mpr
    intro X
    obtain ⟨_,_,hc⟩ := hs.2.2
    obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
    have hr : 0 < Real.exp (-m)^2 := by positivity
    have hi := from_rare ha hu hr (first_step hw hs h X) x
    exact (unchanged (hu x) (hp A ha x).clustering hr (by decide : 0 < 1) X).mp hi 0
  · intro h X
    apply Eventually.frequently
    refine Eventually.of_forall fun b => ⟨0,(compare_iff hw _ _ _ _).mpr (averaged ha _ _ _ _ ?_)⟩
    intro x
    obtain ⟨p,hr,_⟩ := hu x
    have hh : obs (A.comp x) (iter 1 X 1) 0 ≤ 4 * obs (A.comp x) X 0 := by
      have he (Z) : obs (A.comp x) Z 0 = ‖Phase.pulse (A.comp x) p Z 0‖^2 := readout hr Z 0
      rw [he,he,pulse_iter hr 1 X 0]
      refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le _ _) 2).trans_eq ?_
      rw [shift_norm hr,show iter 1 X 0 = X from rfl]
      ring
    unfold along
    rw [Nat.zero_add,mul_one,mul_zero]
    exact (exp_readout (h x) (iter 1 X 1) b).trans
      ((mul_le_mul_of_nonneg_left hh (by positivity)).trans_eq (by rw [show iter 1 X 0 = X from rfl]; ring))

#print axioms compare_iff
#print axioms averaged
#print axioms wilson_upper
#print axioms first_step
#print axioms strides_iff
end
end Paired

import Differences

/-! The first difference raises the squared norm for one fixed shift.
The displacement is chosen before the array size, order or age. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily}
    {Z : PositiveSpan} {d : ℝ} {N : ℕ}

def Start (Z : PositiveSpan) (N : ℕ) (d : ℝ) (σ : TupleFunctional) :=
  d ≤ obs σ Z 1 ∧ obs σ Z 1 + d ≤ obs σ (iter N Z 1) 1

theorem pulse_iter {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    (hr : HasReconstruction σ p) (N : ℕ) (Z : PositiveSpan) (m t : ℕ) :
    Phase.pulse σ p (iter N Z (m+1)) t = Phase.pulse σ p (iter N Z m) t -
      spaceShift σ p (space N) (Phase.pulse σ p (iter N Z m) t) := by
  simp only [Phase.pulse,iter_class hr,map_sub,moves hr,time_space hr]

theorem seed (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (he : ∀ x, Excites (A.comp x) Z) :
    ∃ (N : ℕ) (d : ℝ), 0 < d ∧ ∀ x, Start Z N d (A.comp x) := by
  have := ha.compact
  have := ha.isProb
  have hn : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  obtain ⟨x₀,_⟩ := hn.exists
  obtain ⟨x,_,hmin⟩ := isCompact_univ.exists_isMinOn ⟨x₀,Set.mem_univ _⟩
    (average ha Z 1).1.continuousOn
  let d := obs (A.comp x) Z 1 / 2
  have hu := Excitation.unique hs A ha
  have hd : 0 < d := half_pos (motion (hu x) (he x) 1).1
  have hl (y) : 2*d ≤ obs (A.comp y) Z 1 := by
    rw [show 2*d = obs (A.comp x) Z 1 by unfold d; ring]
    exact hmin (Set.mem_univ y)
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  by_contra! bad
  choose y hy using fun n => bad n d hd
  let σ (n) := A.comp (y n)
  choose p hr _ using fun n => hu (y n)
  have ht := Phase.pulse_mix (σ := σ) (hp := p) hr (fun n => (hc A ha (y n)).clustering) Z Z 1
  have ht' := (Complex.continuous_re.tendsto _).comp ht
  rw [Complex.zero_re] at ht'
  obtain ⟨n,hn⟩ := (ht'.eventually_lt_const (half_pos hd)).exists
  let v := Phase.pulse (σ n) (p n) Z 1
  let U := spaceShift (σ n) (p n) (space n)
  change (⟪v,U v⟫_ℂ).re < d/2 at hn
  have hpulse : Phase.pulse (σ n) (p n) (iter n Z 1) 1 = v - U v := by
    exact pulse_iter (hr n) n Z 0 1
  have heq : obs (σ n) (iter n Z 1) 1 =
      ‖v‖^2 - 2 * (⟪v,U v⟫_ℂ).re + ‖v‖^2 := by
    rw [readout (hr n)]
    change ‖Phase.pulse (σ n) (p n) (iter n Z 1) 1‖^2 = _
    rw [hpulse,norm_sub_sq (𝕜 := ℂ),show ‖U v‖ = ‖v‖ from shift_norm (hr n) _ _]
    rfl
  have hv : obs (σ n) Z 1 = ‖v‖^2 := readout (hr n) _ _
  have hb : 2*d ≤ obs (σ n) Z 1 := hl (y n)
  apply hy n
  change Start Z n d (σ n)
  exact ⟨by linarith only [hd,hb],by linarith only [hb,hv,heq,hn]⟩

theorem mean_start {σ : TupleFunctional} (ha : A.IsCanonical σ)
    (h : ∀ x, Start Z N d (A.comp x)) : Start Z N d σ := by
  have := ha.compact
  have := ha.isProb
  have hi (W) : Integrable (fun x => obs (A.comp x) W 1) A.law :=
    (average ha W 1).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hd := integrable_const (μ := A.law) d
  unfold Start
  rw [← (average ha Z 1).2,← (average ha (iter N Z 1) 1).2]
  have he := integral_mono ((hi Z).add hd) (hi (iter N Z 1)) (fun x => (h x).2)
  simp only [Pi.add_apply] at he
  rw [integral_add (hi Z) hd] at he
  constructor
  · simpa using integral_mono hd (hi Z) (fun x => (h x).1)
  · simpa using he

variable {ι : Type} [Fintype ι] {ε : ℝ}

theorem large_inf {U V : Submodule ℂ (Vec ι)} (hU : Large (ε/2) U)
    (hV : Large (ε/2) V) : Large ε (U ⊓ V) := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq U V
  have hl := (U ⊔ V).finrank_le
  rw [finrank_euclideanSpace] at hl
  have he : (finrank ℂ U : ℝ) + finrank ℂ V ≤ Fintype.card ι + (finrank ℂ ↥(U ⊓ V : Submodule ℂ (Vec ι)) : ℝ) := by
    exact_mod_cast h.ge.trans (Nat.add_le_add_right hl _)
  unfold Large at *
  linarith only [he,hU,hV]

#print axioms pulse_iter
#print axioms seed
#print axioms mean_start
#print axioms large_inf
end
end SpatialRank

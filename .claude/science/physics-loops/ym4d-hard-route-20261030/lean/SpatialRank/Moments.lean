import Repeated
import Integrated

/-! Weighted temporal summability with no choice of order depending
on the lag. The bound is uniform in the test and component. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)} {A : DecompositionData}
    {S : CumulantFamily} {r : ℝ}

theorem probe (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    (N : ℕ) (X : PositiveSpan) :
    Estimates (expense N) (fun n => obs σ (iter N X n)) := by
  let v n t := Phase.pulse σ p (iter N X n) t
  let U := spaceShift σ p (space N)
  let T := timeShift σ p
  have he (n t) : obs σ (iter N X n) t = ‖v n t‖^2 := readout hr _ _
  have ha (n t) : v n (t+1) = T 1 (v n t) := advance (dynamics hr) _ t
  have hf (n t) : v (n+1) t = op σ p N (v n t) := pulse_iter hr N X n t
  constructor
  · intro n t
    rw [he]
    exact sq_nonneg _
  · intro n t
    rw [he,he,ha]
    exact pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction 1 _) _
  · intro n
    rw [he,he,he,hf (n+1),hf n]
    exact op_convex hr N _
  · intro n t
    have hc' : ‖v n t‖^2 - (⟪v n t,U (v n t)⟫_ℂ).re ≤ Momentum.costAt N *
        (‖v n t‖^2 - ‖T 1 (v n t)‖^2) :=
      Momentum.spatial_cost hc (a := (N:ℝ)) (abs_of_nonneg (Nat.cast_nonneg N)).le _
    rw [he,he,he,ha,hf]
    change ‖v n t - U (v n t)‖^2 ≤ _
    rw [norm_sub_sq (𝕜 := ℂ),show ‖U (v n t)‖ = ‖v n t‖ from shift_norm hr _ _,expense]
    change ‖v n t‖^2 - 2 * (⟪v n t,U (v n t)⟫_ℂ).re + ‖v n t‖^2 ≤ _
    linarith only [hc']

def Moment (N n : ℕ) (f : PositiveSpan → ℕ → ℝ) (X : PositiveSpan) :=
  Summable (fun t => weight n t * f (iter N X (n+1)) t) ∧
    ∑' t, weight n t * f (iter N X (n+1)) t ≤ expense N ^ (n+1) * f X 0

theorem component (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (x : A.space)
    (N : ℕ) (X : PositiveSpan) : Estimates (expense N)
      (fun n => obs (A.comp x) (iter N X n)) := by
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,h⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  have hx := h A ha x
  obtain ⟨p,hr,_⟩ := hx.reconstruction.conditions.2.2
  exact probe hr (Momentum.cone hr (hx.reconstruction.energyBound p 0)) _ _

theorem mean_probe (N : ℕ) (X : PositiveSpan) (ha : A.IsCanonical σ)
    (h : ∀ x, Estimates (expense N) (fun n => obs (A.comp x) (iter N X n))) :
    Estimates (expense N) (fun n => obs σ (iter N X n)) := by
  have := ha.compact
  have := ha.isProb
  let e n t x := obs (A.comp x) (iter N X n) t
  have hi (n t) : Integrable (e n t) A.law :=
    (average ha (iter N X n) t).1.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have he (n t) : obs σ (iter N X n) t = ∫ x, e n t x ∂A.law :=
    (average ha _ _).2.symm
  constructor
  · intro n t
    rw [he]
    exact integral_nonneg fun x => (h x).pos n t
  · intro n t
    rw [he,he]
    exact integral_mono (hi _ _) (hi _ _) fun x => (h x).falls n t
  · intro n
    rw [he,he,he,← integral_const_mul,← integral_add (hi _ _) (hi _ _)]
    exact integral_mono ((hi _ _).const_mul _) ((hi _ _).add (hi _ _)) fun x => (h x).convex n
  · intro n t
    rw [he,he,he,← integral_sub (hi _ _) (hi _ _),← integral_const_mul]
    exact integral_mono (hi _ _) (((hi _ _).sub (hi _ _)).const_mul _) fun x => (h x).loss n t

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

def Budget (N n : ℕ) (F : ℕ → PositiveSpan → ℕ → ℝ) (X : PositiveSpan) :=
  ∀ l, ∀ δ : ℝ, 0 < δ → ∀ᶠ j in atTop,
    ∑ t ∈ Finset.range l, weight n t * diff (F j (iter N X (n+1))) t <
      expense N ^ (n+1) * diff (F j X) 0 + δ

theorem moments (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    (ha : A.IsCanonical (centredOf S)) (N n : ℕ) (X : PositiveSpan) :
    (∀ x, Moment N n (obs (A.comp x)) X) ∧ Moment N n (obs (centredOf S)) X ∧
      Budget N n (values L M g₀ K v) X := by
  have h x := component hs ha x N X
  have hm := mean_probe N X ha h
  have hp := (constants N).1.le
  refine ⟨fun x => integrated (h x) hp n,integrated hm hp n,?_⟩
  intro l δ hd
  have ht := (tendsto_finsetSum (Finset.range l) (fun t _ =>
    (readout_limit hw (iter N X (n+1)) t).const_mul (weight n t))).sub
      ((readout_limit hw X 0).const_mul (expense N ^ (n+1)))
  have hl := partial_bound hm hp n l
  filter_upwards [ht.eventually_lt_const ((sub_nonpos.mpr hl).trans_lt hd)] with j hj
  exact (sub_lt_iff_lt_add'.mp hj)

theorem divergent (hs : HasUniqueVacuum σ) (hr : 0 < r) {X : PositiveSpan}
    (h : ∀ᶠ k in atTop, 0 < Phase.defect σ r X k) :
    ¬Summable fun k => obs σ X k / r^k := by
  intro hh
  obtain ⟨k,hk⟩ := h.exists
  have hp (i) : 0 ≤ obs σ X i / r^i := by
    obtain ⟨_,hr',_⟩ := id hs
    rw [readout hr',orbit]
    positivity
  have hb : ∃ b, ∀ i, obs σ X i ≤ b * r^i :=
    ⟨_,fun i => (div_le_iff₀ (pow_pos hr i)).mp (hh.le_tsum i (fun j _ => hp j))⟩
  exact hk.not_ge ((bound_iff hs hr).mpr hb k)

def MomentResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      (∀ N n X, (∀ x, Moment N n (obs (A.comp x)) X) ∧
        Moment N n (obs (centredOf S)) X ∧ Budget N n (values L M g₀ K v) X) ∧
      ∃ (N : ℕ) (a q : ℝ), 0 < N ∧ 0 < a ∧ a < 1 ∧ Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        ∀ r : ℝ, 0 < r → r < q → ∃ X, Runs A (values L M g₀ K v) a r N X ∧
          ∀ m x, ¬Summable (fun k => obs (A.comp x) (iter N X m) k / r^k)

theorem su2_moments : FixedObservableLimit MomentResult := by
  obtain ⟨L₀,h⟩ := su2_repeated
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ⟨moments hw hs ha,?_⟩⟩
  obtain ⟨N,a,q,hn,ha₀,ha₁,hq,hiff,hh⟩ := hx A ha
  refine ⟨N,a,q,hn,ha₀,ha₁,hq,hiff,fun r hr hu => ?_⟩
  obtain ⟨X,hX⟩ := hh r hr hu
  refine ⟨X,hX,fun m x => divergent (Excitation.unique hs A ha x) hr ?_⟩
  filter_upwards [hX.2 m] with k hk
  exact hk.1 x

#print axioms probe
#print axioms component
#print axioms mean_probe
#print axioms moments
#print axioms divergent
#print axioms su2_moments
end
end SpatialRank

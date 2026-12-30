import Translate
import Wilson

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
    {A : DecompositionData} {S : CumulantFamily} {r q D : ℝ}

theorem joint (ha : A.IsCanonical σ) (Y : I → PositiveSpan) (r : ℝ) (k : ℕ) :
    Continuous fun u : A.space × Vec I => Phase.defect (A.comp u.1) r (mix Y u.2) k := by
  have hv (i : I) : Continuous fun u : A.space × Vec I => u.2 i :=
    (PiLp.continuous_apply 2 (fun _ => ℂ) i).comp continuous_snd
  have hm (i j : I) : Continuous fun u : A.space × Vec I =>
      matrixAt r Y k (A.comp u.1).spanExtension i j :=
    (barycenter ha (sense r (Y i) (Y j) k)).1.comp continuous_fst
  simp only [continuum,quad]
  apply Complex.continuous_re.comp
  refine continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ => ?_
  exact (Complex.continuous_conj.comp (hv i)).mul ((hv j).mul (hm i j))

theorem compact_margin {E : Type*} [TopologicalSpace E] {T : Set E}
    (ht : IsCompact T) (hn : T.Nonempty) (f : E → ℝ)
    (hc : Continuous f) (hp : ∀ x ∈ T, 0 < f x) :
    ∃ b > 0, ∀ x ∈ T, b < f x := by
  obtain ⟨u,hu,hl⟩ := ht.exists_isMinOn hn hc.continuousOn
  refine ⟨f u/2,half_pos (hp u hu),fun y hy => ?_⟩
  have hv : f u ≤ f y := hl hy
  exact (half_lt_self (hp u hu)).trans_le hv

set_option maxHeartbeats 600000 in
theorem common_lag (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hr : 0 < r)
    (Y : I → PositiveSpan)
    (h : ∀ x, ∀ z : Vec I, ‖z‖ = 1 → ∃ k, 0 < Phase.defect (A.comp x) r (mix Y z) k) :
    ∃ k : ℕ, ∃ b > 0, ∀ x, ∀ z : Vec I, ‖z‖ = 1 → b < Phase.defect (A.comp x) r (mix Y z) k := by
  have := ha.compact
  let T := (Set.univ : Set A.space) ×ˢ Metric.sphere (0 : Vec I) 1
  have ht : IsCompact T := isCompact_univ.prod (isCompact_sphere _ _)
  have mem (x : A.space) (z : Vec I) (hz : ‖z‖ = 1) : (x,z) ∈ T :=
    ⟨Set.mem_univ x,by simpa using hz⟩
  by_cases hn : T.Nonempty
  · let f (k) (u : A.space × Vec I) := Phase.defect (A.comp u.1) r (mix Y u.2) k
    let U (k) := {u | 0 < f k u}
    obtain ⟨s,hcover⟩ := ht.elim_finite_subcover U
      (fun i => isOpen_lt continuous_const (joint ha Y r i))
      (fun u hu => Set.mem_iUnion.mpr (h u.1 u.2 (by simpa using hu.2)))
    let k := s.sup id
    have hp (u) (hu : u ∈ T) : 0 < f k u := by
      obtain ⟨m,hm,hu'⟩ := Set.mem_iUnion₂.mp (hcover hu)
      obtain ⟨t,he⟩ := Nat.exists_eq_add_of_le (show m ≤ k from Finset.le_sup (f := id) hm)
      have h₀ : 0 < f m u := hu'
      rw [he]
      exact (mul_pos h₀ (pow_pos hr t)).trans_le
        (persist (Excitation.unique hs A ha u.1) hr (X := mix Y u.2) (k := m) (b := f m u) le_rfl t)
    obtain ⟨b,hb,hl⟩ := compact_margin ht hn (f k) (joint ha Y r k) hp
    refine ⟨k,b,hb,?_⟩
    intro x z hz
    change b < f k (x,z)
    exact hl (x,z) (mem x z hz)
  · exact ⟨0,1,zero_lt_one,fun x z hz => (hn ⟨_,mem x z hz⟩).elim⟩

def Grid (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (r : ℝ) :=
  ∃ X : PositiveSpan, ∀ D : ℝ, 0 < D → ∀ (I : Type) [Fintype I] (s : I → Site),
    Function.Injective s → ∃ k : ℕ, ∃ c > 0, Full A F r c k (array s D X)

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem grid (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Phase.Best A q)
    (hr : 0 < r) (hu : r < q) : Grid A (values L M g₀ K v) r := by
  obtain ⟨X,δ,hd,h⟩ := Phase.below hs ha hq hr hu
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  refine ⟨X,fun D hD I inst s hi => ?_⟩
  have hpos (x) (z : Vec I) (hz : ‖z‖ = 1) :
      ∃ k, 0 < Phase.defect (A.comp x) r (mix (array s D X) z) k := by
    by_contra! bad
    have hn : z ≠ 0 := norm_ne_zero_iff.mp (by rw [hz]; exact one_ne_zero)
    exact (hd.trans_le (h x)).not_ge ((stencil_iff (Excitation.unique hs A ha x)
      (hc A ha x).clustering hD hr hi hn X).mp bad 0)
  obtain ⟨k,b,hb,h⟩ := common_lag hs ha hr (array s D X) hpos
  exact ⟨k,b/2,half_pos hb,transfer hw hs ha hr hb h⟩

#print axioms joint
#print axioms compact_margin
#print axioms common_lag
#print axioms grid
end
end Paired

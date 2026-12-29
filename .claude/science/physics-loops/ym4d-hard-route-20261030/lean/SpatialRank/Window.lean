import Seed
import Average

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {ι : Type} [Fintype ι]
    {s : ι → Site} {D d ε : ℝ} {N : ℕ} {Z : PositiveSpan} {σ : TupleFunctional}

def Window (N : ℕ) (d : ℝ) (e : ℕ → ℕ → ℝ) : Prop :=
  ∀ n, d/2 ≤ e n 0 ∧ ∀ k ≤ n,
    (4:ℝ)^k * e n (period N * k) ≤ e n 0 ∧
    ∀ b : ℕ, (b:ℝ)^k * e n (b*k) ≤ expense N ^ k * e n 0

def Regular (σ : TupleFunctional) (s : ι → Site) (D : ℝ) (N : ℕ)
    (Z : PositiveSpan) (ε d : ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
    ∀ z ∈ V, ‖z‖ = 1 → Window N d (energy s D N Z z σ)

theorem regular (hd : 0 < d) (h : Start Z N d σ)
    (hl : ∀ z, Estimates (expense N) (energy s D N Z z σ))
    (ha : ∀ i : Fin 2, let W := iter N Z i.val;
      Typical (ε/2) (d/4) (Phase.defect σ 0 W 0)
        (fun z => Phase.defect σ 0 (mix (array s D W) z) 0)) :
    Regular σ s D N Z ε d := by
  obtain ⟨U,hU,hu⟩ := ha 0
  obtain ⟨V,hV,hv⟩ := ha 1
  refine ⟨U ⊓ V,large_inf hU hV,?_⟩
  intro z hz hone
  let e := energy s D N Z z σ
  have h₀ : |e 0 0 - obs σ Z 1| < d/4 := by
    have hh := hu z hz.1 hone
    simp only [Phase.defect,zero_mul,sub_zero] at hh
    exact hh
  have h₁ : |e 1 0 - obs σ (iter N Z 1) 1| < d/4 := by
    have hh := hv z hz.2 hone
    simp only [Phase.defect,zero_mul,sub_zero] at hh
    exact hh
  have hi : e 0 0 ≤ e 1 0 := by
    linarith only [h.2,hd,(abs_lt.mp h₀).2,(abs_lt.mp h₁).1]
  have lo : d/2 ≤ e 0 0 := by linarith only [hd,h.1,(abs_lt.mp h₀).1]
  obtain ⟨hc,hb⟩ := constants N
  intro n
  refine ⟨lo.trans (order_mono (hl z) hi (Nat.zero_le n)),fun k hk => ?_⟩
  exact ⟨geometric (hl z) hc hi hk hb,powers (hl z) hc.le hi hk⟩

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem windows (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hd : 0 < d) (h : ∀ x, Start Z N d (A.comp x)) (he : 0 < ε) :
    ∀ᶠ D : ℝ in atTop, ∀ (ι : Type) [Fintype ι] (s : ι → Site), Function.Injective s →
      (∀ x, Regular (A.comp x) s D N Z ε d) ∧ Regular (centredOf S) s D N Z ε d := by
  have hb (i : Fin 2) := arrays hw hs ha (iter N Z i.val) 0 (half_pos he)
    (show 0 < d/4 by positivity)
  filter_upwards [eventually_all.mpr hb] with D hD
  intro I inst u hu
  have hh (i) := hD i I u hu 0
  refine ⟨fun x => regular hd (h x) (fun z => (laws u D N Z z hs ha).1 x)
    (fun i => (hh i).1 x),regular hd (mean_start ha h)
      (fun z => (laws u D N Z z hs ha).2) ?_⟩
  intro i
  obtain ⟨V,hV,hz,_⟩ := (hh i).2
  exact ⟨V,hV,hz⟩

#print axioms regular
#print axioms windows
end
end SpatialRank

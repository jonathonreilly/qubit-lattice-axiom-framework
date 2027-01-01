import RadiusChannelConverse

/-! Use one common subsequence for a positive ratio near the reference and a drop at escaping distances. No rate of escape is prescribed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

def samples (ρ : ℕ → ℕ) (h : StrictMono ρ) : Mesh where
  B n := L.B (ρ n)
  β n := L.β (ρ n)
  a n := L.a (ρ n)
  Z n := L.Z (ρ n)
  t n := L.t (ρ n)
  bp n := L.bp (ρ n)
  pos n := L.pos (ρ n)
  fine := L.fine.comp h.tendsto_atTop
  fits r hr := h.tendsto_atTop.eventually (L.fits r hr)
  scale r hr := (L.scale r hr).comp h.tendsto_atTop

theorem along (ρ : ℕ → ℕ) (h : StrictMono ρ) :
    ∃ ψ, StrictMono ψ ∧ ∃ u : ℝ → ℝ, realizes L (ρ ∘ ψ) u := by
  obtain ⟨ψ,s,u,e⟩ := extract (samples L ρ h)
  refine ⟨ψ,s,u,fun t ht a ha => ?_⟩
  unfold Averages.AtTime at ha
  exact e t ht (a ∘ ρ) (ha.comp h.tendsto_atTop)

def holds (δ m : ℝ) (j n : ℕ) :=
  0 < unit L n ∧ δ * unit L n ≤ Averages.raw L n (grid L n 1) ∧
    ∃ k, j ≤ k ∧ passes L m n k

def two_checks := ∃ δ m : ℝ, 0 < δ ∧ 0 < m ∧
  ∀ j : ℕ, ∃ᶠ n in atTop, holds L δ m j n

theorem select (test : two_checks L) :
    ∃ φ, StrictMono φ ∧ (∃ u : ℝ → ℝ, realizes L φ u) ∧ sustained L φ ∧
      ∃ m, 0 < m ∧ late L m φ := by
  obtain ⟨δ,m,p,q,r⟩ := test
  have k (j : ℕ) : ∃ n, j ≤ n ∧ holds L δ m j n := frequently_atTop.mp (r j) j
  choose a h e using k
  have t : Tendsto a atTop atTop := tendsto_atTop_mono h tendsto_id
  obtain ⟨σ,s,d⟩ := strictMono_subseq_of_tendsto_atTop t
  obtain ⟨ψ,i,u,l⟩ := along L _ d
  refine ⟨_,d.comp i,⟨u,l⟩,⟨δ,p,Eventually.frequently (.of_forall fun n =>
    ⟨(e (σ (ψ n))).1,(e (σ (ψ n))).2.1⟩)⟩,m,q,fun j => ?_⟩
  apply Eventually.frequently
  filter_upwards [(s.comp i).tendsto_atTop.eventually_ge_atTop j] with n a
  obtain ⟨k,b,c⟩ := (e (σ (ψ n))).2.2
  exact ⟨k,a.trans b,c⟩

#print axioms along
#print axioms select
end Channel
end ObliqueWilson.Time.Staple.Radius

import RadiusOriginThreshold

/-! Finite test for unshifted reconstruction. The same meshes must support the short-time comparisons and the late pair. Each short lag has its own constant. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

def small (k : ℕ) : ℝ := 1/((k:ℝ)+2)

theorem small_pos (k : ℕ) : 0 < small k := by unfold small; positivity

theorem small_lt (k : ℕ) : small k < 1 := by
  rw [small,div_lt_one (by positivity)]
  linarith [(Nat.cast_nonneg k : (0:ℝ) ≤ k)]

theorem short {t : ℝ} (a : 0 < t) : ∃ k, small k < t := by
  obtain ⟨k,h⟩ := exists_nat_gt (1/t)
  exact ⟨k,by rw [small,div_lt_iff₀ (by positivity)]; nlinarith [(div_lt_iff₀ a).mp h]⟩

def check (c : ℕ → ℝ) (n k : ℕ) :=
  0 < reference L n (small k) ∧ c k * reference L n (small k) ≤ unit L n

def tests := ∃ (c : ℕ → ℝ) (m : ℝ), (∀ k, 0 < c k) ∧ 0 < m ∧
  ∀ j : ℕ, ∃ᶠ n in atTop, (∀ k ≤ j, check L c n k) ∧
    ∃ k, j ≤ k ∧ passes L m n k

theorem pick (g : tests L) :
    ∃ φ, StrictMono φ ∧ control L φ ∧ (∃ u, realizes L φ u) ∧ ∃ m, 0 < m ∧ late L m φ := by
  obtain ⟨c,m,p,q,e⟩ := g
  have w (j : ℕ) : ∃ n, j ≤ n ∧ (∀ k ≤ j, check L c n k) ∧ ∃ k, j ≤ k ∧ passes L m n k :=
    frequently_atTop.mp (e j) j
  choose a b h z using w
  have t : Tendsto a atTop atTop := tendsto_atTop_mono b tendsto_id
  obtain ⟨σ,s,d⟩ := strictMono_subseq_of_tendsto_atTop t
  obtain ⟨ψ,i,u,l⟩ := along L _ d
  refine ⟨_,d.comp i,?_,⟨u,l⟩,m,q,?_⟩
  · intro x hx
    obtain ⟨k,r⟩ := short hx
    refine ⟨_,small_pos k,small_lt k,r,_,p k,?_⟩
    filter_upwards [(s.comp i).tendsto_atTop.eventually_ge_atTop k] with n r
    exact h _ k r
  intro j
  apply Eventually.frequently
  filter_upwards [(s.comp i).tendsto_atTop.eventually_ge_atTop j] with n r
  obtain ⟨k,o,f⟩ := z (σ (ψ n))
  exact ⟨k,r.trans o,f⟩

#print axioms small_pos
#print axioms small_lt
#print axioms short
#print axioms pick
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

import GapChain.SeedStatement

/-!
# Row 2350, stage 1: the coupling-descent architecture, abstract form

Everything here is stated for an arbitrary function `Φ : ℝ → ℕ → ℝ` (a pressure defect as a
function of the inverse coupling and of the lattice side) and an arbitrary coupling sequence
`β : ℕ → ℝ`. Nothing here uses the Wilson action. The abstract form is what lets the
comparator statements be made in Lean: a comparator is another pair `(Φ, β)`.

Nodes:
* `AnchorOn Φ β L n S`  : `Φ (β K) (n L^K) ≤ S` at all late cutoffs `K` (same lattice, own coupling).
* `AFOn β ℓ c`          : `β k / (k ℓ) → c` (the bare inverse coupling grows linearly in the cutoff).
* `CrossOn Φ L n S s`   : there are `Δ ≥ 0` and `b₀` such that on every late lattice `n L^K`,
                          `Φ ≤ S` at a coupling `b'` gives `Φ ≤ s` at every coupling `b` with
                          `b₀ ≤ b ≤ b' - Δ` (a crossover of bounded width in the coupling).
* `SeedOn Φ β L r`      : `Φ (β k) (r L^k) ≤ 1/100` for infinitely many `k`.

Main theorem `seedOn_of_nodes`: `AFOn` (with `ℓ, c > 0`), `AnchorOn` at level `S` and `CrossOn`
from `S` to `1/100` give `SeedOn` at the side `r = n L^J` for some `J`.
-/

set_option autoImplicit false
noncomputable section

open Filter
open scoped Topology

namespace GapChain.Campaign

/-- The anchor: at every late cutoff `K` the lattice of side `n L^K`, at its own coupling
`β K`, has `Φ ≤ S`. -/
def AnchorOn (Φ : ℝ → ℕ → ℝ) (β : ℕ → ℝ) (L n : ℕ) (S : ℝ) : Prop :=
  ∀ᶠ K : ℕ in atTop, Φ (β K) (n * L ^ K) ≤ S

/-- Bounded crossover width in the coupling, from the level `S` to the level `s`, uniformly
on the late lattices `n L^K`. -/
def CrossOn (Φ : ℝ → ℕ → ℝ) (L n : ℕ) (S s : ℝ) : Prop :=
  ∃ Δ b₀ : ℝ, 0 ≤ Δ ∧ ∀ᶠ K : ℕ in atTop, ∀ b b' : ℝ, b₀ ≤ b → b + Δ ≤ b' →
    Φ b' (n * L ^ K) ≤ S → Φ b (n * L ^ K) ≤ s

/-- Linear growth of the coupling sequence in the cutoff index, with slope `c` in units `ℓ`. -/
def AFOn (β : ℕ → ℝ) (ℓ c : ℝ) : Prop :=
  Tendsto (fun k : ℕ => β k / ((k : ℝ) * ℓ)) atTop (𝓝 c)

/-- The seed for the pair `(Φ, β)` at the side `r`. -/
def SeedOn (Φ : ℝ → ℕ → ℝ) (β : ℕ → ℝ) (L r : ℕ) : Prop :=
  {k : ℕ | Φ (β k) (r * L ^ k) ≤ 1 / 100}.Infinite

/-- A sequence converges if every infinite set of indices contains a subsequence along which
it converges to the same limit. -/
theorem tendsto_of_subseq_in_every_infinite {f : ℕ → ℝ} {c : ℝ}
    (h : ∀ A : Set ℕ, A.Infinite → ∃ K : ℕ → ℕ+, StrictMono K ∧ (∀ j, (K j : ℕ) ∈ A) ∧
      Tendsto (fun j => f (K j)) atTop (𝓝 c)) : Tendsto f atTop (𝓝 c) := by
  rw [Filter.tendsto_iff_forall_eventually_mem]
  intro U hU
  by_contra hnot
  have hfreq : ∃ᶠ k : ℕ in atTop, f k ∉ U := not_eventually.mp hnot
  have hA : {k : ℕ | f k ∉ U}.Infinite := Nat.frequently_atTop_iff_infinite.mp hfreq
  obtain ⟨K, -, hmem, hlim⟩ := h _ hA
  obtain ⟨j, hj⟩ := (hlim.eventually_mem hU).exists
  exact hmem j hj

theorem AFOn.eventually_lower {β : ℕ → ℝ} {ℓ c : ℝ} (h : AFOn β ℓ c) (hℓ : 0 < ℓ)
    (hc : 0 < c) : ∀ᶠ k : ℕ in atTop, c / 2 * ((k : ℝ) * ℓ) < β k := by
  have h' : Tendsto (fun k : ℕ => β k / ((k : ℝ) * ℓ)) atTop (𝓝 c) := h
  have hlt : c / 2 < c := by linarith
  have h1 : ∀ᶠ k : ℕ in atTop, c / 2 < β k / ((k : ℝ) * ℓ) :=
    h'.eventually (lt_mem_nhds hlt)
  filter_upwards [h1, eventually_ge_atTop 1] with k hk hk1
  have hk0 : (0 : ℝ) < (k : ℝ) := by exact_mod_cast hk1
  have hpos : 0 < (k : ℝ) * ℓ := mul_pos hk0 hℓ
  exact (lt_div_iff₀ hpos).mp hk

/-- Under `AFOn` the couplings pass every bound. -/
theorem AFOn.eventually_ge {β : ℕ → ℝ} {ℓ c : ℝ} (h : AFOn β ℓ c) (hℓ : 0 < ℓ)
    (hc : 0 < c) (b₀ : ℝ) : ∀ᶠ k : ℕ in atTop, b₀ ≤ β k := by
  have hpos : 0 < c / 2 * ℓ := by positivity
  obtain ⟨N, hN⟩ := exists_nat_ge (b₀ / (c / 2 * ℓ))
  filter_upwards [h.eventually_lower hℓ hc, eventually_ge_atTop N] with k hk hkN
  have hNk : (N : ℝ) ≤ (k : ℝ) := by exact_mod_cast hkN
  have h2 : b₀ ≤ (k : ℝ) * (c / 2 * ℓ) := (div_le_iff₀ hpos).mp (hN.trans hNk)
  have e : (k : ℝ) * (c / 2 * ℓ) = c / 2 * ((k : ℝ) * ℓ) := by ring
  linarith

/-- Under `AFOn`, for every `Δ` there is a fixed number `J` of cutoff steps such that the
coupling gains at least `Δ` over `J` steps at infinitely many cutoffs. -/
theorem AFOn.frequently_gain {β : ℕ → ℝ} {ℓ c : ℝ} (h : AFOn β ℓ c) (hℓ : 0 < ℓ)
    (hc : 0 < c) (Δ : ℝ) : ∃ J : ℕ, ∃ᶠ k : ℕ in atTop, β k + Δ ≤ β (k + J) := by
  have hpos : 0 < c / 2 * ℓ := by positivity
  obtain ⟨J, hJ⟩ := exists_nat_ge ((Δ + 1) / (c / 2 * ℓ))
  refine ⟨J, ?_⟩
  by_contra hnot
  rw [not_frequently] at hnot
  obtain ⟨k₀, hk₀⟩ := eventually_atTop.mp (hnot.and (h.eventually_lower hℓ hc))
  have hind : ∀ m : ℕ, β (k₀ + m * J) ≤ β k₀ + (m : ℝ) * Δ := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      have hlt : β (k₀ + m * J + J) < β (k₀ + m * J) + Δ :=
        not_le.mp (hk₀ (k₀ + m * J) (Nat.le_add_right _ _)).1
      have he : k₀ + (m + 1) * J = k₀ + m * J + J := by ring
      have e2 : (((m + 1 : ℕ) : ℝ)) * Δ = (m : ℝ) * Δ + Δ := by push_cast; ring
      rw [he, e2]
      linarith
  obtain ⟨m, hm⟩ := exists_nat_ge (max (β k₀) 1)
  have hm1 : β k₀ ≤ (m : ℝ) := (le_max_left _ _).trans hm
  have hm2 : (1 : ℝ) ≤ (m : ℝ) := (le_max_right _ _).trans hm
  have hlow := (hk₀ (k₀ + m * J) (Nat.le_add_right _ _)).2
  have hup := hind m
  have hJ' : Δ + 1 ≤ (J : ℝ) * (c / 2 * ℓ) := (div_le_iff₀ hpos).mp hJ
  have h3 : (m : ℝ) * (Δ + 1) ≤ (m : ℝ) * ((J : ℝ) * (c / 2 * ℓ)) :=
    mul_le_mul_of_nonneg_left hJ' (by linarith)
  have h4 : 0 ≤ c / 2 * ((k₀ : ℝ) * ℓ) := by positivity
  have e : c / 2 * (((k₀ + m * J : ℕ) : ℝ) * ℓ) =
      c / 2 * ((k₀ : ℝ) * ℓ) + (m : ℝ) * ((J : ℝ) * (c / 2 * ℓ)) := by push_cast; ring
  have e3 : (m : ℝ) * (Δ + 1) = (m : ℝ) * Δ + (m : ℝ) := by ring
  rw [e] at hlow
  linarith

/-- Two crossovers compose: from `S` to `S₁`, then from `S₁` to `s`. -/
theorem CrossOn.trans {Φ : ℝ → ℕ → ℝ} {L n : ℕ} {S S₁ s : ℝ} (h₁ : CrossOn Φ L n S S₁)
    (h₂ : CrossOn Φ L n S₁ s) : CrossOn Φ L n S s := by
  obtain ⟨Δ₁, b₁, hΔ₁, h₁⟩ := h₁
  obtain ⟨Δ₂, b₂, hΔ₂, h₂⟩ := h₂
  unfold CrossOn
  refine ⟨Δ₁ + Δ₂, max b₁ b₂, add_nonneg hΔ₁ hΔ₂, ?_⟩
  filter_upwards [h₁, h₂] with K hK₁ hK₂ b b' hb hbb' hS
  have hb₁ : b₁ ≤ b := (le_max_left b₁ b₂).trans hb
  have hb₂ : b₂ ≤ b := (le_max_right b₁ b₂).trans hb
  have hmid : Φ (b + Δ₂) (n * L ^ K) ≤ S₁ :=
    hK₁ (b + Δ₂) b' (by linarith) (by linarith) hS
  exact hK₂ b (b + Δ₂) hb₂ le_rfl hmid

/-- **The architecture, abstract form.** Linear growth of the couplings, the anchor at level
`S` and a bounded crossover from `S` to `1/100` give the seed at the side `n L^J`. -/
theorem seedOn_of_nodes {Φ : ℝ → ℕ → ℝ} {β : ℕ → ℝ} {L n : ℕ} {ℓ c S : ℝ}
    (hℓ : 0 < ℓ) (hc : 0 < c) (hF : AFOn β ℓ c) (hA : AnchorOn Φ β L n S)
    (hX : CrossOn Φ L n S (1 / 100)) : ∃ J : ℕ, SeedOn Φ β L (n * L ^ J) := by
  obtain ⟨Δ, b₀, -, hX⟩ := hX
  obtain ⟨J, hJ⟩ := hF.frequently_gain hℓ hc Δ
  refine ⟨J, ?_⟩
  have hshift : Tendsto (fun k : ℕ => k + J) atTop atTop := tendsto_add_atTop_nat J
  have hA0 : ∀ᶠ K : ℕ in atTop, Φ (β K) (n * L ^ K) ≤ S := hA
  have hA' : ∀ᶠ k : ℕ in atTop, Φ (β (k + J)) (n * L ^ (k + J)) ≤ S := hshift.eventually hA0
  have hX' : ∀ᶠ k : ℕ in atTop, ∀ b b' : ℝ, b₀ ≤ b → b + Δ ≤ b' →
      Φ b' (n * L ^ (k + J)) ≤ S → Φ b (n * L ^ (k + J)) ≤ 1 / 100 := hshift.eventually hX
  have hev : ∀ᶠ k : ℕ in atTop, β k + Δ ≤ β (k + J) →
      Φ (β k) (n * L ^ J * L ^ k) ≤ 1 / 100 := by
    filter_upwards [hA', hX', hF.eventually_ge hℓ hc b₀] with k hAk hXk hb hgain
    have he : n * L ^ J * L ^ k = n * L ^ (k + J) := by ring
    rw [he]
    exact hXk (β k) (β (k + J)) hb hgain hAk
  have hfin : ∃ᶠ k : ℕ in atTop, Φ (β k) (n * L ^ J * L ^ k) ≤ 1 / 100 := hJ.mp hev
  exact Nat.frequently_atTop_iff_infinite.mp hfin

/-! ## Comparators, in the abstract form -/

/-- Comparator 1 (scale-invariant models: free Maxwell, weak compact U(1) as argued in the
note). If the calibrated couplings stay bounded, the growth node is false. -/
theorem not_AFOn_of_bounded {β : ℕ → ℝ} {ℓ c B : ℝ} (hℓ : 0 < ℓ) (hc : 0 < c)
    (hB : ∀ k, β k ≤ B) : ¬ AFOn β ℓ c := by
  intro h
  obtain ⟨k, hk⟩ := (h.eventually_ge hℓ hc (B + 1)).exists
  linarith [hB k]

/-- Comparator 2 (coexistence twins, a per-torus factor, a spectator that never decays):
if `Φ > 1/100` at every coupling and side, then with the anchor and the growth node the
crossover node is false. -/
theorem not_crossOn_of_floor {Φ : ℝ → ℕ → ℝ} {β : ℕ → ℝ} {L n : ℕ} {ℓ c S : ℝ}
    (hℓ : 0 < ℓ) (hc : 0 < c) (hF : AFOn β ℓ c) (hA : AnchorOn Φ β L n S)
    (hfloor : ∀ b D, 1 / 100 < Φ b D) : ¬ CrossOn Φ L n S (1 / 100) := by
  intro hX
  obtain ⟨J, hJ⟩ := seedOn_of_nodes hℓ hc hF hA hX
  obtain ⟨k, hk⟩ := hJ.nonempty
  have hk' : Φ (β k) (n * L ^ J * L ^ k) ≤ 1 / 100 := hk
  exact absurd hk' (not_le.mpr (hfloor _ _))

/-- Comparator 2, concrete form: adding a constant `w > 1/100` to a nonnegative defect
(for example `15 log m` for an `m`-fold degenerate vacuum) falsifies the crossover node for
the sum, whenever the sum still has an anchor and the couplings grow. -/
theorem not_crossOn_add_const {Φ : ℝ → ℕ → ℝ} {β : ℕ → ℝ} {L n : ℕ} {ℓ c S w : ℝ}
    (hℓ : 0 < ℓ) (hc : 0 < c) (hF : AFOn β ℓ c) (hΦ : ∀ b D, 0 ≤ Φ b D) (hw : 1 / 100 < w)
    (hA : AnchorOn (fun b D => Φ b D + w) β L n S) :
    ¬ CrossOn (fun b D => Φ b D + w) L n S (1 / 100) :=
  not_crossOn_of_floor hℓ hc hF hA (fun b D => by linarith [hΦ b D])

/-- Comparator 3 (a defect that does not depend on the side, as for a scale-invariant
theory): the crossover node from `S` to `s` then says that the defect is at most `s` on
`[b₀, b' - Δ]` whenever it is at most `S` at `b'`. With an increasing defect `φ` this holds
with `Δ = 0`: the crossover node is not the node that separates such a model. -/
theorem crossOn_of_sideFree_mono {φ : ℝ → ℝ} {L n : ℕ} {S : ℝ} (hmono : Monotone φ) :
    CrossOn (fun b _ => φ b) L n S S := by
  unfold CrossOn
  refine ⟨0, 0, le_rfl, Filter.Eventually.of_forall fun K b b' _ hbb' hS => ?_⟩
  have hle : b ≤ b' := by linarith
  exact (hmono hle).trans hS

end GapChain.Campaign

#print axioms GapChain.Campaign.tendsto_of_subseq_in_every_infinite
#print axioms GapChain.Campaign.AFOn.eventually_lower
#print axioms GapChain.Campaign.AFOn.eventually_ge
#print axioms GapChain.Campaign.AFOn.frequently_gain
#print axioms GapChain.Campaign.CrossOn.trans
#print axioms GapChain.Campaign.seedOn_of_nodes
#print axioms GapChain.Campaign.not_AFOn_of_bounded
#print axioms GapChain.Campaign.not_crossOn_of_floor
#print axioms GapChain.Campaign.not_crossOn_add_const
#print axioms GapChain.Campaign.crossOn_of_sideFree_mono

import WilsonSliceFlowProduct

/-! Place the shorter and longer time estimates within the same period. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def reach (j L n : ℕ) := n*((4*L+2)*j)

structure Scales (w : Shift N) (j L n : ℕ) : Prop where
  short : Fits w j (L*j) 1
  long : Fits w j (reach j L n) 1
  blocks : 0 < n

theorem root_cost {E : ℝ} {n : ℕ} (e : 1 ≤ E) (pn : 0 < n) :
    ∃ M : ℝ, 1 ≤ M ∧ M^n = E := by
  refine ⟨Real.exp (Real.log E/n),Real.one_le_exp_iff.mpr
    (div_nonneg (Real.log_nonneg e) (by positivity)),?_⟩
  have hn : 0 < (n:ℝ) := by exact_mod_cast pn
  rw [← Real.exp_nat_mul,mul_div_cancel₀ _ hn.ne',Real.exp_log (zero_lt_one.trans_le e)]

namespace Scales
variable {w : Shift N} {j L n : ℕ} (h : Scales w j L n)
include h

omit [NeZero N] in
theorem widths :
    0 < j ∧ 0 < L ∧ 2*j < (4*L+2)*j ∧ (L+2)*j ≤ reach j L n ∧
      reach j L n + 2*j ≤ endpoint w j (reach j L n) ∧
      space w.inner (endpoint w j (reach j L n)) := by
  have p := h.short.start
  have q : 0 < L := Nat.pos_of_mul_pos_right
    (by have := h.short.basic; omega : 0 < L*j)
  have r : (4*L+2)*j ≤ reach j L n := Nat.le_mul_of_pos_left _ h.blocks
  exact ⟨p,q,Nat.mul_lt_mul_of_pos_right (by omega) p,
    (Nat.mul_le_mul_right j (by omega)).trans r, h.long.limit.2.2.1,h.long.limit.1⟩

omit [NeZero N] in
theorem room {k : ℕ} (hk : k ≤ reach j L n + 2*j) : space w.inner k := by
  have t := h.widths
  unfold space at *
  omega

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)] {B E z : ℝ}
  (e : 1 ≤ E) (longBound : thermal w ct β j (reach j L n) ≤ E)
include e longBound s cy

theorem path_bound {i : ℕ} (l : j ≤ i) (u : i ≤ reach j L n) :
    mass β (profile ct β w.inner (scale G N β w.H) j false i) ≤ E :=
  h.long.paths β ct s cy e longBound i l (by have := h.widths; omega)

theorem total_bound (b : 1 ≤ B) (shortBound : thermal w ct β j (L*j) ≤ B)
    (hz : 0 < z) (l : z^2 ≤ (L:ℝ)) (t : z^2*Real.log B ≤ (L:ℝ)) :
    total ct β w.inner (scale G N β w.H) j ((4*L+2)*j) n z ≤ 60^n * E^2 := by
  have a := h.widths
  have i : 2*j ≤ reach j L n := (Nat.mul_le_mul_right j (by omega : 2 ≤ L+2)).trans a.2.2.2.1
  have k := h.long.blocks β ct s cy e longBound (reach j L n) le_rfl (by omega)
  have x := h.path_bound ct s cy β e longBound (by omega) i
  have y := h.path_bound ct s cy β e longBound (by omega) (le_refl (reach j L n))
  obtain ⟨M,pm,r⟩ := root_cost e h.blocks
  rw [← r] at k x y ⊢
  exact ordered_total ct s cy β w.inner (scale_pos _ _ _ _) a.1 h.blocks a.2.1
    (h.room (Nat.le_add_right (reach j L n) _)) pm k b
    (h.short.blocks β ct s cy b shortBound _ le_rfl (by omega)) hz l t x y

end Scales
#print axioms root_cost
#print axioms Scales.widths
#print axioms Scales.total_bound
end ObliqueWilson.Time.Transfer

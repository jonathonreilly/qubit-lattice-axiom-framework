import WilsonSliceFlowScales

/-!
The long-time factor occurs squared for every number of blocks.
The short-time factor only restricts the allowed inflation.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def overhead (n : ℕ) : ℝ := 16*(2*n+1)*60^n

theorem compress {n : ℕ} {A D F X Y E : ℝ}
    (a : 1 ≤ A) (e : 1 ≤ E) (x : X ≤ 60^n * E^2) (y : Y ≤ E)
    (h : A*D*F ≤ 16*(((n:ℝ)+1)*X+n*Y)) : D*F ≤ overhead n * E^2 := by
  have u : E ≤ 60^n * E^2 := (by nlinarith only [e] : E ≤ E^2).trans
    (le_mul_of_one_le_left (sq_nonneg _) (one_le_pow₀ (by norm_num)))
  unfold overhead
  rcases le_total 0 (D*F) with p|p
  · linarith only [h,mul_le_mul_of_nonneg_right a p,
      mul_le_mul_of_nonneg_left x (by positivity : 0 ≤ (n:ℝ)+1),
      mul_le_mul_of_nonneg_left (y.trans u) (Nat.cast_nonneg (α:=ℝ) n)]
  · exact p.trans (by positivity)

variable (w : Shift N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (β : ℝ) [IsProbabilityMeasure (law G N β)] {j L n d : ℕ} {z B E t : ℝ}
include s cy tr

theorem suppress_flow (h : Scales w j L n) (b : 1 ≤ B) (e : 1 ≤ E)
    (shortBound : thermal w ct β j (L*j) ≤ B)
    (longBound : thermal w ct β j (reach j L n) ≤ E)
    (hz : 1 ≤ z) (l : z^2 ≤ (L:ℝ)) (c : z^2*Real.log B ≤ (L:ℝ))
    (ht : 1 ≤ t) (rate : z^d ≤ t^L) (hd : d ≤ n) (fit : (n:ℝ) ≤ ((n:ℝ)-d+1)*t) :
    z^d * (w.far ct β - (t^2-1)*corr G N β (2*w.b)) ≤ overhead n * E^2 := by
  have a := h.widths
  have i : (d:ℝ) ≤ n := by exact_mod_cast hd
  have y := h.path_bound ct s cy β e longBound (i:=(L+2)*j)
    (Nat.le_mul_of_pos_left _ (by omega)) a.2.2.2.1
  refine compress (by linarith only [i] : 1 ≤ (n:ℝ)-d+1) e
    (h.total_bound ct s cy β e longBound b shortBound (zero_lt_one.trans_le hz) l c) y ?_
  exact power w ct s cy tr β (scale_pos _ _ _ _) h.short.shift a.1
    a.2.2.1 (h.room le_rfl) (h.room (by omega)) hz ht rate hd fit

#print axioms compress
#print axioms suppress_flow
end ObliqueWilson.Time.Transfer

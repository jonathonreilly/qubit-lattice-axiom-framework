import WilsonSliceLadder

/-!
An arbitrary error power from two transfer identities. This theorem
requires the representation of the Wilson paths by the indicated
operators. It does not assume any high moments of the marked field.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Shift
open Fold Wave Split

theorem combine_cost {a n z t v M C B R F : ℝ}
    (n0 : 0 ≤ n) (z0 : 0 ≤ z) (t0 : 0 ≤ t) (a0 : 0 ≤ a) (fit : n ≤ a*t)
    (c0 : 0 ≤ C) (vbound : C + F ≤ v)
    (left : z*(a*v - n*M) ≤ (n+1)*16*R) (right : z*(M - t*C) ≤ 16*B) :
    a*z*(F - (t^2-1)*C) ≤ 16*((n+1)*R + n*B) := by
  linarith only [left,mul_le_mul_of_nonneg_left right n0,
    mul_le_mul_of_nonneg_left vbound (mul_nonneg a0 z0),
    mul_le_mul_of_nonneg_right fit (mul_nonneg z0 (mul_nonneg t0 c0))]

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (w : Shift N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (p : Paths w.inner.depth ct β)
  (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  [IsProbabilityMeasure (law G N β)]
  {A D : Module.End ℝ (Obs G N)} {L S : ℕ → Obs G N} {n r d : ℕ} {z t : ℝ}
  {U : Obs G N}
include tr s cy

theorem amplified (c : Chain A D L S) (short : S n = p.S) (long : L n = p.L)
    (l : Ladder β r (p.S*w.twin ct β) (p.L*w.common ct β) U)
    (hz : 1 ≤ z) (ht : 1 ≤ t) (rate : z^d ≤ t^r)
    (hd : d ≤ n) (fit : (n:ℝ) ≤ ((n:ℝ)-d+1)*t) :
    ((n:ℝ)-d+1)*z^d*(w.far ct β - (t^2-1)*corr G N β (2*w.b)) ≤
      16*(((n:ℝ)+1)*dot β p.S (Chain.loaded A D L z n) + n*mass β U) := by
  have zp : 0 < z := lt_of_lt_of_le zero_lt_one hz
  have tp : 0 < t := lt_of_lt_of_le zero_lt_one ht
  have a := dominate β c n d z hz
    (show ∀ V, |w.twin ct β V| ≤ 4 from
      fun V => predict_abs ct β tr w.outer.depth 3 (Time.reflect w.b V))
  rw [short,long,p.pair _ _ (w.twin_wall ct β cy) (w.twin_wall ct β cy)] at a
  have b := l.bound tp
  rw [w.marked ct β s cy p] at b
  let Y := second β p.S (w.twin ct β)
  let C := corr G N β (2*w.b)
  have e : z^d * (Y-t*C) ≤ 16 * mass β U := by
    rcases le_total 0 (Y-t*C) with h|h
    · exact (mul_le_mul_of_nonneg_right rate h).trans b
    · exact (mul_nonpos_of_nonneg_of_nonpos (by positivity) h).trans
        (mul_nonneg (by norm_num) (positive β _))
  have i : 0 ≤ w.mismatch ct β := (square _).pos _
  have v : C + w.far ct β ≤ energyOf β (w.twin ct β) := by
    unfold C
    linarith only [w.cost ct s cy β,i]
  have u : (d:ℝ) ≤ n := by exact_mod_cast hd
  exact combine_cost (Nat.cast_nonneg n) (by positivity) tp.le (by linarith only [u]) fit
    (corr_nn ct β s cy w.per w.late) v a e

#print axioms combine_cost
#print axioms amplified
end ObliqueWilson.Time.Shift

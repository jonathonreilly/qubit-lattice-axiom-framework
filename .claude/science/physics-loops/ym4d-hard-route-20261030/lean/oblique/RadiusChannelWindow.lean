import RadiusChannelClock

/-! A short interval around any time above the reference controls the whole oscillation, for arbitrary lattice clocks inside the interval. -/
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

open Averages

theorem unit_bound {x : ℝ} (hx : 1 < x) :
    ∀ᶠ n in atTop, reading L n x ∈ Set.Icc (0:ℝ) 1 := by
  have xp := one_pos.trans hx
  filter_upwards [L.fits 1 one_pos,earlier L (clock L one_pos) (clock L xp) hx,L.fits x xp]
    with n s h t
  exact in_unit L (show 8 ≤ base L n from le_trans (by decide) s.1) h.le t.2

theorem window (t : ℝ) (ht : 1 < t) {ε : ℝ} (ep : 0 < ε) :
    ∃ x y : ℝ, 1 < x ∧ x < t ∧ t < y ∧
      ∀ᶠ n in atTop, ∀ i j : ℕ, stamp L x n ≤ i → i ≤ stamp L y n →
        stamp L x n ≤ j → j ≤ stamp L y n → dist (value L n i) (value L n j) < ε := by
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt (1/ε) (by norm_num : (1:ℝ) < 2)
  let M := (2:ℝ)^m
  have mp : 1 ≤ M := one_le_pow₀ (by norm_num)
  let r := (t-1)/(4*M)
  have rp : 0 < r := div_pos (by linarith) (by linarith)
  have d : r*(4*M) = t-1 := div_mul_cancel₀ _ (by linarith)
  let x := t-r
  let y := t+r
  have u : 1 < x := by unfold x; nlinarith only [d,mul_le_mul_of_nonneg_left mp rp.le,rp]
  have v : x < t := by unfold x; linarith
  have w : t < y := by unfold y; linarith
  have c : 1 + M*(y-x) < y := by unfold x y; linarith only [d,ht,rp]
  refine ⟨x,y,u,v,w,?_⟩
  have a := clock L (one_pos.trans u)
  have b := clock L (one_pos.trans (ht.trans w))
  filter_upwards [L.fits 1 one_pos,earlier L (clock L one_pos) a u,placement L b (by linarith),
    separated L a b (v.trans w) c] with n h s z r₀ i j l k g f
  have p : 8 ≤ base L n := le_trans (by decide) h.1
  have q : base L n ≤ stamp L x n := s.le
  have e := difference L p q (l.trans k) (by omega) m r₀
  have drop : value L n (stamp L x n) - value L n (stamp L y n) < ε := by
    exact lt_of_mul_lt_mul_left (e.trans_lt ((div_lt_iff₀ ep).mp hm)) (by positivity)
  rw [Real.dist_eq,abs_lt]
  have upper := down L p q l (by omega)
  have lower := down L p (q.trans l) k (by omega)
  have high := down L p q g (by omega)
  have low := down L p (q.trans g) f (by omega)
  constructor <;> linarith only [drop,upper,lower,high,low]

#print axioms unit_bound
#print axioms window
end Channel
end ObliqueWilson.Time.Staple.Radius

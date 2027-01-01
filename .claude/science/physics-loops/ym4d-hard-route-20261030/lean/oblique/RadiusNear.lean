import RadiusEnds

/-! If the single plane explains enough of the signal, all the
pins in a long interval give a small total resampling cost. Compare
that cost with the smallest variance along the entire path. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

variable {B s a b t r j y i m : ℕ} {δ q ε : ℝ}

def Near (N : ℕ) [NeZero N] (B s t : ℕ) (ε δ : ℝ) : Prop :=
  ∀ y, 2*(t+s) ≤ y → y ≤ B+t →
    ∀ i ≤ s, let W := pairQ β N (t+i) y - pinQ β N y
      ε*δ < W ∧ leftCost β N t y s < 4*ε*W

theorem height_bound (per : N = 2*B) (h : Flat β N B s t q δ) :
    δ < signal β N t ∧ signal β N (t+s) ≤ signal β N t := by
  have u := h.room
  have k := Shear.Smear.time_mono β per (clover N) Shear.odd h.lo
    (Nat.le_add_right t s) (by omega)
  exact ⟨h.above.trans_le k,k⟩

theorem near (per : N = 2*B) (pos : 0 < ε) (small : ε ≤ 1/8)
    (h : Flat β N B s t (1-ε) δ)
    (single : signal β N (t+s) - pinQ β N (t+s) ≤ ε * signal β N t) :
    Near β N B s t ε δ := by
  obtain ⟨a,z⟩ := height_bound β per h
  have room := h.room
  have lo := h.lo
  intro y l u i m
  dsimp only
  obtain ⟨d,b⟩ := upper β per lo room l u
  have r : pinQ β N (t+s) ≤ pairQ β N (t+i) y :=
    (either_pin β (N:=N) (t+s) y).1.trans
      (compare β (by omega) (by omega) (by omega) (by omega) (by omega) le_rfl)
  have k := mul_le_mul_of_nonneg_right small (h.reference.trans a).le
  have w : signal β N t < 2 * (pairQ β N (t+i) y - pinQ β N y) := by
    linarith only [single,h.near,h.far,b,r,k,z]
  constructor
  · linarith only [w,a,k,mul_lt_mul_of_pos_left a pos,h.reference]
  have v := prepend β (s:=s) (by omega : 3 ≤ t) (by omega : t+s+2 ≤ y) (by omega : y+3 ≤ N)
  linarith only [v,d,(either_pin β (N:=N) (t+s) y).1,single,h.near,
    mul_lt_mul_of_pos_left w pos]

#print axioms height_bound
#print axioms near
end CloverPath
end ObliqueWilson.Time.Staple.Radius

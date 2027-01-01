import RadiusOrdered

/-! A single endpoint test whose full path of predictions loses
very little of its variance. The reference is the conditional
variance at the beginning of the path. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

variable {a b s i : ℕ} {C δ : ℝ}

def initial (a b : ℕ) (f : Obs G N) := spread β a (readAt β a b f)
def lost (a b : ℕ) (f : Obs G N) := Q β f - Q β (readAt β a b f)
def pieceLoss (a b : ℕ) (f : Obs G N) (i : ℕ) :=
  Q β (forecasts β a b f i - readAt β a (b+i) f)

structure Slow (a b s : ℕ) (C δ : ℝ) (f : Obs G N) : Prop where
  left : 3 ≤ a
  start : a+2 ≤ b
  right : b+s+3 ≤ N
  reads : (wallsAt N a (b+s)).reads f
  limited : ∀ U, |f U| ≤ 1
  small : C * lost β a b f + δ < initial β a b f

theorem slow (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (nn : 0 ≤ C) (h : ¬ Estimate β (wallsAt N a (b+s))
      (wallsAt N a b) (planes N {a}) (C+1) δ) :
    ∃ f : Obs G N, Slow β a b s C δ f := by
  unfold Estimate at h
  push Not at h
  obtain ⟨x,y,k,r,d,e⟩ := h
  refine ⟨x,left,start,right,k,d,?_⟩
  have t : lost β a b x ≤ Q β (x-y) := Strip.optimal β _ x y r
  rw [initial,spread,Sweep.retain]
  change _ < Q β x - Q β (baseAt β a x) at e
  have m := mul_le_mul_of_nonneg_left t (add_nonneg nn zero_le_one)
  unfold lost at *
  linarith only [e,m]

namespace Slow

variable (h : Slow β a b s C δ f)
include h

theorem high (nn : 0 ≤ C) : δ < initial β a b f := by
  have u : 0 ≤ lost β a b f := sub_nonneg.mpr (Strip.ceiling _ _ _)
  linarith only [h.small,mul_nonneg nn u]

theorem increment (hi : i < s) : pieceLoss β a b f i =
    Q β (readAt β a (b+(i+1)) f) - Q β (readAt β a (b+i) f) := by
  let y := forecasts β a b f i
  let x := readAt β a (b+i) f
  have k : (wallsAt N a (b+i)).reads x := project_kept _ _ ct β f
  have p : readAt β a (b+i) y = x :=
    Sweep.nested β h.left h.start h.right h.reads (by omega) hi
  apply difference
  exact ((project_test _ _ ct β y x k).symm.trans (congrArg (test _ x) p))

theorem total : ∑ i ∈ range s, pieceLoss β a b f i = lost β a b f := by
  let v := fun i => Q β (readAt β a (b+i) f)
  have k : ∑ i ∈ range s, pieceLoss β a b f i =
      ∑ i ∈ range s, (v (i+1) - v i) :=
    sum_congr rfl fun _ m => h.increment β (mem_range.mp m)
  have e : readAt β a (b+s) f = f := Wave.fixed _ ct β h.reads
  rw [k,sum_range_sub]
  simp only [v,e,Nat.add_zero,lost]

end Slow

#print axioms slow
#print axioms Slow.high
#print axioms Slow.increment
#print axioms Slow.total
end Spatial
end ObliqueWilson.Time.Staple.Radius

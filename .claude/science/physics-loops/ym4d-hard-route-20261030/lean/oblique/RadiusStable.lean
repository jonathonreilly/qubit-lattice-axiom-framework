import RadiusModes

/-! Approximate the signal in the two-plane norm. Halving a
trial leaves room for the error in its gain, including when
the total cost is zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

namespace Trial

variable (w : Trial N)

def half : Trial N := {w with h := fun p => (1/2:ℝ) • w.h p}

theorem pinned_half {a j : ℕ} (k : w.pinned a j) : w.half.pinned a j :=
  ⟨k.1,fun p hp U V => congrArg (fun y : ℝ => (1/2:ℝ) * y) (k.2 p hp U V)⟩

theorem cost_half : w.half.cost β = (1/2:ℝ)^2 * w.cost β := by
  rw [cost,cost,mul_sum]
  apply sum_congr rfl
  intro p _
  rw [mul_sum]
  apply sum_congr rfl
  intro q _
  simp only [half,entry]
  split
  · exact scale_diagonal _ _ _ _ _
  rw [scale_jump,scale_jump,map_smul,Columns.sym,map_smul,Columns.sym]
  simp only [smul_eq_mul]
  ring

theorem gain_half (f : Obs G N) : w.half.gain β f = (1/2:ℝ) * w.gain β f := by
  rw [gain,gain,mul_sum]
  apply sum_congr rfl
  intro p _
  simp only [half]
  rw [Columns.sym,map_smul,smul_eq_mul,Columns.sym]

theorem stable (hn : 2 ≤ N) (u v : Obs G N) :
    (2*w.gain β u - w.cost β)/2 - Q β (u-v) ≤
      2*w.half.gain β v - w.half.cost β := by
  have z := Columns.two β ((1/2:ℝ) • w.sum β) (u-v)
  rw [scaleQ,Columns.sym,map_smul,smul_eq_mul,Columns.sym,map_sub,action,action] at z
  rw [cost_half,gain_half]
  linarith only [z,w.bound β hn]

end Trial

theorem approximate {a j : ℕ} {u v : Obs G N} {D : Finset (Face N)} {F : Face N → Obs G N}
    (hn : 2 ≤ N) (h : Modes β j u D F) (r : (Sweep.wallsAt N a j).reads u) :
    ∃ w : Trial N, w.pinned a j ∧
      (gapStep β)^2 / 48 * (∑ p ∈ D, Q β (F p)) - Q β (u-v) ≤ 2*w.gain β v - w.cost β := by
  obtain ⟨w,k,t⟩ := simultaneous β h r
  exact ⟨w.half,w.pinned_half k,le_trans (by linarith only [t]) (w.stable β hn u v)⟩

#print axioms Trial.pinned_half
#print axioms Trial.cost_half
#print axioms Trial.gain_half
#print axioms Trial.stable
#print axioms approximate
end Spatial
end ObliqueWilson.Time.Staple.Radius

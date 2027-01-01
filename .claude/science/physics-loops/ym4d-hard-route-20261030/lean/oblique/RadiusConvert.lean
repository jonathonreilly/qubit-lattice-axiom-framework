import RadiusRound

/-! Pass from bounded continuous functions to all binary
questions on a pair of planes, at any positive additional tolerance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

open Filter Topology

theorem round_bound (x v z : Obs G N) (i : ℕ) :
    err β (flag x i) (flag (roundScore z i) i) ≤
      4 * (err β (flag x i) v + Q β (v-z)) := by
  let μ := law G N β
  have a := ((bit_int β x i).sub' (bit_int β (roundScore z i) i)).abs
  have b := ((bit_int β x i).sub' (integrable μ v.continuous)).abs
  have c := mul_int μ (v-z) (v-z)
  have h := integral_mono a ((b.add c).const_mul 4)
    (fun U => pointwise (x U) (v U) (z U) i)
  simp only [Pi.add_apply] at h
  rw [integral_const_mul,integral_add b c] at h
  exact h

variable {A B H : Region N} {K δ τ : ℝ}

theorem decisions (w : Estimate β A B H K δ) (e : 4*δ < τ) :
    Cuts β A B H (4*K) τ := by
  intro x y r t i
  have h := ((approximate β x i).add
    (((approach β x y i).const_mul K).add_const δ)).const_mul 4
  obtain ⟨n,u⟩ := (h.eventually (gt_mem_nhds
    (show 4 * (0 + (K * err β (flag x i) (flag y i) + δ)) <
      4*K * err β (flag x i) (flag y i) + τ by linarith only [e]))).exists
  let v := smooth x i n
  let z := H.given ct β v
  have k : H.reads z := project_kept _ _ ct β v
  refine ⟨roundScore z i,fun U V => congrArg (fun q => q+((i:ℝ)+1)-1/2) (k U V),?_⟩
  have b : ∀ U, |v U| ≤ 1 := by
    intro U
    have d := unit_soft i n (x U)
    exact (abs_of_nonneg d.1).le.trans d.2
  have d := w v (smooth y i n) (fun U V => congrArg (soft i n) (r U V))
    (fun U V => congrArg (soft i n) (t U V)) b
  have l := round_bound β x v z i
  rw [show Q β (v-z) = Q β v - Q β z from
    difference β v z (project_test _ _ ct β v _ k).symm] at l
  exact l.trans ((mul_le_mul_of_nonneg_left (add_le_add le_rfl d) (by norm_num : (0:ℝ) ≤ 4)).trans u.le)

#print axioms round_bound
#print axioms decisions
end Sweep
end ObliqueWilson.Time.Staple.Radius

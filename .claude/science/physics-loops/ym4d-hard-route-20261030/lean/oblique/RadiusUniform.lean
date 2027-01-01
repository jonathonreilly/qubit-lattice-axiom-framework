import RadiusRefresh

/-! With arbitrary coupling the explicit coefficient can be
taken to be the inverse of the plane minorization divided by s. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

theorem individual (ne : a ≠ j) (h : (wallsAt N a j).reads f) :
    fraction β N * spread β a f ≤ innovation β j f := by
  let H := planes N {a}
  let R := rest N j
  let z := H.given ct β f
  have hh : H.reads z := project_kept _ _ ct β f
  have l : (wallsAt N a j).reads z := by
    refine H.reads_mono _ ?_ hh
    intro x m
    simp only [H,Strip.has,mem_singleton] at m
    simp [wallsAt,Strip.has,m]
  have u : H.sub R := by
    intro x m
    rw [Strip.off]
    simp only [H,Strip.has,mem_singleton] at m
    exact m.symm ▸ ne
  have e : (wallsAt N a j).reads (f-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,h U V,l U V]
  have c : baseAt β a (f-z) = 0 := by
    change H.given ct β (f-z) = 0
    rw [map_sub,show H.given ct β z = z from Wave.fixed _ _ _ hh]
    exact sub_self _
  have m := center β ne e c
  have r : H.given ct β (R.given ct β f) = z := H.given_tower R ct β u f
  have t : Q β (R.given ct β f-z) = Q β (R.given ct β f) - Q β z :=
    difference β _ z ((project_test _ _ ct β _ _ hh).symm.trans (congrArg (test _ z) r))
  have k : Q β (f-z) = Q β f - Q β z := difference β _ z (project_test _ _ ct β f _ hh).symm
  unfold innovation at m
  change _ ≤ Q β (f-z) - Q β (R.given ct β (f-z)) at m
  rw [map_sub,show R.given ct β z = z from Wave.fixed _ _ _ (H.reads_mono _ u hh),
    t,k,sub_sub_sub_cancel_right] at m
  exact m

theorem sum_spread (a : ℕ) (v : ℕ → Obs G N) (s : ℕ) :
    spread β a (∑ i ∈ range s, v i) ≤ (s:ℝ) * ∑ i ∈ range s, spread β a (v i) := by
  let w i := v i - baseAt β a (v i)
  have p := sum_le_sum (s:=range s) fun i _ =>
    sum_le_sum (s:=range s) fun k _ => Columns.two β (w i) (w k)
  simp only [sum_add_distrib,sum_const,nsmul_eq_mul,card_range,← mul_sum] at p
  have d (x : Obs G N) : spread β a x = Q β (x-baseAt β a x) :=
    (difference β _ _ (project_test _ _ ct β x _ (project_kept _ _ ct β x)).symm).symm
  simp only [d,map_sum,← sum_sub_distrib]
  change Q β (∑ i ∈ range s, w i) ≤ s * ∑ i ∈ range s, Q β (w i)
  rw [Q,bil_sum]
  simp only [map_sum]
  linarith only [p]

def price (N s : ℕ) := (fraction β N)⁻¹ / s

theorem explicit (start : a < b) (pos : 0 < s) :
    Budget β N a b s (price β N s) 0 := by
  intro v k _
  have p : 0 < fraction β N := Real.exp_pos _
  have h := sum_le_sum (s:=range s) fun i m =>
    (le_inv_mul_iff₀ p).mpr (individual β (by omega) (k i m))
  rw [← mul_sum] at h
  refine (sum_spread β a v s).trans ((mul_le_mul_of_nonneg_left h (Nat.cast_nonneg _)).trans_eq ?_)
  unfold price
  have : (s:ℝ) ≠ 0 := by positivity
  rw [add_zero]
  field_simp

#print axioms individual
#print axioms sum_spread
#print axioms explicit
end Sweep
end ObliqueWilson.Time.Staple.Radius

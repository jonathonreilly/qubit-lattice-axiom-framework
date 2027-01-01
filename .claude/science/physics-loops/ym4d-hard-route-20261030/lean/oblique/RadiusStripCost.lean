import RadiusGaugeLocal

/-! Reflect a string of exponential factors on a periodic torus. The reflected string fills exactly the interval immediately before zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

abbrev SumField (N : ℕ) := ZMod N → Field G N → ℝ

structure Fits (B : ℕ) (Y : SumField N) : Prop where
  cont : ∀ t, Continuous (Y t)
  slide : ∀ t r U, Y t (Fold.move (Pi.single 2 r) U) = Y (r+t) U
  refl : ∀ t U, Y t (Time.reflect 0 U) = Y (-t-1) U
  read : ∀ k : ℕ, k < B → Wall.reads B (Y k)

def run (Y : SumField N) (n : ℕ) (U : Field G N) :=
  Real.exp (∑ k ∈ range n, Y k U)
def cost (Y : SumField N) (n : ℕ) := ∫ U, run Y n U ∂law G N β

variable {Y : SumField N} (d : Fits B Y) {a b : ℕ}
include d

omit [NeZero N] in
theorem run_cont (n : ℕ) : Continuous (run Y n) :=
  Real.continuous_exp.comp (continuous_finsetSum _ fun _ _ => d.cont _)

theorem cost_pos (n : ℕ) : 0 < cost β Y n := by
  have i : Integrable (run Y n) (law G N β) :=
    (run_cont d n).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le) i).mpr
  change 0 < law G N β (Function.support (run Y n))
  rw [show Function.support (run Y n) = Set.univ from
    Set.eq_univ_of_forall (fun _ => (Real.exp_pos _).ne'),measure_univ]
  exact zero_lt_one

omit [NeZero N] in
theorem run_reads (ha : a ≤ B) : Wall.reads B (run Y a) := by
  intro U V e
  apply congrArg Real.exp
  exact sum_congr rfl fun k hk => d.read k (lt_of_lt_of_le (mem_range.mp hk) ha) U V e

omit [NeZero N] in
theorem join_run (a b : ℕ) (U : Field G N) :
    run Y a (Time.reflect 0 U) * run Y b U =
      run Y (a+b) (Fold.move (Pi.single 2 (-(a:ZMod N))) U) := by
  simp only [run,d.refl,d.slide,← Real.exp_add,sum_range_add,Nat.cast_add,neg_add_cancel_left]
  congr 2
  rw [← sum_range_reflect (fun k => Y (-(a:ZMod N) + (k:ZMod N)) U)]
  refine sum_congr rfl ?_
  intro k hk
  have := mem_range.mp hk
  rw [Nat.cast_sub (by omega : k ≤ a-1),Nat.cast_sub (by omega : 1 ≤ a),Nat.cast_one]
  congr 1
  abel

theorem join_int (a b : ℕ) :
    (∫ U, run Y a (Time.reflect 0 U) * run Y b U ∂law G N β) = cost β Y (a+b) := by
  simp_rw [join_run d]
  exact translate_int _ ct β _

#print axioms run_cont
#print axioms cost_pos
#print axioms run_reads
#print axioms join_run
#print axioms join_int
end Board
end ObliqueWilson.Time.Staple.Radius

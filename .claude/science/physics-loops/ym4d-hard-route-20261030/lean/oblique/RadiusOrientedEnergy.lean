import RadiusColdPair

/-! Axis exchange and site reflection identify the distribution of every oriented square energy. -/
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

def flipFirst (a : Fin 4) (U : Field G N) := field a (Time.reflect 0 (field a U))

theorem flip_int (a : Fin 4) (f : Field G N → ℝ) :
    (∫ U, f (flipFirst a U) ∂law G N β) = ∫ U, f U ∂law G N β := by
  unfold flipFirst
  rw [rename_int β a (fun U => f (field a (Time.reflect 0 U))),
    integral_rev 0 ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
      (fun U => f (field a U)),rename_int]

omit [NeZero N] in
theorem flip_plaquette {a b : Fin 4} (ne : a ≠ b) (U : Field G N) (s t : Bool) :
    plaquette (flipFirst a U) a b s t = plaquette U a b (!s) t := by
  have w : swap a b ≠ 2 := by rw [← swap_self a]; exact (swap a).injective.ne ne.symm
  have z : Fold.move 0 (field a U) = field a U := by funext x; simp [Fold.move]
  rw [flipFirst,swap_square,swap_self,flip_square,mul_zero,Pi.single_zero,z,swap_square,
    swap_two,swap_swap]
  simp [Shear.turn,w]

def orientCost (a b : Fin 4) (s t : Bool) :=
  ∫ U : Field G N, Real.exp (β/32 * Line.defect (plaquette U a b s t)) ∂law G N β

theorem reverse_cost (a b : Fin 4) (s t : Bool) :
    orientCost (N:=N) β a b s t = orientCost (N:=N) β b a t s := by
  apply integral_congr_ae
  filter_upwards with U
  rw [reverse_square U a b,Line.defect_inv]

theorem first_cost {a b : Fin 4} (ne : a ≠ b) (s t : Bool) :
    orientCost (N:=N) β a b s t = orientCost (N:=N) β a b true t := by
  cases s
  · unfold orientCost
    rw [← flip_int β a (fun U : Field G N =>
      Real.exp (β/32 * Line.defect (plaquette U a b false t)))]
    simp only [flip_plaquette ne,Bool.not_false]
  rfl

theorem orient_eq {a b : Fin 4} (ne : a ≠ b) (s t : Bool) :
    orientCost (N:=N) β a b s t = orientCost (N:=N) β a b true true := by
  rw [first_cost β ne,reverse_cost β a b true t,first_cost β ne.symm,reverse_cost β b a]

#print axioms flip_int
#print axioms flip_plaquette
#print axioms reverse_cost
#print axioms first_cost
#print axioms orient_eq
end Board
end ObliqueWilson.Time.Staple.Radius

import WilsonShearImpulse

/-! Transport the one-link estimate to both orientations
and both axes, then average the four signed squares. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

open Information Information.Junction Overlap.Two
variable (d : Step) (j : Fin 3) {i : Fin 4} (hi : i ≠ 2) (per : N = 2*B)

def moment4 (f : Field G N → ℝ) := ∫ U, β^2 * (f U)^4 ∂law G N β

omit [NeZero N] in
include hi in
theorem flip_axis (U : Field G N) :
    impulse j 2 i true (field i (R (field i U))) = impulse j 2 i false U := by
  simp only [impulse,swap_square,swap_self,swap_two,at_origin,turn,hi,
    ↓reduceIte,Bool.not_true]

include per
include hi in
theorem both_sides (t : Bool) (bp : 1 ≤ β) :
    moment4 β (impulse (N:=N) j 2 i t) ≤ 1843200 := by
  have h := normal β j hi per bp
  cases t
  · let f (U : Field G N) := β^2 * (impulse j 2 i true U)^4
    have e : (∫ U, f (field i (R (field i U))) ∂law G N β) = ∫ U, f U ∂law G N β := by
      rw [rename_int β i (fun U => f (field i (R U))),
        integral_rev 0 ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β (fun U => f (field i U)),
        rename_int]
    simp only [f,flip_axis j hi] at e
    exact e.trans_le h
  exact h

theorem all_sides {a : Fin 4} (ha : a = 0 ∨ a = 2) (b : i = 1 ∨ i = 3) (t : Bool)
    (bp : 1 ≤ β) : moment4 β (impulse (N:=N) j a i t) ≤ 1843200 := by
  have r : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  have k := both_sides β j r per t bp
  rcases ha with rfl|rfl
  · have s : swap 0 i = i := by rcases b with rfl|rfl <;> decide
    have v := rename_int β 0 (fun U : Field G N => β^2 * (impulse j 2 i t U)^4)
    simp only [impulse,swap_square,s,swap_two] at v
    exact v.trans_le k
  exact k

def component (a i : Fin 4) (U : Field G N) :=
  (impulse j a i true U - impulse j a i false U) / 4

omit [NeZero N] per in
theorem component_cont (a i : Fin 4) : Continuous (component (N:=N) j a i) :=
  ((impulse_cont j a i true).sub (impulse_cont j a i false)).div_const _

omit per in
theorem int4 {f : Field G N → ℝ} (c : Continuous f) :
    Integrable (fun U => β^2 * (f U)^4) (law G N β) :=
  (continuous_const.mul (c.pow 4)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

omit per in
theorem quarter (x y : ℝ) :
    ((x-y)/4)^4 ≤ (x^4 + y^4)/32 := by
  linarith only [sq_nonneg ((x+y)^2),sq_nonneg (x^2-y^2)]

theorem component_bound {a : Fin 4} (ha : a = 0 ∨ a = 2) (b : i = 1 ∨ i = 3)
    (bp : 1 ≤ β) : moment4 β (component (N:=N) j a i) ≤ 115200 := by
  let f (t : Bool) (U : Field G N) := β^2 * (impulse j a i t U)^4
  have h (t) : Integrable (f t) (law G N β) := int4 β (impulse_cont j a i t)
  have v := integral_mono (int4 β (component_cont j a i))
    (((h true).add (h false)).div_const 32)
    (fun U => by
      simp only [Pi.add_apply,f,component,← mul_add,mul_div_assoc]
      exact mul_le_mul_of_nonneg_left (quarter _ _) (sq_nonneg _))
  simp only [Pi.add_apply] at v
  rw [integral_div,integral_add (h true) (h false)] at v
  have k (t) := all_sides β j per ha b t bp
  unfold moment4 at k ⊢
  unfold f at v
  linarith only [k true,k false,v]

#print axioms all_sides
#print axioms component_bound
end Wall
end ObliqueWilson.Time.Shear

import WilsonShearSpatial

/-! Change the orientation of the spatial edge everywhere by
a coordinate reflection. This also reverses its magnetic factor. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

def mirror (U : Field G N) := field i (R (field i U))

def flip : Equiv.Perm (Site N) :=
  let m (x : Site N) := Columns.site i (rev 0 (Columns.site i x))
  have e : Function.Involutive m := fun x => by simp [m]
  ⟨m,m,e,e⟩

omit [NeZero N] in
theorem mirror_move (x : Site N) (U : Field G N) :
    Fold.move x (mirror i U) = mirror i (Fold.move (flip i x) U) := by
  have a (y : Site N) (V : Field G N) :
      Fold.move y (field i V) = field i (Fold.move (Columns.site i y) V) := by
    funext z k
    simp only [Fold.move,field,site_add]
  unfold mirror
  rw [a,rev_move,a]
  rfl

theorem mirror_int (f : Field G N → ℝ) :
    (∫ U, f (mirror i U) ∂law G N β) = ∫ U, f U ∂law G N β := by
  unfold mirror
  rw [rename_int β i (fun U => f (field i (R U))),
    integral_rev 0 ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β (fun U => f (field i U)),
    rename_int]

def backward (N : ℕ) : Obs G N :=
  ⟨fun U => signal β j i N (mirror i U),
    (signal β j i N).continuous.comp ((field_cont i).comp (Wall.rev_cont.comp (field_cont i)))⟩

theorem backward_cost (per : N = 2*B) (b : i = 1 ∨ i = 3) (bp : 0 ≤ β)
    {c : Site N → ℝ} (hc : spatial c) :
    Q β (expand c (backward β j i N)) ≤ 37324872 * norm2 c := by
  let v := fun x => c (flip i x)
  have k : spatial v := by
    intro x h
    have e := hc _ h
    have a : i ≠ 2 := by rcases b with rfl|rfl <;> decide
    simpa [flip,Columns.site,rev,a] using e
  have n : norm2 v = norm2 c := Equiv.sum_comp (flip i) (fun x => c x ^ 2)
  let Z := expand v (signal β j i N)
  have r (U : Field G N) : Z (mirror i U) = expand c (backward β j i N) U := by
    rw [apply_sum,apply_sum,← Equiv.sum_comp (flip i)
      (fun x => c x * backward β j i N (Fold.move x U))]
    apply sum_congr rfl
    intro x _
    rw [mirror_move]
    rfl
  have e := mirror_int β i (fun U => Z U * Z U)
  simp only [r] at e
  rw [← n]
  exact e.trans_le (forward β j i per b bp k)

omit [NeZero N] in
theorem combine (b : i = 1 ∨ i = 3) (U : Field G N) :
    signal β j i N U + backward β j i N U =
      4 * (β * (Wall.component j 2 i U * Wall.component j 0 i U)) := by
  have a : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  have e : swap i 0 = 0 := by rcases b with rfl|rfl <;> decide
  have h : mag j i N (mirror i U) = -mag j i N U := by
    change Wall.component j 0 i (mirror i U) = -Wall.component j 0 i U
    simp only [Wall.component,Wall.impulse,mirror,swap_square,swap_self,swap_two,e,
      Wall.at_origin,turn,↓reduceIte,show (0:Fin 4) ≠ 2 by decide,Bool.not_true,Bool.not_false]
    ring
  change β * Wall.impulse j 2 i true U * mag j i N U +
    β * Wall.impulse j 2 i true (mirror i U) * mag j i N (mirror i U) = _
  rw [h,show Wall.impulse j 2 i true (mirror i U) = Wall.impulse j 2 i false U from
    Wall.flip_axis j a U]
  change β * Wall.impulse j 2 i true U * Wall.component j 0 i U +
    β * Wall.impulse j 2 i false U * -Wall.component j 0 i U = _
  unfold Wall.component
  ring

#print axioms backward_cost
#print axioms combine
end Ward
end ObliqueWilson.Time.Shear

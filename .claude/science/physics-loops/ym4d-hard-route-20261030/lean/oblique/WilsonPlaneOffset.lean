import WilsonPlaneSame

/-! Translate the endpoints at 0 and H to the pair based at 5. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact
open Curvature
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
variable {H : ℕ} (l : L.a = 5) (m : L.b = 5+H)

theorem offset (x : Site N) (j : ℕ) (p : 5+j < N) :
    (x 2).val = j ↔ ((Time.point 5 + x : Site N) 2).val = 5+j := by
  have u (a : ZMod N) {b : ℕ} (h : b < N) : a.val = b ↔ a = ↑b := by
    constructor
    · intro e; rw [← e,ZMod.natCast_zmod_val]
    rintro rfl
    rw [ZMod.val_natCast,Nat.mod_eq_of_lt h]
  rw [u _ (by omega : j < N),u _ p,Pi.add_apply,Time.point,Pi.single_eq_same,Nat.cast_add]
  exact (add_right_inj _).symm

theorem shift_given (A B : Region N)
    (h : ∀ x, A.has x ↔ B.has (Time.point 5 + x))
    (x y : Site N) (U : Field G N) :
    A.given ct β (contrastAt x y) (move (Time.point 5) U) =
      B.given ct β (contrastAt (Time.point 5 + x) (Time.point 5 + y)) U := by
  let z := Time.point (N:=N) 5
  have e (V) : A.join (move z U) (move z V) = move z (B.join U V) := by
    funext t
    have w : A.has t ↔ B.has (z+t) := h t
    unfold Region.has at w
    simp only [Region.join,sew,w,Fold.move]
  simp only [Region.given,project,LinearMap.coe_mk,AddHom.coe_mk,
    ContinuousMap.coe_mk,marginal,contrastAt]
  rw [← Transfer.translate_base z (fun V => weight β (A.join (move z U) V) *
    (mark G x (A.join (move z U) V) - mark G y (A.join (move z U) V))),
    ← Transfer.translate_base z (fun V => weight β (A.join (move z U) V))]
  simp only [e,Fold.weight,translate_action,translate_mark]
  rfl

include l m in
theorem shift_loss (x y : Site N) :
    energyOf β ((ends N H).given ct β (contrastAt x y) -
      (Strip.one N 0).given ct β (contrastAt x y)) =
      extra L β (contrastAt (Time.point 5 + x) (Time.point 5 + y)) := by
  have := L.right
  have a (z) : (ends N H).has z ↔ (both L).has (Time.point 5 + z) := by
    rw [at_ends,at_both,l,m,offset z H (by omega),offset z 0 (by omega)]
  have b (z) : (Strip.one N 0).has z ↔ (Strip.one N 5).has (Time.point 5 + z) := by
    rw [Strip.has,Strip.has,offset z 0 (by omega)]
  rw [energyOf,← translate_int (Time.point 5) ct β]
  simp only [ContinuousMap.sub_apply,shift_given β _ _ a,shift_given β _ _ b]
  rfl

#print axioms offset
#print axioms shift_given
#print axioms shift_loss
end ObliqueWilson.Time.Cylinder

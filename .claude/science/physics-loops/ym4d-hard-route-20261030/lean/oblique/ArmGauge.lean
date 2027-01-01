import ArmSum

/-! Removing the temporal links of the patch only needs invariance
under gauge transformations based at the rotated site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (j : Fin 3) (i : Fin 4)

omit [NeZero N] in
theorem commutes (g : Site N → G.Carrier) (e : g 0 = 1) (s : Bool) (U : Field G N) :
    act unit j i s (Fold.gauge g U) = Fold.gauge g (act unit j i s U) := by
  funext y k
  by_cases a : y = 0 <;> simp [act,changeLinks,Fold.gauge,a,e,mul_assoc]

omit [NeZero N] in
theorem fixed_mag (g : Site N → G.Carrier) (e : g 0 = 1) (U : Field G N) :
    mag j i N (Fold.gauge g U) = mag j i N U := by
  change Wall.component j 0 i (Fold.gauge (G:=G) g U) = Wall.component j 0 i U
  simp only [Wall.component,Wall.impulse,Shear.based,e,one_mul,inv_one,mul_one]

theorem anchored (g : Site N → G.Carrier) (e : g 0 = 1) (U : Field G N) :
    corrected β j i N (Fold.gauge g U) = corrected β j i N U := by
  have m (s : Bool) : mag j i N (act unit j i s (Fold.gauge g U)) =
      mag j i N (act unit j i s U) := by rw [commutes j i g e,fixed_mag j i g e]
  have w (V : Field G N) : action G (Fold.gauge g V) = action G V := by
    simp only [action,gauge_face (su_cyclic 2 (by decide))]
  have t (s : Bool) : Tangent.change unit j i 0 (Fold.gauge (G:=G) g U) s =
      Tangent.change unit j i 0 U s := by
    change action G (Fold.gauge g U) - action G (act unit j i s (Fold.gauge g U)) =
      action G U - action G (act unit j i s U)
    rw [w,commutes j i g e,w]
  have r : slope j i N (Fold.gauge g U) = slope j i N U :=
    congrArg₂ (fun u v : ℝ => (u-v)/2) (m true) (m false)
  simp only [corrected,ContinuousMap.coe_mk,score,t,fixed_mag j i g e,r]

theorem on_plane (s : ℕ) {U V : Field G N}
    (e : ∀ x, x 2 = 0 → U x = V x) :
    localScore β s j i N U = localScore β s j i N V := by
  let C := Patch.patch N s
  let p : Site N := Time.point 5
  let f := tr p (corrected β j i N)
  change C.given ct β f (Fold.move (-p) U) = C.given ct β f (Fold.move (-p) V)
  apply Band.same_kept _ (project_kept _ _ _ _ _)
  intro x hx
  apply e
  rw [Pi.add_apply,Pi.neg_apply,neg_add_eq_zero]
  have h := ((Patch.patch_at s x).mp hx).1
  simp only [p,Time.point,Pi.single_eq_same]
  exact (congrArg (Nat.cast : ℕ → ZMod N) h).symm.trans (ZMod.natCast_zmod_val _)

theorem gauge_score (s : ℕ) (g : Site N → G.Carrier) (e : g 0 = 1) (U : Field G N) :
    localScore β s j i N (Fold.gauge g U) = localScore β s j i N U := by
  let C := Patch.patch N s
  let p : Site N := Time.point 5
  let f := tr p (corrected β j i N)
  let k : Site N → G.Carrier := fun x => g (-p+x)
  have m (V : Field G N) : f (Fold.gauge k V) = f V := by
    have w : Fold.move p (Fold.gauge k V) = Fold.gauge g (Fold.move p V) := by
      funext y a
      simp [Fold.move,Fold.gauge,k,← add_assoc]
    change corrected β j i N (Fold.move p (Fold.gauge k V)) = _
    rw [w,anchored β j i g e]
    rfl
  have a : Fold.move (-p) (Fold.gauge g U) = Fold.gauge k (Fold.move (-p) U) := by
    funext y b
    simp [Fold.move,Fold.gauge,k,add_assoc]
  change C.given ct β f (Fold.move (-p) (Fold.gauge g U)) = C.given ct β f (Fold.move (-p) U)
  rw [a]
  exact Band.project_gauge C.d ct (su_cyclic 2 (by decide)) β C.k k m _

#print axioms commutes
#print axioms anchored
#print axioms on_plane
#print axioms gauge_score
end Arm
end ObliqueWilson.Time.Shear.Ward

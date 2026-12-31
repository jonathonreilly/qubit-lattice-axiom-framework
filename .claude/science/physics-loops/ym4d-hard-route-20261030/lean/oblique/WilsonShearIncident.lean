import WilsonShearForce

/-! Exactly one temporal plaquette in the upper arm contains
the spatial link. Other affected upper faces are fixed by reflection. -/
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

theorem back_time (per : N = 2*B) : B ≤ (-1:ZMod N).val := by
  have := NeZero.pos N
  have k := val_back (0:ZMod N)
  simp only [neg_zero,zero_sub,ZMod.val_zero,tsub_zero] at k
  omega

include hi per

theorem primary : share B (Cylinder.pla (0:Site N) hi) = 1 := by
  have p : 0 < B := by have := NeZero.pos N; omega
  have a : ¬(-1:ZMod N).val < B := not_lt.mpr (back_time per)
  unfold Cylinder.pla
  split <;> simp [share,top,upper,Time.face,rev,p,a]

theorem wall_only {p : Face N} (h : top B p) (k : Temporal.hit 0 i p)
    (off : p ≠ Cylinder.pla 0 hi) : Time.face 0 p = p := by
  obtain ⟨⟨x,a,b⟩,ab⟩ := p
  change a < b at ab
  simp only [Temporal.hit] at k
  change upper B x a ∧ upper B x b at h
  have bad (e : x + Pi.single 2 1 = 0) (u : upper B x 2) : False := by
    have c : x 2 = -1 := eq_neg_of_add_eq_zero_left (by simpa using congrFun e 2)
    simp [upper,c,not_lt.mpr (back_time per)] at u
  have v : a ≠ 2 ∧ b ≠ 2 ∧ x 2 = 0 := by
    rcases k with ⟨rfl,rfl|rfl⟩|⟨e,rfl⟩|⟨e,rfl⟩
    · refine ⟨hi,?_,rfl⟩
      rintro rfl
      exact off (by rw [Cylinder.pla,dif_pos ab])
    · refine ⟨?_,hi,rfl⟩
      rintro rfl
      exact off (by rw [Cylinder.pla,dif_neg (not_lt.mpr ab.le)])
    · have z : a ≠ 2 := by rintro rfl; exact bad e h.1
      exact ⟨z,hi,by simpa [Ne.symm z] using congrFun e 2⟩
    have z : b ≠ 2 := by rintro rfl; exact bad e h.2
    exact ⟨hi,z,by simpa [Ne.symm z] using congrFun e 2⟩
  have r : rev (0:ZMod N) x = x := Time.fixed 0 (by rw [v.2.2])
  simp [Time.face,v.1,v.2.1,r]

theorem remove_wall (U : Field G N) (s : Bool) :
    shifted d j B i U s - shifted d j B i (R U) s =
      Tangent.shift d j 0 i (Cylinder.pla 0 hi) U s -
        Tangent.shift d j 0 i (Cylinder.pla 0 hi) (R U) s := by
  let F (p : Face N) (V : Field G N) := Tangent.shift d j 0 i p V s
  have e (V : Field G N) : shifted d j B i V s = ∑ p, share B p * F p V := by
    unfold shifted piece
    rw [← sum_sub_distrib]
    simp only [F,Tangent.shift,mul_sub]
    rfl
  rw [e,e,← sum_sub_distrib,sum_eq_single (Cylinder.pla (0:Site N) hi)]
  · simp only [primary hi per,one_mul,F]
  · intro p _ off
    by_cases t : top B p
    · by_cases a : Temporal.hit 0 i p
      · simp only [F,Tangent.shift,Tangent.energyAfter,commute hi,
          energy_rev 0 (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),
          wall_only hi per t a off,sub_self]
      simp only [F,Tangent.shift,Tangent.energyAfter,Temporal.unchanged 0 _ a,sub_self]
    simp [share,t]
  simp

#print axioms primary
#print axioms wall_only
#print axioms remove_wall
end Wall
end ObliqueWilson.Time.Shear

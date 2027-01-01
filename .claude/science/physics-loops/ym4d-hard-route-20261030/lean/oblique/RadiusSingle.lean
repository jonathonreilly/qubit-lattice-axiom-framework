import RadiusLink

/-! When the other leg is temporal a calibrated face rotation
changes just the chosen spatial link for the observable.
The reverse orientation supplies the inverse group element. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable {x : Site N} (e : (x 2).val = j) (ne : a ≠ j)
  (m : neutral j v) (h : spatialTest a j v)
include e ne h

theorem temporal (g : G.Carrier) : cost β v (changeOne x 2 g) = 0 := by
  have w : left (changeOne x 2 g) v = v := by
    ext U
    apply h
    · intro y t
      have b : y ≠ x := by rintro rfl; exact ne (t.symm.trans e)
      funext i
      simp [changeOne,b]
    intro y _ i k
    simp [changeOne,k]
  rw [cost,w,sub_self,Q,map_zero]

theorem link (k : Fin 4) (b : k ≠ 2) (s : Bool) :
    ∃ p : Face N, (p.val.1 2).val = j ∧
      cost β v (changeOne x k (spin (Response.choose β) 0 s)) =
        Q β (Screen.jump β p (0,s) v) := by
  let u := min k 2
  let w := max k 2
  let p : Face N := ⟨(x,u,w),show u < w by
    rcases lt_or_gt_of_ne b with le|le
    · simpa only [u,w,min_eq_left le.le,max_eq_right le.le] using le
    simpa only [u,w,min_eq_right le.le,max_eq_left le.le] using le⟩
  let g : G.Carrier := spin (Response.choose β) 0 s
  refine ⟨p,e,?_⟩
  have c : left (changeOne x k g) v = moved β p (0,s) v := by
    ext U
    change v (changeOne x k g * U) = v (rot β p (0,s) U)
    have eq (y) (l) (r : changeOne x k g y l = moves (Response.choose β) p 0 s s y l) :
        (changeOne x k g * U) y l = rot β p (0,s) U y l :=
      congrArg (fun t : G.Carrier => t * U y l) r
    apply h
    · intro y t
      have r : y ≠ x := by rintro rfl; exact ne (t.symm.trans e)
      funext l
      apply eq
      simp [changeOne,moves,p,r]
      rfl
    intro y _ l kl
    apply eq
    by_cases r : y = x
    · subst y
      rcases lt_or_gt_of_ne b with le|le
      · simp [changeOne,moves,leg,p,u,w,min_eq_left le.le,
          max_eq_right le.le,kl]
        rfl
      simp [changeOne,moves,leg,p,u,w,min_eq_right le.le,
        max_eq_left le.le,kl]
      rfl
    simp [changeOne,moves,p,r]
    rfl
  rw [cost,Screen.jump,show spin (Response.choose β) 0 s = g from rfl,c]

include m in
theorem from_spin (k : Fin 4) (b : k ≠ 2) {g : SU} (t : τ g = (Response.choose β).x) :
    ∃ (p : Face N) (i : Move), (p.val.1 2).val = j ∧
      cost β v (changeOne x k g) = Q β (Screen.jump β p i v) := by
  let d := Response.choose β
  have y : τ (spin d 0 true) = τ g := by rw [t]; simp [τ,G,reTrace,spin,make,d]
  rcases Spin.equal _ _ y with z|⟨u,z⟩
  · obtain ⟨p,r,w⟩ := link β e ne h k b false
    rw [z,Response.inverse]
    exact ⟨p,_,r,w⟩
  obtain ⟨p,r,w⟩ := link β e ne h k b true
  rw [z]
  exact ⟨p,_,r,(conjugate β m e k (spin d 0 true) u).trans w⟩

#print axioms temporal
#print axioms link
#print axioms from_spin
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius

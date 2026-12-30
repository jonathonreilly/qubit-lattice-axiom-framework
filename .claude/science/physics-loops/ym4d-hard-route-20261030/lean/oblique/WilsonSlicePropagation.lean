import WilsonSliceReach

/-!
No influence from a base site outside the current support, even
though the scalar multiplying the entire sum depends on the sweep.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Response.Screen Overlap.Two
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] {w : Shift N} (β : ℝ) {f : Obs G N} {m : ℕ}

theorem inert (hf : w.limited m f) (p : Face N)
    (far : ¬w.first.depth.r p.val.1 ≤ 3+m) (i : Move) : force β p i f = 0 := by
  have a (k : Move) : moved β p k f = f := by
    ext U
    symm
    apply hf U (rot β p k U)
    intro x hx
    exact unchanged _ _ _ _ _ U x (by rintro rfl; exact far hx)
  simp [force,flux,Screen.jump,a]

namespace Sweep
variable (j : Sweep w)

theorem propagate (h : w.a+m ≤ w.b) (hf : w.limited m f) :
    w.limited (j.advance m) (j.update β f) := by
  intro U V e
  have l : ∀ x, w.first.depth.r x ≤ 3+m → U x = V x :=
    fun x hx => e x (hx.trans (Nat.add_le_add_left (j.step m).1 3))
  have v : j.direction β f U = j.direction β f V := by
    simp only [direction,Screen.vector,ContinuousMap.sum_apply]
    apply sum_congr rfl
    intro p hp
    by_cases active : w.first.depth.r p.val.1 ≤ 3+m
    · have t := (j.before_end hp h active).1
      have n : ∀ x ∈ Local.nbr p.val.1, U x = V x := by
        intro x hx
        have := one_step w.first.depth _ _ hx
        exact e x (by omega)
      have a (k : Move) : f (rot β p k U) = f (rot β p k V) := by
        apply hf
        intro x hx
        funext i
        exact congrArg (fun v : Fin 4 → SU =>
          moves (choose β) p k.1.castSucc k.2 k.2 x i * v i) (l x hx)
      simp only [force,flux,accept,Screen.jump,moved,ContinuousMap.coe_mk,ContinuousMap.add_apply,
        ContinuousMap.mul_apply,ContinuousMap.sub_apply,rel_local β p _ n,hf U V l,a]
    · rw [inert β hf p active]
      rfl
  simp only [update,ContinuousMap.sub_apply,ContinuousMap.smul_apply,hf U V l,v]

theorem preserve (h : w.a+m ≤ w.b) (hf : w.limited m f) (L : Slab N)
    (left : w.a+j.advance m ≤ L.a) (right : L.b ≤ w.H+w.a)
    (g : Obs G N) (hg : L.closed.reads g) :
    test (law G N β) g (j.update β f) = test (law G N β) g f := by
  have z : test (law G N β) g (j.direction β f) = 0 := by
    unfold direction Screen.vector
    rw [map_sum]
    apply sum_eq_zero
    intro p hp
    by_cases active : w.first.depth.r p.val.1 ≤ 3+m
    · rw [symmetry]
      apply invisible
      apply outside_kept p L.depth (tailMask 3) hg
      have t := (j.before_end hp h active).2
      have k : ¬3 ≤ L.depth.r p.val.1 := by rw [Slab.exterior]; omega
      simp [tailMask,k]
    · rw [inert β hf p active,map_zero]
  rw [update,map_sub,map_smul,z,smul_zero,sub_zero]

#print axioms inert
#print axioms propagate
#print axioms preserve
end Sweep
end ObliqueWilson.Time.Shift

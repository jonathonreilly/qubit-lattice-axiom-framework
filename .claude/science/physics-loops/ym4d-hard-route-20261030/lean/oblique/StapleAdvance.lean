import StapleAnnulus

/-! One step in the near direction, with the error from the
opposite direction under the same finite-width hypothesis. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

theorem empty (z : (∫ U, f U ∂law G N β) = 0) : seen β ∅ f = 0 := by
  let A := planes N ∅
  let g := A.given ct β f
  have k : A.reads g := project_kept _ _ _ _ _
  have c (U) : g U = g 1 :=
    Band.same_kept A.d k (fun i h => (notMem_empty _ ((has i _).mp h)).elim)
  have e : (∫ U, g U ∂law G N β) = 0 := (A.mean ct β f).trans z
  simp only [c,integral_const,probReal_univ,one_smul] at e
  change (∫ U, g U * g U ∂law G N β) = 0
  simp only [c,e,mul_zero,integral_zero]

variable {B t : ℕ} (per : N = 2*B) (h : f ∈ oddSlab)
  (w : Window β N s q) (p : 0 ≤ q) (u : q ≤ 1) (hp : 0 < s)

include per h in
theorem zero_arc (lo : 4 ≤ t) (hi : t+4 ≤ B) :
    excess β f B t 0 = V β f (2*t) - seen β {t} f := by
  rw [excess,← walls β per lo hi h,seen]
  have k : (planes N (arc B t 0)).given ct β f = (both (slab per lo hi)).given ct β f := by
    apply same
    intro x
    rw [has,arc,mem_three,at_both]
    change _ ↔ (x 2).val = t ∨ (x 2).val = B+t
    omega
  rw [k]

include per h w p hp in
theorem inner (lo : 4 ≤ t) (hi : 2*(t+s) ≤ B) :
    seen β {t+s} f ≤ q * V β f (2*t) := by
  have top : t+4 ≤ B := by omega
  let L := slab per lo top
  let g := (both L).given ct β f
  have a : L.a = t := rfl
  have b : L.b = B+t := rfl
  have sub : (planes N {t+s}).sub L.closed := by
    intro x k
    rw [has,mem_singleton] at k
    rw [L.in_closed]
    omega
  have z : (∫ U, g U ∂law G N β) = 0 := by
    have m := Shear.Ward.Arm.Mixing.centered β h 0
    rw [slide_zero] at m
    exact ((both L).mean ct β f).trans m
  have k : (planes N {t,B+t}).reads g := by
    refine (both L).reads_mono _ ?_ (project_kept _ _ _ _ _)
    intro x hx
    rw [has,mem_insert,mem_singleton]
    rwa [at_both,a,b] at hx
  have v := exterior β w p hp (j:=t+s) (by omega) (by omega)
    (H:=∅) (by simp) (by simp) _ (by
      intro i m
      rw [mem_insert,mem_singleton] at m
      omega) k
  rw [empty β z,sub_zero,sub_zero] at v
  rw [← walls β per lo top h]
  exact (through β L (past L h) _ sub).trans v

include per h w p u hp in
theorem advance (m : ℕ) (lo : 4 ≤ t) (hi : 2*(t+s) ≤ B)
    (room : t+s+m*s+3 ≤ B) :
    V β f (2*(t+s)) ≤ q * V β f (2*t) + double q ^ m * Q β f := by
  have z := outer β per h w p u hp m room
  rw [zero_arc β per h (by omega) (by omega)] at z
  linarith only [z,inner β per h w p hp lo hi]

#print axioms zero_arc
#print axioms inner
#print axioms advance
end Strip
end ObliqueWilson.Time.Staple

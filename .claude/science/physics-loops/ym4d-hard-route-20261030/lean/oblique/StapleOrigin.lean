import StapleShift

/-! Two families of binary comparisons with the first plane
at time zero. The return tests need only a subset of offsets. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open _root_.ObliqueWilson.Time.Staple.Binary

def Check (N : ℕ) [NeZero N] (B s d : ℕ) (k : ℝ) : Prop :=
  Decisions β (planes N {0,B}) (planes N {s}) (planes N ∅) k ∧
  ∃ (I : Finset ℕ) (K : ℕ → ℝ), I ⊆ range s ∧ (∀ i ∈ I, 1 ≤ K i) ∧
    ((d+1:ℕ):ℝ) * Real.log s ≤ ∑ i ∈ range s, loss I K i ∧
    ∀ i ∈ I, Decisions β (planes N {0,B+(i+1)*s}) (planes N {B+i*s,0})
      (planes N {0}) (K i)

variable {B s d : ℕ} {k : ℝ}

theorem all_times (per : N = 2*B) (room : 2*(s*s) ≤ B) (h : Check β N B s d k) :
    Outward β N B s k ∧ Returning β N B s d := by
  obtain ⟨a,I,K,r,u,c,v⟩ := h
  constructor
  · intro t lo hi
    have b := Triple.shift_pair (N:=N) (t:=t) (a:=0) (b:=B) (by omega) (by omega)
    rw [Nat.add_zero,add_comm t B] at b
    exact transport β b (shift_one (by omega)) (by intro x; simp [Strip.has]) a
  refine ⟨I,K,r,u,c,?_⟩
  intro t lo hi i l
  have j := mem_range.mp (r l)
  have n := Nat.mul_le_mul_right s (show i+1 ≤ s by omega)
  have m := Nat.mul_le_mul_right s j.le
  have b := Triple.shift_pair (N:=N) (t:=t) (a:=0) (b:=B+(i+1)*s) (by omega) (by omega)
  have e := Triple.shift_pair (N:=N) (t:=t) (a:=B+i*s) (b:=0) (by omega) (by omega)
  have f := shift_one (N:=N) (t:=t) (a:=0) (by omega)
  have y (j : ℕ) : t + (B+j*s) = here B t s j := by unfold here; omega
  simp only [Nat.add_zero,y] at b e f
  exact transport β b e f (v i l)

#print axioms all_times

end Triple
end ObliqueWilson.Time.Staple

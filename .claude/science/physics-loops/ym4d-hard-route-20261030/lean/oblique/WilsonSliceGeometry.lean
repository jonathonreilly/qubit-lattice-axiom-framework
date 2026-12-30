import WilsonTimeOrder

/-!
Displace two opposite planes from a to b. The intersection has
width H-(b-a). Reflect its walls through b to get width H+(b-a).
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time

structure Shift (N : ℕ) where
  a : ℕ
  b : ℕ
  H : ℕ
  per : N = 2*H
  start : 3 ≤ a
  le : a ≤ b
  room : 2*b+3 ≤ H

namespace Shift
open Fold Wave
variable {N : ℕ} (w : Shift N)

theorem early : Ready w.H w.a :=
  ⟨w.start,by have := w.room; have := w.le; omega⟩

theorem late : Ready w.H w.b :=
  ⟨w.start.trans w.le,by have := w.room; omega⟩

def first := cut w.per w.early
def last := cut w.per w.late

def inner : Slab N :=
  ⟨w.b,w.H+w.a,w.late.1,by have := w.room; omega,
    by have := w.per; have := w.room; have := w.le; omega⟩

def outer : Slab N :=
  ⟨w.b,w.H+2*w.b-w.a,w.late.1,by have := w.room; have := w.le; omega,
    by have := w.per; have := w.room; omega⟩

theorem left : Within w.inner w.first := ⟨w.le,le_rfl⟩
theorem right : Within w.inner w.last := ⟨le_rfl,Nat.add_le_add_left w.le _⟩
theorem extra : Within w.last w.outer := by
  have := w.le
  simp only [Within,last,outer,cut]
  omega

variable [NeZero N]

omit [NeZero N] in
theorem exchange : rev (w.b : ZMod N) 0 = point (2*w.b) := by
  funext i
  by_cases h : i = 2 <;> simp [h,rev,point,two_mul]

theorem walls (x : Site N) (h : w.outer.depth.r x = 3) :
    w.inner.depth.r (rev w.b x) = 3 := by
  have := w.per
  have := w.room
  have := w.le
  have k : (rev w.b x) 2 = ((2*w.b : ℕ) : ZMod N) - x 2 := by
    simp [rev,two_mul]
  rw [Slab.wall,k,← ZMod.natCast_zmod_val (x 2)]
  rw [Slab.wall] at h
  simp only [inner,outer] at h ⊢
  rcases h with h|h
  · rw [h,← Nat.cast_sub (by omega),ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  · have e : (N : ZMod N) = 0 := ZMod.natCast_self _
    rw [h,← zero_add (((2*w.b : ℕ) : ZMod N)),← e,← Nat.cast_add,← Nat.cast_sub (by omega),
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (cy : Cyclic G) (β : ℝ)

def twin := theta (w.b : ZMod N) (pred ct β w.outer)

include cy in
theorem paired : Kept w.inner.depth (tailMask 3) (w.twin ct β) := by
  intro U V
  apply spatial w.outer ct cy
  intro x hx i hi
  simp [Time.reflect,invert,perm,hi,sew,tailMask,w.walls x hx]

variable (s : SymmTrace G) [IsProbabilityMeasure (law G N β)]
include s cy in
theorem dual :
    test (law G N β) (pred ct β w.inner) (w.twin ct β) = corr G N β (2*w.b) := by
  have := w.room
  have := w.per
  have := w.le
  have := w.start
  have val : (point (N := N) (2*w.b) 2).val = 2*w.b := by
    rw [point,Pi.single_eq_same,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have lo : w.outer.a+2 ≤ (point (N := N) (2*w.b) 2).val := by simp only [val,outer]; omega
  have hi : (point (N := N) (2*w.b) 2).val+2 ≤ w.outer.b := by simp only [val,outer]; omega
  rw [symmetry,pred_test ct β w.inner _ (w.paired ct cy β),symmetry,twin,
    adjoint ct s cy β,corr,read_far _ ct β lo hi]
  change (∫ U, mark G 0 (Time.reflect w.b U) * predict w.outer.depth β 3 U ∂law G N β) = _
  simp only [mark_rev _ s cy,w.exchange,mul_comm]

#print axioms walls
#print axioms paired
#print axioms dual
end Shift
end ObliqueWilson.Time

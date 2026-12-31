import WilsonPlaneSigned

/-! The common plane is shifted to 5 as in the cylinder
estimate. The negative side can wrap around the torus. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact

variable {N : ℕ} [NeZero N] {n : ℕ} {up : Bool}

def allowed (n : ℕ) (up : Bool) (k : ℤ) : Prop :=
  if up then 0 ≤ k ∧ k ≤ n+1 else -(n:ℤ) ≤ k ∧ k ≤ 0

open scoped Classical
def links (N n : ℕ) [NeZero N] (up : Bool) :=
  univ.filter (fun e : Link N => ∃ k, allowed n up k ∧ e.1 2 = 5+(k:ZMod N))

theorem on_strip (fit : n+6 < N) : inRange (n+6) (links N n true) := by
  intro e h
  obtain ⟨k,b,r⟩ := (mem_filter.mp h).2
  change 0 ≤ k ∧ k ≤ (n:ℤ)+1 at b
  have t : ((e.1 2).val:ℤ) = 5+k := by
    rw [show e.1 2 = ((5+k:ℤ) : ZMod N) by simpa using r,ZMod.val_intCast,
      Int.emod_eq_of_lt (by omega) (by omega)]
  omega

theorem off_strip (L : Slab N) (l : L.a = 5) (op : L.opposed) (fit : 2*n+12 < N)
    (e : Link N) (h : e ∈ links N n false) : Split.side false (L.depth.r e.1) := by
  obtain ⟨k,b,r⟩ := (mem_filter.mp h).2
  change -(n:ℤ) ≤ k ∧ k ≤ 0 at b
  unfold Slab.opposed at op
  rw [Information.lower]
  by_cases a : 0 ≤ 5+k
  · have t : ((e.1 2).val:ℤ) = 5+k := by
      rw [show e.1 2 = ((5+k:ℤ) : ZMod N) by simpa using r,ZMod.val_intCast,
        Int.emod_eq_of_lt a (by omega)]
    omega
  have t : ((e.1 2).val:ℤ) = 5+k+N := by
    rw [show e.1 2 = ((5+k+N:ℤ) : ZMod N) by simpa using r,ZMod.val_intCast,
      Int.emod_eq_of_lt (by omega) (by omega)]
  omega

#print axioms on_strip
#print axioms off_strip
end ObliqueWilson.Time.Smeared

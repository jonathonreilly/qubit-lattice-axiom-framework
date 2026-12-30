import WilsonTimeTest

/-!
The extended slab permits both projections at once. The unextended
ones interlace. Reflection exchanges the positions of the two marks.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

structure Window (N : ℕ) where
  a : ℕ
  H : ℕ
  period : N = 2*H
  start : 3 ≤ a
  fit : 3*a+3 ≤ H

namespace Window
variable {N : ℕ} (w : Window N)

def short : Slab N :=
  ⟨w.a,w.H+w.a,w.start,by have := w.fit; omega,by have := w.fit; have := w.period; omega⟩

def long : Slab N :=
  ⟨w.a,w.H+3*w.a,w.start,by have := w.fit; omega,by have := w.fit; have := w.period; omega⟩

theorem antipodal : w.short.opposed := by
  have := w.period
  simp only [short,Slab.opposed]
  omega

theorem nested : Within w.short w.long := by simp [Within,short,long]; omega

def mid : ZMod N := ((2*w.a : ℕ) : ZMod N)

theorem exchange : rev w.mid 0 = point (4*w.a) := by
  funext i
  by_cases e : i = 2
  · simp [mid,rev,point,e]
    ring
  · simp [rev,point,e]

variable [NeZero N]

theorem hits (x : Site N) (hx : w.long.depth.r x = 3 ∨ w.short.depth.r x = 3) :
    3 ≤ w.long.depth.r (rev w.mid x) := by
  have := w.period
  have := w.fit
  have := w.start
  rw [Slab.wall,Slab.wall] at hx
  simp only [long,short] at hx
  rw [Slab.exterior]
  have h : (rev w.mid x) 2 = ((4*w.a : ℕ) : ZMod N) - x 2 := by
    simp [rev,mid]
    ring
  simp only [h,long]
  rw [← ZMod.natCast_zmod_val (x 2)]
  have e : ((N : ℕ) : ZMod N) = 0 := ZMod.natCast_self _
  rcases hx with (hx|hx)|(hx|hx) <;> rw [hx]
  · rw [← Nat.cast_sub (by omega),ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  · rw [← zero_add (((4*w.a : ℕ) : ZMod N)),← e,← Nat.cast_add,← Nat.cast_sub (by omega),
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  · rw [← Nat.cast_sub (by omega),ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  · rw [← zero_add (((4*w.a : ℕ) : ZMod N)),← e,← Nat.cast_add,← Nat.cast_sub (by omega),
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)

include cy in
theorem across_kept {L : Slab N} (h : L = w.long ∨ L = w.short) :
    Kept w.long.depth (tailMask 3) (theta w.mid (pred ct β L)) := by
  intro U V
  apply spatial L ct cy
  intro x hx i hi
  have k := w.hits x (by rcases h with rfl|rfl <;> simp [hx])
  simp [Time.reflect,invert,perm,hi,sew,tailMask,k]

variable [IsProbabilityMeasure (law G N β)]
include s cy

theorem cross {L : Slab N} (h : L = w.long ∨ L = w.short) :
    test (law G N β) (pred ct β w.long) (theta w.mid (pred ct β L)) =
      pair G β (point (N := N) (4*w.a)) := by
  have := w.period
  have := w.fit
  have := w.start
  have val : (point (N := N) (4*w.a) 2).val = 4*w.a := by
    rw [point,Pi.single_eq_same,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have l : L.a+2 ≤ (point (N := N) (4*w.a) 2).val := by
    rcases h with rfl|rfl <;> simp only [long,short,val] <;> omega
  have b : (point (N := N) (4*w.a) 2).val+2 ≤ L.b := by
    rcases h with rfl|rfl <;> simp only [long,short,val] <;> omega
  rw [symmetry,pred_test ct β w.long _ (w.across_kept ct cy β h),symmetry,
    adjoint ct s cy β,read_far L ct β l b]
  change (∫ U, mark G 0 (Time.reflect w.mid U) * predict L.depth β 3 U ∂law G N β) = _
  simp only [mark_rev w.mid s cy,w.exchange,mul_comm]

theorem defect :
    let f := pred ct β w.long
    let u := pred ct β w.short
    let μ := law G N β
    test μ u (theta w.mid u) - pair G β (point (N := N) (4*w.a)) =
      test μ (f-u) (theta w.mid (f-u)) := by
  let f := pred ct β w.long
  let u := pred ct β w.short
  let μ := law G N β
  change test μ u (theta w.mid u) - _ = test μ (f-u) (theta w.mid (f-u))
  rw [theta_sub,map_sub,symmetry μ (f-u) _,symmetry μ (f-u) _,map_sub,map_sub,
    symmetry μ _ u,symmetry μ _ f,symmetry μ _ u,symmetry μ _ f]
  have x := w.cross ct s cy β (Or.inr rfl)
  have y := w.cross ct s cy β (Or.inl rfl)
  rw [adjoint ct s cy β w.mid u f,x,y]
  ring

theorem correction :
    let u := pred ct β w.short
    |test (law G N β) u (theta w.mid u) - pair G β (point (N := N) (4*w.a))| ≤
      powerAt w.long.depth β G 3 - pair G β (point (N := N) (2*w.a)) := by
  have t := Time.identity w.short ct s cy β w.antipodal
  change pair G β (point (N := N) (2*w.a)) = _ at t
  dsimp only
  rw [w.defect ct s cy β,t,← excess ct β w.nested]
  exact Time.bound ct s cy β _ _

#print axioms hits
#print axioms cross
#print axioms defect
#print axioms correction
end Window
end ObliqueWilson.Time

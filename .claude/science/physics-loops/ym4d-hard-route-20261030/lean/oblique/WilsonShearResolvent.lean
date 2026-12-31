import WilsonShearProduct

/-! Remove one geometric factor by a translation difference,
including the wrap at the periodic boundary. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

theorem difference (t : ℕ) (z : ZMod N) :
    ((t:ℝ)+1) * w t z - t * w t (z-1) = if z = 0 then 1 else 0 := by
  have a := sub_pos.mpr (q_lt (t:=t) (N:=N))
  have e : ((t:ℝ)+1)*q t = t := by unfold q; field_simp
  by_cases h : z = 0
  · subst z
    have b : (-1:ZMod N).val + 1 = N := by
      cases N with
      | zero => exact (NeZero.ne 0 rfl).elim
      | succ n => rw [ZMod.val_neg_one]
    simp only [w,ZMod.val_zero,pow_zero,zero_sub,↓reduceIte]
    field_simp
    have hq : q t ^ N = q t ^ (-1:ZMod N).val * q t :=
      (congrArg (fun i => q t ^ i) b).symm.trans (pow_succ _ _)
    rw [hq]
    linear_combination (q t ^ (-1:ZMod N).val) * e
  have nz : 0 < z.val := Nat.pos_of_ne_zero (mt (ZMod.val_eq_zero z).mp h)
  have b : (1 : ZMod N).val = 1 := by
    rw [ZMod.val_one_eq_one_mod,Nat.mod_eq_of_lt (by have := z.val_lt; omega)]
  have c : (z-1).val + 1 = z.val := by rw [ZMod.val_sub (by omega),b]; omega
  rw [if_neg h,w,w,← c,pow_succ]
  field_simp
  linear_combination q t ^ (z-1).val * e

def law3 (T : Fin 4 → ℕ) (x : Site N) : ℝ := ∏ i, line (T i) i (x i)

def field (N : ℕ) [NeZero N] (T : Fin 4 → ℕ) :=
  expand (law3 T) (clover N)

theorem field_odd (T : Fin 4 → ℕ) : field N T ∈ oddSlab := by
  apply on_slice
  intro x h
  by_contra a
  exact h (prod_eq_zero (mem_univ 2) (by simp [line,a]))

variable {i : Fin 4} (hi : i ≠ 2)

include hi in
theorem remove (T : Fin 4 → ℕ) (x : Site N) :
    ((T i:ℝ)+1)*law3 T x - T i*law3 T (x-Pi.single i 1) =
      (if x i = 0 then 1 else 0) * ∏ j ∈ univ.erase i, line (T j) j (x j) := by
  have a : (∏ j ∈ univ.erase i, line (T j) j ((x-Pi.single i 1 : Site N) j)) =
      ∏ j ∈ univ.erase i, line (T j) j (x j) := by
    refine prod_congr rfl fun j hj => ?_
    rw [Pi.sub_apply,Pi.single_eq_of_ne (mem_erase.mp hj).1,sub_zero]
  have split (y : Site N) : law3 T y =
      line (T i) i (y i) * ∏ j ∈ univ.erase i, line (T j) j (y j) :=
    (mul_prod_erase _ _ (mem_univ i)).symm
  erw [split,split,a,Pi.sub_apply,Pi.single_eq_same,
    ← mul_assoc,← mul_assoc,← sub_mul,← difference (T i) (x i)]
  simp [line,hi]

#print axioms difference
#print axioms field_odd
#print axioms remove
end Smear
end ObliqueWilson.Time.Shear

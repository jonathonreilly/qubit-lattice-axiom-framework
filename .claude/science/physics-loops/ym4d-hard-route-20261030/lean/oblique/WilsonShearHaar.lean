import WilsonShearPaste

/-! Reflection positivity of product Haar, with an exact square
on the wall. No invariance of the observable is required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

theorem val_neg {z : ZMod N} (h : 0 < z.val) : (-z).val = N-z.val := by
  have : NeZero z := ⟨fun e => by simp [e] at h⟩
  exact ZMod.val_neg_of_ne_zero _

theorem val_back (z : ZMod N) : (-z-1).val = N-1-z.val := by
  have := z.val_lt
  have r : -z-1 = ↑(N-(z.val+1):ℕ) := by
    rw [Nat.cast_sub (by omega : z.val+1 ≤ N),ZMod.natCast_self]
    simp [sub_eq_add_neg,add_comm]
  rw [r,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  omega

variable (per : N = 2*B) {f : Field G N → ℝ} (hf : reads B f)
include per hf

theorem outside (U V : Field G N) : f (R (paste B U V)) = f (R U) := by
  apply hf
  intro x i h
  by_cases a : i = 2
  · subst i
    simp [upper] at h
    have n : ¬inside B (rev 0 x - Pi.single 2 1) 2 := by
      simp [inside,rev,val_back]
      omega
    simp [Time.reflect,invert,perm,paste,n]
  have n : ¬inside B (rev 0 x) i := by
    have u : (x 2).val ≤ B := by unfold upper at h; omega
    by_cases z : x 2 = 0
    · simp [inside,rev,z,a]
    have k : 0 < (x 2).val := Nat.pos_of_ne_zero (by simpa using z)
    simp [inside,rev,val_neg k]
    omega
  simp [Time.reflect,invert,perm,paste,n,a]

theorem fixed_avg (U : Field G N) : avg B f (R U) = avg B f U := by
  unfold avg
  apply integral_congr_ae
  filter_upwards with V
  apply hf
  intro x i h
  by_cases k : inside B x i
  · simp [paste,k]
  have a : i ≠ 2 := by unfold upper at h; unfold inside at k; omega
  have w : rev (0:ZMod N) x = x := by
    apply Time.fixed
    rw [← ZMod.natCast_zmod_val (x 2)]
    unfold upper at h
    unfold inside at k
    rcases show (x 2).val = 0 ∨ (x 2).val = B by omega with e|e
    · simp [e]
    rw [e,← Nat.cast_add,show B+B = N by omega,ZMod.natCast_self,zero_add]
  simp [paste,k,Time.reflect,invert,perm,a,w]

theorem haar_square (cf : Continuous f) :
    (∫ U, f U * f (R U) ∂base G N) = ∫ U, (avg B f U)^2 ∂base G N := by
  have c : Continuous R := by
    apply continuous_pi
    intro x
    apply continuous_pi
    intro i
    by_cases a : i = 2 <;> simp [Time.reflect,invert,perm,a] <;> fun_prop
  have k : MeasurePreserving R (base G N) (base G N) := invert_pres.comp (perm_pres _)
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨R,R,invol 0,invol 0⟩,k.measurable,k.measurable⟩
  have ke : MeasurePreserving e (base G N) (base G N) := k
  have a (U V : Field G N) : avg B f (paste B U V) = avg B f U := by
    have b (W : Field G N) : paste B (paste B U V) W = paste B U W := by
      funext x i
      by_cases h : inside B x i <;> simp [paste,h]
    simp only [avg,b]
  rw [← avg_int B cf (show Continuous (fun U => f (R U)) from cf.comp c) (outside per hf),
      ← ke.integral_comp' (fun U => avg B f U * f (R U))]
  simp only [e,MeasurableEquiv.coe_mk,Equiv.coe_fn_mk,fixed_avg per hf,invol,
    mul_comm (avg B f _) (f _),sq]
  exact (avg_int B cf (avg_cont B cf) a).symm

#print axioms outside
#print axioms fixed_avg
#print axioms haar_square
end Wall
end ObliqueWilson.Time.Shear

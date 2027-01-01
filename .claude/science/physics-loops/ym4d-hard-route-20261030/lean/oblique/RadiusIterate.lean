import RadiusArc
import WilsonShearTimeLoss

/-! The remote readings are charged once. Only the small errors
from the tolerance and the product on the return arc accumulate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B i j s t a l : ℕ} {δ q r p : ℝ}

def Control (N : ℕ) [NeZero N] (B s : ℕ) (q ε : ℝ) : Prop :=
  ∃ (δ : ℝ) (i j l : ℕ) (r p : ℝ), 0 ≤ δ ∧
    2*i ≤ B ∧ j ≤ i+s ∧ Route β N B δ i j r ∧ r ≤ q ∧
    2*l ≤ B ∧ Route β N B δ 0 l p ∧
    256*δ + 4*p ≤ ε * V β (clover N) (2*s)

theorem one (per : N = 2*B) (lo : 4 ≤ t) (hi : t+s ≤ a) (room : 2*a+6 ≤ B)
    {ε : ℝ} (c : Control β N B s q ε) :
    V β (clover N) (2*(t+s)) - V β (clover N) (2*a) ≤
      q * (V β (clover N) (2*t) - V β (clover N) (2*a)) +
      ε * V β (clover N) (2*s) := by
  obtain ⟨δ,i,j,l,r,p,u,bi,len,v,rq,bl,w,err⟩ := c
  have x := outward β per Shear.odd Shear.bounded lo hi (by omega) v bi len
  have y := pull β per Shear.odd Shear.bounded (t:=t+s) (by omega) (by omega) w bl
  unfold leftExcess at y
  rw [Nat.add_zero,Triple.opposite β per (by omega) (by omega) Shear.odd] at y
  have e : seen β {t+s,B+(t+s)+l} (clover N) - seen β {t+s} (clover N) - 128*δ ≤ 4 := by
    have z : 0 ≤ seen β {t+s} (clover N) := Columns.nonneg β _
    have b : seen β {t+s,B+(t+s)+l} (clover N) ≤ 4 :=
      (Strip.ceiling β _ _).trans (Shear.moment β N)
    linarith only [z,b,u]
  have m := Shear.Smear.time_mono β per (clover N) Shear.odd lo (show t ≤ a by omega)
    (by omega)
  linarith only [x,y.trans (mul_le_mul_of_nonneg_left e (limits β w).2.1.le),err,
    mul_le_mul_of_nonneg_right rq (sub_nonneg.mpr m),mul_nonneg (limits β v).2.1.le u]

theorem finite (per : N = 2*B) (lo : 4 ≤ s) (room : 2*a+6 ≤ B)
    (hq : 0 ≤ q) (uq : q ≤ 1) {ε : ℝ} (hε : 0 ≤ ε) (c : Control β N B s q ε)
    (m : ℕ) (hi : (m+1)*s ≤ a) :
    V β (clover N) (2*((m+1)*s)) ≤
      (q^m + m*ε) * V β (clover N) (2*s) + V β (clover N) (2*a) := by
  induction m with
  | zero =>
    have z := Shear.Smear.pos β per (a:=a) (by simp at hi; omega) (by omega) Shear.odd
    simpa using z
  | succ m ih =>
    rw [Nat.succ_mul (m+1) s] at hi ⊢
    have g : s ≤ (m+1)*s := Nat.le_mul_of_pos_left _ (by omega)
    have z := one β per (lo.trans g) hi room c
    have y := Shear.Smear.pos β per lo (by omega) Shear.odd
    have v := mul_le_mul_of_nonneg_right uq
      (mul_nonneg (mul_nonneg (Nat.cast_nonneg (α:=ℝ) m) hε) y)
    rw [pow_succ,Nat.cast_succ]
    linarith only [z,mul_le_mul_of_nonneg_left (ih (by omega)) hq,v]

#print axioms one
#print axioms finite
end ObliqueWilson.Time.Staple.Radius

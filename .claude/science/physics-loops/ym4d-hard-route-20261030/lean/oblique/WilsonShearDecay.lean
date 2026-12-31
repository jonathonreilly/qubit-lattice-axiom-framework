import WilsonShearGram

/-! Pointwise inverse-distance bound. Sum the same mixed
reflection over all possible splits of the separation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) {f : Obs G N} (h : f ∈ oddSlab)

theorem abs_two (X Y : Obs G N) :
    2 * |bil β X Y| ≤ Q β X + Q β Y := by
  have e : Q β (-Y) = Q β Y := by simpa using scaleQ β (-1) Y
  have u := Columns.two β X (-Y)
  rw [map_neg,e] at u
  rcases le_total 0 (bil β X Y) with a|a
  · rw [abs_of_nonneg a]; exact Columns.two β X Y
  rw [abs_of_nonpos a,mul_neg]
  rwa [mul_neg] at u

include per h

theorem chord {a b : ℕ} (ha : 4 ≤ a) (hb : 4 ≤ b) (fit : a+b ≤ B) :
    2 * |V β f (a+b)| ≤ V β f (2*a) + V β f (2*b) := by
  have lo : 4 ≤ B-4 := by omega
  have hi : B-4+4 ≤ B := by omega
  have k := abs_two β (predictAt β per lo hi f a) (predictAt β per lo hi f b)
  rw [Shear.gram β per lo hi h ha (by omega) hb (by omega),
    diagonal β per lo hi h ha (by omega),diagonal β per lo hi h hb (by omega)] at k
  exact k

theorem tail (s : Finset ℕ) (inside : ∀ a ∈ s, 4 ≤ a ∧ a+4 ≤ B) :
    (∑ a ∈ s, V β f (2*a)) + chi β B 2 f ≤ 8 * Q β f := by
  let c (a : ℕ) := cross β 2 f f (2*(a:ZMod N))
  have u := summed β per (j:=2) (f:=f) (by rw [self]; exact h)
  have p : 2 * (∑ a ∈ s, V β f (2*a)) ≤ ∑ a ∈ range B, (|c a| - c a) := by
    rw [mul_sum]
    apply le_trans _ (sum_le_sum_of_subset_of_nonneg
      (show s ⊆ range B from fun a ha => mem_range.mpr (by have := inside a ha; omega))
      (f:=fun a => |c a| - c a) (fun _ _ _ => sub_nonneg.mpr (le_abs_self _)))
    apply sum_le_sum
    intro a ha
    have r := inside a ha
    have k : c a ≤ 0 := sign β per (j:=2) (f:=f) (by rw [self]; exact h) r.1 r.2
    rw [abs_of_nonpos k,V,Nat.cast_mul,Nat.cast_ofNat]
    unfold c
    linarith only
  unfold c at p
  rw [sum_sub_distrib,total β per] at p
  linarith only [u,p]

theorem distance {t : ℕ} (ht : 8 ≤ t) (fit : t ≤ B) :
    ((t:ℝ)-7) * |V β f t| + chi β B 2 f ≤ 8 * Q β f := by
  let S := Ico 4 (t-3)
  have k (a : ℕ) (ha : a ∈ S) :
      2 * |V β f t| ≤ V β f (2*a) + V β f (2*(t-a)) := by
    have p := mem_Ico.mp ha
    have e : a + (t-a) = t := by omega
    simpa only [e] using chord β per h p.1 (show 4 ≤ t-a by omega) (e.trans_le fit)
  have r : (∑ a ∈ S, V β f (2*(t-a))) = ∑ a ∈ S, V β f (2*a) := by
    apply sum_bij (fun a _ => t-a)
    · intro a ha
      simp only [S,mem_Ico] at ha ⊢
      omega
    · intro a ha b hb e
      simp only [S,mem_Ico] at ha hb
      omega
    · intro b hb
      simp only [S,mem_Ico] at hb
      exact ⟨t-b,mem_Ico.mpr ⟨by omega,by omega⟩,by omega⟩
    · intro _ _; rfl
  have n : (S.card:ℝ) = t-7 := by
    rw [show S.card = t-7 by unfold S; rw [Nat.card_Ico]; omega,Nat.cast_sub (by omega : 7 ≤ t)]
    norm_num
  have p := sum_le_sum k
  rw [sum_const,nsmul_eq_mul,n,sum_add_distrib,r] at p
  have v := tail β per h S (by intro a ha; have := mem_Ico.mp ha; omega)
  linarith only [p,v]

omit h in
theorem clover_decay {t : ℕ} (ht : 8 ≤ t) (fit : t ≤ B) :
    ((t:ℝ)-7) * |V β (clover N) t| ≤ 32 := by
  have a : 0 ≤ chi β B 2 (clover N) := div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  linarith only [a,distance β per odd ht fit,moment β N]

#print axioms chord
#print axioms tail
#print axioms distance
#print axioms clover_decay
end ObliqueWilson.Time.Shear

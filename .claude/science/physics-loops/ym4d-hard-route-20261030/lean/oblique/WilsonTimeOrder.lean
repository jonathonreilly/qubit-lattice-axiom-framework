import WilsonTimeGram

/-!
Reflection gives a symmetric and log-convex sequence in twice
the distance to the source. Its maximum over a central interval
is at either endpoint. This includes the case of vanishing pairs.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time
open Fold Wave

variable {N H : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) (s : SymmTrace G) (cy : Cyclic G)

def corr (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ) (t : ℕ) :=
  pair G β (point (N := N) t)

include ct in
theorem reverse_corr (t : ℕ) (h : t ≤ N) : corr G N β (N-t) = corr G N β t := by
  have e : point (N := N) (N-t) = -point t := by
    funext i
    by_cases b : i = 2 <;> simp [point,b,Nat.cast_sub h]
  unfold corr pair
  rw [e,← translate_int (point t) ct β (fun U => mark G 0 U * mark G (-point t) U)]
  simp only [translate_mark,add_zero,add_neg_cancel,mul_comm]

variable (per : N = 2*H)
include ct s cy per

theorem corr_nn {a : ℕ} (x : Ready H a) : 0 ≤ corr G N β (2*a) := by
  let := probability (N := N) G ct β
  rw [corr,two_mul,← gram per x x ct β s cy]
  exact (square _).pos _

theorem middle {a b : ℕ} (x : Ready H a) (y : Ready H b) :
    corr G N β (a+b)^2 ≤ corr G N β (2*a) * corr G N β (2*b) := by
  let := probability (N := N) G ct β
  simp only [corr,two_mul]
  rw [← gram per x y ct β s cy,← gram per x x ct β s cy,← gram per y y ct β s cy]
  exact Orbit.cs β _ _

theorem lower_time {a b : ℕ} (p : 3 ≤ a) (le : a ≤ b) (fit : a+b ≤ H) :
    corr G N β (2*b) ≤ corr G N β (2*a) := by
  let C := fun n => corr G N β (2*n)
  let I := Icc a (H-a)
  have bin : b ∈ I := mem_Icc.mpr ⟨le,by omega⟩
  obtain ⟨t,ht,high⟩ := exists_max_image I C ⟨b,bin⟩
  obtain ⟨lo,hi⟩ := mem_Icc.mp ht
  let k := min t (H-t)
  have e : C t = C k := by
    unfold k C
    rcases le_total t (H-t) with h|h
    · rw [min_eq_left h]
    · rw [min_eq_right h,show 2*(H-t) = N-2*t by omega,reverse_corr ct β _ (by omega)]
  have kl : a ≤ k := by unfold k; omega
  have kh : 2*k ≤ H := by unfold k; omega
  have j : 2*k-a ∈ I := mem_Icc.mpr ⟨by omega,by omega⟩
  have x : Ready H a := ⟨p,by omega⟩
  have y : Ready H (2*k-a) := ⟨by omega,by omega⟩
  have m := middle ct β s cy per x y
  rw [show a+(2*k-a) = 2*k by omega] at m
  have c : C k ^ 2 ≤ C a * C k :=
    m.trans (mul_le_mul_of_nonneg_left ((high _ j).trans_eq e) (corr_nn ct β s cy per x))
  apply (high _ bin).trans
  change C t ≤ C a
  rw [e]
  by_contra! bad
  have kp : 0 < C k := lt_of_le_of_lt (corr_nn ct β s cy per x) bad
  exact (not_lt_of_ge c) (by rw [sq]; exact mul_lt_mul_of_pos_right bad kp)

#print axioms reverse_corr
#print axioms corr_nn
#print axioms middle
#print axioms lower_time
end ObliqueWilson.Time

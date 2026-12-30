import WilsonScreenRange

/-!
Contraction in the first power of the eigenvalue deficit. The bound
is against a pointwise upper envelope of the integrand and also
works for a signed integrand.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable {D : Finset (Face N)} {l : ℝ} {f g b : Obs G N}

theorem envelope (hn : 2 ≤ N) (hl : -1 ≤ l) (hi : l ≤ 1) (sep : spaced D)
    (act : ∀ p ∈ D, modeAt β p l f) (out : ∀ p ∈ D, outside p g)
    (away : ∀ p ∈ D, outside p b) (pos : ∀ U, 0 ≤ b U) (ub : ∀ U, g U * f U ≤ b U) :
    test (law G N β) f g ≤ speed l ^ D.card * test (law G N β) 1 b := by
  classical
  induction D using Finset.induction_on generalizing g b with
  | empty =>
    rw [card_empty,pow_zero,one_mul]
    apply integral_mono (mul_int _ g f) (mul_int _ b 1)
    intro U
    simpa only [Pi.le_def,ContinuousMap.one_apply,mul_one] using ub U
  | @insert p D hp ih =>
    have sp : spaced D :=
      fun q hq r hr => sep q (mem_insert_of_mem hq) r (mem_insert_of_mem hr)
    have a : ∀ q ∈ D, outside q (tiltAt β p l) := by
      intro q hq
      exact tilt_out β p l q (sep p (mem_insert_self _ _) q (mem_insert_of_mem hq)
        (by rintro rfl; exact hp hq))
    have ext {v : Obs G N} (k : ∀ q ∈ insert p D, outside q v) :
        ∀ q ∈ D, outside q (tiltAt β p l * v) := by
      intro q hq U V e
      simp only [ContinuousMap.mul_apply,a q hq U V e,k q (mem_insert_of_mem hq) U V e]
    have t := ih sp (fun q hq => act q (mem_insert_of_mem hq)) (ext out) (ext away)
      (fun U => mul_nonneg (tilt_nn β p l hn hl U) (pos U)) (fun U => by
        rw [ContinuousMap.mul_apply,ContinuousMap.mul_apply,mul_assoc]
        exact mul_le_mul_of_nonneg_left (ub U) (tilt_nn β p l hn hl U))
    rw [hold β p l (out p (mem_insert_self _ _)) (act p (mem_insert_self _ _))] at t
    rw [card_insert_of_notMem hp,pow_succ,mul_assoc]
    have ge : 0 ≤ speed l := by unfold speed; linarith
    exact t.trans (mul_le_mul_of_nonneg_left
      (contract β p l hi (away p (mem_insert_self _ _)) pos) (pow_nonneg ge _))

theorem signed_bound (hn : 2 ≤ N) (hl : -1 ≤ l) (hi : l ≤ 1) (sep : spaced D)
    (act : ∀ p ∈ D, modeAt β p l f) (out : ∀ p ∈ D, outside p g)
    (ub : ∀ U, |f U| ≤ 1) :
    test (law G N β) f g ^ 2 ≤ speed l ^ (2*D.card) * test (law G N β) g g := by
  let μ := law G N β
  let b : Obs G N := ⟨fun U => |g U|,g.continuous.abs⟩
  have ext (p) (hp : p ∈ D) : outside p b :=
    fun U V e => congrArg abs (out p hp U V e)
  have bound (U) : |g U * f U| ≤ b U := by
    rw [abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _) (ub U)
  have e : |test μ f g| ≤ speed l ^ D.card * test μ 1 b := by
    apply abs_le.mpr
    constructor
    · rw [neg_le]
      rw [← map_neg]
      exact envelope β hn hl hi sep act (fun p hp U V z => congrArg Neg.neg (out p hp U V z))
        ext (fun _ => abs_nonneg _) (fun U => by
          rw [ContinuousMap.neg_apply,neg_mul]
          exact neg_le.mpr (abs_le.mp (bound U)).1)
    exact envelope β hn hl hi sep act out ext (fun _ => abs_nonneg _)
      (fun U => (abs_le.mp (bound U)).2)
  have k := Orbit.cs β (N := N) 1 b
  have q : test μ b b = test μ g g := by
    apply integral_congr_ae
    filter_upwards with U
    exact abs_mul_abs_self (g U)
  have r : test μ 1 1 = 1 := by
    change (∫ U, (1 : Obs G N) U * (1 : Obs G N) U ∂μ) = _
    simp [μ]
  change test μ 1 b ^ 2 ≤ test μ 1 1 * test μ b b at k
  rw [q,r,one_mul] at k
  have h := pow_le_pow_left₀ (abs_nonneg _) e 2
  rw [sq_abs,mul_pow] at h
  rw [Nat.mul_comm 2,pow_mul]
  exact h.trans (mul_le_mul_of_nonneg_left k (sq_nonneg _))

#print axioms envelope
#print axioms signed_bound
end ObliqueWilson.Response.Screen

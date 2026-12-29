import HaarStrip
import HaarGuess

/-!
In an open box all full parallel lines can be used. After
contracting them, keep one transverse family of lines as well.
This extra saving matters for short observation lengths.
-/
namespace HaarLists
open Finset

variable {L : ℕ}

def mate (i : Axis) : Axis := ⟨3-i.val, by omega⟩

theorem distinct (i : Axis) : mate i ≠ i := by
  intro h; have t := congrArg Fin.val h
  simp [mate] at t; omega

theorem inverse (i : Axis) : mate (mate i) = i := by
  apply Fin.ext; simp [mate]; omega

def forest (z : Axis × Fin L) (e : Link L) : Prop :=
  z.1 = e.dir ∨ (z.1 = mate e.dir ∧ z.2 = e.x z.1)

instance (z : Axis × Fin L) (e : Link L) : Decidable (forest z e) := by
  unfold forest; infer_instance

theorem open_cost (e : Link L) :
    (∑ z : Axis × Fin L, if ¬ forest z e then 1 else 0 : ℕ) = 3*L-1 := by
  have h : (∑ z : Axis × Fin L, if forest z e then 1 else 0 : ℕ) = L+1 := by
    rw [Fintype.sum_prod_type]
    calc
      _ = ∑ j : Axis, ((if j = e.dir then L else 0) + (if j = mate e.dir then 1 else 0)) := by
        apply sum_congr rfl; intro j _
        by_cases r : j = e.dir
        · subst j; simp [forest,Ne.symm (distinct e.dir)]
        · by_cases m : j = mate e.dir <;> simp [forest,r,m,distinct]
      _ = L+1 := by simp [sum_add_distrib]
  have f : (∑ z : Axis × Fin L, if forest z e then 1 else 0 : ℕ) +
      (∑ z : Axis × Fin L, if ¬ forest z e then 1 else 0 : ℕ) = 4*L := by
    rw [← sum_add_distrib]
    have w (z : Axis × Fin L) :
        (if forest z e then 1 else 0) + (if ¬forest z e then 1 else 0) = (1:ℕ) := by
      by_cases h' : forest z e <;> simp [h']
    simp only [w]
    simp [Axis]
  omega

theorem discount (A : Finset (Link L)) (h : 0 < L) :
    ∃ z : Axis × Fin L, 4*L * (A.filter (fun e => ¬ forest z e)).card ≤ (3*L-1)*A.card :=
  incidence A h _ _ open_cost

/-- The mass of the links on a forest costs one. Each remaining
link has conditional density bounded by D. -/
theorem marginal (A : Finset (Link L)) (h : 0 < L)
    (w : Axis × Fin L → Finset (Link L) → ℝ)
    {D d : ℝ} (hd : 1 ≤ D) (price : D^(3*L-1) ≤ d^(4*L)) (pos : 0 ≤ d)
    (h0 : ∀ z, w z ∅ ≤ 1)
    (step : ∀ z, ∀ B ⊆ A.filter (fun e => ¬ forest z e), ∀ e ∈ B,
      w z B ≤ D * w z (B.erase e))
    (m : ℝ) (hm : 0 ≤ m)
    (full : ∀ z, m ≤ w z (A.filter (fun e => ¬ forest z e))) :
    m ≤ d^A.card := by
  obtain ⟨z,hz⟩ := discount A h
  have p := zero_le_one.trans hd
  have pt := (full z).trans (expose _ (fun _ => 0) _ _ p (h0 z)
    (fun B hb e he _ => step z B hb e he))
  by_contra! bad
  have y := (pow_lt_pow_left₀ bad (pow_nonneg pos _) (show 4*L ≠ 0 by omega)).trans_le
    (pow_le_pow_left₀ hm pt _)
  rw [← pow_mul,← pow_mul,Nat.mul_comm A.card,Nat.mul_comm _ (4*L)] at y
  have t := pow_le_pow_left₀ (pow_nonneg p _) price A.card
  rw [← pow_mul,← pow_mul] at t
  exact (not_lt.mpr ((pow_le_pow_right₀ hd hz).trans t)) y

#print axioms discount
#print axioms marginal
end HaarLists

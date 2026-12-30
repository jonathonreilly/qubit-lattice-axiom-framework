import WilsonTimeSign

/-!
A coarse difference is a sum of fine differences. We record
two bounds using only local information on the fine differences.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Regular

def block (f : ℕ → ℝ) (h : ℕ) : ℕ → ℕ → ℝ
  | 0 => f
  | p+1 => fun a => block f h p a - block f h p (a+h)

variable (f : ℕ → ℝ) (h : ℕ)

theorem swap (p a d : ℕ) :
    block (fun x => f x - f (x+d)) h p a = block f h p a - block f h p (a+d) := by
  induction p generalizing a with
  | zero => rfl
  | succ p ih =>
    simp only [block.eq_2,ih,show a+h+d = a+d+h by omega]
    ring

theorem unpack (p a : ℕ) :
    block f h (p+1) a = ∑ i ∈ range h, block (diff f 1) h p (a+i) := by
  have e (i : ℕ) : block (diff f 1) h p (a+i) =
      block f h p (a+i) - block f h p (a+(i+1)) :=
    swap f h p (a+i) 1
  simp only [e]
  exact (sum_range_sub' (fun i => block f h p (a+i)) h).symm

theorem iter (p a : ℕ) : diff (diff f 1) p a = diff f (p+1) a := by
  induction p generalizing a with
  | zero => rfl
  | succ p ih =>
    change diff (diff f 1) p a - diff (diff f 1) p (a+1) = _
    rw [ih,ih]
    rfl

theorem control (p a : ℕ) {L U : ℝ}
    (ok : ∀ x, a ≤ x → x ≤ a+p*h → L ≤ diff f p x ∧ diff f p x ≤ U) :
    (h:ℝ)^p * L ≤ block f h p a ∧ block f h p a ≤ (h:ℝ)^p * U := by
  induction p generalizing f a with
  | zero => simpa [block,diff] using ok a le_rfl (by omega)
  | succ p ih =>
    have step (i : ℕ) (hi : i ∈ range h) :
        (h:ℝ)^p * L ≤ block (diff f 1) h p (a+i) ∧
        block (diff f 1) h p (a+i) ≤ (h:ℝ)^p * U := by
      apply ih
      intro x l u
      rw [iter]
      have := mem_range.mp hi
      exact ok _ (by omega) (by rw [Nat.succ_mul]; omega)
    have e (X : ℝ) : (h:ℝ)^(p+1)*X = ∑ _i ∈ range h, (h:ℝ)^p*X := by
      rw [sum_const,card_range,nsmul_eq_mul,pow_succ]
      ring
    rw [unpack,e L,e U]
    exact ⟨sum_le_sum (fun i hi => (step i hi).1),sum_le_sum (fun i hi => (step i hi).2)⟩

#print axioms swap
#print axioms unpack
#print axioms iter
#print axioms control
end ObliqueWilson.Time.Regular

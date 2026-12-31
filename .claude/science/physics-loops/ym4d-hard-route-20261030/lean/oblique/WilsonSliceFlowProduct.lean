import WilsonSliceFlowWilson

/-!
An ordered product with a bound independent of the number of copies
of the long-time moment. No restriction on the order of the links.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem ordered_norm (y : ℕ) (β : ℝ) {K : PairKernel G N}
    (p : Flow.Strict K) (h : readsLeft y K) {C : ℝ}
    (bound : ∀ u, Flow.Pos u → Flow.n2 (Flow.act K u) ≤ C^2 * Flow.n2 u)
    {f : Obs G N} (a : Flow.Pos f) (n : ℕ) :
    Flow.Pos ((operate y K ^ n) f) ∧
    mass β ((operate y K ^ n) f) ≤ (C^n)^2 * mass β f := by
  induction n with
  | zero => simpa using a
  | succ n ih =>
    rw [pow_succ',Module.End.mul_apply,pow_succ' C n,mul_pow,mul_assoc]
    exact ⟨Flow.operate_pos y p ih.1,(Flow.lift_bound y β h bound ih.1).trans
      (mul_le_mul_of_nonneg_left ih.2 (sq_nonneg _))⟩

theorem paired_norm (β : ℝ) {x y : Obs G N} {C E : ℝ} (c : 0 ≤ C) (e : 0 ≤ E)
    (a : mass β x ≤ E) (b : mass β y ≤ C^2*E) : dot β x y ≤ C*E := by
  have t := (cs β x y).trans (mul_le_mul a b (positive β _) e)
  by_contra! h
  linarith only [t,mul_self_lt_mul_self (mul_nonneg c e) h]

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) {ρ : ℝ} (p : 0 < ρ) {j L n : ℕ} {z M B : ℝ}

theorem expand_eq (ρ : ℝ) (j L : ℕ) (z : ℝ) :
    Flow.expand (blocksAt ct β I ρ j (4*L+2)) (blocksAt ct β I ρ j (4*L)) z =
      inflate ct β I ρ j ((4*L+2)*j) z := by
  simp only [Flow.expand,blocksAt,inflate,shared,excess,Nat.add_mul,Nat.add_sub_cancel]

include p s cy

theorem ordered_total (pj : 0 < j) (pn : 0 < n) (pl : 0 < L)
    (h : space I (n*((4*L+2)*j)))
    (pm : 1 ≤ M) (root : hs (blockK ct β I ρ (n*((4*L+2)*j))) ≤ M^n)
    (hb : 1 ≤ B) (hsq : hs (blockK ct β I ρ (L*j)) ≤ B)
    (hz : 0 < z) (l : z^2 ≤ (L:ℝ)) (b : z^2*Real.log B ≤ (L:ℝ))
    (x : mass β (profile ct β I ρ j false (2*j)) ≤ M^n)
    (y : mass β (profile ct β I ρ j false (n*((4*L+2)*j))) ≤ M^n) :
    total ct β I ρ j ((4*L+2)*j) n z ≤ 60^n * (M^n)^2 := by
  have a := powers ct s cy β I p pj (m:=n*(4*L+2)) (by positivity)
    (by rw [Nat.mul_assoc]; exact h)
  have g : 4*L+2 ≤ n*(4*L+2) := Nat.le_mul_of_pos_left _ pn
  rw [← Nat.mul_assoc] at root
  have t := Flow.expand_strict (a.strict (by omega) g)
    (a.strict (i:=4*L) (by omega) (by omega)) hz.le
  have u (f : Obs G N) (q : Flow.Pos f) := a.operator pn pl pm root hb hsq hz l b q
  rw [expand_eq] at t
  simp only [expand_eq] at u
  have v := ordered_norm I.b β t (inflate_left _ _ _ _ _ _ _) u
    (strict_path ct β I p j h) n
  unfold total
  rw [as_operator,show (60:ℝ)^n*(M^n)^2=(60*M)^n*M^n by rw [mul_pow]; ring]
  exact paired_norm β (by have := zero_lt_one.trans_le pm; positivity)
    (zero_le_one.trans (one_le_pow₀ pm)) x
    (v.2.trans (mul_le_mul_of_nonneg_left y (sq_nonneg _)))

#print axioms ordered_norm
#print axioms paired_norm
#print axioms ordered_total
end ObliqueWilson.Time.Transfer

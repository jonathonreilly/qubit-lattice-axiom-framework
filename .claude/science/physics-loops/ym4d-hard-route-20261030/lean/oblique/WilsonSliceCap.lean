import WilsonSliceParity

/-!
The profile at displacement j has mass one. Convexity controls
all masses between j and one earlier unmarked path.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

theorem maximum (f : ℕ → ℝ) {j m : ℕ} {B : ℝ}
    (a : f j ≤ B) (b : f m ≤ B)
    (c : ∀ i, j ≤ i → i+2 ≤ m → 2*f (i+1) ≤ f i + f (i+2)) :
    ∀ i, j ≤ i → i ≤ m → f i ≤ B := by
  have rise (i : ℕ) (l : j ≤ i) (r : i < m) (e : B < f i) : f i < f (i+1) := by
    induction i, l using Nat.le_induction with
    | base => exact (a.not_gt e).elim
    | succ i li ih =>
      have t := c i li (by omega)
      by_cases h : B < f i
      · linarith only [t,ih (by omega) h]
      · linarith only [t,e,not_lt.mp h]
  intro i l r
  by_contra! bad
  have h (n : ℕ) (ni : i ≤ n) (nm : n ≤ m) : B < f n := by
    induction n, ni using Nat.le_induction with
    | base => exact bad
    | succ n en ih =>
      have z := ih (by omega)
      exact z.trans (rise n (by omega) (by omega) z)
  exact b.not_gt (h m r le_rfl)

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) {ρ : ℝ} {j : ℕ} (p : 0 < ρ)

include s cy p

theorem norm_mid (j : ℕ) {i k : ℕ} (kp : 0 < k) (h : space I (i+k+k)) :
    dot β (profile ct β I ρ j false i) (profile ct β I ρ j false (i+k+k)) =
      mass β (profile ct β I ρ j false (i+k)) := by
  have fi : space I (i+k) := by unfold space at *; omega
  rw [← advance ct s cy β I j p kp fi,self ct s cy β I k,advance ct s cy β I j p kp h]
  rfl

variable (w : Shift N) [IsProbabilityMeasure (law G N β)]
  (shift : w.a+2*j = w.b) (jp : 0 < j)
include shift jp

theorem middle_unit : mass β (profile ct β w.inner ρ j false j) = 1 := by
  have a := norm_mid ct s cy β w.inner p j (i:=0) jp
    (by simpa only [Nat.zero_add,← two_mul] using enough w shift)
  rw [Nat.zero_add,← two_mul,finish w ct β p,start w ct s cy β p shift,sym,
    (pair w ct β p j).unit] at a
  exact a.symm

theorem cap {m : ℕ} (h : space w.inner m) {B : ℝ} (b : 1 ≤ B)
    (u : mass β (profile ct β w.inner ρ j false m) ≤ B) :
    ∀ i, j ≤ i → i ≤ m → mass β (profile ct β w.inner ρ j false i) ≤ B := by
  let P := profile ct β w.inner ρ j false
  apply maximum (fun i => mass β (P i))
    ((middle_unit ct s cy β p w shift jp).trans_le b) u
  intro i _ e
  have r : space w.inner (i+1+1) := by unfold space at *; omega
  have a : dot β (P i) (P (i+2)) = mass β (P (i+1)) :=
    norm_mid ct s cy β w.inner p j (by decide : 0 < 1) r
  have v := positive β (P i-P (i+2))
  unfold mass at v a ⊢
  rw [map_sub,sym β (_-_) (P i),sym β (_-_) (P (i+2)),map_sub,map_sub,
    sym β (P (i+2)) (P i)] at v
  linarith only [a,v]

#print axioms maximum
#print axioms middle_unit
#print axioms cap
end ObliqueWilson.Time.Transfer

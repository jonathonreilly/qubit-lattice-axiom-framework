import WilsonPlaneFloor

/-!
A bound on the information from a full opposite block beyond
its first plane. The unmarked cost uses two arbitrary adjacent
strips summing to a half-period.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Strip

def gain (N : ℕ) [NeZero N] (d t : ℕ) :=
  J ct β N (d+1+t) - J ct β N (d+1) - rise ct β N t

variable (p : Partition N)

theorem repeat_le (q d t : ℕ) (fit : d+q*t+1 < N) :
    q * (J ct β N (d+1+t) - J ct β N (d+1)) ≤
      J ct β N (d+q*t+1) - J ct β N (d+1) := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.succ_mul] at fit ⊢
    have a := Information.convex ct β (N:=N) (l:=d+1) (n:=d+q*t+1) (s:=t)
      (by omega) (by omega)
    rw [show d+(q*t+t)+1=d+q*t+1+t by omega,Nat.cast_succ]
    linarith only [a,ih (by omega)]

theorem monotone {m n : ℕ} (hm : 0 < m) (le : m ≤ n) (fit : n+1 < N)
    (u : 0 ≤ slack ct β p n) : slack ct β p m ≤ slack ct β p n := by
  have h := secant ct β fit hm le
  have w : (m:ℝ) ≤ n := by exact_mod_cast le
  have a : (n:ℝ) * slack ct β p m ≤ m * slack ct β p n := by
    unfold slack
    linarith only [h]
  exact le_of_mul_le_mul_left (a.trans (mul_le_mul_of_nonneg_right w u))
    (by exact_mod_cast hm.trans_le le)

theorem cost [IsProbabilityMeasure (law G N β)] :
    slack ct β p (N-2*p.t) + slack ct β p (2*p.t) ≤ p.cost ct β := by
  obtain ⟨lo,hi,k⟩ := p.lengths
  have := p.per
  have a := double_slope ct β (N:=N) lo (by omega)
  have b := double_slope ct β (N:=N) (t:=p.H-p.t) (by omega) (by omega)
  rw [show N-2*(p.H-p.t)+1=2*p.t+1 by omega] at b
  have e : 2*p.t ≤ N := by omega
  unfold slack rise Partition.cost
  have per : (N:ℝ) = 2*p.H := by exact_mod_cast p.per
  rw [Nat.cast_sub e,per]
  linarith only [a,b,price p.A ct β p.first,price p.B ct β k,p.bulk_eq ct β,full ct β p]

variable (s : SymmTrace G) (cy : Cyclic G)
include s cy

theorem bound {q d t : ℕ} (lo : 3 ≤ t) (hd : 3 ≤ d)
    (hq : 1 ≤ q) (fit : d+q*t+2*p.t ≤ N) :
    q * gain ct β N d t ≤ p.cost ct β := by
  let := probability (N := N) G ct β
  have := p.lengths
  have h := Nat.mul_le_mul_right t hq
  rw [one_mul] at h
  have a := repeat_le ct β q d t (by omega : d+q*t+1 < N)
  have b := floor ct β s cy p lo (by omega)
  have c := floor ct β s cy p hd (by omega)
  have e : q * gain ct β N d t ≤ slack ct β p (d+q*t) := by
    have x := mul_le_mul_of_nonneg_left b (Nat.cast_nonneg (α:=ℝ) q)
    unfold gain slack rise at *
    rw [Nat.cast_add,Nat.cast_mul]
    linarith only [a,x,c]
  have r := floor ct β s cy p (t:=N-2*p.t) (by omega) (by omega)
  exact (e.trans (monotone ct β p (by omega) (by omega) (by omega) r)).trans
    ((le_add_of_nonneg_right (floor ct β s cy p (t:=2*p.t) (by omega) (by omega))).trans
      (cost ct β p))

#print axioms repeat_le
#print axioms cost
#print axioms bound
end Strip
end ObliqueWilson.Time.Information

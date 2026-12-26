import Std
namespace BoxTree

-- Trim inactive nodes, retaining all active nodes with no active child as leaves.
inductive Live where
  | tip
  | unary (s : Live)
  | binary (s t : Live)

def tips : Live → Nat
  | .tip => 1
  | .unary s => tips s
  | .binary s t => tips s + tips t

def forks : Live → Nat
  | .tip => 0
  | .unary s => forks s
  | .binary s t => 1 + forks s + forks t

theorem tip_count (s : Live) : tips s = forks s + 1 := by
  induction s <;> simp only [tips, forks] <;> omega
#print axioms tip_count

-- Counting the off-diagonal terms in a child projection expansion.
theorem pair_count (t : Nat) : 2 * (t-1) ≤ t*(t-1) := by
  by_cases h : 2 ≤ t
  · exact Nat.mul_le_mul_right _ h
  · have e : t-1 = 0 := by omega
    simp [e]
#print axioms pair_count

-- A cell interval [q,q+w) missing the two neighboring exterior cells
-- lies inside [x,x+t) or entirely beyond one adjacent exterior cell.
def misses (q w v : Int) : Prop := v < q ∨ q+w ≤ v

theorem stopping (q w x t : Int)
    (a : misses q w (x-1)) (b : misses q w (x+t)) :
    (x ≤ q ∧ q+w ≤ x+t) ∨ q+w ≤ x-1 ∨ x+t < q := by
  unfold misses at *
  omega
#print axioms stopping

-- The offsets placing a specified plane in the interval inject into w slots.
theorem hit_slot (q w v x : Int) (a : q ≤ v+x) (b : v+x < q+w) :
    0 ≤ v+x-q ∧ v+x-q < w := by
  omega
#print axioms hit_slot

theorem hit_inj (q v x y : Int) (h : v+x-q = v+y-q) : x = y := by
  omega
#print axioms hit_inj

-- T has stride u and side u-1. D has side t and split length n.
theorem scales (n t u : Nat) (a : 2*n ≤ u) (b : u < 4*n)
    (c : t ≤ n) (d : n ≤ 2*t) :
    n ≤ u-t ∧ u < 8*t ∧ 2*u < 16*t := by
  omega
#print axioms scales

-- A larger cube with its central plane at c has side 2*u-1.
-- The lower and upper slabs together contain all of T off that plane.
theorem slabs (u c z : Int) (a : 0 ≤ c) (b : c < u-1)
    (e : 0 ≤ z) (f : z < u-1) (h : z ≠ c) :
    (c-(u-1) ≤ z ∧ z < c) ∨ (c < z ∧ z ≤ c+(u-1)) := by
  omega
#print axioms slabs

theorem stride (r k : Nat) (h : r ≤ k) :
    (2 : Nat)^(4*(k-r)) * 2^(4*r) = 2^(4*k) := by
  rw [← Nat.pow_add, show 4*(k-r) + 4*r = 4*k by omega]
#print axioms stride

theorem geom_factor : (2 : Nat)*4 = 8 ∧ 8+1 = 9 ∧ 9*4 = 36 ∧ 36*2 = 72 := by
  decide +kernel
#print axioms geom_factor
end BoxTree

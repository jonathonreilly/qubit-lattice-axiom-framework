import WilsonSliceCost

/-!
Compare a product with any one factor shortened. Split the long
operator into a shared part G and a remainder D. One shortened
factor covers G at the chosen position. Inflate D by z to count
products with at least d remainders. G and D need not commute.
-/
noncomputable section
namespace ObliqueWilson.Time

structure Chain {X : Type*} [AddCommGroup X] [Module ℝ X] [PartialOrder X]
    (G D : X →ₗ[ℝ] X) (L S : ℕ → X) where
  good : Monotone G
  bad : Monotone D
  pos : ∀ n, 0 ≤ L n
  nonneg : ∀ n, 0 ≤ S n
  long : ∀ n, L (n+1) = G (L n) + D (L n)
  start : ∀ n, G (L n) ≤ S (n+1)
  later : ∀ n, G (S n) + D (S n) ≤ S (n+1)

namespace Chain
variable {X : Type*} [AddCommGroup X] [Module ℝ X] [PartialOrder X]
    {G D : X →ₗ[ℝ] X} {L S : ℕ → X} (c : Chain G D L S)
    (z : ℝ) (hz : 1 ≤ z)

def loaded (G D : X →ₗ[ℝ] X) (L : ℕ → X) (z : ℝ) : ℕ → X
  | 0 => L 0
  | n+1 => G (loaded G D L z n) + z • D (loaded G D L z n)

include c hz

theorem major [IsOrderedAddMonoid X] [PosSMulMono ℝ X] (n : ℕ) :
    L n ≤ loaded G D L z n := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    rw [c.long,loaded]
    have a : 0 ≤ D (loaded G D L z n) := (map_zero D).ge.trans (c.bad ((c.pos n).trans ih))
    exact add_le_add (c.good ih) ((c.bad ih).trans (le_smul_of_one_le_left a hz))

theorem count [IsOrderedAddMonoid X] [PosSMulMono ℝ X]
    (n d : ℕ) (f : X →ₗ[ℝ] ℝ) (ok : Monotone f) :
    z^d * (((n:ℝ)-d+1)*f (L n) - n*f (S n)) ≤
      (n+1:ℝ)*f (loaded G D L z n) := by
  have zp : 0 ≤ z := zero_le_one.trans hz
  induction n generalizing d f with
  | zero =>
    simp only [loaded,Nat.cast_zero,zero_mul,sub_zero,zero_add,one_mul]
    cases d with
    | zero => simp
    | succ d =>
      have a := (map_zero f).ge.trans (ok (c.pos 0))
      rw [Nat.cast_succ]
      exact le_trans (mul_nonpos_of_nonneg_of_nonpos (pow_nonneg zp _)
        (mul_nonpos_of_nonpos_of_nonneg (by simp) a)) a
  | succ n ih =>
    have l := (map_zero f).ge.trans (ok (c.pos (n+1)))
    have s := (map_zero f).ge.trans (ok (c.nonneg (n+1)))
    have u := l.trans (ok (c.major z hz (n+1)))
    cases d with
    | zero =>
      rw [pow_zero,one_mul,Nat.cast_zero,sub_zero]
      exact (sub_le_self _ (mul_nonneg (Nat.cast_nonneg _) s)).trans
        (mul_le_mul_of_nonneg_left (ok (c.major z hz _)) (by positivity))
    | succ d =>
      have a := ih (d+1) (f.comp G) (ok.comp c.good)
      have b := ih d (f.comp D) (ok.comp c.bad)
      have x := ok (c.start n)
      have y := ok (c.later n)
      rw [map_add] at y
      rw [loaded,map_add,map_smul,smul_eq_mul] at u
      rw [loaded,c.long,map_add,map_add,map_smul,smul_eq_mul]
      simp only [Nat.cast_succ,LinearMap.comp_apply,pow_succ] at a b ⊢
      have i := mul_le_mul_of_nonneg_left x (pow_nonneg zp (d+1))
      have j := mul_le_mul_of_nonneg_left y (mul_nonneg (pow_nonneg zp (d+1))
        (Nat.cast_nonneg (α:=ℝ) n))
      rw [pow_succ] at i j
      linarith only [a,mul_le_mul_of_nonneg_left b zp,i,j,u]

#print axioms major
#print axioms count
end Chain
end ObliqueWilson.Time

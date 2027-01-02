import Std
/-! Part E: INPUT (18) degree and tail arithmetic; INPUT line 229 on joining steps; allocation bookkeeping. -/
set_option autoImplicit false
namespace Check2544
open Lean.Grind Std

/-- INPUT (18): `sum_{j<n} 2^j (J + A 2^{J-j}) = J(2^n-1) + nA2^J` (`A` a natural majorant of `A_*`), so `O(JK)`. -/
def deg (J A : Nat) : Nat → Nat | 0 => 0 | j+1 => deg J A j + 2^j*(J + A*2^(J-j))
theorem kernelDegree (J A n : Nat) (hn : n ≤ J+1) : deg J A n + J = J*2^n + n*(A*2^J) := by
  induction n with
  | zero => simp [deg]
  | succ n ih =>
    have h := ih (by omega)
    have e : 2^n*2^(J-n) = 2^J := by rw [← Nat.pow_add]; congr 1; omega
    have e2 : 2^n*(J + A*2^(J-n)) = J*2^n + A*2^J := by
      rw [Nat.mul_add, Nat.mul_left_comm, e, Nat.mul_comm (2^n) J]
    have e3 : J*(2^n*2) = J*2^n + J*2^n := by rw [← Nat.mul_assoc, Nat.mul_two]
    simp only [deg]
    rw [e2, Nat.pow_succ, Nat.succ_mul, e3]
    omega
#print axioms kernelDegree

section Field
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]
/-- INPUT line 276: beyond `1/K` the chosen factor pays `(B+K)θ`. Here `s = 2^j`, `sθ ≤ P = max(2,π)`. -/
theorem tailExponent (c A K B P θ s : R) (h : s*θ ≤ P) (hBK : 0 ≤ B+K)
    (hA : (B+K)*P ≤ c*A*K) : s*((B+K)*θ) ≤ c*A*K := by
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left h hBK
  grind
#print axioms tailExponent
end Field

/-! ### Joining steps -/
structure Grp (G : Type) where
  mul : G → G → G
  one : G
  inv : G → G
  assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  inv_mul : ∀ a, mul (inv a) a = one
  mul_inv : ∀ a, mul a (inv a) = one

/-- A constant vertex gauge `g` on a component fixes a revealed link `v` iff `g` commutes with `v`. -/
theorem constantGaugeIff {G : Type} (S : Grp G) (g v : G) :
    S.mul (S.mul g v) (S.inv g) = v ↔ S.mul g v = S.mul v g := by
  constructor
  · intro h
    have := congrArg (fun z => S.mul z g) h
    simpa [S.assoc, S.inv_mul, S.mul_one] using this
  · intro h; rw [h, S.assoc, S.mul_inv, S.mul_one]
#print axioms constantGaugeIff

/-- The covariantly constant gauge `g_x = v h v⁻¹`, `g_y = h` fixes the link `v = U_xy`, for every `h` and any group. -/
theorem covariantGaugeFixes {G : Type} (S : Grp G) (v h : G) :
    S.mul (S.mul (S.mul (S.mul v h) (S.inv v)) v) (S.inv h) = v := by
  simp only [S.assoc, S.inv_mul, S.mul_one]
  rw [S.mul_inv, S.mul_one]
#print axioms covariantGaugeFixes

/-- Tree component: its root gauge acts transitively on the joining link with history and mark fixed, so the
conditional reading is constant and the gain is zero. -/
theorem treeStepHasNoGain {G X : Type} (S : Grp G) (cond : G → X)
    (inv : ∀ g u, cond (S.mul g u) = cond u) (u v : G) : cond u = cond v := by
  have h := inv (S.mul v (S.inv u)) u
  rw [S.assoc, S.inv_mul, S.mul_one] at h
  exact h.symm
#print axioms treeStepHasNoGain

structure Quat where (r i j k : Int) deriving DecidableEq
namespace Quat
def mul (p q : Quat) : Quat :=
  ⟨p.r*q.r-p.i*q.i-p.j*q.j-p.k*q.k, p.r*q.i+p.i*q.r+p.j*q.k-p.k*q.j,
   p.r*q.j-p.i*q.k+p.j*q.r+p.k*q.i, p.r*q.k+p.i*q.j-p.j*q.i+p.k*q.r⟩
def conj (p : Quat) : Quat := ⟨p.r,-p.i,-p.j,-p.k⟩
def units : List Quat := [⟨1,0,0,0⟩,⟨-1,0,0,0⟩,⟨0,1,0,0⟩,⟨0,-1,0,0⟩,⟨0,0,1,0⟩,⟨0,0,-1,0⟩,⟨0,0,0,1⟩,⟨0,0,0,-1⟩]
/-- The gauge-invariant reading `Re(a U b U⁻¹)` of loops `a`, `b` on two components joined by `U`. -/
def joint (a b U : Quat) : Int := (mul (mul a U) (mul b (conj U))).r
end Quat
open Quat

/-- In SU(2) a constant vertex gauge does move revealed links. -/
theorem constantGaugeMovesLinks : ∃ g ∈ units, ∃ a ∈ units, mul (mul g a) (conj g) ≠ a := by decide +kernel
#print axioms constantGaugeMovesLinks
/-- With a loop on each component the reading is invariant under every vertex gauge (checked on the eight units)... -/
theorem jointGaugeInvariant : ∀ a ∈ units, ∀ b ∈ units, ∀ U ∈ units, ∀ g ∈ units,
    joint (mul (mul g a) (conj g)) b (mul g U) = joint a b U ∧
    joint a (mul (mul g b) (conj g)) (mul U (conj g)) = joint a b U := by decide +kernel
#print axioms jointGaugeInvariant
/-- ...but at one fixed history it depends on the joining link, so no gauge argument can remove this step. -/
theorem jointDependsOnLink : joint ⟨0,1,0,0⟩ ⟨0,1,0,0⟩ ⟨1,0,0,0⟩ = -1 ∧
    joint ⟨0,1,0,0⟩ ⟨0,1,0,0⟩ ⟨0,0,1,0⟩ = 1 := by decide +kernel
#print axioms jointDependsOnLink

/-! ### Bookkeeping, rule 13(c): "two rounds of a line without a proved lemma at a named coupling in the band" -/
def ordinaryEnded (rounds lemmasInBand : Nat) : Bool := decide (2 ≤ rounds) && lemmasInBand == 0
theorem mCount : ordinaryEnded 1 0 = false ∧ ordinaryEnded (1+1) 0 = true := by decide
#print axioms mCount
end Check2544

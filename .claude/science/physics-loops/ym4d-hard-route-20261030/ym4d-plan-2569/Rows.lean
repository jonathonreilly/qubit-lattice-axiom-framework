import Std

/- Coefficient identities in the band proof. Variables in polynomial
   certificates are integers. No claim that spectral quantities are
   integer valued. The geometric exponents are natural numbers. -/
namespace Rows

-- Rotation in (i,j) of the curl with indices (i,k) at a fixed center.
-- L is the derivative of the vector index and X the orbital derivative.
theorem curl_spin (L X : Int) : 1 * X - (1 * L + 0 * X) = X - L := by
  grind
#print axioms curl_spin

-- Unit-cell boost b^2 D = h. U = b D. Clear the factor b in h/b.
theorem boost_balance (b D h U : Int)
    (hb : b^2 * D = h) (hu : b * D = U) :
    h + b^2 * D = b * (2 * U) ∧ U^2 = h * D := by
  subst h
  subst U
  constructor <;> grind
#print axioms boost_balance

-- Two times the boosted longitudinal energy multiplied by b.
theorem boost_null (h k b : Int) :
    (b^2+1)*h - (b^2-1)*k = (h+k) + b^2*(h-k) := by
  grind
#print axioms boost_null

-- 2^(j+2) times the gap of successive band radii, with cleared unit.
theorem band_gap (q : Int) : 2 * (q + 1) - (2 * q + 1) = 1 := by
  omega
#print axioms band_gap

theorem radii (j : Nat) : 4^(j+1) = 2^j * 2^(j+2) := by
  rw [← Nat.pow_add, show (4 : Nat) = 2^2 from rfl, ← Nat.pow_mul]
  congr 1
  omega
#print axioms radii

theorem growth (j : Nat) : (4^(j+1))^5 = 4^5 * (4^5)^j := by
  rw [← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_add]
  congr 1
  omega
#print axioms growth

theorem tail (j : Nat) : ((4^5)^j)^2 = (2^j)^20 := by
  rw [show (4 : Nat) = 2^2 from rfl]
  repeat rw [← Nat.pow_mul]
  congr 1
  omega
#print axioms tail

-- Multiply the bound for x_{j+1} by B q, q = B^j, and clear q^2.
theorem renormalize (B q K x e : Int) :
    B*q*(K*q*(q^2*x^2+e^2)) =
    q^2*(K*B*((q*x)^2+e^2)) := by
  grind
#print axioms renormalize

-- Factorization of the exact slack in induction (16).
theorem invariant_slack (D M e z : Int) :
    M*e-D*(z^2+e^2) =
    e*(M-D*(M^2+1)*e) + D*(M*e-z)*(M*e+z) := by
  grind
#print axioms invariant_slack

theorem invariant_step (D M e z : Int)
    (hd : 0 ≤ D) (he : 0 ≤ e) (hz : 0 ≤ z) (hi : z ≤ M*e)
    (ht : D*(M^2+1)*e ≤ M) : D*(z^2+e^2) ≤ M*e := by
  have h1 : 0 ≤ e*(M-D*(M^2+1)*e) := Int.mul_nonneg he (by omega)
  have h2 : 0 ≤ D*(M*e-z)*(M*e+z) :=
    Int.mul_nonneg (Int.mul_nonneg hd (by omega)) (by omega)
  have hh := invariant_slack D M e z
  omega
#print axioms invariant_step

theorem root_count (n : Nat) : 2*(n+n) = 4*n := by
  omega
#print axioms root_count

theorem pair_scale : (2 : Nat)^10 = 2^5 * 2^5 := by decide +kernel
#print axioms pair_scale

end Rows

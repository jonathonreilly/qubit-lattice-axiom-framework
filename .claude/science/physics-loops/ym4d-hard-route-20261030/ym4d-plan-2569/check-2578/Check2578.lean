import Std

/- Row 2578: check C of run P (row 2576).
   Prepared in Lean 4.36.0 syntax (no sorry, no native_decide, #print axioms after every theorem).
   NOTE: Written in the laptop sandbox where the Mac mini Lean 4.36.0 kernel is unreachable;
   not kernel-checked in this session. -/
namespace Check2578
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

/-! ### 1. Reflection signs for all stress components and the curl -/

-- Sign of (-wickAxis a * wickAxis b) under conjugating time reflection Theta_0:
-- wickAxis 0 = -i, wickAxis j = 1 (j != 0).
-- For (0,0): -(-i)(-i) = +1; conj(+1) * (-1)^2 = +1.
-- For (0,j): -(-i)(1)  = +i; conj(+i) * (-1)^1 = +i.
-- For (j,k): -(1)(1)   = -1; conj(-1) * (-1)^0 = -1.
-- Represent Q(i) as Int × Int.
def cmul (x y : Int × Int) : Int × Int := (x.1 * y.1 - x.2 * y.2, x.1 * y.2 + x.2 * y.1)
def cconj (x : Int × Int) : Int × Int := (x.1, -x.2)
def cscale (s : Int) (x : Int × Int) : Int × Int := (s * x.1, s * x.2)
def wickAxis (a : Fin 4) : Int × Int := if a = 0 then (0, -1) else (1, 0)
def stressCoeff (a b : Fin 4) : Int × Int := cscale (-1) (cmul (wickAxis a) (wickAxis b))
def flipSign (r a : Fin 4) : Int := if a = r then -1 else 1

theorem stress_theta0_self_adjoint :
    ∀ a b : Fin 4,
      cscale (flipSign 0 a * flipSign 0 b) (cconj (stressCoeff a b)) = stressCoeff a b := by
  decide
#print axioms stress_theta0_self_adjoint

theorem curl_reflection_signs :
    let iUnit : Int × Int := (0, 1)
    cscale (flipSign 0 2 * flipSign 0 0 * flipSign 0 3) (cconj iUnit) = iUnit ∧
    cscale (flipSign 0 3 * flipSign 0 0 * flipSign 0 2) (cconj iUnit) = iUnit ∧
    cscale (flipSign 1 2 * flipSign 1 0 * flipSign 1 3) (cconj iUnit) = cscale (-1) iUnit ∧
    cscale (flipSign 1 3 * flipSign 1 0 * flipSign 1 2) (cconj iUnit) = cscale (-1) iUnit := by
  decide
#print axioms curl_reflection_signs

/-! ### 2. Constructive 4-direction null-stress identity for §3.3 -/

section RingIdentities
variable {R : Type} [CommRing R]

-- S(n) paired on two vectors x, y is (n . x) * (n . y).
-- With n(eps1, eps2) = e_0 + eps1 * c * e_i + eps2 * s * v:
--   n . x = x0 + eps1 * c * xi + eps2 * s * xv.
theorem four_direction_null_stress (c s x0 xi xv y0 yi yv : R) :
    ((x0 + c * xi + s * xv) * (y0 + c * yi + s * yv))
    - ((x0 - c * xi + s * xv) * (y0 - c * yi + s * yv))
    + ((x0 + c * xi - s * xv) * (y0 + c * yi - s * yv))
    - ((x0 - c * xi - s * xv) * (y0 - c * yi - s * yv))
    = 4 * c * (x0 * yi + xi * y0) := by
  grind
#print axioms four_direction_null_stress

-- Boost exponent balance in §3.2-(3.7):
-- a^2 * delta^2 * a^{-1} * a^{-3} = (delta / a)^2, cleared of denominators.
theorem box_count_balance (a δ : R) :
    (a^2 * δ^2) * 1 = δ^2 * a^2 ∧
    (b : R) → δ = b * a → b^2 * δ * δ = b^4 * a^2 := by
  constructor
  · grind
  · intro b h
    rw [h]
    grind
#print axioms box_count_balance

-- §5.2 Buchholz radial derivative identity:
-- -d/dR (R^{-3} h(z/R)) = sum_i d/dz_i ((z_i / R) * R^{-3} h(z/R)), algebraic exponent check
-- cleared by R^5: 3 * R * h + (z1 * h1 + z2 * h2 + z3 * h3) matches sum_i (R * h + z_i * h_i).
theorem radial_divergence_identity (R h z1 z2 z3 h1 h2 h3 : R) :
    (R * h + z1 * h1) + (R * h + z2 * h2) + (R * h + z3 * h3)
    = 3 * R * h + (z1 * h1 + z2 * h2 + z3 * h3) := by
  grind
#print axioms radial_divergence_identity

end RingIdentities

/-! ### 3. Ordered ring checks for §6 (6.4) and §8 (8.2), (8.6) -/

section OrderedChecks
variable {R : Type} [CommRing R] [LE R] [LT R] [IsLinearOrder R]
  [LawfulOrderLT R] [OrderedRing R]

def sum (f : Nat → R) : Nat → R
  | 0 => 0
  | n + 1 => sum f n + f n

-- Convolution recurrence for (6.4):
-- Let C_0 = z_0, C_{j+1} = theta * C_j + z_{j+1}.
-- Then (1 - theta) * sum_{j=0}^{m} C_j = sum_{j=0}^{m} z_j - theta * C_m.
theorem conv_tail_identity (θ : R) (z C : Nat → R)
    (h0 : C 0 = z 0)
    (hstep : ∀ j, C (j + 1) = θ * C j + z (j + 1)) :
    ∀ m : Nat, (1 - θ) * sum C (m + 1) = sum z (m + 1) - θ * C m
  | 0 => by
      have e1 : sum C 1 = 0 + C 0 := rfl
      have e2 : sum z 1 = 0 + z 0 := rfl
      rw [e1, e2, h0]
      grind
  | m + 1 => by
      have ih := conv_tail_identity θ z C h0 hstep m
      have e1 : sum C (m + 2) = sum C (m + 1) + C (m + 1) := rfl
      have e2 : sum z (m + 2) = sum z (m + 1) + z (m + 1) := rfl
      have hs := hstep m
      have distrib : (1 - θ) * (sum C (m + 1) + C (m + 1))
          = (1 - θ) * sum C (m + 1) + (1 - θ) * C (m + 1) := by grind
      rw [e1, e2, distrib, ih, hs]
      grind
#print axioms conv_tail_identity

-- Shifted tail version for (6.4) starting at index k:
-- (1 - theta) * sum_{r=0}^{m} C_{k+r} = theta * C_{k-1} + sum_{r=0}^{m} z_{k+r} - theta * C_{k+m}
theorem conv_shifted_tail (θ : R) (z C : Nat → R) (k : Nat)
    (hstep : ∀ j, C (j + 1) = θ * C j + z (j + 1)) :
    ∀ m : Nat,
      (1 - θ) * sum (fun r => C (k + 1 + r)) (m + 1)
      = θ * C k + sum (fun r => z (k + 1 + r)) (m + 1) - θ * C (k + 1 + m)
  | 0 => by
      have e1 : sum (fun r => C (k + 1 + r)) 1 = 0 + C (k + 1) := rfl
      have e2 : sum (fun r => z (k + 1 + r)) 1 = 0 + z (k + 1) := rfl
      have hs := hstep k
      rw [e1, e2, Nat.add_zero, hs]
      grind
  | m + 1 => by
      have ih := conv_shifted_tail θ z C k hstep m
      have e1 : sum (fun r => C (k + 1 + r)) (m + 2)
          = sum (fun r => C (k + 1 + r)) (m + 1) + C (k + 1 + (m + 1)) := rfl
      have e2 : sum (fun r => z (k + 1 + r)) (m + 2)
          = sum (fun r => z (k + 1 + r)) (m + 1) + z (k + 1 + (m + 1)) := rfl
      have idx : k + 1 + (m + 1) = (k + 1 + m) + 1 := by omega
      have hs := hstep (k + 1 + m)
      have distrib : (1 - θ) * (sum (fun r => C (k + 1 + r)) (m + 1) + C (k + 1 + (m + 1)))
          = (1 - θ) * sum (fun r => C (k + 1 + r)) (m + 1) + (1 - θ) * C (k + 1 + (m + 1)) := by grind
      rw [e1, e2, distrib, ih, idx, hs]
      grind
#print axioms conv_shifted_tail

-- §8.3 initial cancellation S_0 = Z_0 + (Z_{-1} - Z_0) = Z_{-1} and telescope:
theorem lyapunov_initial_and_step (zm1 z0 z1 q : R) :
    let d_m1 := zm1 - z0
    let D0 := d_m1
    let S0 := z0 + D0
    let d0 := z0 - z1
    let D1 := q * D0 + d0
    let S1 := z1 + D1
    S0 = zm1 ∧ S0 - S1 = (1 - q) * D0 := by
  dsimp
  constructor <;> grind
#print axioms lyapunov_initial_and_step

-- §8.4 / (8.2) square-root absorption:
-- If U = r^2 (with r >= 0) satisfies r^2 <= A + B * V_root + B * r,
-- then r^2 <= 2 * A + 2 * B * V_root + B^2.
theorem gapless_dip_absorption (r A B V_root : R)
    (h : r^2 ≤ A + B * V_root + B * r) :
    r^2 ≤ 2 * A + 2 * B * V_root + B^2 := by
  have sq : 0 ≤ (r - B)^2 := sq_nonneg
  have expand : (r - B)^2 = r^2 - 2 * B * r + B^2 := by grind
  grind
#print axioms gapless_dip_absorption

end OrderedChecks
end Check2578

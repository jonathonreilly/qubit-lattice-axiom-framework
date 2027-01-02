/-
Repair 2522 (T line of plan 2514). Exact finite arithmetic used in repair.md.
Lean 4.36.0 core only, no imports. No placeholder proof and no native evaluation.
Each theorem is followed by its axiom report.

Conventions. Fractions are compared after clearing denominators, so every
statement is an equality or inequality of integers. The comments give the
formula of repair.md that the line supports. All integrals, limits and signs
are written proofs outside Lean.
-/
namespace Repair2522

/-- |x|^2 for an integer vector in four dimensions. -/
def sq (a b c d : Int) : Int := a * a + b * b + c * c + d * d

/-- |x|^6 times the Hessian of 1/|x|^2: entry (i,j) is -2 delta_ij |x|^2 + 8 x_i x_j. -/
def hess (s i j del : Int) : Int := (-2) * del * s + 8 * i * j

/-- |x|^12 times the trace of the squared Hessian of 1/|x|^2. -/
def trHessSq (a b c d : Int) : Int :=
  let s := sq a b c d
  hess s a a 1 * hess s a a 1 + hess s b b 1 * hess s b b 1
    + hess s c c 1 * hess s c c 1 + hess s d d 1 * hess s d d 1
    + 2 * (hess s a b 0 * hess s a b 0 + hess s a c 0 * hess s a c 0
      + hess s a d 0 * hess s a d 0 + hess s b c 0 * hess s b c 0
      + hess s b d 0 * hess s b d 0 + hess s c d 0 * hess s c d 0)

/-- tr(H^2) |x|^12 = 48 |x|^4 on the grid {0,..,4}^4. Both sides are polynomials of
degree at most 4 in each variable, so the grid determines the identity. -/
theorem hessianTraceGrid :
    ∀ a b c d : Fin 5,
      trHessSq a.val b.val c.val d.val
        = 48 * (sq a.val b.val c.val d.val * sq a.val b.val c.val d.val) := by
  decide
#print axioms hessianTraceGrid

/-- The same trace from its three coefficients: 4*(-2)^2 + 2*(-2)*8 + 8^2 = 48. -/
theorem hessianTraceCoefficients : (4 : Int) * ((-2) * (-2)) + 2 * ((-2) * 8) + 8 * 8 = 48 := by
  decide
#print axioms hessianTraceCoefficients

/-- Wick normalisation: 2 * 48 / (4 pi^2)^2 = 6 / pi^4, so C_D = 6 (1-6 xi)^2 / (pi^4 r^8). -/
theorem wickTrace : 2 * 48 = 6 * 16 := by decide
#print axioms wickTrace

/-- Rational parts of 2 Gamma(p) Gamma(q) / (pi Gamma(p+q)) for the five radial integrals.
Gamma(3/2), Gamma(5/2), Gamma(7/2), Gamma(9/2) = (1/2, 3/4, 15/8, 105/16) sqrt(pi);
Gamma(4), Gamma(5), Gamma(6) = 6, 24, 120.
Values: 1/8, 3/64, 3/128, 5/64, 7/128. -/
theorem radialIntegrals :
    2 * 1 * 3 * 8 = 1 * (2 * 4 * 6)
    ∧ 2 * 3 * 3 * 64 = 3 * (4 * 4 * 24)
    ∧ 2 * 15 * 3 * 128 = 3 * (8 * 4 * 120)
    ∧ 2 * 1 * 15 * 64 = 5 * (2 * 8 * 24)
    ∧ 2 * 1 * 105 * 128 = 7 * (2 * 16 * 120) := by decide
#print axioms radialIntegrals

/-- Means over the unit 2-sphere: n1^2 -> 1/3, n1^4 -> 3/15, n1^2 n2^2 -> 1/15,
so n1^2 + n2^2 -> 2/3 and (n1^2 - n2^2)^2 -> 4/15. -/
theorem sphereMoments :
    1 * 3 + 1 * 3 = 2 * 3 ∧ 3 + 3 - 2 * 1 = 4 ∧ 3 * 5 = 15 := by decide
#print axioms sphereMoments

/-- Trace channel: 48 * (1/8) = 6; 2 * 6 / 16 = 3/4; (3/4) / 8 = 3/32.
So t^5 Z_D = 3 (1-6 xi)^2 / (32 pi^5). -/
theorem restTrace : 48 * 1 = 6 * 8 ∧ 2 * 6 * 4 = 3 * 16 ∧ 3 * 32 = 3 * (4 * 8) := by decide
#print axioms restTrace

/-- Spin-two channel: 8*(1/8) - (64/3)*(3/64) + (256/15)*(3/128) = 2/5;
(2/16)*(2/5) = 1/20; (1/20)/8 = 1/160. So t^5 Z_X = 1/(160 pi^5). -/
theorem restSpinTwo :
    8 * 1 = 1 * 8 ∧ 64 * 3 = 1 * (3 * 64) ∧ 256 * 3 * 5 = 2 * (15 * 128)
    ∧ (5 : Int) - 5 + 2 = 2
    ∧ 2 * 2 * 20 = 1 * (16 * 5) ∧ 20 * 8 = 160 := by decide
#print axioms restSpinTwo

/-- Mixed channel at xi = 0: (64/15)*(3/128) = 1/10; 2*(64/3)*(3/128) = 1;
4*(1/8) - 32*(5/64) + 64*(7/128) = 3/2; 1/10 - 1 + 3/2 = 3/5;
(2/16)*(3/5) = 3/40; (3/40)/8 = 3/320. So t^5 K = 3/(320 pi^5). -/
theorem restMixed :
    64 * 3 * 10 = 1 * (15 * 128) ∧ 2 * 64 * 3 = 1 * (3 * 128)
    ∧ (4 : Int) * 16 - 32 * 10 + 64 * 7 = 3 * 64
    ∧ (1 : Int) - 10 + 15 = 6 ∧ 6 * 5 = 3 * 10
    ∧ 2 * 3 * 40 = 3 * (16 * 5) ∧ 40 * 8 = 320 := by decide
#print axioms restMixed

/-- K = Z_D/9 - Z_X/6 at xi = 0: 3/(32*9) - 1/(160*6) = 3/320. -/
theorem restRelation : (3 : Int) * 10 - 1 * 3 = 27 ∧ 32 * 9 * 10 = 2880 ∧ 160 * 6 * 3 = 2880
    ∧ 27 * 320 = 3 * 2880 := by decide
#print axioms restRelation

/-- The family in xi = p/q. q^2 times the three numerators:
trace 3 (q-6p)^2 over 32, mixed (120 p^2 - 40 p q + 3 q^2) over 320, and
10 (q-6p)^2 - q^2 = 3 (120 p^2 - 40 p q + 3 q^2), which is K = Z_D/9 - Z_X/6 for all xi.
Degree two in each variable; the grid {-3,..,3}^2 determines the identity. -/
theorem familyPolynomial :
    ∀ p q : Fin 7,
      let P : Int := (p.val : Int) - 3
      let Q : Int := (q.val : Int) - 3
      10 * ((Q - 6 * P) * (Q - 6 * P)) - Q * Q = 3 * (120 * (P * P) - 40 * (P * Q) + 3 * (Q * Q)) := by
  decide
#print axioms familyPolynomial

/-- Values of 120 xi^2 - 40 xi + 3: at xi = 0 it is 3; at xi = 1/6 it is -1/3;
at xi = 1/12 it is 1/2. And 960 * (3/32) = 90, so
960 pi^5 (K + c Z_D) t^5 = (10 + 90 c)(1-6 xi)^2 - 1. -/
theorem familyValues :
    (120 : Int) * 0 - 40 * 0 + 3 = 3
    ∧ ((120 : Int) * 1 - 40 * 6 + 3 * 36) * 3 = (-1) * 36
    ∧ ((120 : Int) * 1 - 40 * 12 + 3 * 144) * 2 = 1 * 144
    ∧ 960 * 3 = 90 * 32 := by decide
#print axioms familyValues

/-- Goldstone values 3 N / 32 for N = 3, 8, 5, 2: 9/32, 3/4, 15/32, 3/16.
Coset dimensions: 2^2-1 = 3, 3^2-1 = 8, dim SU(4) - dim Sp(4) = 15 - 10 = 5, dim SU(2) - dim SO(2) = 2. -/
theorem goldstoneValues :
    3 * 3 = 9 ∧ 3 * 8 * 4 = 3 * 32 ∧ 3 * 5 = 15 ∧ 3 * 2 * 16 = 3 * 32
    ∧ 2 * 2 - 1 = 3 ∧ 3 * 3 - 1 = 8 ∧ 15 - 10 = 5 ∧ 3 - 1 = 2 := by decide
#print axioms goldstoneValues

/-- Measure normalisation. Gamma(5) = 24; c = (3/32)/24 = 1/256; (1/(32 pi^2))/(8 pi^3) = 1/(256 pi^5);
Bessel moment 2^5 Gamma(3) Gamma(4) = 384; 2 * 384 / (4 * 32) = 6. -/
theorem measureNormalisation :
    1 * 2 * 3 * 4 = 24 ∧ 3 * 256 = 32 * 24 ∧ 32 * 8 = 256
    ∧ 2 ^ 5 * 2 * 6 = 384 ∧ 2 * 384 = 6 * (4 * 32) := by decide
#print axioms measureNormalisation

/-- Fourth moment. Mean of n_4^4 over the unit 3-sphere is 3/(4*6) = 1/8;
integral_0^oo t^4 Z dt = (2 pi)^-3 (1/2)(1/8) integral |x|^4 C_D d^4x, and 8*2*8 = 128;
free scalar: (6/pi^4)(2 pi^2) = 12/pi^2 per unit of log r, and 12/128 = 3/32;
the cited normalisation 1/(2^9 * 3) = 1/1536, and 1536/128 = 12. -/
theorem fourthMoment :
    3 * 8 = 1 * (4 * 6) ∧ 8 * 2 * 8 = 128 ∧ 6 * 2 = 12 ∧ 12 * 32 = 3 * 128
    ∧ 2 ^ 9 * 3 = 1536 ∧ 1536 = 12 * 128 := by decide
#print axioms fourthMoment

/-- Form factor. With D = -1 + 4 xi and xi = p/q: q (1 + 3 D) = -2 (q - 6 p).
Linear in each variable; the grid {-3,..,3}^2 determines the identity.
At xi = 0: (1 + 3 D)^2 = 4. At xi = 1/6: 1 + 3 D = 0. -/
theorem dTerm :
    (∀ p q : Fin 7,
      let P : Int := (p.val : Int) - 3
      let Q : Int := (q.val : Int) - 3
      Q + 3 * (-Q + 4 * P) = (-2) * (Q - 6 * P))
    ∧ ((1 : Int) + 3 * (-1)) * (1 + 3 * (-1)) = 4
    ∧ (3 : Int) + 3 * (-1) = 0 := by
  decide
#print axioms dTerm

/-- Trace of the improvement term: delta_mu_nu (d_mu d_nu - delta_mu_nu box) = (1 - 4) box. -/
theorem improvementTrace : (1 : Int) - 4 = -3 := by decide
#print axioms improvementTrace

/-- Counting with the Euler coefficient in units where a real scalar counts 1:
a vector counts 62, so SU(2) gives 62 * 3 = 186; a Goldstone tail then has at most 186 scalars,
and 3 * 186 / 32 = 279/16. -/
theorem anomalyCount : 62 * 3 = 186 ∧ 3 * 186 * 16 = 279 * 32 := by decide
#print axioms anomalyCount

/-- One-loop exponent for a single self-coupled scalar: (N+2)/(N+8) at N = 1 is 1/3;
the tail f ~ u^(-2/3) has exponent 2/3 < 1 (mean tends to zero, integral diverges). -/
theorem rgExponent : (1 + 2) * 3 = (1 + 8) * 1 ∧ 2 * 1 < 1 * 3 := by decide
#print axioms rgExponent

/-- Ultraviolet completion of the control: A = 9/pi^4 for SU(2), I = 1/(64 pi),
A I / 24 = 9/(1536 pi^5) = 3/(512 pi^5). -/
theorem uvCompletion : 64 * 24 = 1536 ∧ 9 * 512 = 3 * 1536 := by decide
#print axioms uvCompletion

/-- Free Maxwell cross-check: 12 * (1/160) = 3/40 and (4/64)*(6/5) = 3/40. -/
theorem maxwellRatio : 12 * 40 = 3 * 160 ∧ 4 * 6 * 40 = 3 * (64 * 5) := by decide
#print axioms maxwellRatio

/-- Ultraviolet value of the spin-two rest weight for SU(2), from the cited ratio -4/15:
-6 * (-4/15) * (9/64) = 9/40; three vectors count 12 * 3 = 36 and 36/160 = 9/40. -/
theorem uvSpinTwo : 6 * 4 * 9 * 40 = 9 * (15 * 64) ∧ 12 * 3 = 36 ∧ 36 * 40 = 9 * 160 := by decide
#print axioms uvSpinTwo

/-- Conformal two-point form: 3 C_T / (160 pi) at C_T = 1/(3 pi^4) is 1/(160 pi^5),
and the mixed weight is -1/6 of the spin-two weight: 6 * 160 = 3 * 320. -/
theorem conformalDictionary : 3 * 1 * 160 = 1 * (160 * 3) ∧ 6 * 160 = 3 * 320 := by decide
#print axioms conformalDictionary

end Repair2522

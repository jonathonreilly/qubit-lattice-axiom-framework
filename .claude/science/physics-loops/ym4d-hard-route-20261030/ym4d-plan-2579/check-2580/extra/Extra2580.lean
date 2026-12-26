import Std
/- Algebra behind the checker's NEW argument C-1 (free massless scalar with the canonical
   stress). Not part of the verdict on PLAN. No integral, state or limit is formalized. -/
namespace Extra2580
open Std Lean.Grind
variable {R : Type} [CommRing R]

/-- Sum of the two time orders of one exchange, denominators 2 l (l-e) and 2 l (l+e)
cleared. l = |l|, e = k0 - E2, b1 = l.p1, b2 = l.p2. The covariant exchange plus a term
E1 E2 that does not depend on the direction n. -/
theorem two_orders (l e E1 E2 b1 b2 : R) :
    (l*E1-b1)*(l*E2-b2)*(l+e) + (l*E1+b1)*(l*E2+b2)*(l-e)
      = 2*l*((e*E1-b1)*(e*E2-b2) + (l*l-e*e)*(E1*E2)) := by grind
#print axioms two_orders

/-- 2 l.p2 = K - L and 2 l.p1 = L - K' with K = k^2, K' = (p-k)^2, L = l^2. -/
theorem exchange (K K' L : R) :
    (K-L)*(L-K') = L*(K+K'-L) - K*K' := by grind
#print axioms exchange

/-- t and u channel together at K = K' = kap: L_t + L_u = 2 kap - s, so the part without
a pole is 2 kap + s, a constant. a = k.p1, b = k.p2, massless p1 and p2, a + b = k.p = s/2. -/
theorem channel_sum (kap s a b : R) (h : 2*(a+b) = s) :
    (kap - 2*a) + (kap - 2*b) = 2*kap - s ∧
    (2*kap - (kap-2*a)) + (2*kap - (kap-2*b)) = 2*kap + s := by grind
#print axioms channel_sum

/-- The pole variable. l^2 = kap - 2 k.p2 with 4 kap = (1-lam^2) s, 2 k.p2 = s/2 + 2 lam v.p2
and 4 v.p2 = -s c. Then 4 l^2 = -s (1 + lam^2 - 2 lam c), which is negative for lam > 1. -/
theorem pole_variable (s lam c kap kp vp L : R) (h1 : 4*kap = (1-lam*lam)*s)
    (h2 : 4*kp = s + 4*lam*vp) (h3 : 4*vp = -(s*c)) (h4 : L = kap - 2*kp) :
    4*L = -(s*(1+lam*lam-2*lam*c)) := by grind
#print axioms pole_variable
end Extra2580

import Std
/-!
Check 2542 (checker's own encoding). Finite algebra and ordered-field inequalities used by the
re-derivations in check.md. Generic over any ordered field R in the sense of Lean core `grind`
(so the statements apply verbatim to the real numbers), or over Nat where stated.
No statement here is about a field theory: each is a finite step of a written proof.
-/
open Lean.Grind Std

namespace Check2542

section Identities
variable {R : Type} [Field R]

/-- F-law moments: from b F = t² C, t C' = −g C, F' = −t C, F'' = −C − t C', one gets
t² F'' F − (t F')² = b (g − 1 − b) F², and t F' = −b F (in the cleared form). -/
theorem fLawVariance (t b g C C' F F' F'' : R)
    (hC : b * F = t^2 * C) (hC' : t * C' = -(g * C)) (hF' : F' = -(t * C))
    (hF'' : F'' = -C - t * C') :
    t^2 * F'' * F - (t * F')^2 = b * (g - 1 - b) * F^2 ∧ t * F' = -(b * F) := by
  constructor <;> grind

/-- Log-derivative of b = t² C / F (cleared): t b' F = b (2 − g + b) F, and 2 − g + b = 1 − (g − 1 − b). -/
theorem bEvolution (t b b1 g C C' F F' : R)
    (hb : b * F = t^2 * C) (hdb : b1 * F + b * F' = 2 * t * C + t^2 * C')
    (hC' : t * C' = -(g * C)) (hF' : F' = -(t * C)) :
    t * b1 * F = b * (2 - g + b) * F ∧ b * (2 - g + b) = b - b * (g - 1 - b) := by
  constructor <;> grind

/-- Spatial moments in the F law: E Z = 5b, E Z² = 35 b g give Var Z = 35U + 35b + 10b². -/
theorem spatialVariance (b g : R) :
    35 * b * g - (5 * b)^2 = 35 * (b * (g - 1 - b)) + 35 * b + 10 * b^2 := by grind

/-- Checker's own score route in z = tE (density (z²−x²)^α e^{−z}, w = x²/(z²−x²)):
E z = 1 + 2α + 2α E w and E z² = (2+2α) E z + 2α E[zw] give Var z = E z + 2α Cov(z,w). -/
theorem scoreVariance (α Ez Ez2 Ew Ezw : R)
    (h1 : Ez = 1 + 2*α + 2*α*Ew) (h2 : Ez2 = (2 + 2*α) * Ez + 2*α*Ezw) :
    Ez2 - Ez^2 = Ez + 2*α*(Ezw - Ez*Ew) := by grind

/-- Tent constant of (6): the second difference of −log u at t, 2t, 3t is log of (2t)²/(t·3t) = 4/3. -/
theorem tentRatio (t : R) (ht : t ≠ 0) : (2*t)^2 / (t * (3*t)) = 4/3 := by
  have : t * t ≠ 0 := by grind
  grind
end Identities

section Order
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- Strict mean bound by the checker's score route: E[tE|m] = 1 + 2α K with K > 1, α > 0. -/
theorem meanAbove (α K mean : R) (hα : 0 < α) (hK : 1 < K) (h : mean = 1 + 2*α*K) :
    1 + 2*α < mean := by
  have : 2*α*1 < 2*α*K := OrderedRing.mul_lt_mul_of_pos_left hK (by grind)
  grind

/-- INPUT's within-orbit chain (my encoding): the Stein identities, the two Chebyshev inequalities
and x, α, q ≥ 0 give 1 + α ≤ Var y ≤ 1 + 2α. -/
theorem orbitVarianceBounds (α x q n Ey Ery Cv V : R)
    (hα : 0 ≤ α) (hx : 0 ≤ x) (hq : 0 ≤ q)
    (hscore : 1 = α*Ey + α*Ery) (hn : n = 1 + α + α*q) (hV : V = n + α*Cv)
    (hcov : Cv = n*(1-q) - 2*x*q) (h1q : 1 - q = 2*x*Ery)
    (hcheb : Ery ≤ q*Ey) (hcov0 : 0 ≤ Cv) :
    1 + α ≤ V ∧ V ≤ 1 + 2*α := by
  have p1 : 0 ≤ α*Cv := OrderedRing.mul_nonneg hα hcov0
  have p2 : 0 ≤ α*q := OrderedRing.mul_nonneg hα hq
  have p3 : α*Ery ≤ α*(q*Ey) := OrderedRing.mul_le_mul_of_nonneg_left hcheb hα
  have e1 : q*(α*Ey) + q*(α*Ery) = q := by
    have : q*(α*Ey + α*Ery) = q*1 := by rw [← hscore]
    grind
  have e0 : (n - 1)*Ery = α*Ery + q*(α*Ery) := by rw [hn]; grind
  -- (n-1) Ery ≤ q
  have k1 : (n - 1)*Ery ≤ q := by grind
  have p4 : x*((n-1)*Ery - q) ≤ 0 :=
    OrderedRing.mul_nonpos_of_nonneg_of_nonpos hx (by grind)
  have e2 : (n-1)*(1-q) = (n-1)*(2*x*Ery) := by rw [h1q]
  have k2 : Cv ≤ 1 - q := by grind
  have p5 : α*Cv ≤ α*(1-q) := OrderedRing.mul_le_mul_of_nonneg_left k2 hα
  constructor <;> grind

/-- (4): U = W + V with 5/2 ≤ W ≤ 4, V ≥ 0, and bR the positive part of U − 4 give 0 ≤ V − bR ≤ 3/2. -/
theorem fourBounds (U W V Rb : R) (hU : U = W + V) (hW1 : 5/2 ≤ W) (hW2 : W ≤ 4) (hV : 0 ≤ V)
    (hR1 : U - 4 ≤ Rb) (hR2 : 0 ≤ Rb) (hR3 : Rb = 0 ∨ Rb = U - 4) :
    0 ≤ V - Rb ∧ V - Rb ≤ 3/2 := by
  constructor <;> grind

/-- (11): b(2t) > 4 gives 4 b(t) < b(t) b(2t), i.e. 2 log 2 + log(b(t)/b(2t)) < log b(t). -/
theorem elevenStep (b1 b2 : R) (h1 : 0 < b1) (h2 : 4 < b2) : 4*b1 < b1*b2 := by
  have := OrderedRing.mul_lt_mul_of_pos_left h2 h1
  grind

/-- (10): b(w) t0 ≥ w (b0 E − 4) + 4 t0 with w ≥ t0 > 0 and b0 E > B ≥ 8 force b(w) > B. -/
theorem tenStep (t0 w b0 E B bw : R) (ht0 : 0 < t0) (hw : t0 ≤ w) (hB : 8 ≤ B) (hbE : B < b0*E)
    (hbw : bw * t0 ≥ w * (b0*E - 4) + 4*t0) : B < bw := by
  have q1 : t0*(b0*E - 4) ≤ w*(b0*E - 4) :=
    OrderedRing.mul_le_mul_of_nonneg_right hw (by grind)
  have q2 : t0*B < t0*(b0*E) := OrderedRing.mul_lt_mul_of_pos_left hbE ht0
  -- bw*t0 > B*t0, hence bw > B
  apply Classical.byContradiction
  intro hn
  have q3 : bw*t0 ≤ B*t0 := OrderedRing.mul_le_mul_of_nonneg_right (by grind) (by grind)
  grind

/-- The identity behind (10): w (h0 E − 4/t0 + 4/w) = (w/t0)(b0 E − 4) + 4 with b0 = t0 h0. -/
theorem tenIdentity (t0 w h0 E : R) (ht0 : t0 ≠ 0) (hw : w ≠ 0) :
    w * (h0*E - 4/t0 + 4/w) = (w/t0) * ((t0*h0)*E - 4) + 4 := by
  grind

/-- (12): b e^{−P} ≥ 8 gives b e^{−P} − 4 ≥ b e^{−P}/2; and d < 2b gives d E/4 < b E/2 for E > 0. -/
theorem twelveChain (b d E : R) (hE : 0 < E) (hbE : 8 ≤ b*E) (hd : d < 2*b) :
    b*E/2 ≤ b*E - 4 ∧ d*E/4 < b*E/2 := by
  have := OrderedRing.mul_lt_mul_of_pos_right hd hE
  constructor <;> grind

/-- (12): the two interval ends have ratio 24 e^P (as 24 Q with Q = e^P). -/
theorem twelveRatio (X Q : R) (hX : X ≠ 0) (hQ : Q ≠ 0) : (6*X) / (X/(4*Q)) = 24*Q := by
  grind

/-- (13): U/b ≤ 4/b + R, 4/b ≤ 4/B, R ≤ K B^{−δ}, 4/B + K B^{−δ} ≤ 1/2 give (log b)˙ = 1 − U/b ≥ 1/2. -/
theorem thirteenStep (Ub fb fB Rr KB : R) (h1 : Ub ≤ fb + Rr) (h2 : fb ≤ fB) (h3 : Rr ≤ KB)
    (h4 : fB + KB ≤ 1/2) : 1/2 ≤ 1 - Ub := by grind

/-- (W1), numeric core: for b ≥ 8 and λ ≤ b, (1 + 2λ) b ≤ 3 (b² − 1); with ε = b^{−2} this is
ε (1+2λ)/(1−ε) ≤ 3/b. -/
theorem w1Numeric (b lam : R) (hb : 8 ≤ b) (hl : lam ≤ b) : (1 + 2*lam)*b ≤ 3*(b*b - 1) := by
  have s : 0 ≤ (b-8)*(b-8) := OrderedRing.mul_nonneg (by grind) (by grind)
  have p : 2*lam*b ≤ 2*b*b := by
    have := OrderedRing.mul_le_mul_of_nonneg_right hl (show (0:R) ≤ b by grind)
    grind
  grind

/-- (W1), rearrangement: (1−ε) Rr ≤ Ro + ε K1, ε K1 ≤ (1−ε) T, 0 ≤ ε ≤ 1/2, Ro ≥ 0 give Rr ≤ 2 Ro + T. -/
theorem w1Rearrange (ε Rr Ro K1 T : R) (he0 : 0 ≤ ε) (he1 : ε ≤ 1/2) (hRo : 0 ≤ Ro)
    (h1 : (1 - ε)*Rr ≤ Ro + ε*K1) (h2 : ε*K1 ≤ (1 - ε)*T) : Rr ≤ 2*Ro + T := by
  have q1 : 0 ≤ (1 - 2*ε)*Ro := OrderedRing.mul_nonneg (by grind) hRo
  apply Classical.byContradiction
  intro hn
  have q2 : 0 < (1 - ε)*(Rr - 2*Ro - T) := OrderedRing.mul_pos (by grind) (by grind)
  grind

/-- (W1), upper comparison: positive parts with Qo ≤ Q and 0 ≤ δ2 < ib give Ro ≤ R + ib, where
R is the positive part of Rraw = Q − (1+2λ) − δ2 and Ro that of Qo − (1+2λ). -/
theorem w1Upper (Q Qo K δ2 ib Rr Rp Ro : R) (hQ : Qo ≤ Q) (hd0 : 0 ≤ δ2) (hd1 : δ2 < ib)
    (hRr : Rr = Q - K - δ2) (hR1 : Rr ≤ Rp) (hR2 : 0 ≤ Rp)
    (hRo : Ro = 0 ∨ Ro = Qo - K) : Ro ≤ Rp + ib := by grind

/-- (W1), last inequality: U = b Rraw + 4 and Rraw ≤ 2 Ro + 3 ib with ib b = 1, b > 0 give U ≤ 2 b Ro + 7. -/
theorem w1U (b ib U Rraw Ro : R) (hb : 0 < b) (hib : ib*b = 1) (hU : U = b*Rraw + 4)
    (h : Rraw ≤ 2*Ro + 3*ib) : U ≤ 2*b*Ro + 7 := by
  have := OrderedRing.mul_le_mul_of_nonneg_left h (show (0:R) ≤ b by grind)
  grind

/-- (W2) constants: low end 2c < b² for c = e^{−2} < 1 < b; high end of t²S₁: 4 < 7g for g > 6;
high end of S_{−1}: 20 < 4096 b for b ≥ 8. -/
theorem w2Constants (b c g : R) (hb : 8 ≤ b) (hc : c < 1) (hg : 6 < g) :
    2*c < b*b ∧ 4 < 7*g ∧ 20 < 4096*b := by
  have : 64 ≤ b*b := by
    have := OrderedRing.mul_le_mul_of_nonneg_left hb (show (0:R) ≤ b by grind)
    have := OrderedRing.mul_le_mul_of_nonneg_right hb (show (0:R) ≤ 8 by grind)
    grind
  refine ⟨by grind, by grind, by grind⟩

/-- §4.6 sign calculation: at z = 7λ the signed integrand times 7λ equals −2λ² − 7λ − 20 < 0. -/
theorem signedAt7l (lam : R) (hl : 0 < lam) :
    (7*lam)*lam + (5*lam^2 - 20) - (7*lam)*(1 + 2*lam) = -(2*lam^2 + 7*lam + 20) ∧
    -(2*lam^2 + 7*lam + 20) < 0 := by
  have : 0 ≤ lam^2 := OrderedRing.sq_nonneg
  constructor <;> grind

/-- (21)-(22): η = 1/4 and π ≤ 1/256 give (1/4 + 1/4)² = 1/4; J_keep ≥ (S − C2) − S/4 gives
C2 + J_keep ≥ 3S/4. -/
theorem rareKeep (S C2 Jk : R) (h : Jk ≥ (S - C2) - S/4) :
    ((1:R)/4 + 1/4)^2 = 1/4 ∧ ((1:R)/4)^4 = 1/256 ∧ C2 + Jk ≥ 3*S/4 := by
  refine ⟨by grind, by grind, by grind⟩

/-! ### (23): geometry of the double-cone step, for all parameter values -/

/-- Every point of the joining segment lies in the zero-jet region a − |k−c| < ω < M
(n is the unit vector along k − c, so |k + (1−θ)L n − c| = K + (1−θ)L exactly). -/
theorem segmentInZero (a l M Mp L K θ : R) (hal : a < l) (hlM : l < Mp) (hMp : Mp < M)
    (hL : 0 < L) (hK : 0 ≤ K) (h0 : 0 ≤ θ) (h1 : θ ≤ 1) :
    a - (K + (1-θ)*L) < (l - L) + θ*(Mp - l + L) ∧ (l - L) + θ*(Mp - l + L) < M := by
  have q1 : θ*(Mp - l + L) ≤ 1*(Mp - l + L) :=
    OrderedRing.mul_le_mul_of_nonneg_right h1 (by grind)
  have q2 : 0 ≤ θ*(Mp - l) := OrderedRing.mul_nonneg h0 (by grind)
  constructor <;> grind

/-- The observation point (τ,k,y), y² ≤ R², is in the open double cone of the tips
(l−L, k+Ln, 0) and (M', k, 0). -/
theorem inDoubleCone (τ l L Rad y Mp : R) (hL : 0 < L) (hlt : l < τ) (hR : 0 ≤ Rad)
    (hy : y*y ≤ Rad*Rad) (hcone : L*L + Rad*Rad < (L + τ - l)^2) (hMp : τ + Rad < Mp) :
    L*L + y*y < (τ - (l - L))^2 ∧ 0 < τ - (l - L) ∧ y*y < (Mp - τ)^2 ∧ 0 < Mp - τ := by
  have q1 : Rad*Rad < (Mp - τ)*(Mp - τ) := by
    have a1 : Rad*Rad ≤ Rad*(Mp - τ) := OrderedRing.mul_le_mul_of_nonneg_left (by grind) hR
    have a2 : Rad*(Mp - τ) < (Mp - τ)*(Mp - τ) :=
      OrderedRing.mul_lt_mul_of_pos_right (by grind) (by grind)
    grind
  refine ⟨by grind, by grind, by grind, by grind⟩

/-- Frequencies |ω| < R − τ have ball of dependence of radius |τ − ω| < R at the slice τ > 0. -/
theorem bandInStrip (τ Rad ω : R) (hτ : 0 < τ) (h1 : -(Rad - τ) < ω) (h2 : ω < Rad - τ) :
    τ - ω < Rad ∧ ω - τ < Rad := by constructor <;> grind

/-- Feasibility: whenever 2(e+r) < m_W, explicit parameters satisfy every constraint of the step,
with a nonempty removed band R − τ > 0. Here δ = (m_W − 2(e+r))/20, ξ = δ/2, and L δ = R² + δ. -/
theorem parametersExist (e r mW δ L : R) (he : 0 ≤ e) (hr : 0 ≤ r)
    (hδ : 20*δ = mW - 2*(e + r)) (hδp : 0 < δ) (hL : L*δ = ((mW - δ)/2)*((mW - δ)/2) + δ) :
    let ξ := δ/2; let a := e + r + 2*δ; let l := e + r + 3*δ; let τ := e + r + 4*δ
    let M := mW - δ; let Rr := M/2; let Mp := (Rr + τ + M)/2
    e + r + 2*ξ < a ∧ a < l ∧ l < τ ∧ τ < Rr ∧ Rr < M - τ ∧ Rr + τ < Mp ∧ Mp < M ∧
      M < mW - ξ ∧ 0 < Rr - τ ∧ L*L + Rr*Rr < (L + τ - l)^2 := by
  intro ξ a l τ M Rr Mp
  have hsq : 0 ≤ ((mW - δ)/2)^2 := OrderedRing.sq_nonneg
  have hLpos : 0 < L := by
    apply Classical.byContradiction
    intro hn
    have : L*δ ≤ 0 := OrderedRing.mul_nonpos_of_nonpos_of_nonneg (by grind) (by grind)
    grind
  refine ⟨by grind, by grind, by grind, by grind, by grind, by grind, by grind, by grind, by grind, ?_⟩
  have hτl : τ - l = δ := by grind
  have hδ2 : 0 < δ*δ := OrderedRing.mul_pos hδp hδp
  grind

/-- Converse of the feasibility: the constraints of the step force 2(e + r) < m_W. -/
theorem parametersNeed (e r ξ a l τ Rr M mW : R) (hξ : 0 ≤ ξ) (h1 : e + r + 2*ξ < a) (h2 : a < l)
    (h3 : l < τ) (h4 : τ < Rr) (h5 : Rr < M - τ) (h6 : M < mW - ξ) : 2*(e + r) < mW := by grind

/-- Checker's JLD-type cross-check (guide argument of check.md §6): a two-sheeted hyperboloid with
centre (u0, u), mass s0 ≥ 0 avoiding the gap region must have its upper sheet ≥ m_W
(u0 + s0 ≥ m_W) and its lower sheet below the bra cone (u0 + |u − c| ≤ e + r); then every
lower-sheet frequency is ≤ 2(e + r) − m_W. -/
theorem jldLowerSheet (u0 s0 U mW e r ω : R) (hU : 0 ≤ U) (hup : mW ≤ u0 + s0)
    (hlow : u0 + U ≤ e + r) (hω : ω ≤ u0 - s0) : ω ≤ 2*(e + r) - mW := by grind

/-- §6 control (v), exact costs on the dyadic lattice r = 2^{j−n}: r³ + 6 = 7r at r = 1, 2
(cost r² + 6/r = 7), 12 r ≤ r³ + 6 for 0 < r ≤ 1/2, and 16 r ≤ r³ + 6 for r ≥ 4. -/
theorem rateCosts (r : R) (hr : 0 < r) :
    ((1:R)^3 + 6 = 7*1 ∧ (2:R)^3 + 6 = 7*2) ∧ (r ≤ 1/2 → 12*r ≤ r*r*r + 6) ∧
      (4 ≤ r → 16*r ≤ r*r*r + 6) := by
  have c0 : 0 ≤ r*r := OrderedRing.mul_nonneg (by grind) (by grind)
  have c1 : 0 ≤ r*r*r := OrderedRing.mul_nonneg c0 (by grind)
  refine ⟨⟨by grind, by grind⟩, fun h => by grind, fun h => ?_⟩
  have : 16 ≤ r*r := by
    have := OrderedRing.mul_le_mul_of_nonneg_left h (show (0:R) ≤ r by grind)
    have := OrderedRing.mul_le_mul_of_nonneg_right h (show (0:R) ≤ 4 by grind)
    grind
  have := OrderedRing.mul_le_mul_of_nonneg_right this (show (0:R) ≤ r by grind)
  grind
end Order


/-- §6 control (v): at t_n = 6·8^n the two leading orbit means differ by t_n(2^{−n} − 2^{−n−1}) = 3·4^n,
i.e. 6·8^n = 3·4^n·2^{n+1}. -/
theorem rateMeans (n : Nat) : 6 * 8^n = 3 * 4^n * 2^(n+1) := by
  have h : 8^n = 4^n * 2^n := by rw [← Nat.mul_pow]
  rw [h, Nat.pow_succ]; grind

/-! ### Dispatch logic as read by the checker (inputs are judgments of check.md, not kernel facts) -/
inductive Kill | K1 | K2 | K3 | K4
  deriving DecidableEq

structure Outcome where
  kills : List Kill          -- checked kill labels earned by the return
  concreteChange : Bool      -- a specified change to a failed assertion or method
  survivingEstimate : Bool
  consumer : Bool
  hRoundsUsed : Nat

/-- PLAN §3 rule 6 as read: P needs a checked K2 or K3 (or a K4 whose last failure qualifies)
together with a concrete change, a surviving estimate and a consumer. -/
def pEligible (o : Outcome) : Bool :=
  (o.kills.any fun k => k == Kill.K2 || k == Kill.K3) && o.concreteChange && o.survivingEstimate && o.consumer

/-- This return as judged in check.md: no kill label (open estimate only), surviving estimates and
consumers exist, no concrete change to a failed step, one H round used of the one allocated. -/
def row2540 : Outcome :=
  { kills := [], concreteChange := false, survivingEstimate := true, consumer := true, hRoundsUsed := 1 }

def hAllocated : Nat := 1

theorem noRepairEarned : pEligible row2540 = false := by decide
theorem hAllocationSpent : row2540.hRoundsUsed = hAllocated := rfl
/-- Rule 13(c) ends a line after two rounds; one round does not reach it, so no K4 on H. -/
theorem noTwoRoundEnd : ¬ (2 ≤ row2540.hRoundsUsed) := by decide

end Check2542

-- axioms report
#print axioms Check2542.fLawVariance
#print axioms Check2542.bEvolution
#print axioms Check2542.spatialVariance
#print axioms Check2542.scoreVariance
#print axioms Check2542.tentRatio
#print axioms Check2542.meanAbove
#print axioms Check2542.orbitVarianceBounds
#print axioms Check2542.fourBounds
#print axioms Check2542.elevenStep
#print axioms Check2542.tenStep
#print axioms Check2542.tenIdentity
#print axioms Check2542.twelveChain
#print axioms Check2542.twelveRatio
#print axioms Check2542.thirteenStep
#print axioms Check2542.w1Numeric
#print axioms Check2542.w1Rearrange
#print axioms Check2542.w1Upper
#print axioms Check2542.w1U
#print axioms Check2542.w2Constants
#print axioms Check2542.signedAt7l
#print axioms Check2542.rareKeep
#print axioms Check2542.segmentInZero
#print axioms Check2542.inDoubleCone
#print axioms Check2542.bandInStrip
#print axioms Check2542.parametersExist
#print axioms Check2542.parametersNeed
#print axioms Check2542.jldLowerSheet
#print axioms Check2542.rateCosts
#print axioms Check2542.rateMeans
#print axioms Check2542.noRepairEarned
#print axioms Check2542.hAllocationSpent
#print axioms Check2542.noTwoRoundEnd

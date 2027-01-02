import Std
/-! Row 2544, own kernel encoding for the check of row 2543 (run M).
Statements are over an arbitrary linearly ordered field where possible, with all quantifiers.
Nothing here asserts a continuum, action or November statement. -/
set_option autoImplicit false
namespace Check2544
open Lean.Grind Std

/-! ### 1. INPUT (2)-(3), by power series and one integration by parts (all orders) -/
def fac : Nat → Nat | 0 => 1 | n+1 => (n+1) * fac n
/-- `I_{6+2n} = (-1)^n odd7 n ((1/t)d/dt)^n I_6` for the radial moments `I_k = ∫ p^k e^{-tE}/E dp`. -/
def odd7 : Nat → Nat | 0 => 1 | n+1 => (2*n+7) * odd7 n

/-- Weighted ball: coefficient `1/(2n+1)! * 15/((2n+3)(2n+5))` times the moment factor is `1/(2^n n!)`,
the Taylor coefficient of `C(sqrt(t^2+r^2))` in `r^2/2` along `(1/t)d/dt`. -/
theorem weightedAverage (n : Nat) :
    15 * 2^n * fac n * odd7 n = fac (2*n+1) * ((2*n+3)*(2*n+5)) := by
  induction n with
  | zero => decide
  | succ n ih =>
    have e : fac (2*(n+1)+1) = (2*n+3)*((2*n+2)*fac (2*n+1)) := by
      show fac (2*n+1+1+1) = _
      simp only [fac]
    rw [e]; simp only [fac, odd7, Nat.pow_succ]; grind
#print axioms weightedAverage

section Field
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- `U = D + r D'/5` and `P = U + r U'/3` on the power `r^{2n}`; the operator in INPUT (13); its value at n=1. -/
theorem averageOperators (n : R) :
    (1 + 2*n/5)*(1 + 2*n/3) = 1 + 4/3*n + 4/15*(n*(n-1)) ∧
    15*(1 + 2*n/5) = 3*(2*n+5) ∧ ((1:R)+2/5)*(1+2/3) = 7/3 := by
  refine ⟨?_, ?_, ?_⟩ <;> grind
#print axioms averageOperators

/-- (2) at `r^2 = 3 t^2`, `w = 2t`: `r D' = (r^2/w) C'(w)/C(t)` and `g = -w C'(w)/C(w)`. -/
theorem uniformReading (t Ct Cw C' g : R) (ht : t ≠ 0) (hC : Ct ≠ 0) (hg : g*Cw = -(2*t)*C') :
    Cw/Ct + (3*t^2/(2*t))*C'/Ct/5 = Cw/Ct*(1 - 3/20*g) := by
  grind
#print axioms uniformReading

/-! ### 2. INPUT (6) by the Riccati equation of `K_2/K_3`, and the orbit gain -/
/-- `r = K_2/K_3` solves `r' = r^2 + 5r/x - 1`; `1-5/(2x)` has slope above the right side by `35/(4x^2)`. -/
theorem riccatiBarrier (x : R) (hx : 0 < x) :
    5/(2*x^2) - ((1-5/(2*x))^2 + 5/x*(1-5/(2*x)) - 1) = 35/(4*x^2) := by
  have : x ≠ 0 := by grind
  grind
#print axioms riccatiBarrier

theorem orbitGain (x h d1 d2 : R) (h1 : d1 ≤ x + 6*h) (h2 : 2*x + 7/2*h ≤ d2) :
    d1 - 17/2*h ≤ d2 - d1 := by grind
#print axioms orbitGain

/-! ### 3. INPUT (8): the majorant integrated over a finite law, and its value at the two contacts -/
structure Pt (R : Type) where (w y A B : R)
def tot (f : Pt R → R) : List (Pt R) → R | [] => 0 | p::ps => f p + tot f ps

theorem majorant (c0 c1 c2 : R) (law : List (Pt R)) (hw : ∀ p ∈ law, 0 ≤ p.w)
    (hB : ∀ p ∈ law, p.B ≤ c0 + c1*p.y + c2*p.A) :
    tot (fun p => p.w*p.B) law ≤
      c0*tot (fun p => p.w) law + c1*tot (fun p => p.w*p.y) law + c2*tot (fun p => p.w*p.A) law := by
  induction law with
  | nil => simp only [tot]; grind
  | cons p ps ih =>
    have := ih (fun q hq => hw q (List.mem_cons_of_mem _ hq)) (fun q hq => hB q (List.mem_cons_of_mem _ hq))
    have h1 := OrderedRing.mul_le_mul_of_nonneg_left (hB p List.mem_cons_self) (hw p List.mem_cons_self)
    simp only [tot]; grind
#print axioms majorant

theorem contactValue (c0 c1 c2 q k Ak Bk : R) (h6 : c0 + c1*6 + c2*64 = 1/64) (hk : c0 + c1*k + c2*Ak = Bk) :
    c0 + c1*((1-q)*6+q*k) + c2*((1-q)*64+q*Ak) = (1-q)/64 + q*Bk := by grind
#print axioms contactValue

/-! ### 4. INPUT (9), the variable bound, and the three doublings -/
theorem oneStep (a q Bk : R) (ha : 0 < a) (hB : 0 ≤ Bk) (hq : q ≤ 1)
    (hq' : a*(1-q) ≤ 16) (horb : (a*Bk)^2 ≤ 1/8) : a*((1-q)/64 + q*Bk) < 3/4 := by
  have h0 : 0 ≤ a*Bk := OrderedRing.mul_nonneg (by grind) hB
  have h1 : a*Bk < 1/2 := by
    false_or_by_contra
    have h2 : 1/2 ≤ a*Bk := by grind
    have h3 := OrderedRing.mul_le_mul_of_nonneg_left h2 h0
    grind
  have h4 := OrderedRing.mul_le_mul_of_nonneg_left hq h0
  grind
#print axioms oneStep

theorem band (a q : R) (ha : a ≤ 2048) (hq : 127/128 ≤ q) (hq1 : q ≤ 1) : a*(1-q) ≤ 16 := by
  have h1 := OrderedRing.mul_le_mul_of_nonneg_right ha (show 0 ≤ 1-q by grind)
  grind
#print axioms band

theorem threeDoublings (x y z : R) (hx : 4/3 < x) (hy : 4/3 < y) (hz : 4/3 < z) : 2 < x*y*z := by
  have h1 := OrderedRing.mul_lt_mul_of_pos_left hy (show 0 < x by grind)
  have h2 : 16/9 < x*y := by grind
  have h3 := OrderedRing.mul_lt_mul_of_pos_left hz (show 0 < x*y by grind)
  grind
#print axioms threeDoublings

/-- INPUT line 317: at the radiation reading `a*b=1` with `b` strictly below the envelope the test cannot pass. -/
theorem uvTestFails (a b Psi : R) (ha : 0 < a) (hab : a*b = 1) (hb : b < Psi) : 1 < a*Psi := by
  have := OrderedRing.mul_lt_mul_of_pos_left hb ha; grind
#print axioms uvTestFails

/-! ### 5. INPUT (12): the forced soft weight of a trap (h j = H_{j+1}) -/
theorem trapPowers (a : R) (ha : 0 < a) (h : Nat → R) (h0 : h 0 = 1) (trap : ∀ j, h j ≤ a*h (j+1)) :
    ∀ j, 1 ≤ a^j*h j := by
  intro j
  induction j with
  | zero => rw [h0]; grind
  | succ j ih =>
    have hp : (0:R) ≤ a^j := by
      clear ih; induction j with
      | zero => grind
      | succ j ihj => have := OrderedRing.mul_nonneg ihj (show 0 ≤ a by grind); grind
    have := OrderedRing.mul_le_mul_of_nonneg_left (trap j) hp
    grind
#print axioms trapPowers

theorem softWeight (a : R) (ha : 0 < a) (h mu : Nat → R) (h0 : h 0 = 1) (trap : ∀ j, h j ≤ a*h (j+1))
    (split : ∀ j, 64^(j+1)*h (j+1) ≤ mu (j+1) + 64^(j+1)*(h j/(2*a))) :
    ∀ j, (64:R)^(j+1) ≤ 2*a^(j+1)*mu (j+1) := by
  intro j
  have hP := trapPowers a ha h h0 trap (j+1)
  have pw : ∀ (c : R), 0 < c → ∀ n : Nat, 0 < c^n := by
    intro c hc n; induction n with
    | zero => have := @OrderedRing.zero_lt_one R _ _ _ _ _ _; grind
    | succ n ih => have := OrderedRing.mul_pos ih hc; grind
  have p64 := pw 64 (by grind) (j+1)
  have pa := pw a ha (j+1)
  have hne : a ≠ 0 := by grind
  have hs : h j/(2*a) ≤ h (j+1)/2 := by
    have e : h j/(2*a) = h j*a⁻¹/2 := by grind
    have := (Field.IsOrdered.mul_inv_le_iff_le_mul (h j) (h (j+1)) ha).2 (by have := trap j; grind)
    grind
  have s1 := OrderedRing.mul_le_mul_of_nonneg_left hs (show 0 ≤ (64:R)^(j+1) by grind)
  have s2 : 64^(j+1)*h (j+1) ≤ 2*mu (j+1) := by have := split j; grind
  have s3 := OrderedRing.mul_le_mul_of_nonneg_left s2 (show 0 ≤ a^(j+1) by grind)
  have s4 := OrderedRing.mul_le_mul_of_nonneg_left hP (show 0 ≤ (64:R)^(j+1) by grind)
  grind
#print axioms softWeight

/-! ### 6. INPUT (13): the pointwise bound under the integral -/
theorem taylorBound (z : R) (hz : 0 ≤ z) :
    1 - 4/3*z + 4/15*z^2 ≤ 1 + z/2 + z^2/8 + z^3/48 := by
  have h1 := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (10*z-34)
  have h2 := OrderedRing.mul_nonneg hz (show 0 ≤ (10*z-34)^2 + 7644 by grind)
  grind
#print axioms taylorBound

/-! ### 7. INPUT (14) with its quantifiers: all-window equivalence with M -/
section Windows
variable {T : Type} (dbl : T → T) (d : T → R) (J : R → T → R)
def it : Nat → T → T | 0, t => t | n+1, t => it n (dbl t)

theorem it_add (m n : Nat) (t : T) : it dbl (m+n) t = it dbl n (it dbl m t) := by
  induction m generalizing t with
  | zero => simp [it]
  | succ m ih => rw [Nat.succ_add]; exact ih (dbl t)

theorem it_succ (n : Nat) (t : T) : it dbl (n+1) t = dbl (it dbl n t) := by
  rw [it_add]; rfl

/-- (M) on a window -/
def Esc (l L : R) : Prop := ∃ n : Nat, ∃ δ : R, 1 ≤ n ∧ 0 < δ ∧
  ∀ t, l ≤ d t → d t ≤ L → ∃ j, 1 ≤ j ∧ j ≤ n ∧ d t + δ ≤ d (it dbl j t)
/-- (14) on a window -/
def Spat (l L : R) : Prop := ∃ N : Nat, 2 ≤ N ∧
  ∀ t, l ≤ d t → d t ≤ L → ∃ i, 2 ≤ i ∧ i ≤ N ∧ 1/2 ≤ J L (it dbl i t)

/-- What (13) gives with `r_L^2 = 3/(28L)`; `d(2t) ≤ 2 d(t)`; Archimedes. -/
structure Read : Prop where
  up : ∀ L w, 0 < L → 4*L*J L (dbl w) ≤ d w
  low : ∀ L w, 0 < L → 56*L < d w → 1/2 < J L w
  double : ∀ t, d (dbl t) ≤ 2*d t
  arch : ∀ x y : R, 0 < y → ∃ n : Nat, x < (n:R)*y

variable {dbl d J}
theorem spat_esc (H : Read dbl d J) (l L : R) (hL : 0 < L) (h : Spat dbl d J l L) : Esc dbl d l L := by
  obtain ⟨N, hN, h⟩ := h
  refine ⟨N-1, L, by omega, hL, fun t h1 h2 => ?_⟩
  obtain ⟨i, hi, hiN, hJ⟩ := h t h1 h2
  obtain ⟨k, rfl⟩ : ∃ k, i = k+1 := ⟨i-1, by omega⟩
  refine ⟨k, by omega, by omega, ?_⟩
  rw [it_succ] at hJ
  have u := H.up L (it dbl k t) hL
  have := OrderedRing.mul_le_mul_of_nonneg_left hJ (show 0 ≤ 4*L by grind)
  grind
#print axioms spat_esc

theorem climb (l U δ : R) (n : Nat) (hδ : 0 < δ)
    (h : ∀ t, l ≤ d t → d t ≤ U → ∃ j, 1 ≤ j ∧ j ≤ n ∧ d t + δ ≤ d (it dbl j t)) :
    ∀ (k : Nat) (t : T), l ≤ d t → d t ≤ U → ∃ i, i ≤ k*n ∧
      (U < d (it dbl i t) ∨ (l ≤ d (it dbl i t) ∧ d (it dbl i t) ≤ U ∧ d t + (k:R)*δ ≤ d (it dbl i t))) := by
  intro k
  induction k with
  | zero => intro t h1 h2; exact ⟨0, by omega, Or.inr ⟨h1, h2, by simp only [it]; grind⟩⟩
  | succ k ih =>
    intro t h1 h2
    obtain ⟨i, hi, hc⟩ := ih t h1 h2
    have e : (k+1)*n = k*n + n := Nat.succ_mul k n
    rcases hc with hc | ⟨a1, a2, a3⟩
    · exact ⟨i, by omega, Or.inl hc⟩
    · obtain ⟨j, _, hjn, hj⟩ := h _ a1 a2
      refine ⟨i+j, by omega, ?_⟩
      rw [it_add]
      by_cases hU : d (it dbl j (it dbl i t)) ≤ U
      · refine Or.inr ⟨by grind, hU, ?_⟩
        have : ((k+1 : Nat) : R) = (k:R) + 1 := Semiring.natCast_succ k
        rw [this]; grind
      · exact Or.inl (by grind)
#print axioms climb

theorem esc_spat (H : Read dbl d J) (l L : R) (hL : 0 < L) (h : Esc dbl d l (56*L)) : Spat dbl d J l L := by
  obtain ⟨n, δ, _, hδ, h⟩ := h
  obtain ⟨k, hk⟩ := H.arch (56*L - l) δ hδ
  refine ⟨k*n+2, by omega, fun t h1 h2 => ?_⟩
  obtain ⟨i, hi, hc⟩ := climb l (56*L) δ n hδ h k t h1 (by grind)
  have hbig : 56*L < d (it dbl i t) := by
    rcases hc with hc | ⟨_, a2, a3⟩
    · exact hc
    · false_or_by_contra; grind
  have h2i : 2 ≤ i := by
    rcases i with _ | _ | i
    · simp only [it] at hbig; false_or_by_contra; grind
    · simp only [it] at hbig; have := H.double t; false_or_by_contra; grind
    · omega
  exact ⟨i, h2i, by omega, by have := H.low L _ hL hbig; grind⟩
#print axioms esc_spat

/-- INPUT's "exact all-window comparison", base level `b ≥ 0` (there `b = 10 log 2`). -/
theorem allWindows (H : Read dbl d J) (b : R) (hb : 0 ≤ b) :
    (∀ l L, b < l → l < L → Esc dbl d l L) ↔ (∀ l L, b < l → l < L → Spat dbl d J l L) := by
  constructor
  · intro h l L h1 h2; exact esc_spat H l L (by grind) (h l (56*L) h1 (by grind))
  · intro h l L h1 h2; exact spat_esc H l L (by grind) (h l L h1 h2)
#print axioms allWindows

/-- Compatibility with a stopping level: one success at one visit already reaches any level `≤ 2L`. -/
theorem oneVisitReachesLevel (H : Read dbl d J) (L level : R) (w : T) (hL : 0 < L) (hlev : level ≤ 2*L)
    (hJ : 1/2 ≤ J L (dbl w)) : level ≤ d w := by
  have u := H.up L w hL
  have := OrderedRing.mul_le_mul_of_nonneg_left hJ (show 0 ≤ 4*L by grind)
  grind
#print axioms oneVisitReachesLevel

/-- The margin statement after (14): a trap caps the reading at 1/4, and 1/4+η pays a rise 4ηL. -/
theorem quarterMargin (H : Read dbl d J) (L η : R) (t w : T) (hL : 0 < L) (ht : d t ≤ L) :
    (d w ≤ d t → J L (dbl w) ≤ 1/4) ∧ (1/4 + η ≤ J L (dbl w) → d t + 4*η*L ≤ d w) := by
  have u := H.up L w hL
  constructor
  · intro h; false_or_by_contra
    have h3 : 1/4 < J L (dbl w) := by grind
    have := OrderedRing.mul_lt_mul_of_pos_left h3 (show 0 < 4*L by grind)
    grind
  · intro h
    have := OrderedRing.mul_le_mul_of_nonneg_left h (show 0 ≤ 4*L by grind)
    grind
#print axioms quarterMargin
end Windows

/-! ### 8. INPUT (19) by another route: weighted squares, no total variation; sharper constant -/
def sq (a : Nat → R) : Nat → R | 0 => a 0^2 | m+1 => sq a m + a (m+1)^2
def nb (a : Nat → R) : Nat → R | 0 => 0 | m+1 => nb a m + a m*a (m+1)

theorem halfLine (a : Nat → R) (ρ : R) (m : Nat) :
    2*ρ*nb a m + a 0^2 + ρ^2*a m^2 ≤ (1+ρ^2)*sq a m := by
  induction m with
  | zero => simp only [nb, sq]; grind
  | succ m ih =>
    have := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (a (m+1) - ρ*a m)
    simp only [nb, sq]; grind
#print axioms halfLine

/-- `a`, `b` are the block norms to the right and left of the best strip (`b 0 = a 0`), `c = 1-J` is the
translation overlap, bounded by neighbouring blocks plus the mass outside them. -/
theorem stripBound (a b : Nat → R) (m : Nat) (c : R) (hab : b 0 = a 0) (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (mass : sq a m + sq b m - a 0^2 ≤ 1)
    (overlap : c ≤ nb a m + nb b m + (1 - (sq a m + sq b m - a 0^2))) :
    (a 0^2)^2 + c^2 ≤ 1 ∧ (a 0^2)^2 ≤ 2*(1-c) - (1-c)^2 := by
  have hP : 0 ≤ a 0^2 := OrderedRing.sq_nonneg
  have key : ∀ ρ : R, 0 ≤ ρ → ρ ≤ 1 → 2*ρ*c ≤ (1+ρ^2) - (1-ρ^2)*a 0^2 := by
    intro ρ h0 _
    have h1 := halfLine a ρ m
    have h2 := halfLine b ρ m
    have n1 := OrderedRing.mul_nonneg (@OrderedRing.sq_nonneg R _ _ _ _ _ _ ρ) (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (a m))
    have n2 := OrderedRing.mul_nonneg (@OrderedRing.sq_nonneg R _ _ _ _ _ _ ρ) (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (b m))
    have h3 := OrderedRing.mul_le_mul_of_nonneg_left overlap (show 0 ≤ 2*ρ by grind)
    have h4 := OrderedRing.mul_nonneg (@OrderedRing.sq_nonneg R _ _ _ _ _ _ (1-ρ))
      (show 0 ≤ 1 - (sq a m + sq b m - a 0^2) by grind)
    rw [hab] at h2
    grind
  have hpos : 0 < 1 + a 0^2 := by grind
  have hinv : 0 < (1 + a 0^2)⁻¹ := (Field.IsOrdered.inv_pos_iff).2 hpos
  have hρ0 : 0 ≤ c*(1 + a 0^2)⁻¹ := OrderedRing.mul_nonneg hc0 (by grind)
  have hρ1 : c*(1 + a 0^2)⁻¹ ≤ 1 := (Field.IsOrdered.mul_inv_le_iff_le_mul c 1 hpos).2 (by grind)
  have k := key _ hρ0 hρ1
  have hne : (1 + a 0^2) ≠ 0 := by grind
  have e1 : (1 + a 0^2)*(1 + a 0^2)⁻¹ = 1 := Field.mul_inv_cancel hne
  have k2 := OrderedRing.mul_le_mul_of_nonneg_left k (show 0 ≤ 1 + a 0^2 by grind)
  constructor <;> grind
#print axioms stripBound

/-! ### 9. Kernel (18): degree and the exponential gain beyond `1/K` -/
theorem tailExponent (c A K B P θ s : R) (hs : 0 < s) (hc : 0 ≤ c) (h : s*θ ≤ P) (hBK : 0 ≤ B+K)
    (hA : (B+K)*P ≤ c*A*K) : (B+K)*θ ≤ c*(A*K/s) := by
  have hne : s ≠ 0 := by grind
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left h hBK
  have h2 : (B+K)*θ*s ≤ c*A*K := by grind
  have := (Field.IsOrdered.le_mul_inv_iff_mul_le ((B+K)*θ) (c*A*K) hs).2 h2
  grind
#print axioms tailExponent

/-! ### 10. Thin soft control: `x = 2^{2/3}`, `x^3 = 4` -/
theorem thinRatio (x : R) (hx : 1 < x) (h3 : x^3 = 4) : 2/3*x < 2*(x-1) := by
  false_or_by_contra
  have h : x ≤ 3/2 := by grind
  have a1 := OrderedRing.mul_le_mul_of_nonneg_left h (show 0 ≤ x by grind)
  have a2 : x*x ≤ 9/4 := by grind
  have a3 := OrderedRing.mul_le_mul_of_nonneg_left a2 (show 0 ≤ x by grind)
  grind
#print axioms thinRatio
end Field

def deg (J A : Nat) : Nat → Nat | 0 => 0 | j+1 => deg J A j + 2^j*(J + A*2^(J-j))
theorem kernelDegree (J A n : Nat) (hn : n ≤ J+1) : deg J A n + J = J*2^n + n*(A*2^J) := by
  induction n with
  | zero => simp [deg]
  | succ n ih =>
    have h := ih (by omega)
    have e : 2^n*2^(J-n) = 2^J := by rw [← Nat.pow_add]; congr 1; omega
    have e2 : 2^n*(J + A*2^(J-n)) = J*2^n + A*2^J := by rw [← e]; grind
    simp only [deg, e2, Nat.pow_succ]; grind
#print axioms kernelDegree

/-! ### 11. INPUT line 229: which joining steps have no gain -/
structure Quat where (r i j k : Int) deriving DecidableEq
namespace Quat
def mul (p q : Quat) : Quat :=
  ⟨p.r*q.r-p.i*q.i-p.j*q.j-p.k*q.k, p.r*q.i+p.i*q.r+p.j*q.k-p.k*q.j,
   p.r*q.j-p.i*q.k+p.j*q.r+p.k*q.i, p.r*q.k+p.i*q.j-p.j*q.i+p.k*q.r⟩
def conj (p : Quat) : Quat := ⟨p.r,-p.i,-p.j,-p.k⟩
def units : List Quat := [⟨1,0,0,0⟩,⟨-1,0,0,0⟩,⟨0,1,0,0⟩,⟨0,-1,0,0⟩,⟨0,0,1,0⟩,⟨0,0,-1,0⟩,⟨0,0,0,1⟩,⟨0,0,0,-1⟩]
/-- The gauge-invariant reading of two loops `a`, `b` joined by `U`. -/
def joint (a b U : Quat) : Int := (mul (mul a U) (mul b (conj U))).r
end Quat
open Quat

/-- A constant vertex gauge on a component moves its revealed links. -/
theorem constantGaugeMovesLinks : ∃ g ∈ units, ∃ a ∈ units, mul (mul g a) (conj g) ≠ a := by decide +kernel
#print axioms constantGaugeMovesLinks

/-- The covariantly constant gauge `g_x = v h v*`, `g_y = h` on a tree link `v` fixes it (unit `v`,`h`). -/
theorem treeGaugeFixesLink (v h : Quat) (hv : v.r^2+v.i^2+v.j^2+v.k^2 = 1) (hh : h.r^2+h.i^2+h.j^2+h.k^2 = 1) :
    mul (mul (mul (mul v h) (conj v)) v) (conj h) = v := by
  simp only [mul, conj, Quat.mk.injEq]
  obtain ⟨vr, vi, vj, vk⟩ := v; obtain ⟨hr, hi, hj, hk⟩ := h
  simp only at hv hh ⊢
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind
#print axioms treeGaugeFixesLink

/-- With a loop on both components the reading is invariant under every vertex gauge (checked on the unit
quaternions) but not constant in the joining link at fixed history: no gauge argument removes the gain. -/
theorem jointGaugeInvariant : ∀ a ∈ units, ∀ b ∈ units, ∀ U ∈ units, ∀ g ∈ units,
    joint (mul (mul g a) (conj g)) b (mul g U) = joint a b U ∧
    joint a (mul (mul g b) (conj g)) (mul U (conj g)) = joint a b U := by decide +kernel
#print axioms jointGaugeInvariant
theorem joiningStepHasGain : joint ⟨0,1,0,0⟩ ⟨0,1,0,0⟩ ⟨1,0,0,0⟩ = -1 ∧
    joint ⟨0,1,0,0⟩ ⟨0,1,0,0⟩ ⟨0,0,1,0⟩ = 1 := by decide +kernel
#print axioms joiningStepHasGain

/-- If one component is a tree its root gauge acts transitively on the joining link with the history fixed. -/
theorem treeStepHasNoGain {G X : Type} (mulG : G → G → G) (transitive : ∀ u v, ∃ g, mulG g u = v)
    (cond : G → X) (inv : ∀ g u, cond (mulG g u) = cond u) (u v : G) : cond u = cond v := by
  obtain ⟨g, rfl⟩ := transitive u v; exact (inv g u).symm
#print axioms treeStepHasNoGain

/-! ### 12. Allocation bookkeeping (rule 13(c) and the row 2533 plan): M has one run; at most one older round is charged -/
theorem mCount : ∀ older ≤ 1, let used := older + 1
    used ≤ 2 ∧ (older = 1 → used = 2) ∧ 1 - 1 = 0 := by decide
#print axioms mCount
end Check2544

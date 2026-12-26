import Std

/-! Row 2575, check C of run E (row 2574).
    The statements are chosen to differ from the author's E.lean: Bessel variables,
    a covariant projector at arbitrary momentum, lists of two-state orbits, a complete
    finite probability model, explicit integer polynomials, and full finite forms of (5)-(7).
    Scope: algebra, finite sums and small exact tables. The integrals, the probability
    theory, the release, the choice of vacuum and E itself are NOT checked here. -/
namespace Check2575
open Std Lean.Grind

/-! ### Kernels in Bessel variables, a = sqrt u, p = pi/4
    I1 = 4p a K1(2a), I3 = 6p a^2 K2(2a), I5 = 15p a^3 K3(2a). -/
section Ring
variable {R : Type} [CommRing R]

/-- 4 I5 = 20 I3 + 15 u I1 from the recurrence a K3 = a K1 + 2 K2. -/
theorem bessel_kernel (a k1 k2 k3 p : R) (h : a*k3 = a*k1 + 2*k2) :
    4*(15*p*a^3*k3) = 20*(6*p*a^2*k2) + 15*a^2*(4*p*a*k1) := by
  have e : a^3*k3 = a^2*(a*k3) := by grind
  have e2 : a^3*k3 = a^3*k1 + 2*a^2*k2 := by rw [e, h]; grind
  grind
#print axioms bessel_kernel

/-- L(L-6) on a^3 K3 with L = a d/da and d/da[a^n K_n(2a)] = -2 a^n K_{n-1}(2a). -/
theorem bessel_radial (a k1 k2 k3 : R) (h : a*k3 = a*k1 + 2*k2) :
    (-2*(2*a^4*k2 - 2*a^5*k1)) - 6*(-2*a^4*k2) = 4*a^2*(a^3*k3) := by
  have e2 : a^3*k3 = a^2*(a*k1 + 2*k2) := by rw [← h]; grind
  rw [e2]; grind
#print axioms bessel_radial

/-! ### Covariant spin-two projector at arbitrary momentum -/
def mom (E k1 k2 k3 : R) : Fin 4 → R
  | 0 => E | 1 => k1 | 2 => k2 | 3 => k3

def metric : Fin 4 → Fin 4 → R
  | 0, 0 => 1 | 1, 1 => -1 | 2, 2 => -1 | 3, 3 => -1 | _, _ => 0

/-- p_mu p_nu - s g_mu_nu -/
def proj (E k1 k2 k3 s : R) (m n : Fin 4) : R :=
  mom E k1 k2 k3 m * mom E k1 k2 k3 n - s * metric m n

/-- six times the traceless transverse sum over polarizations, times s^2 -/
def spin2 (E k1 k2 k3 s : R) (m n r q : Fin 4) : R :=
  3*(proj E k1 k2 k3 s m r * proj E k1 k2 k3 s n q
     + proj E k1 k2 k3 s m q * proj E k1 k2 k3 s n r)
  - 2*(proj E k1 k2 k3 s m n * proj E k1 k2 k3 s r q)

/-- 3H - 2A - K = 5 n s (here times 6), n = |k|^2, no choice of axis. -/
theorem covariant_cost (E k1 k2 k3 s : R) (h : E^2 = k1^2+k2^2+k3^2+s) :
    3*(spin2 E k1 k2 k3 s 0 1 0 1 + spin2 E k1 k2 k3 s 0 2 0 2 + spin2 E k1 k2 k3 s 0 3 0 3)
    - 2*spin2 E k1 k2 k3 s 0 0 0 0
    - (spin2 E k1 k2 k3 s 0 0 1 1 + spin2 E k1 k2 k3 s 0 0 2 2 + spin2 E k1 k2 k3 s 0 0 3 3)
    = 30*(k1^2+k2^2+k3^2)*s := by
  simp only [spin2, proj, mom, metric]
  grind
#print axioms covariant_cost

/-- The 00,00 numerator is (2/3) n^2: here 6 * (2/3) = 4. -/
theorem covariant_time (E k1 k2 k3 s : R) (h : E^2 = k1^2+k2^2+k3^2+s) :
    spin2 E k1 k2 k3 s 0 0 0 0 = 4*(k1^2+k2^2+k3^2)^2 := by
  simp only [spin2, proj, mom, metric]
  grind
#print axioms covariant_time

/-- One curl component k2 T03 - k3 T02: six times (1/2) n s (k2^2+k3^2). -/
theorem covariant_curl (E k1 k2 k3 s : R) (h : E^2 = k1^2+k2^2+k3^2+s) :
    k2^2*spin2 E k1 k2 k3 s 0 3 0 3 - 2*k2*k3*spin2 E k1 k2 k3 s 0 2 0 3
      + k3^2*spin2 E k1 k2 k3 s 0 2 0 2
    = 3*(k1^2+k2^2+k3^2)*s*(k2^2+k3^2) := by
  simp only [spin2, proj, mom, metric]
  grind
#print axioms covariant_curl

/-- The scalar shell (any s, so also the null shell s = 0) drops out of V and of the curl. -/
theorem scalar_drops (E k1 k2 k3 s : R) (h : E^2 = k1^2+k2^2+k3^2+s) :
    3*(proj E k1 k2 k3 s 0 1^2 + proj E k1 k2 k3 s 0 2^2 + proj E k1 k2 k3 s 0 3^2)
      - 2*proj E k1 k2 k3 s 0 0^2
      - proj E k1 k2 k3 s 0 0*(proj E k1 k2 k3 s 1 1 + proj E k1 k2 k3 s 2 2
          + proj E k1 k2 k3 s 3 3) = 0
    ∧ k2*proj E k1 k2 k3 s 0 3 - k3*proj E k1 k2 k3 s 0 2 = 0 := by
  simp only [proj, mom, metric]
  constructor <;> grind
#print axioms scalar_drops

/-- (14) tested on every power law f = t^(-p), T = 1, with I = 1/(p-8), Z = 1, tau = p. -/
theorem power_laws (p I : R) (h : I*(p-8) = 1) :
    p*(p+1)*I = 72*I + 9 + p ∧
    (100 - 20*p + p*(p+1))*I = 12*I + p - 11 := by
  constructor <;> grind
#print axioms power_laws

/-! ### Orbits of the exchange, for a list of any length -/
structure Orbit (R : Type) where
  l : R   -- weight of the configuration
  r : R   -- weight of its partner
  x : R   -- A1 there, A2 at the partner
  y : R   -- A2 there, A1 at the partner
  w : R   -- the common train factor
  d : R   -- tanh(Delta/2) there, minus it at the partner

/-- Weighted sum over both members of every orbit. -/
def total (f g : Orbit R → R) : List (Orbit R) → R
  | [] => 0
  | o :: os => (o.l * f o + o.r * g o) + total f g os

theorem total_congr (f g f' g' : Orbit R → R) (L : List (Orbit R))
    (h : ∀ o, o ∈ L → o.l * f o + o.r * g o = o.l * f' o + o.r * g' o) :
    total f g L = total f' g' L := by
  induction L with
  | nil => rfl
  | cons o os ih =>
    simp only [total]
    rw [h o (by simp), ih (fun q hq => h q (by simp [hq]))]
#print axioms total_congr

/-- (10): E[P K] = E[P d K], for every finite list of orbits. -/
theorem orbit_response (L : List (Orbit R))
    (h : ∀ o, o ∈ L → o.d*(o.l+o.r) = o.l-o.r) :
    total (fun o => o.w*(o.x-o.y)) (fun o => o.w*(o.y-o.x)) L
      = total (fun o => o.d*(o.w*(o.x-o.y))) (fun o => -o.d*(o.w*(o.y-o.x))) L := by
  apply total_congr
  intro o ho
  have e := h o ho
  grind
#print axioms orbit_response

/-- E d = E d^2, for every finite list of orbits. -/
theorem orbit_mean (L : List (Orbit R))
    (h : ∀ o, o ∈ L → o.d*(o.l+o.r) = o.l-o.r) :
    total (fun o => o.d) (fun o => -o.d) L
      = total (fun o => o.d^2) (fun o => (-o.d)^2) L := by
  apply total_congr
  intro o ho
  have e := h o ho
  grind
#print axioms orbit_mean

theorem total_linear (f g f' g' : Orbit R → R) (c : R) (L : List (Orbit R)) :
    total (fun o => f o - c * f' o) (fun o => g o - c * g' o) L
      = total f g L - c * total f' g' L := by
  induction L with
  | nil => simp only [total]; grind
  | cons o os ih => simp only [total]; rw [ih]; grind
#print axioms total_linear

/-- (17): the centered response is omega times the whole response, omega = 1 - E d^2. -/
theorem centered_response (L : List (Orbit R)) (m e : R)
    (h : ∀ o, o ∈ L → o.d*(o.l+o.r) = o.l-o.r)
    (hm : total (fun o => o.w*(o.x-o.y)) (fun o => o.w*(o.y-o.x)) L = m)
    (he : total (fun o => o.d^2) (fun o => (-o.d)^2) L = e) :
    total (fun o => o.d*(o.w*(o.x-o.y)) - total (fun o => o.d) (fun o => -o.d) L * (o.w*(o.x-o.y)))
          (fun o => -o.d*(o.w*(o.y-o.x)) - total (fun o => o.d) (fun o => -o.d) L * (o.w*(o.y-o.x))) L
      = (1-e)*m := by
  rw [total_linear, ← orbit_response L h, orbit_mean L h, hm, he]
  grind
#print axioms centered_response

/-- The example of INPUT:302 at one cut, any u, v and any bias d0 with inverse i0. -/
theorem biased_sign (u v d0 i0 c : R) (hc : 2*c = 1) (hi : i0*d0 = 1) :
    let up := c*(1+d0); let dn := c*(1-d0)
    let a := c*(u+v+i0*(u-v)); let b := c*(u+v-i0*(u-v))
    up*a + dn*b = u ∧ up*b + dn*a = v ∧
    up*(d0*(a-b)) + dn*(-d0*(b-a)) = u - v ∧
    up*d0 + dn*(-d0) = d0^2 ∧ d0*(up+dn) = up-dn := by
  dsimp
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> grind
#print axioms biased_sign
end Ring

/-! ### Finite sums in an ordered ring -/
section Order
variable {R : Type} [CommRing R] [LE R] [LT R] [IsLinearOrder R]
  [LawfulOrderLT R] [OrderedRing R]

def sum (f : Nat → R) : Nat → R
  | 0 => 0
  | n+1 => sum f n + f n

theorem sum_mono (f : Nat → R) (h : ∀ j, 0 ≤ f j) (n k : Nat) : sum f n ≤ sum f (n+k) := by
  induction k with
  | zero => simp only [Nat.add_zero]; grind
  | succ k ih =>
    have e : sum f (n+(k+1)) = sum f (n+k) + f (n+k) := rfl
    have p := h (n+k)
    grind
#print axioms sum_mono

/-- (5), full finite form: each octave supremum is paid by two neighbouring octaves. -/
theorem octave_sum (z F B : Nat → R) (hF : ∀ j, 0 ≤ F j)
    (hz : ∀ j, z j ≤ F j + F (j+1)) (hB : ∀ j, F j ≤ B j - B (j+1)) (n : Nat) :
    sum z n ≤ 2*(B 0 - B (n+1)) := by
  have key : ∀ n, sum z n ≤ 2*(B 0 - B (n+1)) - F 0 - F n := by
    intro n
    induction n with
    | zero =>
      have e : sum z 0 = 0 := rfl
      have := hB 0
      grind
    | succ n ih =>
      have e : sum z (n+1) = sum z n + z n := rfl
      have h1 := hz n
      have h2 := hB (n+1)
      grind
  have a := key n
  have b := hF 0
  have c := hF n
  grind
#print axioms octave_sum

omit [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R] in
theorem sum_split (f : Nat → R) (a b : Nat) :
    sum f (a+b) = sum f a + sum (fun i => f (a+i)) b := by
  induction b with
  | zero => simp only [Nat.add_zero, sum]; grind
  | succ b ih =>
    have e : sum f (a+(b+1)) = sum f (a+b) + f (a+b) := rfl
    have e2 : sum (fun i => f (a+i)) (b+1) = sum (fun i => f (a+i)) b + f (a+b) := rfl
    rw [e, e2, ih]; grind
#print axioms sum_split

theorem sum_blocks (f : Nat → R) (h q : Nat) :
    sum (fun r => sum (fun i => f (r*h+i)) h) q = sum f (q*h) := by
  induction q with
  | zero => simp only [Nat.zero_mul, sum]
  | succ q ih =>
    have e : sum (fun r => sum (fun i => f (r*h+i)) h) (q+1)
        = sum (fun r => sum (fun i => f (r*h+i)) h) q + sum (fun i => f (q*h+i)) h := rfl
    rw [e, ih, Nat.succ_mul, sum_split]
#print axioms sum_blocks

theorem least_index (g : Nat → R) (q : Nat) : ∃ r, r < q+1 ∧ ∀ i, i < q+1 → g r ≤ g i := by
  induction q with
  | zero =>
    refine ⟨0, by omega, ?_⟩
    intro i hi
    have : i = 0 := by omega
    subst this
    grind
  | succ q ih =>
    obtain ⟨r, hr, hm⟩ := ih
    by_cases c : g r ≤ g (q+1)
    · refine ⟨r, by omega, ?_⟩
      intro i hi
      by_cases e : i = q+1
      · subst e; exact c
      · exact hm i (by omega)
    · refine ⟨q+1, by omega, ?_⟩
      intro i hi
      by_cases e : i = q+1
      · subst e; grind
      · have := hm i (by omega)
        grind
#print axioms least_index

theorem copies_le (g : Nat → R) (c : R) (q : Nat) (h : ∀ i, i < q → c ≤ g i) :
    sum (fun _ => c) q ≤ sum g q := by
  induction q with
  | zero => simp only [sum]; grind
  | succ q ih =>
    have a := ih (fun i hi => h i (by omega))
    have b := h q (by omega)
    have e : sum (fun _ => c) (q+1) = sum (fun _ => c) q + c := rfl
    have e2 : sum g (q+1) = sum g q + g q := rfl
    grind
#print axioms copies_le

theorem term_le (f : Nat → R) (h : ∀ j, 0 ≤ f j) (n i : Nat) (hi : i < n) : f i ≤ sum f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    have e : sum f (n+1) = sum f n + f n := rfl
    have z0 : (0 : R) ≤ sum f n := by
      have := sum_mono f h 0 n
      simp only [Nat.zero_add] at this
      exact this
    by_cases c : i = n
    · subst c; grind
    · have := ih (by omega)
      have := h n
      grind
#print axioms term_le

/-- (6), full finite form. Among n octaves some run of h consecutive ones has
    (floor (n/h) copies of) every one of its readings below the total. -/
theorem quiet_run (z : Nat → R) (hz : ∀ j, 0 ≤ z j) (n h : Nat) (h1 : 1 ≤ h) (hn : h ≤ n) :
    ∃ r, r*h + h ≤ n ∧ ∀ i, i < h → sum (fun _ => z (r*h+i)) (n/h) ≤ sum z n := by
  have qpos : 0 < n/h := Nat.div_pos hn h1
  obtain ⟨q, hq⟩ : ∃ q, n/h = q+1 := ⟨n/h-1, by omega⟩
  have hle : (n/h)*h ≤ n := Nat.div_mul_le_self n h
  let g : Nat → R := fun r => sum (fun i => z (r*h+i)) h
  obtain ⟨r, hr, hm⟩ := least_index g q
  have fit : r*h + h ≤ n := by
    have : (r+1)*h ≤ (n/h)*h := Nat.mul_le_mul_right h (by omega)
    rw [Nat.succ_mul] at this
    omega
  refine ⟨r, fit, ?_⟩
  intro i hi
  have t : z (r*h+i) ≤ g r := term_le (fun i => z (r*h+i)) (fun _ => hz _) h i hi
  have c := copies_le g (z (r*h+i)) (n/h) (by
    intro k hk
    have := hm k (by omega)
    grind)
  have bl : sum g (n/h) = sum z ((n/h)*h) := sum_blocks z h (n/h)
  obtain ⟨k, hk⟩ : ∃ k, n = (n/h)*h + k := ⟨n-(n/h)*h, by omega⟩
  have mo := sum_mono z hz ((n/h)*h) k
  rw [← hk] at mo
  grind
#print axioms quiet_run

/-- (7), full finite form with w = 1/g: bounded total and divergent weights force
    z_j < c w_j at arbitrarily late j, for every c > 0. -/
theorem late_gain (z w : Nat → R) (S c : R) (hc : 0 < c) (hz : ∀ j, 0 ≤ z j)
    (hw : ∀ j, 0 ≤ w j) (hS : ∀ N, sum z N ≤ S) (hd : ∀ K, ∃ N, K < c * sum w N) :
    ∀ M, ∃ j, M ≤ j ∧ z j < c * w j := by
  intro M
  refine Classical.byContradiction ?_
  intro no
  have all : ∀ j, M ≤ j → c * w j ≤ z j := by
    intro j hj
    by_cases c0 : z j < c * w j
    · exact absurd ⟨j, hj, c0⟩ no
    · grind
  have grow : ∀ k, c * sum w (M+k) - c * sum w M ≤ sum z (M+k) - sum z M := by
    intro k
    induction k with
    | zero => simp only [Nat.add_zero]; grind
    | succ k ih =>
      have e : sum w (M+(k+1)) = sum w (M+k) + w (M+k) := rfl
      have e2 : sum z (M+(k+1)) = sum z (M+k) + z (M+k) := rfl
      have p := all (M+k) (by omega)
      rw [e, e2]
      grind
  obtain ⟨N, hN⟩ := hd (S + c * sum w M)
  have s0 : (0 : R) ≤ sum z M := by
    have := sum_mono z hz 0 M
    simp only [Nat.zero_add] at this
    exact this
  by_cases cs : M ≤ N
  · obtain ⟨k, hk⟩ : ∃ k, N = M+k := ⟨N-M, by omega⟩
    subst hk
    have a := grow k
    have b := hS (M+k)
    grind
  · obtain ⟨k, hk⟩ : ∃ k, M = N+k := ⟨M-N, by omega⟩
    have a := sum_mono w hw N k
    rw [← hk] at a
    have S0 : (0 : R) ≤ S := by
      have e : sum z 0 = 0 := rfl
      have := hS 0
      grind
    have b : 0 ≤ c * (sum w M - sum w N) :=
      OrderedRing.mul_nonneg (by grind) (by grind)
    grind
#print axioms late_gain

/-- Number of marked indices below N. -/
def count (b : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => count b n + b n

/-- The index count in (16): costs e_i >= 0 with 2 sum e_i <= N L, L > 0.
    Then at most half of the N indices have e_i > L. -/
theorem half_good (e : Nat → R) (b : Nat → Nat) (L : R) (N : Nat) (hL : 0 < L)
    (he : ∀ i, 0 ≤ e i) (hb : ∀ i, b i = 0 ∨ (b i = 1 ∧ L < e i))
    (h : 2 * sum e N ≤ sum (fun _ => L) N) : 2 * count b N ≤ N := by
  have key : ∀ n, sum (fun _ => L) (count b n) ≤ sum e n := by
    intro n
    induction n with
    | zero => simp only [count, sum]; grind
    | succ n ih =>
      have s1 : sum e (n+1) = sum e n + e n := rfl
      have c1 : count b (n+1) = count b n + b n := rfl
      rcases hb n with h0 | ⟨h1, h2⟩
      · rw [c1, h0, Nat.add_zero, s1]
        have := he n
        grind
      · have c2 : sum (fun _ => L) (count b n + 1) = sum (fun _ => L) (count b n) + L := rfl
        rw [c1, h1, c2, s1]
        grind
  refine Classical.byContradiction ?_
  intro no
  obtain ⟨k, hk⟩ : ∃ k, count b N + count b N = N + (k+1) :=
    ⟨count b N + count b N - N - 1, by omega⟩
  have a1 := sum_split (fun _ => L) (count b N) (count b N)
  have a2 := sum_split (fun _ => L) N (k+1)
  rw [hk] at a1
  have p1 : L ≤ sum (fun _ => L) (k+1) := term_le (fun _ => L) (fun _ => by grind) (k+1) 0 (by omega)
  have kN := key N
  grind
#print axioms half_good

/-- (20) is equivalent to 2<p+,p-> >= theta (|p+|^2+|p-|^2), for theta > 0 (cleared by theta^2). -/
theorem criterion (p q d t : R) (ht : 0 < t) :
    t^2*q - 2*t*d + p ≤ (1-t^2)*p ↔ t*(p+q) ≤ 2*d := by
  constructor
  · intro h
    by_cases c : t*(p+q) ≤ 2*d
    · exact c
    · have pos : 0 < t*(t*(p+q) - 2*d) := OrderedRing.mul_pos ht (by grind)
      grind
  · intro h
    have pos : 0 ≤ t*(2*d - t*(p+q)) := OrderedRing.mul_nonneg (by grind) (by grind)
    grind
#print axioms criterion
end Order

/-- floor(n/h) >= n/(2h) when 1 <= h <= n. -/
theorem half_runs (n h : Nat) (h1 : 1 ≤ h) (hn : h ≤ n) : n ≤ 2*(h*(n/h)) := by
  have e := Nat.div_add_mod n h
  have m := Nat.mod_lt n h1
  have q : h*1 ≤ h*(n/h) := Nat.mul_le_mul_left h (Nat.div_pos hn h1)
  omega
#print axioms half_runs

/-! ### A complete finite model of INPUT:302 (three cuts, a sign, a reflected sign) -/
def cuts (b a2 : Rat) : List (Rat × Rat × Rat) :=
  [(1/4, 2, 2*b), (a2-b*b, 0, 1), (3/4-(a2-b*b), 0, 0)]

/-- Expectation over cut, sign and reflected sign, both signs of bias d0. -/
def expect (b a2 d0 : Rat) (f : Rat → Rat → Rat → Rat → Rat) : Rat :=
  ((cuts b a2).map fun (w, u, v) =>
    ([(1:Rat), -1].map fun e => ([(1:Rat), -1].map fun e' =>
      w*((1+e*d0)/2)*((1+e'*d0)/2)*f u v e e').sum).sum).sum

def mark (d0 s u v e : Rat) : Rat := ((u+v) + s*e*(u-v)/d0)/2

/-- Both marks, all three products of (9), the signed response (10), the uniform action
    bound of (16), and the verdict on (20) with lambda = 2; bias 1/2. -/
def modelOK (b a2 : Rat) (sameAsRadiation : Bool) : Bool :=
  let d0 : Rat := 1/2
  let E := expect b a2 d0
  let A := mark d0
  let D := E fun u v e e' => (A 1 u v e + A (-1) u v e) * (e'*d0*(A 1 u v e' - A (-1) u v e'))
  let S := E fun u v e e' => A 1 u v e * A 1 u v e' + A (-1) u v e * A (-1) u v e'
  (cuts b a2).all (fun c => decide (0 < c.1)) &&
  E (fun _ _ _ _ => 1) == 1 &&
  E (fun u v e e' => A 1 u v e * A 1 u v e') == 1 &&
  E (fun u v e e' => A 1 u v e * A (-1) u v e') == b &&
  E (fun u v e e' => A (-1) u v e * A (-1) u v e') == a2 &&
  D == 1 - a2 && S == 1 + a2 &&
  E (fun _ _ e _ => 1 - (e*d0)*(e*d0)) == 3/4 &&
  (if sameAsRadiation then D * 1025 == 1023 * S else decide (D * 1025 < 1023 * S))

/-- Pure radiation, pair t^(-10): every requirement holds and the gain is exactly zero. -/
theorem model_radiation : modelOK ((2/3)^10) ((1/2)^10) true = true := by decide +kernel
#print axioms model_radiation

/-- Density s^(-1/2), pair t^(-9): the same requirements hold and the sign is wrong. -/
theorem model_wrong_sign : modelOK ((2/3)^9) ((1/2)^9) false = true := by decide +kernel
#print axioms model_wrong_sign

/-- Controls: the tests above can fail. A wrong verdict flag fails both ways, and an
    inadmissible Gram matrix (b^2 > a2) fails. -/
theorem model_controls :
    modelOK ((2/3)^10) ((1/2)^10) false = false ∧ modelOK ((2/3)^9) ((1/2)^9) true = false ∧
    modelOK (1/2) (1/8) true = false := by decide +kernel
#print axioms model_controls

/-! ### The filter of (21) as explicit integer polynomials, lowest degree first -/
def padd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a::p, b::q => (a+b) :: padd p q

def pscale (c : Int) (p : List Int) : List Int := p.map (c * ·)

/-- T_k(2x-1) and T_{k+1}(2x-1). -/
def cheb : Nat → List Int × List Int
  | 0 => ([1], [-1, 2])
  | k+1 => let (a, b) := cheb k
           (b, padd (padd (0 :: pscale 4 b) (pscale (-2) b)) (pscale (-1) a))

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => choose n k + choose n (k+1)

/-- 4^J P_{J,n} -/
def filt (J : Nat) : Nat → List Int
  | 0 => pscale (choose (2*J) J) [1]
  | n+1 => padd (filt J n) (pscale (2 * choose (2*J) (J+n+1)) (cheb (n+1)).1)

def l1 (p : List Int) : Nat := (p.map Int.natAbs).sum

def valueAt (x : Int) (p : List Int) : Int := p.foldr (fun a r => a + x*r) 0

/-- The full binomial sum is x^J, coefficient by coefficient, for J = 1..9. -/
theorem filter_full : ∀ J : Fin 9,
    filt (J.val+1) (J.val+1) = List.replicate (J.val+1) 0 ++ [4^(J.val+1)] := by decide +kernel
#print axioms filter_full

/-- Control: a truncated filter is not x^J. -/
theorem filter_control : filt 3 2 ≠ [0, 0, 0, 64] ∧ filt 3 3 = [0, 0, 0, 64] := by decide +kernel
#print axioms filter_control

/-- Coefficient norm of T_k(2x-1): equal to T_k(3) = |T_k(2(-1)-1)| and at most 7^k, k = 0..14. -/
theorem cheb_norm : ∀ k : Fin 15,
    ((l1 (cheb k.val).1 : Int) = (valueAt (-1) (cheb k.val).1).natAbs) ∧
    l1 (cheb k.val).1 ≤ 7^k.val := by decide +kernel
#print axioms cheb_norm

/-- Truncated filters: norm at most 7^n 4^J (J = 1..8, all n <= J). -/
theorem filter_norm : ∀ J : Fin 8, ∀ n : Fin 9, n.val ≤ J.val+1 →
    l1 (filt (J.val+1) n.val) ≤ 7^n.val * 4^(J.val+1) := by decide +kernel
#print axioms filter_norm

/-! ### The Mellin transform of the kernel at integers, G(n)/pi = (15/8)(n-1)!(n+2)! -/
def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

/-- 7*9*...*(2n+5) -/
def odd7 : Nat → Nat
  | 0 => 1
  | n+1 => odd7 n * (2*n+7)

/-- From the Beta integral and int q^(2n+5) e^(-2q) dq; n = 1..12, denominators cleared. -/
theorem mellin_integers : ∀ k : Fin 12, let n := k.val+1
    2 * fact (n-1) * 2^n * fact (2*n+5) * 8
      = 15 * fact (n-1) * fact (n+2) * 2^(2*n+6) * odd7 n := by decide +kernel
#print axioms mellin_integers

/-- A = G(2)/3 = 15 pi, and the constants used in (5), (13), (18), (20). -/
theorem constants :
    15 * fact 1 * fact 4 = 8 * (3*15) ∧ 2 * 2^8 = 2^9 ∧ (2*2^4)^2 = 2^2 * 2^8 ∧
    5 * 2 * 2^8 = 10 * 2^8 ∧ (511:Nat) * 1025 < 1023 * 513 ∧ (63:Nat) * 1025 < 1023 * 65 := by
  decide
#print axioms constants

/-! ### INPUT:284: the one-step bound alone does not give (8) -/
/-- X_j = 16^j has X_{j+1} = 2^4 X_j, the worst case allowed by d >= (2^6-1)/(2^6+1);
    its terms X_j/4^j are 4^j. -/
theorem one_step_only (j : Nat) : 16^j = 4^j * 4^j ∧ 16^(j+1) = 2^4 * 16^j ∧ 1 ≤ 4^j := by
  refine ⟨?_, ?_, Nat.one_le_pow _ _ (by omega)⟩
  · rw [← Nat.mul_pow]
  · rw [Nat.pow_succ, Nat.mul_comm]
#print axioms one_step_only

/-! ### Support for my own argument C2 (Laguerre), l = 0..9 -/
/-- sum_j C(l,j)(-1)^j (1+r)^(l-j) = r^l, as integer polynomials in r. -/
def onePlus : Nat → List Int
  | 0 => [1]
  | n+1 => padd (onePlus n) (0 :: onePlus n)

def lag (l : Nat) : List Int :=
  (List.range (l+1)).foldl
    (fun acc j => padd acc (pscale ((-1)^j * choose l j) (onePlus (l-j)))) []

theorem laguerre_moment : ∀ l : Fin 10,
    lag l.val = List.replicate l.val 0 ++ [1] := by decide +kernel
#print axioms laguerre_moment

/-- int L_l(v)^2 e^(-v) dv = 1, l = 0..9. -/
def lagNorm (l : Nat) : Rat :=
  ((List.range (l+1)).map fun i => ((List.range (l+1)).map fun j =>
    ((-1)^(i+j) * (choose l i * choose l j * fact (i+j) : Nat) : Rat) / (fact i * fact j : Nat)).sum).sum

theorem laguerre_norm : ∀ l : Fin 10, lagNorm l.val = 1 := by decide +kernel
#print axioms laguerre_norm

end Check2575

import Std
/-! Check 0 of row 2558 (FINISH row 2559), own file A. Rational algebra only.
No statement here is about a measure, a spectrum, a limit or Yang-Mills. No native_decide, no sorry. -/
namespace CheckA

theorem sq (a : Rat) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Rat.mul_nonneg h h
  · have hc := Rat.mul_nonneg (show 0 ≤ -a by grind) (show 0 ≤ -a by grind)
    grind
#print axioms sq

/-! ### (14): Cauchy-Schwarz for the weights themselves, by a route other than the author's shifted square -/
def m0 : List (Rat × Rat) → Rat | [] => 0 | (_,q)::t => q + m0 t
def m1 : List (Rat × Rat) → Rat | [] => 0 | (k,q)::t => k*q + m1 t
def m2 : List (Rat × Rat) → Rat | [] => 0 | (k,q)::t => k*k*q + m2 t

/-- one step: if B^2 ≤ A C with A, C ≥ 0 then 2 k B ≤ k^2 A + C -/
theorem amgm (A B C k : Rat) (hA : 0 ≤ A) (hC : 0 ≤ C) (h : B*B ≤ A*C) : 2*k*B ≤ k*k*A + C := by
  by_cases h0 : A = 0
  · subst h0
    have hB : B = 0 := by
      by_cases hb : B = 0
      · exact hb
      · exfalso
        have h1 : 0 < B*B := by
          have := sq B
          have hne : B*B ≠ 0 := by
            intro hz; rcases Rat.mul_eq_zero.mp hz with h | h <;> exact hb h
          grind
        grind
    subst hB; grind
  · have hp : 0 < A := by grind
    have h1 := sq (A*k - B)
    have h2 : A*(2*k*B) ≤ A*(k*k*A + C) := by grind
    exact Rat.le_of_mul_le_mul_left h2 hp
#print axioms amgm

theorem cs (l : List (Rat × Rat)) (h : ∀ p ∈ l, 0 ≤ p.2) :
    0 ≤ m0 l ∧ 0 ≤ m2 l ∧ m1 l * m1 l ≤ m0 l * m2 l := by
  induction l with
  | nil => simp only [m0, m1, m2]; grind
  | cons p t ih =>
    rcases p with ⟨k,q⟩
    have hq : 0 ≤ q := h (k,q) (by simp)
    obtain ⟨a, c, b⟩ := ih (fun p hp => h p (by simp [hp]))
    have hk := Rat.mul_nonneg (sq k) hq
    have ha := Rat.mul_nonneg hq (show 0 ≤ k*k*m0 t + m2 t - 2*k*m1 t by
      have := amgm _ _ _ k a c b; grind)
    refine ⟨by simp only [m0]; grind, by simp only [m2]; grind, ?_⟩
    simp only [m0, m1, m2]; grind
#print axioms cs

/-- the finite-degree price: degrees at most K cost at most K U -/
theorem trunc (K : Rat) (l : List (Rat × Rat)) (h : ∀ p ∈ l, 0 ≤ p.2 ∧ p.1 ≤ K) : m1 l ≤ K * m0 l := by
  induction l with
  | nil => simp only [m0, m1]; grind
  | cons p t ih =>
    rcases p with ⟨k,q⟩
    have h1 := h (k,q) (by simp)
    have h2 := ih (fun p hp => h p (by simp [hp]))
    have h3 := Rat.mul_nonneg h1.1 (show 0 ≤ K - k by grind)
    simp only [m0, m1]; grind
#print axioms trunc

/-! ### (2) from I^2 ≤ U (I+J), without the case I = 0 being excluded -/
theorem window (U I J M lam H d na first last : Rat) (hI : 0 ≤ I) (hU : 0 ≤ U) (hM : 0 ≤ M) (hl : 0 ≤ lam)
    (c : I*I ≤ U*(I+J)) (bJ : J ≤ M*I) (r : lam*H ≤ I) (area : na*last ≤ H)
    (loss : U ≤ d*(first-last)) : (d*(1+M) + na*lam)*last ≤ d*(1+M)*first := by
  have a1 : I ≤ (1+M)*U := by
    by_cases h0 : I = 0
    · subst h0; have := Rat.mul_nonneg (show 0 ≤ 1+M by grind) hU; grind
    · have hp : 0 < I := by grind
      have h1 := Rat.mul_nonneg hU (show 0 ≤ M*I - J by grind)
      have h2 : I*I ≤ I*((1+M)*U) := by grind
      exact Rat.le_of_mul_le_mul_left h2 hp
  have a2 := Rat.mul_nonneg hl (show 0 ≤ H - na*last by grind)
  have a3 := Rat.mul_nonneg (show 0 ≤ 1+M by grind) (show 0 ≤ d*(first-last) - U by grind)
  grind
#print axioms window

/-! ### 5.6, finite stage: only the NUMBER of good windows enters -/
def count (good : Nat → Bool) : Nat → Nat | 0 => 0 | N+1 => count good N + (if good N then 1 else 0)

theorem decay (S : Nat → Rat) (good : Nat → Bool) (D : Rat) (hD : 0 ≤ D)
    (mono : ∀ h, S (h+1) ≤ S h) (gd : ∀ h, good h = true → D * S (h+1) ≤ S h) (N : Nat) :
    D^(count good N) * S N ≤ S 0 := by
  induction N with
  | zero => simp only [count, Rat.pow_zero]; grind
  | succ N ih =>
    have pn : 0 ≤ D^(count good N) := Rat.pow_nonneg hD
    by_cases h : good N = true
    · have h1 := Rat.mul_nonneg pn (show 0 ≤ S N - D * S (N+1) by have := gd N h; grind)
      have e : count good (N+1) = count good N + 1 := by simp [count, h]
      rw [e, Rat.pow_succ]; grind
    · have h1 := Rat.mul_nonneg pn (show 0 ≤ S N - S (N+1) by have := mono N; grind)
      have e : count good (N+1) = count good N := by simp [count, h]
      rw [e]; grind
#print axioms decay

/-! ### 5.4: the actual polynomial. The author's file bounds the recursion `box`; the comparison of the
recursion with a coefficient list, the range of the polynomial on the support, its lowest degree and its closed form are done here. -/
abbrev Poly := List Rat
/-- absolute value, spelled out -/
def ab (x : Rat) : Rat := if 0 ≤ x then x else -x
def ev (x : Rat) : Poly → Rat | [] => 0 | c::p => c + x*ev x p
def l1 : Poly → Rat | [] => 0 | c::p => ab c + l1 p
def smul (a : Rat) : Poly → Poly | [] => [] | c::p => (a*c) :: smul a p
def add : Poly → Poly → Poly | [], q => q | p, [] => p | c::p, d::q => (c+d) :: add p q
def X (p : Poly) : Poly := 0 :: p

/-- k successes needed, at most l failures, success x/rho = a x -/
def poly (a : Rat) : Nat → Nat → Poly
  | 0, _ => [1]
  | k+1, 0 => X (smul a (poly a k 0))
  | k+1, l+1 => add (X (smul a (poly a k (l+1)))) (add (poly a (k+1) l) (X (smul (-a) (poly a (k+1) l))))

theorem ev_smul (a x : Rat) (p : Poly) : ev x (smul a p) = a * ev x p := by
  induction p with
  | nil => simp only [smul, ev]; grind
  | cons c p ih => simp only [smul, ev, ih]; grind
#print axioms ev_smul
theorem ev_add (x : Rat) (p q : Poly) : ev x (add p q) = ev x p + ev x q := by
  induction p generalizing q with
  | nil => simp only [add, ev]; grind
  | cons c p ih =>
    cases q with
    | nil => simp only [add, ev]; grind
    | cons d q => simp only [add, ev, ih]; grind
#print axioms ev_add
theorem abs_le (u v : Rat) : ab (u+v) ≤ ab u + ab v := by
  unfold ab; grind
#print axioms abs_le
theorem abs_mul' (u v : Rat) : ab (u*v) = ab u * ab v := by
  by_cases hu : 0 ≤ u <;> by_cases hv : 0 ≤ v
  · have := Rat.mul_nonneg hu hv; unfold ab; grind
  · have := Rat.mul_nonneg hu (show 0 ≤ -v by grind); unfold ab; grind
  · have := Rat.mul_nonneg (show 0 ≤ -u by grind) hv; unfold ab; grind
  · have := Rat.mul_nonneg (show 0 ≤ -u by grind) (show 0 ≤ -v by grind); unfold ab; grind
#print axioms abs_mul'
theorem l1_smul (a : Rat) (p : Poly) : l1 (smul a p) = ab a * l1 p := by
  induction p with
  | nil => simp only [smul, l1]; grind
  | cons c p ih => simp only [smul, l1, ih, abs_mul']; grind
#print axioms l1_smul
theorem l1_add (p q : Poly) : l1 (add p q) ≤ l1 p + l1 q := by
  induction p generalizing q with
  | nil => simp only [add, l1]; grind
  | cons c p ih =>
    cases q with
    | nil => simp only [add, l1]; grind
    | cons d q => have := ih q; have := abs_le c d; simp only [add, l1]; grind
#print axioms l1_add
theorem l1_X (p : Poly) : l1 (X p) = l1 p := by simp only [X, l1, ab]; grind
#print axioms l1_X
theorem pow_le_one (z : Rat) (hz : 0 ≤ z) (hz1 : z ≤ 1) (l : Nat) : z^l ≤ 1 := by
  induction l with
  | zero => simp
  | succ l ih =>
    have h1 := Rat.mul_nonneg hz (show 0 ≤ 1 - z^l from (Rat.le_iff_sub_nonneg _ _).mp ih)
    rw [Rat.pow_succ]; grind
#print axioms pow_le_one

/-- (9) for the actual coefficient list: a = 1/rho, b = 1 + 1/rho, v = 1 - b z -/
theorem price (a z : Rat) (ha : 0 ≤ a) (hz : 0 ≤ z) (hz1 : z ≤ 1) (hv : 0 ≤ 1-(1+a)*z) (k l : Nat) :
    l1 (poly a k l) * z^l * (1-(1+a)*z)^k ≤ a^k := by
  have bz : 0 ≤ (1+a)*z := Rat.mul_nonneg (by grind) hz
  have aa : ab a = a := by unfold ab; grind
  have na : ab (-a) = a := by unfold ab; grind
  induction k generalizing l with
  | zero =>
    have o : l1 (poly a 0 l) = 1 := by simp only [poly, l1, ab]; grind
    have p := pow_le_one z hz hz1 l
    rw [o, Rat.pow_zero, Rat.pow_zero]; grind
  | succ k ih =>
    have pa : 0 ≤ a^k := Rat.pow_nonneg ha
    have pv : 0 ≤ (1-(1+a)*z)^k := Rat.pow_nonneg hv
    induction l with
    | zero =>
      have h0 := ih 0
      have e : l1 (poly a (k+1) 0) = a * l1 (poly a k 0) := by simp only [poly, l1_X, l1_smul, aa]
      rw [e]
      simp only [Rat.pow_succ, Rat.pow_zero] at h0 ⊢
      have h1 := Rat.mul_nonneg (Rat.mul_nonneg ha hv) (show 0 ≤ a^k - l1 (poly a k 0) * (1-(1+a)*z)^k by grind)
      have h2 := Rat.mul_nonneg (Rat.mul_nonneg ha pa) bz
      grind
    | succ l il =>
      have e : l1 (poly a (k+1) (l+1)) ≤ a * l1 (poly a k (l+1)) + (1+a) * l1 (poly a (k+1) l) := by
        have h1 := l1_add (X (smul a (poly a k (l+1)))) (add (poly a (k+1) l) (X (smul (-a) (poly a (k+1) l))))
        have h2 := l1_add (poly a (k+1) l) (X (smul (-a) (poly a (k+1) l)))
        simp only [l1_X, l1_smul, aa, na] at h1 h2
        rw [poly]; grind
      have zl : 0 ≤ z^(l+1) := Rat.pow_nonneg hz
      have w : 0 ≤ z^(l+1) * (1-(1+a)*z)^(k+1) := Rat.mul_nonneg zl (Rat.pow_nonneg hv)
      have h1 := Rat.mul_nonneg w (show 0 ≤ a * l1 (poly a k (l+1)) + (1+a) * l1 (poly a (k+1) l) - l1 (poly a (k+1) (l+1)) by grind)
      have h2 := Rat.mul_nonneg (Rat.mul_nonneg ha hv) (show 0 ≤ a^k - l1 (poly a k (l+1)) * z^(l+1) * (1-(1+a)*z)^k by have := ih (l+1); grind)
      have h3 := Rat.mul_nonneg bz (show 0 ≤ a^(k+1) - l1 (poly a (k+1) l) * z^l * (1-(1+a)*z)^(k+1) by grind)
      simp only [Rat.pow_succ] at h1 h2 h3 ⊢
      grind
#print axioms price

theorem ev_step (a x : Rat) (k l : Nat) : ev x (poly a (k+1) (l+1))
    = (a*x) * ev x (poly a k (l+1)) + (1-a*x) * ev x (poly a (k+1) l) := by
  rw [poly]; simp only [ev_add, X, ev, ev_smul]; grind
#print axioms ev_step

/-- on the support, 0 ≤ x ≤ rho, the polynomial lies in [0,1] -/
theorem range (a x : Rat) (h0 : 0 ≤ a*x) (h1 : a*x ≤ 1) (k l : Nat) :
    0 ≤ ev x (poly a k l) ∧ ev x (poly a k l) ≤ 1 := by
  induction k generalizing l with
  | zero => simp only [poly, ev]; grind
  | succ k ih =>
    induction l with
    | zero =>
      have e : ev x (poly a (k+1) 0) = (a*x) * ev x (poly a k 0) := by simp only [poly, X, ev, ev_smul]; grind
      have := ih 0
      have p1 := Rat.mul_nonneg h0 this.1
      have p2 := Rat.mul_nonneg h0 (show 0 ≤ 1 - ev x (poly a k 0) by grind)
      rw [e]; grind
    | succ l il =>
      have t := ih (l+1)
      have p1 := Rat.mul_nonneg h0 t.1
      have p2 := Rat.mul_nonneg h0 (show 0 ≤ 1 - ev x (poly a k (l+1)) by grind)
      have p3 := Rat.mul_nonneg (show 0 ≤ 1-a*x by grind) il.1
      have p4 := Rat.mul_nonneg (show 0 ≤ 1-a*x by grind) (show 0 ≤ 1 - ev x (poly a (k+1) l) by grind)
      rw [ev_step]; grind
#print axioms range

/-- mc k j = C(k+j-1, j), by Pascal's rule, with mc 0 j = 1 if j = 0 and 0 otherwise -/
def row (prev : Nat → Nat) : Nat → Nat | 0 => 1 | j+1 => prev (j+1) + row prev j
def mc0 : Nat → Nat | 0 => 1 | _+1 => 0
def mc : Nat → Nat → Nat | 0 => mc0 | k+1 => row (mc k)
def tail (s : Rat) (k : Nat) : Nat → Rat | 0 => 1 | l+1 => tail s k l + (mc k (l+1) : Rat) * s^(l+1)

theorem mc_zero (k : Nat) : mc k 0 = 1 := by cases k <;> rfl
#print axioms mc_zero
theorem tail_zero (s : Rat) (l : Nat) : tail s 0 l = 1 := by
  induction l with
  | zero => rfl
  | succ l ih => simp only [tail, mc, mc0, ih]; grind
#print axioms tail_zero
theorem mc_step (k j : Nat) : mc (k+1) (j+1) = mc k (j+1) + mc (k+1) j := rfl
#print axioms mc_step
theorem tail_step (s : Rat) (k l : Nat) : tail s (k+1) (l+1) = tail s k (l+1) + s * tail s (k+1) l := by
  induction l with
  | zero =>
    have e : mc (k+1) 1 = mc k 1 + 1 := by rw [mc_step, mc_zero]
    simp only [tail, Nat.zero_add, e, Rat.pow_succ, Rat.pow_zero, Rat.natCast_add]; grind
  | succ l ih =>
    have e : tail s (k+1) (l+1+1) = tail s (k+1) (l+1) + (mc (k+1) (l+1+1) : Rat) * s^(l+1+1) := rfl
    have e2 : tail s k (l+1+1) = tail s k (l+1) + (mc k (l+1+1) : Rat) * s^(l+1+1) := rfl
    have e3 : tail s (k+1) (l+1) = tail s (k+1) l + (mc (k+1) (l+1) : Rat) * s^(l+1) := rfl
    have e4 : mc (k+1) (l+1+1) = mc k (l+1+1) + mc (k+1) (l+1) := rfl
    rw [e, e2, e4, Rat.natCast_add, ih, Rat.pow_succ]
    rw [e3] at ih
    grind
#print axioms tail_step

/-- the closed form printed in 5.4: y^k sum_{j ≤ l} C(k+j-1,j) (1-y)^j at y = a x; it exhibits the factor x^k -/
theorem closed (a x : Rat) (k l : Nat) : ev x (poly a k l) = (a*x)^k * tail (1-a*x) k l := by
  induction k generalizing l with
  | zero => rw [tail_zero]; simp only [poly, ev, Rat.pow_zero]; grind
  | succ k ih =>
    induction l with
    | zero =>
      have := ih 0
      simp only [poly, X, ev, ev_smul, tail, Rat.pow_succ] at this ⊢
      rw [this]; grind
    | succ l il => rw [ev_step, ih, il, tail_step, Rat.pow_succ]; grind
#print axioms closed

/-- mc against factorials for k ≤ 7, j ≤ 7 -/
def fac : Nat → Nat | 0 => 1 | n+1 => (n+1) * fac n
theorem binom_small : ∀ k : Fin 7, ∀ j : Fin 8, mc (k.1+1) j.1 * (fac j.1 * fac k.1) = fac (k.1 + j.1) := by decide +kernel
#print axioms binom_small

/-- the low coefficients vanish: degrees below k are absent -/
def low : Nat → Poly → Bool | 0, _ => true | _+1, [] => true | n+1, c::p => (c == 0) && low n p
theorem low_smul (a : Rat) (n : Nat) (p : Poly) (h : low n p = true) : low n (smul a p) = true := by
  induction n generalizing p with
  | zero => simp only [low]
  | succ n ih =>
    cases p with
    | nil => simp only [smul, low]
    | cons c p =>
      simp only [low, Bool.and_eq_true, beq_iff_eq] at h
      simp only [smul, low, Bool.and_eq_true, beq_iff_eq]
      exact ⟨by rw [h.1]; grind, ih p h.2⟩
#print axioms low_smul
theorem low_add (n : Nat) (p q : Poly) (hp : low n p = true) (hq : low n q = true) : low n (add p q) = true := by
  induction n generalizing p q with
  | zero => simp only [low]
  | succ n ih =>
    cases p with
    | nil => simpa only [add] using hq
    | cons c p =>
      cases q with
      | nil => simpa only [add] using hp
      | cons d q =>
        simp only [low, Bool.and_eq_true, beq_iff_eq] at hp hq
        simp only [add, low, Bool.and_eq_true, beq_iff_eq]
        exact ⟨by rw [hp.1, hq.1]; grind, ih p q hp.2 hq.2⟩
#print axioms low_add
theorem low_mono (n : Nat) (p : Poly) (h : low (n+1) p = true) : low n p = true := by
  induction n generalizing p with
  | zero => simp only [low]
  | succ n ih =>
    cases p with
    | nil => simp only [low]
    | cons c p =>
      rw [low, Bool.and_eq_true] at h
      rw [low, Bool.and_eq_true]
      exact ⟨h.1, ih p h.2⟩
#print axioms low_mono
theorem low_X (n : Nat) (p : Poly) (h : low n p = true) : low (n+1) (X p) = true := by
  simp only [X, low, Bool.and_eq_true, beq_iff_eq]; exact ⟨trivial, h⟩
#print axioms low_X
theorem lowest (a : Rat) (k l : Nat) : low k (poly a k l) = true := by
  induction k generalizing l with
  | zero => simp only [low]
  | succ k ih =>
    induction l with
    | zero => rw [poly]; exact low_X _ _ (low_smul _ _ _ (ih 0))
    | succ l il =>
      rw [poly]
      refine low_add _ _ _ (low_X _ _ (low_smul _ _ _ (ih (l+1)))) (low_add _ _ _ il ?_)
      exact low_X _ _ (low_smul _ _ _ (low_mono _ _ il))
#print axioms lowest

/-! ### colors: direction and the three parities of the starting site -/
/-- one transverse step changes the parity on every even period, also across the seam -/
theorem parity_step (N x : Nat) (h : x < 2*N) : ((x+1) % (2*N)) % 2 ≠ x % 2 := by
  by_cases h1 : x+1 < 2*N
  · rw [Nat.mod_eq_of_lt h1]; omega
  · have : x+1 = 2*N := by omega
    rw [this, Nat.mod_self]; omega
#print axioms parity_step
/-- on an odd period the seam breaks it -/
theorem odd_period_fails : ((4+1) % 5) % 2 = 4 % 2 := by decide
#print axioms odd_period_fails

abbrev Site := Fin 4 × Fin 4 × Fin 4
def step (d : Fin 3) (x : Site) : Site := match d with | 0 => (x.1+1, x.2) | 1 => (x.1, x.2.1+1, x.2.2) | 2 => (x.1, x.2.1, x.2.2+1)
def color (x : Site) (d : Fin 3) : Nat := d.1 * 8 + (x.1.1 % 2) * 4 + (x.2.1.1 % 2) * 2 + x.2.2.1 % 2
/-- side 4: the four links of every spatial plaquette of a row have four different colors, all below 24 -/
theorem plaquettes : ∀ x1 x2 x3 : Fin 4, ∀ a b : Fin 3, a < b →
    ([color (x1,x2,x3) a, color (step a (x1,x2,x3)) b, color (step b (x1,x2,x3)) a, color (x1,x2,x3) b].Nodup ∧
     color (x1,x2,x3) a < 24 ∧ color (x1,x2,x3) b < 24) := by decide +kernel
#print axioms plaquettes

/-! ### 5.9: the weights p and p^2 have the same null lists, but p-mass does not control p^2-mass -/
def w1 : List (Rat × Rat) → Rat | [] => 0 | (p,m)::t => p*m + w1 t
def w2 : List (Rat × Rat) → Rat | [] => 0 | (p,m)::t => p*p*m + w2 t
theorem same_null (l : List (Rat × Rat)) (h : ∀ x ∈ l, 0 ≤ x.1 ∧ 0 ≤ x.2) : (w1 l = 0 ↔ w2 l = 0) := by
  have pos : ∀ l : List (Rat × Rat), (∀ x ∈ l, 0 ≤ x.1 ∧ 0 ≤ x.2) → 0 ≤ w1 l ∧ 0 ≤ w2 l := by
    intro l; induction l with
    | nil => intro _; simp only [w1, w2]; grind
    | cons x t ih =>
      intro h; rcases x with ⟨p,m⟩
      have h1 := h (p,m) (by simp); have h2 := ih (fun x hx => h x (by simp [hx]))
      have a := Rat.mul_nonneg h1.1 h1.2; have b := Rat.mul_nonneg (sq p) h1.2
      simp only [w1, w2]; grind
  induction l with
  | nil => simp only [w1, w2]
  | cons x t ih =>
    rcases x with ⟨p,m⟩
    have h1 := h (p,m) (by simp)
    have ht : ∀ x ∈ t, 0 ≤ x.1 ∧ 0 ≤ x.2 := fun x hx => h x (by simp [hx])
    have h2 := pos t ht; have i := ih ht
    have a := Rat.mul_nonneg h1.1 h1.2; have b := Rat.mul_nonneg (sq p) h1.2
    have key : p*m = 0 ↔ p*p*m = 0 := by
      constructor
      · intro e; have : p*p*m = p*(p*m) := by grind
        rw [this, e]; grind
      · intro e
        rcases Rat.mul_eq_zero.mp e with e | e
        · rcases Rat.mul_eq_zero.mp e with e | e <;> (rw [e]; grind)
        · rw [e]; grind
    simp only [w1, w2]
    constructor
    · intro e
      have e1 : p*m = 0 := by grind
      have e2 : w1 t = 0 := by grind
      rw [key.mp e1, i.mp e2]; grind
    · intro e
      have e1 : p*p*m = 0 := by grind
      have e2 : w2 t = 0 := by grind
      rw [key.mpr e1, i.mpr e2]; grind
#print axioms same_null
/-- singular localisation: weight n on a set of measure 1/n^2 has p^2-mass 1 and p-mass 1/n (instance n = 1000) -/
theorem singular : w2 [((1000:Rat), 1/1000000)] = 1 ∧ w1 [((1000:Rat), 1/1000000)] = 1/1000 := by decide +kernel
#print axioms singular

end CheckA

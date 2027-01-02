/-
Check 2507: independent kernel checks for the sign and counting facts used in
the derivation of check.md (Lean 4.36.0 core, no Mathlib, no native_decide,
no sorry). Own definitions throughout; `scatter` is the NOV recursion
(lean/YM/MS/Koszul*.lean) transcribed over Int with letters of an arbitrary
type and a parity map.
-/
namespace C2507

/-- sign of two parities (-1 iff both odd); own definition, same values as NOV `cross`. -/
def cr (p q : Bool) : Int := if p && q then -1 else 1

section Scatter
variable {M : Type} (p : M → Bool)

/-- parity of a word -/
def dg : List M → Bool
  | [] => false
  | x :: l => xor (p x) (dg l)

/-- NOV `scatter` transcribed over Int. -/
def scatter : List M → (List M → List M → Int) → Int
  | [], f => f [] []
  | i :: w, f => scatter w (fun l r => f (i :: l) r + cr (p i) (dg p l) * f l (i :: r))

/-- Own definition: the left-Leibniz (Koszul) product of two symbols on a word:
    (u*v)([]) = u([])v([]),  (u*v)(x::l) = ((D_x u)*v)(l) + ((sign_x u)*(D_x v))(l),
    with (D_x u)(t) = u(x::t) and (sign_x u)(t) = cr(|x|, |t|) u(t). -/
def kprod : List M → (List M → Int) → (List M → Int) → Int
  | [], u, v => u [] * v []
  | x :: l, u, v => kprod l (fun t => u (x :: t)) v
      + kprod l (fun t => cr (p x) (dg p t) * u t) (fun t => v (x :: t))

theorem scatter_add : ∀ (w : List M) (f g : List M → List M → Int),
    scatter p w (fun l r => f l r + g l r) = scatter p w f + scatter p w g := by
  intro w
  induction w with
  | nil => intro f g; rfl
  | cons i w ih =>
    intro f g
    have h : (fun l r => (f (i :: l) r + g (i :: l) r) + cr (p i) (dg p l) * (f l (i :: r) + g l (i :: r)))
        = (fun l r => (f (i :: l) r + cr (p i) (dg p l) * f l (i :: r))
            + (g (i :: l) r + cr (p i) (dg p l) * g l (i :: r))) := by
      funext l r
      rw [Int.mul_add]
      omega
    show scatter p w (fun l r => (f (i :: l) r + g (i :: l) r) + cr (p i) (dg p l) * (f l (i :: r) + g l (i :: r)))
        = scatter p w (fun l r => f (i :: l) r + cr (p i) (dg p l) * f l (i :: r))
          + scatter p w (fun l r => g (i :: l) r + cr (p i) (dg p l) * g l (i :: r))
    rw [h]
    exact ih _ _
#print axioms C2507.scatter_add

/-- NOV's scatter product is the left-Leibniz Koszul product, for every word. -/
theorem scatter_kprod : ∀ (w : List M) (u v : List M → Int),
    scatter p w (fun l r => u l * v r) = kprod p w u v := by
  intro w
  induction w with
  | nil => intro u v; rfl
  | cons x w ih =>
    intro u v
    have h : (fun l r => u (x :: l) * v r + cr (p x) (dg p l) * (u l * v (x :: r)))
        = (fun l r => (fun t => u (x :: t)) l * v r
            + (fun t => cr (p x) (dg p t) * u t) l * (fun t => v (x :: t)) r) := by
      funext l r
      show u (x :: l) * v r + cr (p x) (dg p l) * (u l * v (x :: r))
        = u (x :: l) * v r + cr (p x) (dg p l) * u l * v (x :: r)
      rw [Int.mul_assoc]
    show scatter p w (fun l r => u (x :: l) * v r + cr (p x) (dg p l) * (u l * v (x :: r)))
        = kprod p w (fun t => u (x :: t)) v
          + kprod p w (fun t => cr (p x) (dg p t) * u t) (fun t => v (x :: t))
    rw [h, scatter_add, ih, ih]
#print axioms C2507.scatter_kprod

end Scatter

/-! Sign identities (all parities, plain decide). -/

/-- Bridge sign: if the left child is even, the parity of the leftover word u equals
    the parity of the bridged slot a; then NOV's cross(|b|, deg u) is cross(|a|,|b|). -/
theorem bridge_sign : ∀ a b du : Bool, du = a → cr b du = cr a b := by decide
#print axioms C2507.bridge_sign

/-- Component exchange of a bridge: the ratio of the exchanged to the original term is
    (-1)^{|l||r| + |i||j| + |i||r| + |j||l|} = (-1)^{(|i|+|l|)(|j|+|r|)}. -/
theorem exchange_sign : ∀ i j l r : Bool,
    cr l r * cr i j * cr i r * cr j l = cr (xor i l) (xor j r) := by decide
#print axioms C2507.exchange_sign

/-- For even children (|i| = |l|, |j| = |r|) the two orders of a bulk merge are equal. -/
theorem exchange_even : ∀ i j l r : Bool, xor i l = false → xor j r = false →
    cr l r * cr i j * cr i r * cr j l = 1 := by decide
#print axioms C2507.exchange_even

/-- Orientation of a closed line: swapping the two letters of a symbol and transposing
    the graded covariance give the same sign twice. -/
theorem orientation_sign : ∀ a b : Bool, cr a b * cr a b = 1 := by decide
#print axioms C2507.orientation_sign

/-- Koszul sign for (2.2): D_y((D_x P) e^P) with P even: sign_y applied to D_x P (parity |x|). -/
theorem exp_second_sign : ∀ x y : Bool, cr y (xor x false) = cr x y := by decide
#print axioms C2507.exp_second_sign

/-! Ghost cycles: moving K_1 past the 2a-1 odd entries c_1 K_2 c_2 ... K_a c_a. -/

def oddCount : List Bool → Bool
  | [] => false
  | b :: l => xor b (oddCount l)

theorem replicate_odd : ∀ a : Nat, oddCount (List.replicate (2 * a + 1) true) = true := by
  intro a
  induction a with
  | zero => rfl
  | succ a ih =>
    have e : 2 * (a + 1) + 1 = (2 * a + 1) + 1 + 1 := by omega
    rw [e]
    show xor true (xor true (oddCount (List.replicate (2 * a + 1) true))) = true
    rw [ih]
    rfl
#print axioms C2507.replicate_odd

/-- one minus sign per closed ghost loop of length a+1 (2(a+1)-1 = 2a+1 odd entries). -/
theorem ghost_cycle : ∀ a : Nat, cr true (oddCount (List.replicate (2 * a + 1) true)) = -1 := by
  intro a
  rw [replicate_odd a]
  rfl
#print axioms C2507.ghost_cycle

/-! Inversion count of the cyclic matching list [1,2,...,2a-1,0] (guide for small a). -/

def invCount : List Nat → Nat
  | [] => 0
  | x :: l => (l.filter (fun y => decide (y < x))).length + invCount l

def ghostList (a : Nat) : List Nat := (List.range (2 * a - 1)).map (· + 1) ++ [0]

theorem ghost_inversions_small :
    (List.range 7).all (fun a => a = 0 || invCount (ghostList a) == 2 * a - 1) = true := by decide
#print axioms C2507.ghost_inversions_small

/-! Rank and ladder bounds (general, omega). -/

theorem bulk_lit_rank (d : Int) (hd : 1 ≤ d) : d + 2 ≤ 2 * d + 2 := by omega
#print axioms C2507.bulk_lit_rank
theorem bulk_merge_rank (i j rl rr : Int) (hl : rl ≤ 2 * i + 2) (hr : rr ≤ 2 * j + 2) :
    rl + rr - 2 ≤ 2 * (i + j) + 2 := by omega
#print axioms C2507.bulk_merge_rank
theorem bulk_close_count (n r c : Int) (hr : r ≤ 2 * n + 2) (hc : 2 * c ≤ r) (hn : 0 ≤ n) :
    c ≤ 2 * n + 2 := by omega
#print axioms C2507.bulk_close_count
theorem mark_lit_rank (a k h : Int) (hk : k + a ≤ h) (ha : 0 ≤ a) : k + a ≤ 2 * a + h := by omega
#print axioms C2507.mark_lit_rank
theorem mark_merge_rank (i j rl rr h : Int) (hl : rl ≤ 2 * i + 2) (hr : rr ≤ 2 * j + h) :
    rl + rr - 2 ≤ 2 * (i + j) + h := by omega
#print axioms C2507.mark_merge_rank
theorem mark_close_count (n r c h : Int) (hr : r ≤ 2 * n + h) (hc : 2 * c ≤ r) (hn : 0 ≤ n)
    (hh : 0 ≤ h) : c ≤ 2 * n + h := by omega
#print axioms C2507.mark_close_count

/-! Scaling exponent of a graph under a common shift of all scales (integer part;
    the loop measure adds -2z per loop on both sides). -/

theorem scaling_count (dw S Dv Hv H V L E : Int)
    (hE : E = V - 1 + L) (hD : Dv = dw + S) (hH : Hv = 4 * (V - 1) + H) :
    (Dv - Hv) + (4 * E - S) - 4 * L = dw - H := by omega
#print axioms C2507.scaling_count

/-- dimension count of the trace split: d_m + 2 test axes at level m+1 plus 2(z-m-1)
    sampled outside axes give D = 4 + 2z, with d_m = 4 + 2m. -/
theorem trace_count (m z : Int) : (4 + 2 * m) + 2 + 2 * (z - m - 1) = 4 + 2 * z := by omega
#print axioms C2507.trace_count

end C2507

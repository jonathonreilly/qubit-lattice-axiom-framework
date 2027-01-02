import Std
/-! Part C: INPUT (14) with its quantifiers. `T` = physical times, `dbl` = doubling, `d` = the curl reading,
`J L w` = the displacement cost at `r_L`. -/
set_option autoImplicit false
namespace Check2544
open Lean.Grind Std
section Windows
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]
variable {T : Type}

def it (dbl : T → T) : Nat → T → T | 0, t => t | n+1, t => it dbl n (dbl t)
def steps : Nat → R → R | 0, _ => 0 | n+1, x => steps n x + x

theorem it_add (dbl : T → T) (m n : Nat) (t : T) : it dbl (m+n) t = it dbl n (it dbl m t) := by
  induction m generalizing t with
  | zero => simp [it]
  | succ m ih => rw [Nat.succ_add]; exact ih (dbl t)

theorem it_succ (dbl : T → T) (n : Nat) (t : T) : it dbl (n+1) t = dbl (it dbl n t) := by
  rw [it_add]; rfl

/-- (M) on one window. -/
def Esc (dbl : T → T) (d : T → R) (l L : R) : Prop := ∃ n : Nat, ∃ δ : R, 1 ≤ n ∧ 0 < δ ∧
  ∀ t, l ≤ d t → d t ≤ L → ∃ j, 1 ≤ j ∧ j ≤ n ∧ d t + δ ≤ d (it dbl j t)
/-- (14) on one window. -/
def Spat (dbl : T → T) (d : T → R) (J : R → T → R) (l L : R) : Prop := ∃ N : Nat, 2 ≤ N ∧
  ∀ t, l ≤ d t → d t ≤ L → ∃ i, 2 ≤ i ∧ i ≤ N ∧ 1/2 ≤ J L (it dbl i t)

/-- Consequences of (13) at `r_L^2 = 3/(28L)`, of `d(2t) ≤ 2d(t)`, and Archimedes. -/
structure Read (dbl : T → T) (d : T → R) (J : R → T → R) : Prop where
  up : ∀ L w, 0 < L → 4*L*J L (dbl w) ≤ d w
  low : ∀ L w, 0 < L → 56*L < d w → 1/2 < J L w
  double : ∀ t, d (dbl t) ≤ 2*d t
  arch : ∀ x y : R, 0 < y → ∃ n : Nat, x < steps n y

variable {dbl : T → T} {d : T → R} {J : R → T → R}

/-- (14) on a window gives (M) on the same window, with `n = N-1`, `δ = L`. -/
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
      (U < d (it dbl i t) ∨ (l ≤ d (it dbl i t) ∧ d (it dbl i t) ≤ U ∧ d t + steps k δ ≤ d (it dbl i t))) := by
  intro k
  induction k with
  | zero => intro t h1 h2; exact ⟨0, by omega, Or.inr ⟨h1, h2, by simp only [it, steps]; grind⟩⟩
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
      · exact Or.inr ⟨by grind, hU, by simp only [steps]; grind⟩
      · exact Or.inl (by grind)
#print axioms climb

/-- (M) on the larger window `[l,56L]` gives (14) on `[l,L]`, with a common wait and index at least two. -/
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

/-- INPUT's "exact all-window comparison" above a base level `b ≥ 0` (there `b = 10 log 2`). -/
theorem allWindows (H : Read dbl d J) (b : R) (hb : 0 ≤ b) :
    (∀ l L, b < l → l < L → Esc dbl d l L) ↔ (∀ l L, b < l → l < L → Spat dbl d J l L) := by
  constructor
  · intro h l L h1 h2; exact esc_spat H l L (by grind) (h l (56*L) h1 (by grind))
  · intro h l L h1 h2; exact spat_esc H l L (by grind) (h l L h1 h2)
#print axioms allWindows

/-- INPUT lines 46 and 336: one entry and (M) on all windows give unbounded readings. -/
theorem entryEscapes (b : R) (harch : ∀ x y : R, 0 < y → ∃ n : Nat, x < steps n y)
    (hM : ∀ l L, b < l → l < L → Esc dbl d l L) (t : T) (ht : b < d t) : ∀ U : R, ∃ i, U < d (it dbl i t) := by
  intro U
  by_cases hU : U < d t
  · exact ⟨0, hU⟩
  · obtain ⟨n, δ, _, hδ, h⟩ := hM (d t) (U+1) ht (by grind)
    obtain ⟨k, hk⟩ := harch (U+1 - d t) δ hδ
    obtain ⟨i, _, hc⟩ := climb (d t) (U+1) δ n hδ h k t (by grind) (by grind)
    refine ⟨i, ?_⟩
    rcases hc with hc | ⟨_, _, a3⟩ <;> grind
#print axioms entryEscapes

/-- Threshold compatibility: one success of (14)'s test at one time already reaches every level `≤ 2L`. -/
theorem oneVisitReachesLevel (H : Read dbl d J) (L level : R) (w : T) (hL : 0 < L) (hlev : level ≤ 2*L)
    (hJ : 1/2 ≤ J L (dbl w)) : level ≤ d w := by
  have u := H.up L w hL
  have := OrderedRing.mul_le_mul_of_nonneg_left hJ (show 0 ≤ 4*L by grind)
  grind
#print axioms oneVisitReachesLevel

/-- INPUT line 211: a trap caps the cost at 1/4, and `1/4+η` pays a rise of `4ηL`. -/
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

/-! Quantifier control: along one orbit, unbounded readings and a later strict improvement after every visit
do not give a uniform wait. So (M) is strictly more than "every visit is eventually improved". -/
def isSq (n : Nat) : Bool := (List.range (n+1)).any fun k => k*k == n
def dq (n : Nat) : Nat := if isSq n then n+2 else 1

theorem isSq_iff (n : Nat) : isSq n = true ↔ ∃ k, k*k = n := by
  simp only [isSq, List.any_eq_true, List.mem_range, beq_iff_eq]
  constructor
  · rintro ⟨k, _, h⟩; exact ⟨k, h⟩
  · rintro ⟨k, h⟩
    refine ⟨k, ?_, h⟩
    rcases Nat.eq_zero_or_pos k with h0 | h0
    · omega
    · have := Nat.le_mul_of_pos_right k h0; omega

theorem between (m t : Nat) (h1 : m*m < t) (h2 : t < (m+1)*(m+1)) : isSq t = false := by
  cases h : isSq t with
  | false => rfl
  | true =>
    exfalso
    obtain ⟨k, hk⟩ := (isSq_iff t).1 h
    rcases Nat.lt_or_ge m k with h3 | h3
    · have h4 : (m+1)*(m+1) ≤ k*k := Nat.mul_le_mul h3 h3
      rw [hk] at h4; exact absurd h2 (Nat.not_lt.2 h4)
    · have h4 : k*k ≤ m*m := Nat.mul_le_mul h3 h3
      rw [hk] at h4; exact absurd h1 (Nat.not_lt.2 h4)

theorem eventualIsNotUniform :
    (∀ U, ∃ t, U < dq t) ∧
    (∀ t, dq t = 1 → ∃ j, 1 ≤ j ∧ dq t + 1 ≤ dq (t+j)) ∧
    ¬ ∃ n, ∀ t, dq t = 1 → ∃ j, 1 ≤ j ∧ j ≤ n ∧ dq t + 1 ≤ dq (t+j) := by
  have sqv : ∀ k, dq (k*k) = k*k+2 := fun k => by
    have : isSq (k*k) = true := (isSq_iff _).2 ⟨k, rfl⟩
    simp [dq, this]
  refine ⟨fun U => ⟨U*U, ?_⟩, fun t h => ?_, ?_⟩
  · rw [sqv]; rcases Nat.eq_zero_or_pos U with h0 | h0
    · omega
    · have := Nat.le_mul_of_pos_right U h0; omega
  · have h1 : t < (t+1)*(t+1) := by
      have h2 : t+1 ≤ (t+1)*(t+1) := Nat.le_mul_of_pos_right (t+1) (Nat.succ_pos t)
      omega
    refine ⟨(t+1)*(t+1) - t, by omega, ?_⟩
    have e : t + ((t+1)*(t+1) - t) = (t+1)*(t+1) := by omega
    rw [e, sqv, h]; omega
  · rintro ⟨n, h⟩
    have big : (n+1+1)*(n+1+1) = (n+1)*(n+1) + (2*n+3) := by grind
    have h0 : isSq ((n+1)*(n+1)+1) = false := between (n+1) _ (by omega) (by omega)
    obtain ⟨j, h1, h2, h3⟩ := h ((n+1)*(n+1)+1) (by simp [dq, h0])
    have h4 : isSq ((n+1)*(n+1)+1+j) = false := between (n+1) _ (by omega) (by omega)
    simp [dq, h0, h4] at h3
#print axioms eventualIsNotUniform
end Check2544

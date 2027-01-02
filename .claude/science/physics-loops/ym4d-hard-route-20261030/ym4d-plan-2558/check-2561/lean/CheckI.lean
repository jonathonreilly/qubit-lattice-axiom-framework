import Std

/-!
Check Ic (FINISH row 2561): finite rational algebra used in the check of run I.
Nothing here is a statement about measures, limits, spectra or Yang-Mills.
No `sorry`, no `native_decide`.
-/

namespace CheckI

theorem sq_nonneg' (x : Rat) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have h' : 0 ≤ -x := by grind
    have p := Rat.mul_nonneg h' h'
    grind
#print axioms sq_nonneg'

/-- (35), cleared of pi by pi < 22/7: every rational s, z with
12 (22/7)^2 < 11 s (2 - z) is admissible; the author's point and the
borderline value of s at z = 0 (s > 5808/1078 = 2904/539). -/
theorem margin_window :
    (12 * ((22/7 : Rat)^2) < 11 * (11/2) * (2 - 1/100)) ∧
    (12 * ((22/7 : Rat)^2) = 11 * (2904/539) * 2) ∧
    ((2904/539 : Rat) < 11/2) ∧ ((5 : Rat) < 2904/539) ∧
    -- with s < 6 the tolerance z must stay below 2 - 12 (22/7)^2 / 66
    (12 * ((22/7 : Rat)^2) < 11 * 6 * (2 - 1/5)) ∧
    ¬ (12 * ((22/7 : Rat)^2) < 11 * 6 * (2 - 1/4)) := by
  decide +kernel
#print axioms margin_window

/-- If the running constant were half as large (k0 = 11/(6 pi^2)), (35) could
not hold for any s < 6, z > 0, even with the lower bound pi > 3:
4 * 6 * 3^2 = 216 > 11 * 6 * 2 = 132. So the value of k0 is load-bearing. -/
theorem half_running_fails : ¬ ((4 : Rat) * 6 * 3^2 < 11 * 6 * 2) := by
  decide +kernel
#print axioms half_running_fails

/-- Incidences behind (44): one spatial copy, and two joining bonds each
shared by at most six row links; 1 + 2*6 = 13 <= 18. -/
theorem incidences : (1 + 2 * 6 = (13 : Nat)) ∧ (13 ≤ (18 : Nat)) := by
  decide
#print axioms incidences

/-- (59): completing the square (same identity as the author's `bridge`,
restated), and the consequence that the optimum is at most each loss. -/
theorem bridge' (p q x : Rat) :
    (p+q)*(x*x*p + (1-x)*(1-x)*q) =
    p*q + ((p+q)*x-q)*((p+q)*x-q) := by
  grind
#print axioms bridge'

/-- V <= x^2 p + (1-x)^2 q for all x gives V <= q (x = 0) and V <= p (x = 1). -/
theorem below_each_loss (V p q : Rat)
    (h : ∀ x : Rat, V ≤ x*x*p + (1-x)*(1-x)*q) : V ≤ q ∧ V ≤ p := by
  have h0 := h 0
  have h1 := h 1
  constructor
  · grind
  · grind
#print axioms below_each_loss

/-- Direct window step from an occupation bound alone.
s = S at the start of the window, t = S at its end, V <= s - t (because the
next prediction is measurable in the recorded data), v H <= V, w t <= H.
Then (1 + w v) t <= s. No conversion constant, no number of colours. -/
theorem direct (s t V v H w : Rat)
    (hv : 0 ≤ v) (loss : V ≤ s - t) (occ : v * H ≤ V) (area : w * t ≤ H) :
    (1 + w * v) * t ≤ s := by
  have a := Rat.mul_nonneg hv (show 0 ≤ H - w * t by grind)
  grind
#print axioms direct

/-- The same step from B >= v H with B <= d (s - t): (d + w v) t <= d s. -/
theorem directB (s t B v H w d : Rat)
    (hv : 0 ≤ v) (loss : B ≤ d * (s - t)) (occ : v * H ≤ B) (area : w * t ≤ H) :
    (d + w * v) * t ≤ d * s := by
  have a := Rat.mul_nonneg hv (show 0 ≤ H - w * t by grind)
  grind
#print axioms directB

/-- The author's route through (48): from U >= (v/(2C)) H and U <= d (s - t)
one gets (d + w v/(2C)) t <= d s, written without division:
(2 C d + w v) t <= 2 C d s. -/
theorem viaUnion (s t U v H w d C : Rat)
    (hv : 0 ≤ v) (hC : 0 < C) (upper : U ≤ d * (s - t))
    (resp : v * H ≤ 2 * C * U) (area : w * t ≤ H) :
    (2 * C * d + w * v) * t ≤ 2 * C * d * s := by
  have a := Rat.mul_nonneg hv (show 0 ≤ H - w * t by grind)
  have b := Rat.mul_nonneg (show (0:Rat) ≤ 2 * C by grind) (show 0 ≤ d * (s - t) - U by grind)
  grind
#print axioms viaUnion

/-- The direct factor is at least the factor through the union:
for C >= 1, d >= 1 and w v >= 0, (1 + w v) * (2 C d) >= 2 C d + w v. -/
theorem direct_is_stronger (w v d C : Rat)
    (hwv : 0 ≤ w * v) (hC : 1 ≤ C) (hd : 1 ≤ d) :
    2 * C * d + w * v ≤ (1 + w * v) * (2 * C * d) := by
  have h1 : (1:Rat) ≤ C * d := by
    have := Rat.mul_nonneg (show (0:Rat) ≤ C - 1 by grind) (show (0:Rat) ≤ d - 1 by grind)
    grind
  have h2 := Rat.mul_nonneg hwv (show (0:Rat) ≤ 2 * (C * d) - 1 by grind)
  grind
#print axioms direct_is_stronger

/-- Loss ratios on a window with bounded log drop (I:510-512), cleared:
monotone values sPrev >= sm >= s0 >= ... >= sLast1 >= sNext >= 0,
sPrev <= E sNext, H >= w sNext. Then w (Delta + Delta^-) <= 2 E H.
(The first build showed that 0 <= sLast1 and 0 <= H are not needed; they are dropped.) -/
theorem loss_ratio (sPrev sm s0 sLast1 sNext E H w : Rat)
    (m1 : sm ≤ sPrev) (m2 : s0 ≤ sm) (m3 : sNext ≤ sLast1) (m4 : 0 ≤ sNext)
    (hw : 0 ≤ w)
    (drop : sPrev ≤ E * sNext) (area : w * sNext ≤ H) (hE : 0 ≤ E) :
    w * ((s0 - sNext) + (sm - sLast1)) ≤ 2 * E * H := by
  -- each loss is at most sPrev <= E sNext
  have a1 : (s0 - sNext) + (sm - sLast1) ≤ 2 * (E * sNext) := by grind
  have a2 := Rat.mul_nonneg hw (show 0 ≤ 2 * (E * sNext) - ((s0 - sNext) + (sm - sLast1)) by grind)
  have a3 := Rat.mul_nonneg (show (0:Rat) ≤ 2 * E by grind) (show 0 ≤ H - w * sNext by grind)
  grind
#print axioms loss_ratio

/-- Telescoping behind (61): sum_{k<M} (l k - l (k+2)) = l 0 + l 1 - l M - l (M+1). -/
def tele (l : Nat → Rat) : Nat → Rat
  | 0 => 0
  | M+1 => tele l M + (l M - l (M+2))

theorem telescope (l : Nat → Rat) (M : Nat) :
    tele l M = l 0 + l 1 - l M - l (M+1) := by
  induction M with
  | zero => simp [tele]; grind
  | succ M ih => simp only [tele, ih]; grind
#print axioms telescope

/-- Markov count behind (61) on finite lists: for nonnegative drops,
B times the number of drops above B is at most their total.
(No sign condition on B is needed; the first build showed it unused.) -/
def total : List Rat → Rat
  | [] => 0
  | x :: xs => x + total xs
def above (B : Rat) : List Rat → Rat
  | [] => 0
  | x :: xs => (if B < x then 1 else 0) + above B xs

theorem markov (xs : List Rat) (B : Rat) (h : ∀ x ∈ xs, 0 ≤ x) :
    B * above B xs ≤ total xs := by
  induction xs with
  | nil => simp [above, total]
  | cons x xs ih =>
    have hx := ih (fun t ht => h t (by simp [ht]))
    have x0 := h x (by simp)
    simp only [above, total]
    split <;> grind
#print axioms markov

/-- Union bound for 0/1 indicators on a finite list (the counting form of
1 - prod(1 - h_i) <= sum h_i used after (52)). -/
def anyHit : List Bool → Rat
  | [] => 0
  | b :: bs => if b then 1 else anyHit bs
def hits : List Bool → Rat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + hits bs

theorem hits_nonneg (bs : List Bool) : 0 ≤ hits bs := by
  induction bs with
  | nil => simp [hits]
  | cons b bs ih => simp only [hits]; split <;> grind

theorem union_le_sum (bs : List Bool) : anyHit bs ≤ hits bs := by
  induction bs with
  | nil => simp [anyHit, hits]
  | cons b bs ih =>
    have := hits_nonneg bs
    simp only [anyHit, hits]
    split <;> grind
#print axioms union_le_sum

end CheckI

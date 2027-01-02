import Init
namespace Limits2509

/- The two limits are encoded by eventual bounds at dyadic tolerances.
   X indexes the allowed spatial boxes at a fixed physical time.
   The lower bound on N is chosen AFTER x, never conversely.
   P k x n means cost at refinement n in box x is at most
   2^(-k) times (spatial length)^3. No discretization of x. -/
def Vanishes {X : Type} (large : Nat → X → Prop)
    (P : Nat → X → Nat → Prop) : Prop :=
  ∀ k, ∃ l, ∀ x, large l x → ∃ n₀, ∀ n, n ≥ n₀ → P k x n

theorem rankOne {X : Type} (large : Nat → X → Prop)
    (cost captured : Nat → X → Nat → Prop)
    (toCaptured : ∀ k x n, cost k x n → captured k x n)
    (toCost : ∀ k x n, captured (k+1) x n → cost k x n) :
    Vanishes large cost ↔ Vanishes large captured := by
  constructor
  · intro h k
    obtain ⟨l, hl⟩ := h k
    refine ⟨l, ?_⟩
    intro x hx
    obtain ⟨n₀, hn⟩ := hl x hx
    exact ⟨n₀, fun n hge => toCaptured k x n (hn n hge)⟩
  · intro h k
    obtain ⟨l, hl⟩ := h (k+1)
    refine ⟨l, ?_⟩
    intro x hx
    obtain ⟨n₀, hn⟩ := hl x hx
    exact ⟨n₀, fun n hge => toCost k x n (hn n hge)⟩
#print axioms rankOne

-- Same quantifier order for the residual. Use a half-budget on both parts.
theorem residual {X : Type} (large : Nat → X → Prop)
    (nested : ∀ i j x, i ≤ j → large j x → large i x)
    (cost kept err : Nat → X → Nat → Prop)
    (split : ∀ k x n, kept (k+1) x n → err (k+1) x n → cost k x n)
    (bounded : ∀ k x n, cost k x n → kept k x n)
    (he : Vanishes large err) : Vanishes large cost ↔ Vanishes large kept := by
  constructor
  · intro h k
    obtain ⟨l, hl⟩ := h k
    refine ⟨l, ?_⟩
    intro x hx
    obtain ⟨n₀, hn⟩ := hl x hx
    exact ⟨n₀, fun n hge => bounded k x n (hn n hge)⟩
  · intro h k
    obtain ⟨a, ha⟩ := h (k+1)
    obtain ⟨b, hb⟩ := he (k+1)
    refine ⟨max a b, ?_⟩
    intro x hx
    obtain ⟨m, hm⟩ := ha x (nested a _ x (Nat.le_max_left a b) hx)
    obtain ⟨n, hn⟩ := hb x (nested b _ x (Nat.le_max_right a b) hx)
    refine ⟨max m n, ?_⟩
    intro j hj
    exact split k x j (hm j (Nat.le_trans (Nat.le_max_left _ _) hj))
      (hn j (Nat.le_trans (Nat.le_max_right _ _) hj))
#print axioms residual

-- Monotone heat permits increasing a common time ONCE.
theorem commonTime {A T : Type} (next : A → A) (inRange : A → Prop)
    (admiss : ∀ a, inRange (next a))
    (largeTime : Nat → T → Prop) (F R : A → T → Prop)
    (mono : ∀ a t, F a t → F (next a) t)
    (agree : ∀ a t, inRange a → (F a t ↔ R a t)) :
    (∃ a k, ∀ t, largeTime k t → F a t) ↔
    (∃ a k, inRange a ∧ ∀ t, largeTime k t → R a t) := by
  constructor
  · rintro ⟨a, k, h⟩
    exact ⟨next a, k, admiss a, fun t ht =>
      (agree _ t (admiss a)).mp (mono a t (h t ht))⟩
  · rintro ⟨a, k, ha, h⟩
    exact ⟨a, k, fun t ht => (agree a t ha).mpr (h t ht)⟩
#print axioms commonTime

-- Scale counts by a denominator for the deficit.
-- highCost dominates both high indices and removed endpoints.
theorem pastBudget (total mid high lost highCost deficit : Nat)
    (hm : 2*mid+deficit ≤ 2*total) (hb : 4*highCost < deficit)
    (hh : high ≤ highCost) (hl : lost ≤ highCost) :
    mid + high + lost < total := by omega
#print axioms pastBudget

-- Midpoint test with mean gap 2h, count n, and variance bound c/n.
theorem observationTest (c h n : Int) :
    2*(2*c + 2*n*h^2) = 4*c + n*(2*h)^2 := by grind
#print axioms observationTest

-- Two opposite correlations have cancelling precision cross terms.
theorem gaussianDifference (x y r : Int) :
    (x^2 - 2*r*x*y + y^2) + (x^2 + 2*r*x*y + y^2) =
      2*(x^2 + y^2) := by grind
#print axioms gaussianDifference

-- At least one grid point per two units of open interval length.
theorem interior (n : Nat) (h : 2 ≤ n) : n ≤ 2*(n-1) := by omega
#print axioms interior

end Limits2509

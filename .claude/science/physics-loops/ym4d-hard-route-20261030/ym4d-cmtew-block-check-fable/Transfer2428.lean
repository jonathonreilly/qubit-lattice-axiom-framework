/-
Row 2428 (check of row 2425).  The three-way reading of a certified interval
[l, u] for J, given the source reduction D = Y + J + R with |R| ≤ ρ.
Stated for an arbitrary linearly ordered additive commutative group presented
through core's `Lean.Grind` classes, so that it applies to the reals without
importing them.  Kernel-checked; no native_decide, no sorry.
-/
open Lean.Grind

variable {α : Type} [IntModule α] [LE α] [LT α] [Std.LawfulOrderLT α]
  [Std.IsLinearOrder α] [OrderedAdd α]

/-- (a) certified upper endpoint below −ρ: a decrement of at least −u − ρ > 0. -/
theorem decrement_of_upper (D Y J R ρ u : α)
    (h : D = Y + J + R) (h1 : -ρ ≤ R) (h2 : R ≤ ρ) (hu : J ≤ u) (hlt : u < -ρ) :
    -u - ρ ≤ Y - D ∧ 0 < Y - D := by
  grind
#print axioms decrement_of_upper

/-- (b) the adverse branch: certified lower endpoint at least ρ excludes a
strictly positive decrement of this readout. -/
theorem no_decrement_of_lower (D Y J R ρ l : α)
    (h : D = Y + J + R) (h1 : -ρ ≤ R) (h2 : R ≤ ρ) (hl : l ≤ J) (hge : ρ ≤ l) :
    Y - D ≤ 0 := by
  grind
#print axioms no_decrement_of_lower

/-- (c) in every case the interval gives a two-sided bound on the change. -/
theorem two_sided (D Y J R ρ l u : α)
    (h : D = Y + J + R) (h1 : -ρ ≤ R) (h2 : R ≤ ρ) (hl : l ≤ J) (hu : J ≤ u) :
    l - ρ ≤ D - Y ∧ D - Y ≤ u + ρ := by
  grind
#print axioms two_sided

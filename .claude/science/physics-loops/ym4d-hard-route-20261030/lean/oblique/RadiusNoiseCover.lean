import RadiusNoiseSource

/-! At least one of the 36 two-link moves produces a fixed scaled residual. This is a pointwise covering statement. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

abbrev Choice := Fin 3 × Fin 3 × Bool × Bool

def move (d : Step) (k : Choice) (U : Field G N) :=
  stir U (spin d k.1 k.2.2.1) (spin d k.2.1 k.2.2.2)

def miss (L : ℝ) (F : Field G N → ℝ) :=
  {U | 1/3840 ≤ L * |Seam.source U - F U|}

theorem small_delta (g : Bool → Bool → ℝ) {r : ℝ} (small : ∀ a b, |g a b| < r) :
    (delta g)^2 < (4*r)^2 := by
  have h : |delta g| < 4*r := by
    rw [abs_lt,delta]
    constructor <;> linarith only [abs_lt.mp (small true true),abs_lt.mp (small true false),
      abs_lt.mp (small false true),abs_lt.mp (small false false)]
  simpa only [sq_abs] using pow_lt_pow_left₀ h (abs_nonneg _) (show (2:ℕ) ≠ 0 by decide)

omit [NeZero N] in
theorem cover {L : ℝ} (lp : 1 ≤ L) {d : Step} (fit : 80 * L * d.y^2 = 1)
    {F : Field G N → ℝ} (free : Separate F) (hn : 4 ≤ N) (U : Field G N) :
    ∃ k : Choice, move d k U ∈ miss L F := by
  by_contra! h
  have b (i j : Fin 3) (s t : Bool) :
      |test d (Seam.source - F) U i j s t| < d.y^2/48 := by
    apply lt_of_mul_lt_mul_left _ (by linarith only [lp] : 0 ≤ L)
    have c : L * |test d (Seam.source - F) U i j s t| < 1/3840 :=
      lt_of_not_ge (h (i,j,s,t))
    linarith only [c,fit]
  have a := sum_lt_sum_of_nonempty (s:=univ) univ_nonempty
    (fun i _ => sum_lt_sum_of_nonempty (s:=univ) univ_nonempty
      (fun j _ => small_delta _ (b i j)))
  have e := (residual d free hn U).trans_lt a
  norm_num [nsmul_eq_mul] at e
  linarith only [e]

#print axioms small_delta
#print axioms cover
end Noise
end ObliqueWilson.Time.Staple.Radius

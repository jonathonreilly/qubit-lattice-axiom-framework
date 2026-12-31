import WilsonPlanePredict

/-! Keep a forward observable in the half path. The complementary
half still factors out, even at a different boundary value. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Split
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
  (r : Fin 4 → G.Carrier) (x : Site N) (f : Obs G N)

def forward (L : Slab N) (f : Obs G N) :=
  ∀ U V, (∀ y, side true (L.depth.r y) → U y = V y) → f U = f V

def marked (U : Field G N) := ∫ V,
  piece L.depth β true ((both L).join U V) * f ((both L).join U V) ∂base G N

variable (hf : forward L f)
include hf

theorem separate (U W : Field G N) :
    marked L β f U * path L.depth β ct false W =
    ∫ V, piece L.depth β true ((both L).join U V) * f ((both L).join U V) *
      piece L.depth β false ((both L).join W V) ∂base G N := by
  let X := (both L).join U
  let Y := (both L).join W
  let ν := base G N
  let d := L.depth
  let g := fun p : Field G N × Field G N =>
    piece d β true (X p.1) * f (X p.1) * piece d β false (Y p.1)
  have i : (∫ p, g p ∂ν.prod ν) =
      ∫ V, piece d β true (X V) * f (X V) * piece d β false (Y V) ∂ν := by
    simpa [g,ν] using integral_fun_fst (μ := ν) (ν := ν)
      (fun V => piece d β true (X V) * f (X V) * piece d β false (Y V))
  change (∫ V, piece d β true (X V) * f (X V) ∂ν) * (∫ V, piece d β false (Y V) ∂ν) = _
  rw [← integral_prod_mul,← i,← exchange_int d (tailMask 3) g]
  apply integral_congr_ae
  filter_upwards with p
  have h (y) (hy : side true (d.r y)) :
      X p.1 y = X (sew d (tailMask 3) p.1 p.2) y := by
    have e : 3 ≤ d.r y := hy
    simp [X,sew,tailMask,e]
  have b : piece d β false (Y p.2) = piece d β false (Y (sew d (tailMask 3) p.1 p.2)) := by
    apply localize
    intro y hy
    have e : d.r y ≤ 3 := hy
    rcases e.eq_or_lt with eq|lt
    · change L.depth.r y = 3 at eq
      simp [Y,Information.both,sew,Split.wall,eq]
    · simp [Y,sew,tailMask,not_le.mpr lt]
  rw [localize d β h,hf _ _ h,b]
  rfl

theorem predicted (U : Field G N) :
    (both L).given ct β f U = marked L β f U / path L.depth β ct true U := by
  let X := (both L).join U
  change (∫ V, weight β (X V) * f (X V) ∂base G N) / marginal L.depth Split.wall (weight β) U = _
  rw [← factorize L.depth β ct,
    ← mul_div_mul_right (marked L β f U) _ (path_pos L.depth β ct false U).ne',separate L β f hf]
  congr 1
  apply integral_congr_ae
  filter_upwards with V
  rw [← pieces L.depth,mul_right_comm]

#print axioms separate
#print axioms predicted
end ObliqueWilson.Time.Cylinder

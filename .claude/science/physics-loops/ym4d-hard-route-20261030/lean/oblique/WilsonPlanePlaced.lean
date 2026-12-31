import WilsonPlanePositions

/-! The product tested at an interior site is exactly the
full ratio for the translated change of the outgoing links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)

def pull (z : Site N) (f : Obs G N) : Obs G N :=
  ⟨fun U => f (Fold.move z U),f.continuous.comp (move_cont z)⟩

variable (r : Fin 4 → G.Carrier) (L : Slab N)

omit [IsProbabilityMeasure (law G N β)] [SecondCountableTopology G.Carrier] in
theorem placement {z : Site N} (u : Bool) (R : Region N)
    (h : ∀ y ∈ Local.nbr (Time.point 5), side u (L.depth.r y) → R.has (z+y)) :
    R.reads (pull z (halfRatio ct β r (Time.point 5) L u)) := by
  intro U V
  exact near_half ct β r (Time.point 5) L u (U:=Fold.move z (R.join U V))
    (V:=Fold.move z U) fun y hy b => if_pos (h y hy b)

theorem measured {s j : ℕ} {x : Site N} (fit : s < N) (big : 6 < N)
    (c : central s x) (hj : 1 ≤ j) (t : (x 2).val = time j)
    (l : L.a = 5) (a : captures Q s j) :
    let z := x-Time.point 5
    Q.val (relative ct β r x) =
      test (law G N β) (pull z (halfRatio ct β r (Time.point 5) L false))
        ((seam N s j).E.given ct β (pull z (halfRatio ct β r (Time.point 5) L true))) := by
  let z := x-Time.point 5
  let u := fun b => pull z (halfRatio ct β r (Time.point 5) L b)
  have e : relative ct β r x = u false * u true := by
    ext U
    have d := move_relative ct β r z (Time.point 5) U
    rw [show z+Time.point 5=x from sub_add_cancel _ _,
      relative_product ct β r (Time.point 5) L] at d
    exact d.symm
  have g (y : Site N) (h : y ∈ Local.nbr (Time.point 5)) := place fit big c hj t L l h
  have b : (seam N s j).D.reads (u false) :=
    placement r L false _ (fun y h w => ((g y h).1 w).1)
  have d : (seam N s (j-1)).A.reads (u false) :=
    placement r L false _ (fun y h w => ((g y h).1 w).2)
  have v : (seam N s j).A.reads (u true) :=
    placement r L true _ (fun y h w => ((g y h).2 w).1)
  have w : (seam N s (j+1)).D.reads (u true) :=
    placement r L true _ (fun y h w => ((g y h).2 w).2)
  rw [e,a (u false) (u true) b d v w,separated _ _ _ b v]

#print axioms placement
#print axioms measured
end ObliqueWilson.Time.Information.Patch

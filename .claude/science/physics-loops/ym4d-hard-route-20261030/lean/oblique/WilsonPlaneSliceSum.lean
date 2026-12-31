import WilsonPlaneLiftRead

/-! A single continuous reader for the translated smear. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact

variable (L K : ℕ) [NeZero L] (j : ℕ) (f : Point → ℝ)
  {n : ℕ} {up : Bool}

def combineCells (D : Finset Cell) : C((↥D → ℝ),ℝ) :=
  ⟨fun a => ∑ v : D, a v * f (bary L K v),by fun_prop⟩

def scan (n : ℕ) (up : Bool) :=
  (plaquette.vec ↥(cells n up)).post (combineCells L K f (cells n up))

def shiftedSmear (U : Field G (siteCount L j K)) :=
  YangMills.Wilson.smear G L j K f (Fold.move (Time.point 5) U)

theorem reads_sum (h : covers L K f (cells n up)) :
    (scan L K f n up).uses (links (siteCount L j K) n up) (shiftedSmear L K j f) := by
  let D := cells n up
  let Y := fun (v : D) (U : Field G (siteCount L j K)) =>
    YangMills.Wilson.energy G (Fold.move (Time.point 5) U) (torus (siteCount L j K) v)
  have b : ∀ v : D, plaquette.uses (links (siteCount L j K) n up) (Y v) :=
    fun v => slot_use v.property
  have e : shiftedSmear L K j f = fun U => combineCells L K f D (fun v => Y v U) := by
    funext U
    rw [shiftedSmear,unfold_smear L K j G f D h]
    exact (Finset.sum_attach D (fun v =>
      YangMills.Wilson.energy G (Fold.move (Time.point 5) U) (torus (siteCount L j K) v) *
        f (bary L K v))).symm
  rw [e]
  exact Reader.uses.post _ (Reader.uses.vec b)

theorem shifted_cont : Continuous (shiftedSmear L K j f) := by
  unfold shiftedSmear YangMills.Wilson.smear
  apply continuous_finsetSum
  intro p _
  exact ((face_cont G ct p).comp (move_cont _)).mul continuous_const

#print axioms reads_sum
#print axioms shifted_cont
end ObliqueWilson.Time.Smeared

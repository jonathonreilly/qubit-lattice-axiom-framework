import RadiusLabelMoment

/-! At a maximum of the exponential moment, reflection of either half attains the same maximum. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable {ι : Type} (Y : ι → SumField N) (v w : ZMod N → ι) (d : ∀ i, Fits B (Y i))
  (per : N = 2*B)

def rowObs (d : ∀ i, Fits B (Y i)) : Obs G N := ⟨rowWeight Y v B,row_cont Y v d⟩

include d per

theorem row_bil :
    bil β (theta 0 (rowObs Y w d)) (rowObs Y v d) = moment β Y (joinLabels v w B) :=
  integral_congr_ae (ae_of_all _ (fun U => (row_pair Y v w d per U).symm))

theorem swap_rows :
    moment β Y (joinLabels v w B) = moment β Y (joinLabels w v B) := by
  unfold moment
  rw [← integral_rev 0 ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
    (fun U => Real.exp (logField Y (joinLabels v w B) U))]
  apply integral_congr_ae
  filter_upwards with U
  rw [row_pair Y v w d per,row_pair Y w v d per,Time.invol,mul_comm]

theorem twin_rows :
    2*moment β Y (joinLabels v w B) ≤
      moment β Y (joinLabels v v B) + moment β Y (joinLabels w w B) := by
  let X := rowObs Y v d - rowObs Y w d
  have r : Wall.reads B X := fun U V e => congrArg₂ (· - ·)
    (row_reads Y v d U V e) (row_reads Y w d U V e)
  have p : 0 ≤ bil β (theta 0 (rowObs Y v d) - theta 0 (rowObs Y w d))
      (rowObs Y v d - rowObs Y w d) := Wall.positive β per r X.continuous
  rw [map_sub,Columns.sym β _ (rowObs Y v d),Columns.sym β _ (rowObs Y w d),
    map_sub,map_sub] at p
  simp only [Columns.sym β (rowObs _ _ _),row_bil β Y _ _ d per] at p
  linarith only [p,swap_rows β Y v w d per]

theorem fold_max (h : ∀ w, moment β Y w ≤ moment β Y v) :
    moment β Y (joinLabels v v B) = moment β Y v := by
  have a := twin_rows β Y v (other v) d per
  rw [join_other] at a
  exact le_antisymm (h _) (by linarith only [a,h (joinLabels (other v) (other v) B)])

#print axioms row_bil
#print axioms swap_rows
#print axioms twin_rows
#print axioms fold_max
end Board
end ObliqueWilson.Time.Staple.Radius

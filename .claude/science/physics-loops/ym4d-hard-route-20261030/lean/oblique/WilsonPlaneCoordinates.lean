import WilsonPlaneMonomial

/-! The four real coordinates separate points on SU(2). -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response
open Matrix

theorem adjoint_eq (x : SU) : star x.val = adjugate x.val := by
  have l : star x.val * x.val = 1 := x.property.1.1
  have a := mul_adjugate x.val
  rw [show x.val.det = 1 from x.property.2,one_smul] at a
  calc
    _ = star x.val * (x.val * adjugate x.val) := by rw [a,mul_one]
    _ = _ := by rw [← mul_assoc,l,one_mul]

theorem separate (x y : SU) (h : ∀ j, coord x j = coord y j) : x = y := by
  have u : x.val 0 0 = y.val 0 0 := Complex.ext (h 0) (neg_inj.mp (h 1))
  have v : x.val 1 0 = y.val 1 0 := Complex.ext (h 2) (neg_inj.mp (h 3))
  have a (z : SU) : star (z.val 0 0) = z.val 1 1 := by
    simpa [adjugate_fin_two] using congrArg (fun m => m 0 0) (adjoint_eq z)
  have b (z : SU) : star (z.val 1 0) = -z.val 0 1 := by
    simpa [adjugate_fin_two] using congrArg (fun m => m 0 1) (adjoint_eq z)
  have p := neg_inj.mp ((b x).symm.trans ((congrArg star v).trans (b y)))
  have q := (a x).symm.trans ((congrArg star u).trans (a y))
  apply Subtype.ext
  ext i j : 1
  fin_cases i <;> fin_cases j <;> assumption

theorem continuous_coordinate (j : Fin 4) : Continuous (fun x : SU => coord x j) := by
  have e : (fun x : SU => coord x j) = (fun x => τ (axes j true * x)) := by
    funext x
    exact (evaluate x j true).symm
  rw [e]
  exact ct.comp (continuous_const.mul continuous_id)

theorem continuous_word (w : List (Fin 4)) : Continuous (mono w) := by
  induction w with
  | nil => exact continuous_const
  | cons j w ih => exact (continuous_coordinate j).mul ih

#print axioms separate
#print axioms continuous_word
end ObliqueWilson.Time.TraceApprox

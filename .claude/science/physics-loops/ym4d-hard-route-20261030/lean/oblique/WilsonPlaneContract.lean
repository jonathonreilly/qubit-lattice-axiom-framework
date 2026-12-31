import WilsonPlaneShrinking
import WilsonPlaneGram

/-! A local mixed observable, built from two plaquettes with the
same origin. Use only their nonscalar parts. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ}

def contraction (a b : SU) : ℝ := τ (a⁻¹*b) - τ a * τ b

theorem three (a b : SU) :
    contraction a b = ∑ j : Fin 3, coord a j.succ * coord b j.succ := by
  change TraceApprox.inner a b - _ = _
  rw [TraceApprox.dot,Fin.sum_univ_succ,
    show coord a 0 = τ a from (reTrace a).symm,
    show coord b 0 = τ b from (reTrace b).symm,add_sub_cancel_left]

theorem simultaneous_conjugation (a b h : SU) :
    contraction (h*a*h⁻¹) (h*b*h⁻¹) = contraction a b := by
  have e (x : SU) : τ (h*x*h⁻¹) = τ x := by
    rw [cyc _ h⁻¹,← mul_assoc,inv_mul_cancel,one_mul]
  unfold contraction
  rw [show (h*a*h⁻¹)⁻¹ * (h*b*h⁻¹) = h*(a⁻¹*b)*h⁻¹ by group,e,e,e]

theorem based (h : Site N → G.Carrier) (U : Field G N) (p : Face N) :
    Response.loop p (Fold.gauge (G:=G) h U) =
      (show G.Carrier from h p.val.1 * (show G.Carrier from Response.loop p U) * (h p.val.1)⁻¹) := by
  obtain ⟨⟨x,a,b⟩,_⟩ := p
  let P := U x a * U (x+Pi.single a 1) b * (U (x+Pi.single b 1) a)⁻¹ * (U x b)⁻¹
  let V := Fold.gauge h U
  change V x a * V (x+Pi.single a 1) b * (V (x+Pi.single b 1) a)⁻¹ * (V x b)⁻¹ = h x * P * (h x)⁻¹
  unfold V Fold.gauge P
  rw [add_right_comm x (Pi.single a 1) (Pi.single b 1)]
  group

def magnetic (i : Fin 4) (N : ℕ) (hi : i < 2) : Face N :=
  ⟨(Time.point 5,i,3),show i < 3 from hi.trans (by decide)⟩

def spatialComponent (j : Fin 3) (i : Fin 4) (N : ℕ) (hi : i < 2) : Obs G N :=
  ⟨fun U => coord (Response.loop (magnetic i N hi) U) j.succ,Response.comp_cont _ _⟩

def mixed (i : Fin 4) (N : ℕ) (hi : i < 2) : Obs G N :=
  ∑ j : Fin 3, component j i N hi * spatialComponent j i N hi

variable (i : Fin 4) (hi : i < 2)

theorem mixed_trace (U : Field G N) :
    mixed i N hi U = contraction (Response.loop (Temporal.face (Time.point 5) hi) U)
      (Response.loop (magnetic i N hi) U) := by
  rw [three,mixed,ContinuousMap.sum_apply]
  rfl

theorem mixed_invariant : Band.invariant (mixed i N hi) := by
  intro h U
  rw [mixed_trace,mixed_trace]
  exact (congrArg₂ contraction (based h U (Temporal.face (Time.point 5) hi))
    (based h U (magnetic i N hi))).trans
    (simultaneous_conjugation _ _ (h (Time.point 5)))

#print axioms three
#print axioms based
#print axioms mixed_trace
#print axioms mixed_invariant
end ObliqueWilson.Time.Tangent

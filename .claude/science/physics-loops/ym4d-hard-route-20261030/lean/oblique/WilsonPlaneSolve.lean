import WilsonPlanePad

/-! Express one spatial link using the temporal loop behind it and
three earlier links. No temporal gauge fixing is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

attribute [local instance] invSU

def solveLink : C((C(SU,ℝ) × SU × SU × SU), C(SU,ℝ)) := ContinuousMap.curry
  ⟨fun z => z.1.1 ((z.1.2.2.2)⁻¹ * z.2⁻¹ * z.1.2.1 * z.1.2.2.1),by
    apply continuous_eval.comp (f:=fun z : (C(SU,ℝ) × SU × SU × SU) × SU =>
      (z.1.1,(z.1.2.2.2)⁻¹ * z.2⁻¹ * z.1.2.1 * z.1.2.2.1))
    fun_prop⟩

def earlier (R : Reader ℝ) :=
  (R.openAt.pair (single.pair (single.pair single))).post solveLink

variable {N : ℕ} {S : Finset (Link N)} {R : Reader ℝ} {f : Obs G N}
  (x : Site N) (i : Fin 4)

def nextLink : Link N := (x+Pi.single 2 1,i)

theorem solve_hol (U : Field G N) :
    (fetch (x,2) U)⁻¹ * (hol x i U)⁻¹ * fetch (x,i) U * fetch (x+Pi.single i 1,2) U =
      U (x+Pi.single 2 1) i := by
  let W : FieldN N := U
  change (W x 2)⁻¹ *
    (W x i * W (x+Pi.single i 1) 2 * (W (x+Pi.single 2 1) i)⁻¹ * (W x 2)⁻¹)⁻¹ *
      W x i * W (x+Pi.single i 1) 2 = W (x+Pi.single 2 1) i
  group

theorem open_loop (a : R.uses S f)
    (b : (x,i) ∈ S.erase (nextLink x i))
    (d : (x+Pi.single i 1,2) ∈ S.erase (nextLink x i))
    (e : (x,2) ∈ S.erase (nextLink x i)) :
    ∃ g : Field G N → C(SU,ℝ), (earlier R).uses (S.erase (nextLink x i)) g ∧
      ∀ U, f U = g U (hol x i U) := by
  obtain ⟨v,k,w⟩ := expose a (nextLink x i)
  have h := Reader.uses.post solveLink (k.pair ((slot b).pair ((slot d).pair (slot e))))
  refine ⟨_,h,fun U => ?_⟩
  have y : (fetch (x,2) U)⁻¹ * (hol x i U)⁻¹ * fetch (x,i) U * fetch (x+Pi.single i 1,2) U =
      fetch (nextLink x i) U := solve_hol x i U
  exact ((congrArg (v U) y).trans ((w U _).trans
    (congrArg f (replace_self (nextLink x i) U)))).symm

#print axioms solve_hol
#print axioms open_loop
end ObliqueWilson.Time.Cylinder

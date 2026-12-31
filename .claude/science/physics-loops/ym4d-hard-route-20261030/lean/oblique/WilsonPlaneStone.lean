import WilsonPlaneCoordinates
import Mathlib.Topology.ContinuousMap.StoneWeierstrass

/-! Approximate in one link with continuous coefficients depending
on an arbitrary compact Hausdorff space of parameters. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable {P : Type} [TopologicalSpace P]

def term (c : C(P,ℝ)) (w : List (Fin 4)) : C(P × SU,ℝ) :=
  ⟨fun z => c z.1 * mono w z.2,(c.continuous.comp continuous_fst).mul
    ((continuous_word w).comp continuous_snd)⟩

inductive Poly : C(P × SU,ℝ) → Prop
  | basic (c : C(P,ℝ)) (w : List (Fin 4)) : Poly (term c w)
  | plus {f g} : Poly f → Poly g → Poly (f+g)

theorem Poly.mul {f g : C(P × SU,ℝ)} (u : Poly f) (v : Poly g) : Poly (f*g) := by
  induction u with
  | plus _ _ a b => rw [add_mul]; exact .plus a b
  | basic c w =>
    induction v with
    | plus _ _ a b => rw [mul_add]; exact .plus a b
    | basic d t =>
      have e : term c w * term d t = term (c*d) (w++t) := by
        ext z
        simp only [term,ContinuousMap.mul_apply,ContinuousMap.coe_mk,mono_append]
        ring
      rw [e]
      exact .basic _ _

def polys (P : Type) [TopologicalSpace P] : Subalgebra ℝ C(P × SU,ℝ) where
  carrier := {f | Poly f}
  add_mem' := Poly.plus
  mul_mem' := Poly.mul
  algebraMap_mem' a := by
    have e : algebraMap ℝ C(P × SU,ℝ) a = term (ContinuousMap.const P a) [] := by
      ext z
      change a = a * 1
      exact (mul_one _).symm
    rw [e]
    exact Poly.basic _ _

variable [CompactSpace P] [T2Space P]

theorem separates (P : Type) [TopologicalSpace P] [CompactSpace P] [T2Space P] :
    (polys P).SeparatesPoints := by
  rintro ⟨x,t⟩ ⟨y,s⟩ ne
  by_cases h : x = y
  · have a : ∃ j, coord t j ≠ coord s j := by
      by_contra! fail
      exact ne (Prod.ext h (separate _ _ fail))
    obtain ⟨j,d⟩ := a
    refine ⟨_,⟨term (1 : C(P,ℝ)) [j],Poly.basic _ _,rfl⟩,?_⟩
    simpa [term,mono] using d
  obtain ⟨c,u,v,_⟩ := exists_continuous_zero_one_of_isClosed
    (isClosed_singleton (x:=x)) (isClosed_singleton (x:=y)) (Set.disjoint_singleton.mpr h)
  refine ⟨_,⟨term c [],Poly.basic _ _,rfl⟩,?_⟩
  have a : c x = 0 := u (Set.mem_singleton x)
  have b : c y = 1 := v (Set.mem_singleton y)
  simp [term,mono,a,b]

#print axioms Poly.mul
#print axioms separates
end ObliqueWilson.Time.TraceApprox

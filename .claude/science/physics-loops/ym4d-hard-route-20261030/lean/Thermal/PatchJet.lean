import Thermal.ArrayForm
import Thermal.GramSeries
import Thermal.LineAngle
import Thermal.Mismatch

/-! Use one row of an SU(2) matrix as a real unit vector. Contract the
Gaussian derivative array against the coordinate and the constant one. -/

namespace GapChain.Thermal
open Wilson Kernel
open scoped Matrix
noncomputable section

variable {R : Box}

theorem row_trace (u : SU2) : halfTrace u = (u.val 0 0).re := by
  have h := congrArg (fun m : Matrix (Fin 2) (Fin 2) ℂ => (m 0 0).re) (trace_sum_inv u).2
  change ((u.val + u.valᴴ) 0 0).re = _ at h
  simp at h
  linarith

def rowEntry (e : Edge R) (j : Fin 2 × Fin 2) : C(Slice R,ℝ) :=
  if j.2 = 0 then entryRe e 0 j.1 else entryIm e 0 j.1

theorem row_dot (e : Edge R) (x y : Slice R) :
    ∑ j, rowEntry e j x * rowEntry e j y = halfTrace (y e * (x e)⁻¹) := by
  rw [row_trace]
  change _ = (((y e).val * (x e).valᴴ) 0 0).re
  simp [Fintype.sum_prod_type,Fin.sum_univ_two,rowEntry,entryRe,entryIm,
    Matrix.mul_apply,Complex.mul_re]
  ring

def patchEntry (s : Finset (Edge R)) (i : ↥s × Fin 2 × Fin 2) := rowEntry i.1.val i.2

def patchLoss (s : Finset (Edge R)) : PairFn (Slice R) :=
  ContinuousMap.const _ (s.card:ℝ) - ∑ i, gram (patchEntry s i)

theorem patch_apply (s : Finset (Edge R)) (x y : Slice R) :
    patchLoss s (x,y) = ∑ e ∈ s, loss (y e) (x e) := by
  simp only [patchLoss,ContinuousMap.sub_apply,ContinuousMap.const_apply,ContinuousMap.sum_apply,
    gram,ContinuousMap.coe_mk,patchEntry,loss,Finset.sum_sub_distrib,
    Finset.sum_const,nsmul_eq_mul,mul_one]
  rw [Fintype.sum_prod_type]
  simp only [row_dot]
  rw [Finset.sum_coe_sort s (fun e => halfTrace (y e * (x e)⁻¹))]

theorem patch_variation (s : Finset (Edge R)) (x y : Slice R) :
    ∑ i, (patchEntry s i x - patchEntry s i y)^2 = 2 * patchLoss s (x,y) := by
  have h (u v : Slice R) : ∑ i, patchEntry s i u * patchEntry s i v =
      (s.card:ℝ) - patchLoss s (u,v) := by
    simp [patchLoss,gram,ContinuousMap.sum_apply]
  have h0 (u : Slice R) : patchLoss s (u,u) = 0 := by simp only [patch_apply,loss,
    align_self,sub_self,Finset.sum_const_zero]
  have he : ∑ i, (patchEntry s i x - patchEntry s i y)^2 =
      (∑ i, patchEntry s i x * patchEntry s i x) + (∑ i, patchEntry s i y * patchEntry s i y)
        - 2 * ∑ i, patchEntry s i x * patchEntry s i y := by
    rw [← Finset.sum_add_distrib,Finset.mul_sum,← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [he,h,h,h,h0,h0]
  ring

variable {X I : Type*} [TopologicalSpace X] [CompactSpace X]

theorem cone_total (s : Finset I) (f : I → PairFn X) (hf : ∀ i, InCone (f i)) :
    InCone (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    rw [Finset.sum_empty]
    exact subset_closure FiniteGram.zero
  | insert i s hi ih =>
    rw [Finset.sum_insert hi]
    refine (isClosed_closure.preimage (show Continuous (fun k : PairFn X => f i + k) by
      fun_prop)).closure_subset_iff.mpr ?_ ih
    exact fun _ h => cone_add (hf i) h

def jetBound [Fintype I] (a : ℝ) (v : I → C(X,ℝ)) (i : I) : PairFn X :=
  (ContinuousMap.const _ a⁻¹ -
    ((v i).comp ContinuousMap.fst - (v i).comp ContinuousMap.snd)^2) * atomWeight a v

theorem jet_bound_gram [Fintype I] [DecidableEq I] {a : ℝ} (ha : 0 < a)
    (v : I → C(X,ℝ)) (i : I) : InCone (jetBound a v i) := by
  let w (j : Fin 2) : C(X,ℝ) := if j = 0 then -v i else 1
  let r (j : Fin 2) : Option I := if j = 0 then none else some i
  have h := form_gram w (array_reindex (jet_gram ha v) r)
  refine (congrArg InCone ?_).mpr h
  ext ⟨x,y⟩
  simp [arrayForm,Fin.sum_univ_two,jetBound,w,r,jetTerm]
  ring

#print axioms row_trace
#print axioms row_dot
#print axioms patch_apply
#print axioms patch_variation
#print axioms cone_total
#print axioms jet_bound_gram
end
end GapChain.Thermal

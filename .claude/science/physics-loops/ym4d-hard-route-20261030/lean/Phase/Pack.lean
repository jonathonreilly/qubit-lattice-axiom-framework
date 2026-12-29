import SpatialProduct

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def sides (X U : Upper) := (push TimeAxis.timeReflection X.val).juxt U.val

theorem sides_shift (Y V : Upper) (a : Fin 3 → ℝ) :
    sides (shifted Y a) (shifted V a) = push (translate (embedSpatial a)) (sides Y V) := by
  apply Subtype.ext
  rw [sides,sides,SepTuple.juxt_val (mirror_composable _ _),push_translate_val,
    SepTuple.juxt_val (mirror_composable _ _),mirror_list,mirror_list]
  simp only [shifted,push_translate_val,pushList_translate,List.map_append,List.map_map]
  congr 2
  funext f y
  apply congrArg f
  ext i
  fin_cases i <;> simp [TimeAxis.timeReflection,embedSpatial]

theorem sides_attach {σ : TupleFunctional} (hs : σ.IsPermInvariant) (X Y U V : Upper)
    (h : X.val.Composable Y.val) (g : U.val.Composable V.val)
    (h' : (sides X U).Composable (sides Y V)) :
    σ (sides (attachTuple X Y h) (attachTuple U V g)) = σ ((sides X U).juxt (sides Y V)) := by
  apply permute hs
  rw [SepTuple.juxt_val h',sides,SepTuple.juxt_val (mirror_composable _ _)]
  simp only [sides,SepTuple.juxt_val (mirror_composable _ _),mirror_list,attachTuple,
    SepTuple.juxt_val h,SepTuple.juxt_val g,List.map_append,List.append_assoc]
  apply List.Perm.append_left
  rw [← List.append_assoc,← List.append_assoc]
  exact List.perm_append_comm.append_right _

theorem later_attach (U V : Upper) (a : Fin 3 → ℝ) (t : ℝ≥0)
    (g : U.val.Composable (shifted V a).val)
    (g' : (later U t).val.Composable (shifted (later V t) a).val) :
    later (attachTuple U (shifted V a) g) t =
      attachTuple (later U t) (shifted (later V t) a) g' := by
  apply Subtype.ext
  apply Subtype.ext
  change (push (translate ((t:ℝ) • timeBasisVec)) (U.val.juxt (shifted V a).val)).val =
    ((later U t).val.juxt (shifted (later V t) a).val).val
  rw [push_translate_val,SepTuple.juxt_val g,SepTuple.juxt_val g']
  simp only [later,shifted,push_translate_val,pushList_translate,List.map_append,List.map_map]
  congr 2
  funext f y
  exact congrArg f (sub_right_comm _ _ _)

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def elem (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ))
    (t : ℝ≥0) (X U : PositiveSpan) : ℂ :=
  ⟪posClass σ p X,timeShift σ p t (posClass σ p U)⟫_ℂ

theorem packed {C : SystemsWithFiveBounds.LimitConstants}
    (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (t : ℝ≥0) (X Y U V : Upper) :
    Tendsto (fun n => elem σ p t (times (space n) (posTupleVec X) (posTupleVec Y))
      (times (space n) (posTupleVec U) (posTupleVec V))) atTop
      (𝓝 (elem σ p t (posTupleVec X) (posTupleVec U) *
        elem σ p t (posTupleVec Y) (posTupleVec V))) := by
  apply Metric.tendsto_nhds.mpr
  intro ε he
  filter_upwards [far_cluster C X.val Y.val he,far_cluster C U.val V.val he,
    far_cluster C (later U t).val (later V t).val he,
    far_cluster C (sides X (later U t)) (sides Y (later V t)) he] with n hx hu hg hh
  let a := space n
  have h₁ : X.val.Composable (shifted Y a).val := (hx σ hc).1
  have h₂ : U.val.Composable (shifted V a).val := (hu σ hc).1
  have h₃ : (later U t).val.Composable (shifted (later V t) a).val := (hg σ hc).1
  have ht := hh σ hc
  rw [← sides_shift] at ht
  have hm (A B : Upper) : elem σ p t (posTupleVec A) (posTupleVec B) =
      (σ (sides A (later B t)) : ℂ) := matrix hr A B t
  rw [times_tuple a X Y h₁,times_tuple a U V h₂,hm,hm,hm,later_attach U V a t h₂ h₃,
    sides_attach hs _ _ _ _ h₁ h₃ ht.1,dist_eq_norm,← Complex.ofReal_mul,
    ← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
  exact ht.2

#print axioms sides_shift
#print axioms sides_attach
#print axioms later_attach
#print axioms packed
end
end Phase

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

theorem packed_seq {C : SystemsWithFiveBounds.LimitConstants}
    {τ : ℕ → TupleFunctional} {b : ∀ n, IsPosSemidef (reflectionForm (τ n))}
    (hr : HasReconstruction σ p) (hr' : ∀ n, HasReconstruction (τ n) (b n))
    (hs : ∀ n, (τ n).IsPermInvariant)
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (τ n))
    (ht : ∀ W : SepTuple, Tendsto (fun n => τ n W) atTop (𝓝 (σ W)))
    {m : ℕ → ℕ} (hm : Tendsto m atTop atTop)
    (t : ℝ≥0) (X Y U V : Upper) :
    Tendsto (fun n => elem (τ n) (b n) t (times (space (m n)) (posTupleVec X) (posTupleVec Y))
      (times (space (m n)) (posTupleVec U) (posTupleVec V))) atTop
      (𝓝 (elem σ p t (posTupleVec X) (posTupleVec U) *
        elem σ p t (posTupleVec Y) (posTupleVec V))) := by
  have he (A B : Upper) : Tendsto
      (fun n => elem (τ n) (b n) t (posTupleVec A) (posTupleVec B)) atTop
      (𝓝 (elem σ p t (posTupleVec A) (posTupleVec B))) := by
    have heq (n) := matrix (hr' n) A B t
    simp only [elem,heq,matrix hr]
    exact (Complex.continuous_ofReal.tendsto _).comp (ht _)
  let f := fun n => elem (τ n) (b n) t (times (space (m n)) (posTupleVec X) (posTupleVec Y))
      (times (space (m n)) (posTupleVec U) (posTupleVec V))
  let g := fun n => elem (τ n) (b n) t (posTupleVec X) (posTupleVec U) *
    elem (τ n) (b n) t (posTupleVec Y) (posTupleVec V)
  suffices h₀ : Tendsto (fun n => f n - g n) atTop (𝓝 0) by
    have hh := h₀.add ((he X U).mul (he Y V))
    simpa only [g,sub_add_cancel,zero_add] using hh
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  filter_upwards [hm.eventually (far_cluster C X.val Y.val hε),
    hm.eventually (far_cluster C U.val V.val hε),
    hm.eventually (far_cluster C (later U t).val (later V t).val hε),
    hm.eventually (far_cluster C (sides X (later U t)) (sides Y (later V t)) hε)]
    with n hx hu hg hh
  let a := space (m n)
  have h₁ : X.val.Composable (shifted Y a).val := (hx _ (hc n)).1
  have h₂ : U.val.Composable (shifted V a).val := (hu _ (hc n)).1
  have h₃ : (later U t).val.Composable (shifted (later V t) a).val := (hg _ (hc n)).1
  have hd := hh _ (hc n)
  rw [← sides_shift] at hd
  have heq (A B : Upper) : elem (τ n) (b n) t (posTupleVec A) (posTupleVec B) =
      (τ n (sides A (later B t)) : ℂ) := matrix (hr' n) A B t
  dsimp only [f,g]
  rw [times_tuple a X Y h₁,times_tuple a U V h₂,heq,heq,heq,later_attach U V a t h₂ h₃,
    sides_attach (hs n) _ _ _ _ h₁ h₃ hd.1,dist_zero_right,← Complex.ofReal_mul,
    ← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
  exact hd.2

theorem packed {C : SystemsWithFiveBounds.LimitConstants}
    (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (t : ℝ≥0) (X Y U V : Upper) :
    Tendsto (fun n => elem σ p t (times (space n) (posTupleVec X) (posTupleVec Y))
      (times (space n) (posTupleVec U) (posTupleVec V))) atTop
      (𝓝 (elem σ p t (posTupleVec X) (posTupleVec U) *
        elem σ p t (posTupleVec Y) (posTupleVec V))) := by
  exact packed_seq (τ := fun _ => σ) (b := fun _ => p) hr (fun _ => hr) (fun _ => hs)
    (fun _ => hc) (fun _ => tendsto_const_nhds) tendsto_id t X Y U V

#print axioms packed_seq
#print axioms sides_shift
#print axioms sides_attach
#print axioms later_attach
#print axioms packed
end
end Phase

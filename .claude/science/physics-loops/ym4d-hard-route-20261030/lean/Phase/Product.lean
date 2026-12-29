import Permute
import Shift

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem permute {σ : TupleFunctional} (hs : σ.IsPermInvariant)
    {X Y : SepTuple} (h : X.val.Perm Y.val) : σ X = σ Y := by
  obtain ⟨e,he⟩ := list_reorder h
  have hv : Y.reorder e = X := Subtype.ext he
  rw [← hv]
  exact hs Y e

theorem translate_above (Y : SepTuple) :
    ∃ v, push (SeparatedTuples.translate v) Y ∈ supportedIn TimeAxis.upperHalfSpace := by
  have hk := Y.val.finite_toSet.isCompact_biUnion
    (f := fun f => tsupport f) (fun f hf => (Y.property.1 f hf).2)
  obtain ⟨b,hb⟩ := (hk.image (continuous_apply 3)).bddBelow
  refine ⟨(1-b) • timeBasisVec,?_⟩
  intro f hf
  rw [push_translate_val,pushList_translate] at hf
  obtain ⟨g,hg,rfl⟩ := List.mem_map.mp hf
  intro y hy
  have hy' : y - (1-b) • timeBasisVec ∈ tsupport g :=
    tsupport_comp_subset_preimage g (continuous_id.sub continuous_const) hy
  have h : b ≤ (y - (1-b) • timeBasisVec) 3 :=
    hb ⟨_, Set.mem_biUnion hg hy',rfl⟩
  change b ≤ y 3 - (1-b) * timeBasisVec 3 at h
  have he : timeBasisVec 3 = 1 := by
    simp [timeBasisVec,PeriodicLattice.coordVec,TimeAxis.timeIdx]
  rw [he,mul_one] at h
  exact (show 0 < y 3 by linarith)

theorem mirror_list (X : SepTuple) :
    (push TimeAxis.timeReflection X).val = X.val.map (fun f => f ∘ TimeAxis.timeReflection) := by
  have hi : Function.Involutive TimeAxis.timeReflection := by
    intro x
    ext i
    fin_cases i <;> simp [TimeAxis.timeReflection]
  have he : invMap TimeAxis.timeReflection = TimeAxis.timeReflection := by
    funext x
    obtain ⟨y,rfl⟩ := hi.surjective x
    rw [hi y]
    exact Function.leftInverse_invFun hi.injective y
  rw [ConditionDefaults.push_val separatedTuples_basic.1
    (ConditionDefaults.isEuclidIsometry_timeReflection unit_normal_reflection_lattice_mirror),
    pushList,he]

theorem mirror_composable (X Y : Upper) : (push TimeAxis.timeReflection X.val).Composable Y.val := by
  have hc : Continuous TimeAxis.timeReflection := by
    apply continuous_pi
    intro i
    fin_cases i <;> simp [TimeAxis.timeReflection] <;> fun_prop
  intro f hf g hg
  rw [mirror_list] at hf
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hf
  apply Set.disjoint_left.mpr
  intro y hy hz
  have h₁ : 0 < -y 3 := X.property a ha
    (show TimeAxis.timeReflection y ∈ tsupport a from tsupport_comp_subset_preimage a hc hy)
  have h₂ : 0 < y 3 := Y.property g hg hz
  linarith

def doublet (X : Upper) := (push TimeAxis.timeReflection X.val).juxt X.val

def attachTuple (X W : Upper) (h : X.val.Composable W.val) : Upper :=
  ⟨X.val.juxt W.val,by
    intro f hf
    rw [SepTuple.juxt_val h] at hf
    exact (List.mem_append.mp hf).elim (X.property f) (W.property f)⟩

theorem doublet_shift (V : Upper) (a : Fin 3 → ℝ) :
    doublet (shifted V a) = push (translate (embedSpatial a)) (doublet V) := by
  apply Subtype.ext
  rw [doublet,doublet,SepTuple.juxt_val (mirror_composable _ _),push_translate_val,
    SepTuple.juxt_val (mirror_composable _ _),mirror_list,mirror_list]
  simp only [shifted,push_translate_val,pushList_translate,List.map_append,List.map_map]
  congr 2
  funext f y
  apply congrArg f
  ext i
  fin_cases i <;> simp [TimeAxis.timeReflection,embedSpatial]

theorem doublet_join {σ : TupleFunctional} (hs : σ.IsPermInvariant) (X W : Upper)
    (h : X.val.Composable W.val) (h' : (doublet X).Composable (doublet W)) :
    σ (doublet (attachTuple X W h)) = σ ((doublet X).juxt (doublet W)) := by
  apply permute hs
  rw [SepTuple.juxt_val h',doublet,SepTuple.juxt_val (mirror_composable _ _)]
  simp only [doublet,SepTuple.juxt_val (mirror_composable _ _),mirror_list,attachTuple,
    SepTuple.juxt_val h,List.map_append,List.append_assoc]
  apply List.Perm.append_left
  rw [← List.append_assoc,← List.append_assoc]
  exact List.perm_append_comm.append_right _

theorem cross_join (X W : Upper) (h : X.val.Composable W.val)
    (h' : (doublet X).Composable W.val) :
    (push TimeAxis.timeReflection X.val).juxt (attachTuple X W h).val = (doublet X).juxt W.val := by
  apply Subtype.ext
  rw [SepTuple.juxt_val h',SepTuple.juxt_val (mirror_composable _ _)]
  simp only [doublet,SepTuple.juxt_val (mirror_composable _ _),attachTuple,
    SepTuple.juxt_val h,List.append_assoc]

#print axioms permute
#print axioms translate_above
#print axioms mirror_list
#print axioms mirror_composable
#print axioms doublet_shift
#print axioms doublet_join
#print axioms cross_join
end
end Phase

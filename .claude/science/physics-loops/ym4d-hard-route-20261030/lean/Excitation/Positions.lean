import Spatial

/-! The translated measurements come from genuine positive-time test tuples. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

def shifted (X : Upper) (a : Fin 3 → ℝ) : Upper :=
  ⟨push (translate (embedSpatial a)) X.val, by
    intro f hf
    rw [push_translate_val,pushList_translate] at hf
    obtain ⟨g,hg,rfl⟩ := List.mem_map.mp hf
    intro y hy
    have hs := X.property g hg (show y - embedSpatial a ∈ tsupport g from
      tsupport_comp_subset_preimage g (continuous_id.sub continuous_const) hy)
    change 0 < y 3 - (0:ℝ) at hs
    exact (show 0 < y 3 by simpa using hs)⟩

theorem vector_shifted (hr : HasReconstruction σ hp) (X : Upper) (a : Fin 3 → ℝ) :
    posClass σ hp (posTupleVec (shifted X a)) =
      spaceShift σ hp a (posClass σ hp (posTupleVec X)) := by
  have he := hr.2.2.1.2.1 0 (posTupleVec (shifted X a))
  have hz : embedSpatial 0 = 0 := by ext i; fin_cases i <;> rfl
  rw [hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,hz] at he
  rw [he,hr.2.2.1.2.1]
  have hid (Y : SepTuple) : push (SeparatedTuples.translate 0) Y = Y := by
    apply Subtype.ext
    rw [push_translate_val, pushList_translate]
    convert List.map_id Y.val using 2
    funext f t
    exact congrArg f (sub_zero t)
  simp only [posTupleVec,pushSpan_basisVec,hid,shifted]

def evolved (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (X : Upper)
    (a : Fin 3 → ℝ) (t : ℝ≥0) :=
  timeShift σ hp t (spaceShift σ hp a (localState σ hp X))

def signalVec (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (X : Upper)
    (a : Fin 3 → ℝ) (t : ℝ≥0) :=
  timeShift σ hp t (move (timeShift σ hp) (posClass σ hp (posTupleVec (shifted X a))))

theorem signal_norm (hr : HasReconstruction σ hp) (X : Upper) (a : Fin 3 → ℝ) (k : ℕ) :
    ‖signalVec σ hp X a k‖^2 = obs σ (posTupleVec X) k := by
  let T := timeShift σ hp
  let U := spaceShift σ hp
  let x := posClass σ hp (posTupleVec X)
  rw [readout hr,orbit,signalVec,vector_shifted hr]
  have hm : move T (U a x) = U a (move T x) := by
    change U a x - T (1+1) (U a x) = U a (x - T (1+1) x)
    rw [map_sub]
    exact congrArg (U a x - ·) (time_space hr _ _ _)
  rw [hm,time_space hr,shift_norm hr]

theorem signal_sub (hr : HasReconstruction σ hp) (X : Upper) (a : Fin 3 → ℝ) (t : ℝ≥0) :
    signalVec σ hp X a t = evolved σ hp X a t - evolved σ hp X a (t+(1+1)) := by
  let x := posClass σ hp (posTupleVec X)
  let T := timeShift σ hp
  let U := spaceShift σ hp
  let Ω := vacuum σ hp
  have d := dynamics hr
  have hz : U a Ω = Ω := hr.2.2.1.2.2.2.2.2.1 a
  rw [signalVec,vector_shifted hr,evolved,evolved,d.add]
  change T t (U a x - T (1+1) (U a x)) =
    T t (U a (x - ⟪Ω,x⟫_ℂ • Ω)) - T t (T (1+1) (U a (x - ⟪Ω,x⟫_ℂ • Ω)))
  have hf : ∀ u, T u Ω = Ω := d.fixed
  simp only [map_sub,map_smul,hz,hf]
  abel

#print axioms vector_shifted
#print axioms signal_norm
#print axioms signal_sub
end
end Excitation

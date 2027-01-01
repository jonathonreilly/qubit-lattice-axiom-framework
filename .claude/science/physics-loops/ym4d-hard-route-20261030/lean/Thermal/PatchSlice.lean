import Thermal.PatchAxes
import Thermal.SpatialSecond

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section

variable {R : Box} {β u : ℝ}

structure SlicePatch (R : Box) where
  axis : Fin 3
  edges : Finset (Edge R)
  transverse : ∀ e ∈ edges, axis ≠ e.2
  common : Fin (spatialSides R axis)
  atLayer : ∀ e ∈ edges, e.1 axis = common

def plaquetteLoss (i : Fin 3) (e : Edge R) : C(Slice R,ℝ) :=
  let f (q : Slice R) :=
    (q (e.1,i) * q (spatialStep e.1 i,e.2),q e * q (spatialStep e.1 e.2,i))
  ⟨(fun p : SU2 × SU2 => loss p.1 p.2) ∘ f,loss_cont.comp (show Continuous f by
    unfold f
    fun_prop)⟩

def sliceLoss (s : SlicePatch R) : C(Slice R,ℝ) :=
  ∑ e : ↥s.edges, plaquetteLoss s.axis e.val

def sliceTilt (s : SlicePatch R) (c : ℝ) : C(Slice R,ℝ) :=
  ⟨fun q => Real.exp (c * sliceLoss s q), by fun_prop⟩

theorem slice_moment (s : SlicePatch R) (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hv : R.Valid) (t : ℕ) :
    weighted (cylinder β R t) (firstWeight (sliceTilt s ((1-u)*β))) ≤
      (u^(2*s.edges.card))⁻¹ * Z β (2*(t+1)) R := by
  let a := t+t+2
  let z (e : ↥s.edges) := site a R (0,e.val.1)
  let d (e : ↥s.edges) := e.val.2.succ
  have hd (e) : s.axis.succ ≠ d e :=
    fun h => s.transverse _ e.property (Fin.succ_inj.mp h)
  have hf : Function.Injective (fun e => (z e,d e)) := by
    intro e f h
    have hx : z e = z f := congrArg Prod.fst h
    have hi : d e = d f := congrArg Prod.snd h
    exact Subtype.ext (Prod.ext (congrArg Prod.snd ((site a R).injective hx)) (Fin.succ_inj.mp hi))
  have hz (e) : z e s.axis.succ = s.common := s.atLayer _ e.property
  have h := wilson_patch_moment hb hu h1 (spatial_period hv t) s.axis.succ z d hd hf s.common hz
  rw [Fintype.card_coe] at h
  rw [show 2*(t+1) = t+t+2 by omega]
  refine le_trans (le_of_eq ?_) h
  apply spatial_insert hb.le t _ _ (layerTilt_cont _ _ z d hd)
  intro U
  apply congrArg (fun x : ℝ => Real.exp (((1-u)*β)*x))
  simp only [sliceLoss,ContinuousMap.sum_apply]
  refine Finset.sum_congr rfl fun e _ => ?_
  exact spatial_entry a 0 e.val.1 s.axis e.val.2 U

#print axioms slice_moment
end
end GapChain.Thermal

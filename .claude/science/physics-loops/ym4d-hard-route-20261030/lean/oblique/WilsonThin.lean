import WilsonPack
import WilsonBarrier

/-!
A limitation of the consecutive-cut estimate on the original
periodic SU(2) law, uniform at large β. This is a lower bound on
an upper estimate. It gives no lower bound on the physical pair.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Overlap
open Fold
variable {G : GaugeModel} {β : ℝ} {N : ℕ} [NeZero N]

def assemble (w : Frame G β) (cy : Cyclic G) (symm : SymmTrace G) (r : ℕ)
    (hr : 24 ≤ r) (room : 2*r+6 ≤ N) : Patches (box N) β G r where
  rotate := turns w
  frame := frames w
  off s y hy := (untouched w s hr room y hy).1
  same s y hy := (untouched w s hr room y hy.le).2
  profiles U := by
    refine ⟨-β * action G U, -β * action G (flip (box N) r U),
      fun i => increment w (center N r i) id U,
      fun i => increment w (center N r i) (flip (box N) r) U,
      fun _ => span w _ cy symm (by omega) U,
      fun i => mixed w cy (flat_center hr room i) (by omega) U,?_,?_⟩
    · exact fun s => additive_log w s hr room U false
    · exact fun s => additive_log w s hr room U true

theorem thin (hβ : 1 ≤ β) (r k : ℕ) (hr : 24 ≤ r) (room : 2*(r+k)+6 ≤ N)
    (last : 0 < powerAt (box N) β selectedGauge (r+k)) :
    (1 - rho^r/(1-rho)) * powerAt (box N) β selectedGauge r ≤
      bound (box N) β (fun j => r+j) selectedGauge k := by
  have : SecondCountableTopology selectedGauge.Carrier :=
    TopologicalSpace.secondCountableTopology_induced
      (Matrix.specialUnitaryGroup (Fin 2) ℂ) (Fin 2 → Fin 2 → ℂ) (fun g => g.val)
  obtain ⟨w⟩ := Two.frame β hβ
  have symm : SymmTrace selectedGauge := su_symm 2 (by decide)
  have cy : Cyclic selectedGauge := su_cyclic 2 (by decide)
  exact interval (box N) β (su_cont 2 le_rfl) symm cy r k (by omega)
    (fun j hj => assemble w cy symm _ (by omega) (by omega)) last

#print axioms assemble
#print axioms thin
end ObliqueWilson.Overlap

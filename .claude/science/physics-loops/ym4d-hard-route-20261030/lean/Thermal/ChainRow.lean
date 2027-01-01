import Thermal.PickRow
import Thermal.EntropyUpper

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)}

def rowAt (k : PairFn (Slice R)) (x : Slice R) : C(Slice R, ℝ) :=
  ⟨fun y => k (x,y),by fun_prop⟩

def colAt (k : PairFn (Slice R)) (p : Slice R × Slice R) : C(Slice R, ℝ) :=
  ⟨fun x => k (x,p.2) / k p,by fun_prop⟩

theorem det_error (hk : StrictAmp k) (p : Slice R × Slice R) :
    (∫ z, (k z - colAt k p z.1 * lastWeight (rowAt k p.1) z)^2 ∂boundaryLaw R) * k p^2 =
      rowError k p := by
  rw [← integral_mul_const]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  change (k z - k (z.1,p.2) / k p * k (p.1,z.2))^2 * k p^2 =
    (k p * k z - k (p.1,z.2) * k (z.1,p.2))^2
  have hp := hk p
  field_simp

theorem chain_row (hk : StrictAmp k) {A H : ℝ} (hh : 0 ≤ H)
    (hl : ∀ x y u v, Real.log (k (x,y)) - Real.log (k (u,y)) -
      (Real.log (k (x,v)) - Real.log (k (u,v))) ≤ H)
    (h : (4*H+3) * (2 * (costMass k ^ 2 - mass2 (sliceHaar R) (overlap (sliceHaar R) k))) ≤
      A * costMass k) :
    ∃ x, ∀ s, chainCost s k (lastWeight (rowAt k x)) ≤ A := by
  obtain ⟨p,hp⟩ := pick_row k h
  have hu : StrictAmp (firstWeight (colAt k p)) := fun z => div_pos (hk _) (hk _)
  have hq : StrictAmp (lastWeight (rowAt k p.1)) := fun z => hk _
  refine ⟨p.1,fun s => (chain_upper s hk hq hu hh ?_).trans ?_⟩
  · intro z
    change Real.log (k z) - Real.log (k (p.1,z.2)) -
      Real.log (k (z.1,p.2) / k p) ≤ H
    rw [Real.log_div (hk _).ne' (hk _).ne']
    exact hl z.1 z.2 p.1 p.2
  · apply le_of_mul_le_mul_right _ (sq_pos_of_pos (hk p))
    rw [mul_assoc,det_error hk]
    exact hp

#print axioms det_error
#print axioms chain_row
end
end GapChain.Thermal

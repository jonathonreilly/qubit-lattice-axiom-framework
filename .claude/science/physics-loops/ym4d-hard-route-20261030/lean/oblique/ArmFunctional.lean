import ArmShortSquare

/-! Finite linear combinations commute with the positive
energy integral. Keep integrability in the statement. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


variable {j : ℕ}

def Lifts (j : ℕ) (u : (ℕ → ℝ) → ℝ) : Prop :=
  Integrable (fun z => u (modeData (still p) origin j z)) p.law.μ ∧
    u (data (still p) origin j) = ∫ z, u (modeData (still p) origin j z) ∂p.law.μ

variable {p} {u v : (ℕ → ℝ) → ℝ}

theorem at_index (i : ℕ) : Lifts p j (fun f => f i) :=
  ⟨entry (still p) origin j i,rfl⟩

theorem Lifts.mul (a : ℝ) (h : Lifts p j u) : Lifts p j (fun f => a * u f) :=
  ⟨h.1.const_mul _,by dsimp only; rw [integral_const_mul,h.2]⟩

theorem Lifts.add (h : Lifts p j u) (g : Lifts p j v) :
    Lifts p j (fun f => u f + v f) :=
  ⟨h.1.add g.1,by dsimp only; rw [integral_add h.1 g.1,h.2,g.2]⟩

theorem Lifts.sub (h : Lifts p j u) (g : Lifts p j v) :
    Lifts p j (fun f => u f - v f) :=
  ⟨h.1.sub g.1,by dsimp only; rw [integral_sub h.1 g.1,h.2,g.2]⟩

theorem combine (s : Finset ℕ) (w : ℕ → (ℕ → ℝ) → ℝ)
    (h : ∀ i ∈ s, Lifts p j (w i)) : Lifts p j (fun f => ∑ i ∈ s, w i f) := by
  have a := fun i hi => (h i hi).1
  refine ⟨integrable_finsetSum s a,?_⟩
  rw [integral_finsetSum s a]
  exact sum_congr rfl fun i hi => (h i hi).2

theorem lifts_form (k : ℕ) : Lifts p j (form j k) := by
  unfold form
  refine combine _ (fun a f => ∑ b ∈ range (width j+1),
    (half j k).coeff a * (half j k).coeff b * f (a+b)) fun a _ => ?_
  exact combine _ (fun b f => (half j k).coeff a * (half j k).coeff b * f (a+b))
    fun _ _ => Lifts.mul _ (at_index _)

theorem lifts_forecast (k : ℕ) : Lifts p j (forecast j k) := by
  have a : Lifts p j (estimate j k) :=
    combine _ (fun i f => (short j k).coeff i * f i) fun _ _ => Lifts.mul _ (at_index _)
  have d : Lifts p j Recovery.second :=
    ((at_index 2).sub (Lifts.mul 2 (at_index 1))).add (at_index 0)
  exact a.add (Lifts.mul _ d)

#print axioms combine
#print axioms lifts_form
#print axioms lifts_forecast
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward

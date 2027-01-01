import ChargePoint

/-! Energy support defined by scalar measures, including continuous
spectrum. The support of a pushforward need not be a set of eigenvalues. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def law (x : H) : Measure ℝ :=
  (diagPos hE.isPVM x).map (fun p => p 0)

def energies : Set ℝ := {e | ∃ x : H, e ∈ (law hE x).support}

theorem project_law (a : ℝ) (x : H) :
    E (band a) x = 0 ↔ law hE x (Set.Ioo 0 a) = 0 := by
  rw [project_iff hE,ae_iff,law,Measure.map_apply (measurable_pi_apply 0) measurableSet_Ioo]
  simp only [not_not]
  rfl

theorem clear_iff (a : ℝ) :
    E (band a) = 0 ↔ ∀ e ∈ energies hE, 0 < e → a ≤ e := by
  constructor
  · rintro z e ⟨x,hx⟩ he
    by_contra! h
    have q := (Measure.mem_support_iff_forall e).mp hx (Set.Ioo 0 a)
      (Ioo_mem_nhds he h)
    exact q.ne' ((project_law hE a x).mp (by rw [z]; rfl))
  · intro h
    ext x
    apply (project_law hE a x).mpr
    have t : ∀ᵐ e ∂law hE x, e ∉ Set.Ioo (0 : ℝ) a := by
      filter_upwards [Measure.support_mem_ae] with e he
      exact fun m => (h e ⟨x,he⟩ m.1).not_gt m.2
    simpa only [ae_iff,not_not,Set.ofPred_mem_eq] using t

theorem has_energy (m : Moves T) : ∃ e ∈ energies hE, 0 < e := by
  obtain ⟨u,_,h⟩ := excited_band hE m
  rw [ne_eq,clear_iff hE] at h
  push Not at h
  obtain ⟨e,hp,he,_⟩ := h
  exact ⟨e,hp,he⟩

theorem energy_bound {F : Corners E} (I : Implements T E F) {a : ℝ}
    (z : F.N a = 0) : ∀ e ∈ energies hE, 0 < e → a ≤ e :=
  (clear_iff hE _).mp (exclude hE I z)

#print axioms project_law
#print axioms clear_iff
#print axioms has_energy
#print axioms energy_bound
end StressCharge.Wightman

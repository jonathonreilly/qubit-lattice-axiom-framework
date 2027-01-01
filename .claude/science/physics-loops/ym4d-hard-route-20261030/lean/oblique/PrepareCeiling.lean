import PrepareShell

/-! The momentum law is unchanged. Use auxiliary nonnegative
coefficients realizing the actual signal at each time in the
allowed interval. All short-grid comparisons stay in the same law. -/
noncomputable section
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (M : Momentum p) (P : Shape)

def upper (p : FaceRay.Data α) (r : ℝ) := ceiling (p.u r).V (p.u r).D

theorem auxiliary {f : ℝ → ℝ} (ok : ∀ t, 0 < t → 0 ≤ f t ∧ f t ≤ upper p t) :
    ∃ q : FaceRay.Data α, q.law = p.law ∧ ∀ t, 0 < t → f t = (q.u t).H := by
  have h (t : ℝ) : ∃ s : FaceRay.Shell, s.V = (p.u t).V ∧ s.D = (p.u t).D ∧
      (0 < t → f t = s.H) := by
    by_cases a : 0 < t
    · obtain ⟨l,m,_⟩ := feasible (p.u t)
      obtain ⟨s,x,y,z⟩ := realize_shell l m (ok t a).1 (ok t a).2
      exact ⟨s,x,y,fun _ => z.symm⟩
    exact ⟨p.u t,rfl,rfl,fun b => (a b).elim⟩
  choose s v d g using h
  exact ⟨⟨p.law,s,fun t ht => (v t).trans (p.heat t ht),
    fun t ht => (d t).trans (p.derivative t ht)⟩,rfl,g⟩

theorem same_grids (g : Grids M P L X) {s : FaceRay.Data α} (e : s.law = p.law) :
    ∃ A : Momentum s, Grids A P L X := by
  obtain ⟨l,v,h,d⟩ := p
  obtain ⟨r,w,a,c⟩ := s
  change r = l at e
  subst r
  exact ⟨⟨M.k,M.measurable,M.cone⟩,g⟩

variable {F : Corners E} (I : VacuumCharges T E F)
variable {D q : ℕ} {A : ℝ}
  (growth : PolynomialBound F D) (iso : Isotropic T F) (loc : LocalColumns T F D)
  (ha : 0 < A) (turns : Rotates T F D A)
  (bound : ∀ t, 0 < t → t^2 * Pulse.value hE F t ≤ upper p t)
  (g : Grids M P L X) (align : Aligned L)

include unique b I growth iso loc ha turns bound g align in
theorem spectral_of_upper (hq : 0 < q) (hd : q+5 ≤ D)
    (h : Dips L X ∨ SmallProducts L X q ∨ TwoReadings L X q) : SpectralGap E := by
  have c := (thermal hE growth iso).pos
  obtain ⟨s,e,k⟩ := auxiliary (p:=p) (f:=fun t => t^2 * Pulse.value hE F t)
    (fun t ht => ⟨mul_nonneg (sq_nonneg _) (c t ht),bound t ht⟩)
  obtain ⟨M',g'⟩ := same_grids L X M P g e
  rcases h with d|d|d
  · exact spectral_of_dips hE I unique b L X M' P growth iso loc ha turns k g' align (by omega) d
  · exact spectral_of_small_products hE I unique b L X M' P hq hd growth iso loc ha turns k g' align d
  · exact spectral_of_local_columns hE I unique b L X M' P hq hd growth iso loc ha turns k g' align d

#print axioms auxiliary
#print axioms same_grids
#print axioms spectral_of_upper
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint

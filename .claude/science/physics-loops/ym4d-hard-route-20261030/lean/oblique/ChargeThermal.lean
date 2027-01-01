import ChargeIsotropy

/-! Existence of a common heat function and its short-time bound
from polynomial corners and equal finite-cutoff vacuum norms. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

def Isotropic (T : HermitianScalarTheory H) (F : Corners E) : Prop :=
  ∀ v, 0 < v → ∀ i, ‖F.field v i T.vacuum‖ = ‖F.field v 0 T.vacuum‖

def value (hE : T.IsEnergyMomentumMeasure E) (F : Corners E) (t : ℝ) :=
  ⨆ v : ℝ, readHeat hE F 0 t (max v 1)

variable (p : PolynomialBound F D) (iso : Isotropic T F) {t : ℝ} (ht : 0 < t)

include p ht in
theorem heat_limit :
    Tendsto (readHeat hE F 0 t) atTop (𝓝 (value hE F t)) := by
  let f := fun v => readHeat hE F 0 t (max v 1)
  have z : ∀ v : ℝ, 0 < max v 1 := fun v => zero_lt_one.trans_le (le_max_right _ _)
  have m : Monotone f := fun a b h => (compare_heat (F := F) hE ht 0
    (z a) (max_le_max h (le_refl 1))).1
  obtain ⟨V,_,env⟩ := p
  let s := min t 1
  have hs : 0 < s := lt_min ht zero_lt_one
  have b : BddAbove (Set.range f) := by
    refine ⟨3 * limitCost D V / s^(2*D),?_⟩
    rintro _ ⟨v,rfl⟩
    apply (cooler hE (F.field (max v 1) 0 T.vacuum) hs (min_le_left t 1)).trans
    rw [le_div_iff₀ (by positivity),mul_comm]
    exact finite_uv hE hs (min_le_right t 1) env 0 (z v)
  refine (tendsto_atTop_ciSup m b).congr' ?_
  filter_upwards [eventually_ge_atTop (1:ℝ)] with v hv
  simp only [f,max_eq_left hv]

include iso in
theorem component_heat (i : Fin 3) {v : ℝ} (hv : 0 < v) (t : ℝ) :
    readHeat hE F i t v = readHeat hE F 0 t v := by
  apply heat_eq
  intro a ha
  have c : ∀ j, F.field v j T.vacuum = E (low v) (F.field v j T.vacuum) := by
    intro j
    simpa only [vacuum_low hE hv] using F.compress v v hv le_rfl j T.vacuum
  rcases le_total a v with h|h
  · have b : ∀ j, F.field a j T.vacuum = E (low a) (F.field v j T.vacuum) := by
      intro j
      simpa only [vacuum_low hE ha] using F.compress a v ha h j T.vacuum
    rw [← b,← b,iso a ha i]
  · have b : ∀ j, E (low a) (F.field v j T.vacuum) = F.field v j T.vacuum := by
      intro j
      rw [c j,nested hE h]
    rw [b,b,iso v hv i]

def thermal (p : PolynomialBound F D) (iso : Isotropic T F) : Thermal hE F where
  Q := value hE F
  limit i t ht := by
    apply (heat_limit hE p ht).congr'
    filter_upwards [eventually_gt_atTop 0] with v hv
    exact (component_heat hE iso i hv t).symm

include p in
theorem short_time (q : Thermal hE F) :
    ∃ U, 0 < U ∧ UV q.Q D U := by
  obtain ⟨V,_,env⟩ := p
  refine ⟨3 * limitCost D V + 1,by unfold limitCost; positivity,fun t h l => ?_⟩
  apply le_of_tendsto ((q.limit 0 t h).const_mul (t^(2*D)))
  filter_upwards [eventually_gt_atTop 0] with v hv
  exact (finite_uv hE h l env 0 hv).trans (le_add_of_nonneg_right zero_le_one)

#print axioms heat_limit
#print axioms component_heat
#print axioms thermal
#print axioms short_time
end StressCharge.Wightman.Pulse

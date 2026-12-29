import Formulation.WilsonDefinitions

/-!
Finite Wilson correlations in the November fixture. A four-plane
contrast is read from four strictly positive local changes of weight.
No identifications with continuum fields are made here.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson

variable (G : GaugeModel) {N : ℕ}

def atCorner (x : Site N) (a b : Fin 4) (h : a < b) (U : Field G N) :=
  (energy G U ⟨(x,a,b),h⟩ + energy G U ⟨(x-Pi.single a 1,a,b),h⟩ +
    energy G U ⟨(x-Pi.single b 1,a,b),h⟩ +
    energy G U ⟨(x-Pi.single a 1-Pi.single b 1,a,b),h⟩)/4

def sides (x : Site N) (i : Bool) (U : Field G N) :=
  if i then atCorner G x 1 2 (by decide) U + atCorner G x 1 3 (by decide) U
  else atCorner G x 0 2 (by decide) U + atCorner G x 0 3 (by decide) U

def mark (x : Site N) (U : Field G N) := sides G x false U - sides G x true U

/-- Average multiplier 1+Re χ/2, with the trace normalized by dimension. -/
def tilt (x : Site N) (i : Bool) (U : Field G N) := 3/2 - sides G x i U / 4

theorem tilt_bounds (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
    (x : Site N) (i : Bool) (U : Field G N) :
    1/2 ≤ tilt G x i U ∧ tilt G x i U ≤ 3/2 := by
  have face (p : Face N) : 0 ≤ energy G U p ∧ energy G U p ≤ 2 := by
    rcases p with ⟨⟨y,a,b⟩,h⟩
    dsimp only [energy]
    have t := abs_le.mp (tr (U y a * U (y + Pi.single a 1) b *
      (U (y + Pi.single b 1) a)⁻¹ * (U y b)⁻¹))
    constructor <;> linarith
  have localBound (a b : Fin 4) (h : a < b) :
      0 ≤ atCorner G x a b h U ∧ atCorner G x a b h U ≤ 2 := by
    unfold atCorner
    have b₁ := face ⟨(x,a,b),h⟩
    have b₂ := face ⟨(x-Pi.single a 1,a,b),h⟩
    have b₃ := face ⟨(x-Pi.single b 1,a,b),h⟩
    have b₄ := face ⟨(x-Pi.single a 1-Pi.single b 1,a,b),h⟩
    constructor <;> linarith
  unfold tilt sides
  cases i <;> simp only [Bool.false_eq_true, ↓reduceIte] <;> constructor <;>
    linarith [localBound 0 2 (by decide),localBound 0 3 (by decide),
      localBound 1 2 (by decide),localBound 1 3 (by decide)]

theorem su_bound (r : ℕ) (hr : 2 ≤ r) (g : Matrix.specialUnitaryGroup (Fin r) ℂ) :
    |(specialUnitary r hr).normalizedRealTrace g| ≤ 1 := by
  change |((g : Matrix (Fin r) (Fin r) ℂ).trace).re / (r:ℝ)| ≤ 1
  have p : 0 < (r:ℝ) := by exact_mod_cast (by omega : 0 < r)
  rw [abs_div,abs_of_pos p,div_le_iff₀ p,one_mul]
  refine (Complex.abs_re_le_norm _).trans ?_
  rw [Matrix.trace]
  refine (norm_sum_le _ _).trans ?_
  have h : (g : Matrix (Fin r) (Fin r) ℂ) ∈ Matrix.unitaryGroup (Fin r) ℂ := g.property.1
  simpa using Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => entry_norm_bound_of_unitary h i i)

theorem su_cont (r : ℕ) (hr : 2 ≤ r) :
    Continuous (specialUnitary r hr).normalizedRealTrace := by
  change Continuous (fun g : Matrix.specialUnitaryGroup (Fin r) ℂ =>
    ((g : Matrix (Fin r) (Fin r) ℂ).trace).re / (r:ℝ))
  exact (Complex.continuous_re.comp continuous_subtype_val.matrix_trace).div_const _

variable (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem face_cont (ct : Continuous G.normalizedRealTrace) (p : Face N) :
    Continuous (fun U : Field G N => energy G U p) := by
  rcases p with ⟨⟨x,a,b⟩,h⟩
  dsimp only [energy]
  apply continuous_const.sub
  apply ct.comp
  fun_prop

include ct in
theorem tilt_cont (x : Site N) (i : Bool) : Continuous (tilt G x i) := by
  have k (a b : Fin 4) (h : a < b) : Continuous (atCorner G x a b h) :=
    ((((face_cont G ct _).add (face_cont G ct _)).add
      (face_cont G ct _)).add (face_cont G ct _)).div_const 4
  cases i <;> exact continuous_const.sub (((k _ _ _).add (k _ _ _)).div_const _)

variable [NeZero N] [SecondCountableTopology G.Carrier]

include ct in
theorem probability : IsProbabilityMeasure (law G N β) := by
  let μ := Measure.pi fun _ : Site N => Measure.pi fun _ : Fin 4 => haar G
  let w := fun U : Field G N => Real.exp (-β * action G U)
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  have : IsProbabilityMeasure μ := by unfold μ; infer_instance
  have h : Continuous w := by
    unfold w action
    apply Real.continuous_exp.comp
    exact continuous_const.mul (continuous_finsetSum _ fun p _ => face_cont G ct p)
  have wpos : 0 < ∫ V, w V ∂μ := by
    have hi : Integrable w μ := h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le) hi).mpr
    rw [show Function.support w = Set.univ from Set.eq_univ_of_forall
      (fun U => (Real.exp_pos _).ne'),measure_univ]
    exact zero_lt_one
  let f := fun U => w U / ∫ V, w V ∂μ
  have hi : Integrable f μ :=
    (h.div_const _).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have a : 0 ≤ᵐ[μ] f := ae_of_all _ fun _ => div_nonneg (Real.exp_pos _).le wpos.le
  constructor
  change μ.withDensity (fun U => ENNReal.ofReal (f U)) Set.univ = 1
  rw [withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ,
    ← ofReal_integral_eq_lintegral_ofReal hi a]
  unfold f
  rw [integral_div, div_self wpos.ne', ENNReal.ofReal_one]

def pair (x : Site N) := ∫ U, mark G 0 U * mark G x U ∂law G N β
def modified (x : Site N) (i j : Bool) := ∫ U, tilt G 0 i U * tilt G x j U ∂law G N β

def contrast (x : Site N) :=
  modified G β x true true - modified G β x true false -
  (modified G β x false true - modified G β x false false)

include ct in
theorem identity (x : Site N) : pair G β x = 16 * contrast G β x := by
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have h (i j : Bool) : Integrable (fun U => tilt G 0 i U * tilt G x j U) (law G N β) :=
    ((tilt_cont G ct 0 i).mul (tilt_cont G ct x j)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  unfold pair contrast modified
  rw [← integral_sub (h true true) (h true false),← integral_sub (h false true) (h false false),
    ← integral_sub ((h true true).sub' (h true false)) ((h false true).sub' (h false false)),← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with U
  unfold mark tilt
  ring

#print axioms tilt_bounds
#print axioms su_bound
#print axioms su_cont
#print axioms probability
#print axioms identity
end ObliqueWilson

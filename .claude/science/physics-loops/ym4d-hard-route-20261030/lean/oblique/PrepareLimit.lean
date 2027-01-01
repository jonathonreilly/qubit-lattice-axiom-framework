import PrepareFixedHeat
import PrepareCauchy

/-! One mixed two-point test suffices for the entire sequence of
local approximations. No separability and no prior point operator
are required for this version. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

variable {hE}
variable {N : VacuumNet T} (S : ShortDistance hE N D)

def ShortDistance.Mixed (t : ℝ) : Prop :=
  ∀ i, ∀ ε : ℝ, 0 < ε → ∃ K : ℕ, ∀ n ≥ K, ∀ m ≥ K,
    heat hE (S.op i n T.vacuum - S.op i m T.vacuum) t < ε

def ShortDistance.Converges (F : Corners E) : Prop :=
  ∀ i v, 0 < v → Tendsto (fun n => truncate E (S.op i n) v) atTop (𝓝 (F.field v i))

def ShortDistance.Symmetric : Prop :=
  ∀ i, ∃ U : Op H, (∀ z, ‖U z‖ = ‖z‖) ∧
    (∀ v, 0 < v → Commute U (E (low v))) ∧
    ∀ᶠ n in atTop, U (S.op 0 n T.vacuum) = S.op i n T.vacuum

theorem ShortDistance.vacuum_cauchy {t : ℝ} (ht : 0 < t) (mixed : S.Mixed t) (i : Fin 3)
    (s : ℝ) : CauchySeq (fun n => E (low s) (S.op i n T.vacuum)) := by
  apply Metric.cauchySeq_iff.mpr
  intro ε he
  obtain ⟨K,h⟩ := mixed i (ε^2 / Real.exp (t*s)) (by positivity)
  refine ⟨K,fun m hm n hn => ?_⟩
  rw [dist_eq_norm,← map_sub,← sq_lt_sq₀ (norm_nonneg _) he.le]
  have z := (lt_div_iff₀ (Real.exp_pos _)).mp (h m hm n hn)
  rw [mul_comm] at z
  exact (fixed_heat hE ht _ s).trans_lt z

theorem ShortDistance.limit (unique : T.UniqueVacuum) {t : ℝ} (ht : 0 < t) (mixed : S.Mixed t) :
    ∃ F : Corners E, S.Converges F ∧ PolynomialBound F D ∧ LocalColumns T F D ∧
      (S.Symmetric → Isotropic T F) := by
  obtain ⟨P,e⟩ := S.family hE unique
  have h : P.OnVacuum := by
    intro i v _
    rw [e]
    exact S.vacuum_cauchy ht mixed i v
  obtain ⟨F,a,b,c⟩ := P.full hE unique h
  refine ⟨F,by unfold ShortDistance.Converges; rwa [← e],b,c,fun r => ?_⟩
  apply P.isotropic hE (φ:=id) strictMono_id (fun i v hv => matrix_of_norm (a i v hv))
  unfold LocalFamily.Symmetry
  rw [e]
  exact r

theorem ShortDistance.Converges.unique {G : Corners E} (a : S.Converges F)
    (b : S.Converges G) (v : ℝ) (hv : 0 < v) :
    F.field v = G.field v :=
  funext fun i => tendsto_nhds_unique (a i v hv) (b i v hv)

#print axioms ShortDistance.vacuum_cauchy
#print axioms ShortDistance.limit
#print axioms ShortDistance.Converges.unique
end StressCharge.Preparation

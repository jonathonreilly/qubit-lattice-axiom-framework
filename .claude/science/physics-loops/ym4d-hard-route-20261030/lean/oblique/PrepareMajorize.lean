import PrepareAverageLimit

/-! No mixed two-point information is required for the averaged
limit. Diagonal upper bounds survive the finite averages and then
the increasing energy cutoffs. -/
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


variable {N : VacuumNet T}

variable (P : LocalFamily N E D) {y : ℕ → Fin 3 → Op H}

variable {P}

def UpperHeat (hE : T.IsEnergyMomentumMeasure E) (A : ℕ → Op H) (f : ℝ → ℝ) :=
  ∀ t, 0 < t → ∀ ε : ℝ, 0 < ε → ∀ᶠ n in atTop, t^2 * heat hE (A n T.vacuum) t ≤ f t + ε

theorem LocalFamily.Blend.majorize (k : P.Blend y) {f : ℝ → ℝ}
    (b : UpperHeat hE (P.op 0) f) : UpperHeat hE (fun n => y n 0) f := by
  intro t ht ε he
  apply k.preserve (L:=fun a => t^2 * heat hE (a 0 T.vacuum) t ≤ f t + ε) _ (b t ht ε he)
  intro a b l r
  rw [mul_comm,← le_div_iff₀ (sq_pos_of_pos ht)] at l r ⊢
  exact heat_bisect hE ht l r

variable {f : ℝ → ℝ}

theorem UpperHeat.limit {A : ℕ → Op H} (b : UpperHeat hE A f)
    (l : ∀ v, 0 < v → Tendsto (fun n => truncate E (A n) v) atTop (𝓝 (F.field v 0)))
    (p : PolynomialBound F D) (t : ℝ) (ht : 0 < t) :
    t^2 * Pulse.value hE F t ≤ f t := by
  apply le_of_tendsto ((heat_limit hE p ht).const_mul (t^2))
  filter_upwards [eventually_gt_atTop (0:ℝ)] with v hv
  have a := at_vector (l v hv) T.vacuum
  simp only [truncate_apply,vacuum_low hE hv] at a
  have g := (((continuous_heat hE ht).tendsto _).comp a).const_mul (t^2)
  apply le_of_forall_pos_le_add
  intro ε he
  apply le_of_tendsto g
  filter_upwards [b t ht ε he] with n hn
  exact (mul_le_mul_of_nonneg_left (heat_diff hE ht (A n T.vacuum) v).1
    (sq_nonneg t)).trans hn

variable {hE} (S : ShortDistance hE N D)

def ShortDistance.Averaged (F : Corners E) :=
  ∃ y : ℕ → Fin 3 → Op H, (∀ n, y n ∈ tailPool (fun n i => S.op i n) n) ∧
    ∀ i v, 0 < v → Tendsto (fun n => truncate E (y n i) v) atTop (𝓝 (F.field v i))

theorem ShortDistance.averaged (unique : T.UniqueVacuum) (r : S.Symmetric)
    (a : UpperHeat hE (S.op 0) f) :
    ∃ F : Corners E, S.Averaged F ∧ PolynomialBound F D ∧ Isotropic T F ∧
      LocalColumns T F D ∧ ∀ t, 0 < t → t^2 * Pulse.value hE F t ≤ f t := by
  obtain ⟨P,e⟩ := S.family hE unique
  have s : P.Symmetry := by unfold LocalFamily.Symmetry; rwa [e]
  have c (n) : heat hE (P.op 0 n T.vacuum) 1 ≤ S.C := by
    simpa [e] using S.two 0 n 1 le_rfl
  obtain ⟨z,k,F,l,p,u,i⟩ := P.average hE unique s c
  refine ⟨F,⟨z,?_,l⟩,p,i,u,?_⟩
  · unfold LocalFamily.Blend LocalFamily.row at k
    rwa [e] at k
  exact UpperHeat.limit hE (k.majorize hE (by rwa [e])) (l 0) p

#print axioms LocalFamily.Blend.majorize
#print axioms UpperHeat.limit
#print axioms ShortDistance.averaged
end StressCharge.Preparation

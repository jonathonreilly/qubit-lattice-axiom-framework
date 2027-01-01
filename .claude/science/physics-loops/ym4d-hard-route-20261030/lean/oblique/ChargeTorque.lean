import ChargeSum

/-! A rotation input stated as a weak commutator identity. The charge
before the time averages is a smear of one curl component. Its L¹
cost, the cutoff identity and the existence of the fields are inputs. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

local notation "cut" => StressCharge.band

def Profile (T : HermitianScalarTheory H) (F : Corners E) (A : Layer E)
    (L : ℝ) : Prop :=
  ∃ (i : Fin 3) (f : RealVec4 → ℂ), Integrable f ∧ (∫ z, ‖f z‖) ≤ L ∧
    ∀ v, 0 < v → ∀ x, A.op v x =
      ∫ z, f z • T.rep (pureTranslation z)
        (F.field v i ((T.rep (pureTranslation z)).symm x))

variable {F : Corners E} {A : Layer E} {C L V : ℝ} {D j i : ℕ}

theorem profile_norm (h : Profile T F A L) (v : ℝ) (hv : 0 < v) :
    ‖A.op v‖ ≤ L * F.N v := by
  obtain ⟨i,f,hi,p,hf⟩ := h
  have l : 0 ≤ L := (integral_nonneg (fun z => norm_nonneg (f z))).trans p
  have n : 0 ≤ F.N v := norm_nonneg _
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro x
  rw [hf v hv x]
  refine (norm_integral_le_of_norm_le (hi.norm.mul_const (F.N v * ‖x‖)) ?_).trans ?_
  · filter_upwards with z
    rw [norm_smul,LinearIsometryEquiv.norm_map]
    refine mul_le_mul_of_nonneg_left (((F.field v i).le_opNorm _).trans ?_) (norm_nonneg _)
    rw [LinearIsometryEquiv.norm_map]
    exact mul_le_mul_of_nonneg_right (norm_le_pi_norm _ _) (norm_nonneg _)
  · rw [integral_mul_const,mul_assoc L]
    exact mul_le_mul_of_nonneg_right p (by positivity)

theorem profile_cost (h : Profile T F A L) (d : Fin 3) :
    Cost F A (component F d) L := by
  intro v hv
  rw [sq,← mul_assoc]
  have g := profile_norm h v hv
  exact mul_le_mul g (norm_le_pi_norm (F.field v) d) (norm_nonneg _)
    ((norm_nonneg _).trans g)

def bracket (T : HermitianScalarTheory H) (A B : Layer E) (b r : ℝ) (k : ℕ)
    (x y : H) (v : ℝ) : ℂ :=
  Complex.I * (pair T A B b r k x y v - star (pair T A B b r k y x v))

def Rotates (T : HermitianScalarTheory H) (F : Corners E) (D : ℕ) (C : ℝ) : Prop :=
  ∀ r : ℝ, 0 < r → ∀ e : Fin 3, ∃ (A : Layer E) (d : Fin 3),
    Profile T F A (C * r^5) ∧ ∀ b : ℝ, 0 < b → ∀ x y : H,
    Tendsto (bracket T A (component F d) b r (order D) x y)
      atTop (𝓝 ⟪x,F.field b e y⟫_ℂ)

include hE in
theorem bracket_bound (hL : 0 ≤ L) (p : Profile T F A L) (d : Fin 3)
    (env : Envelope F D j V) (i n : ℕ) (x y : H) :
    ‖bracket T A (component F d) (cut j (i+1)) (radius j i) (order D) x y
      (level j i n)‖ ≤ 2 * cap F D j i L V * ‖x‖ * ‖y‖ := by
  have g := ordered_bound hE hL (profile_cost p d) env i n
  rw [bracket,norm_mul,Complex.norm_I,one_mul]
  refine (norm_sub_le _ _).trans ?_
  rw [norm_star]
  exact (add_le_add (g x y) (g y x)).trans_eq (by ring)

omit [CompleteSpace H] in
theorem inner_bound (B : BddOp H) (hL : 0 ≤ L)
    (p : ∀ x y : H, ‖⟪x,B y⟫_ℂ‖ ≤ L * ‖x‖ * ‖y‖) : ‖B‖ ≤ L := by
  apply B.opNorm_le_bound hL
  intro y
  by_cases z : B y = 0
  · rw [z,norm_zero]; positivity
  have h := p (B y) y
  rw [inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _),
    sq,mul_comm L,mul_assoc] at h
  exact le_of_mul_le_mul_left h (norm_pos_iff.mpr z)

include hE in
theorem rotated (hc : 0 ≤ C) (rot : Rotates T F D C) (env : Envelope F D j V)
    (i : ℕ) : F.N (cut j (i+1)) ≤ 2 * cap F D j i (C * radius j i ^ 5) V := by
  have r := radius_pos j i
  have t : 0 ≤ 2 * cap F D j i (C * radius j i ^ 5) V := by
    unfold cap tailCost
    have := sq_nonneg (F.N (cut j i))
    positivity
  apply (pi_norm_le_iff_of_nonneg t).mpr
  intro e
  obtain ⟨A,d,p,h⟩ := rot _ r e
  refine inner_bound _ t fun x y => ?_
  apply le_of_tendsto (((h _ (cut_pos j (i+1)) x y).comp (level_limit j i)).norm)
  exact Eventually.of_forall fun n => bracket_bound hE (by positivity) p d env i n x y

#print axioms profile_norm
#print axioms profile_cost
#print axioms bracket_bound
#print axioms inner_bound
#print axioms rotated
end StressCharge.Wightman

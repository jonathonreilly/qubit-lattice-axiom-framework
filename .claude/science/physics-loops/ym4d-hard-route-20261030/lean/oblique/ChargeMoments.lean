import ChargeCubic

/-! Signed or complex moments suffice. These estimates do not assume
positivity of an off-diagonal spectral measure. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {a b t c : ℝ} {x y : H} {g : RealVec4 → ℂ}

def moment (t : ℝ) (n : ℕ) (g : RealVec4 → ℂ) (p : RealVec4) :=
  test t 0 p ^ n * g p

theorem multiplied {f : RealVec4 → ℂ} (hf : IsBddMeasurableFun f)
    (hg : IsBddMeasurableFun g) : IsBddMeasurableFun (fun p => f p * g p) := by
  obtain ⟨m,M,h⟩ := hf
  obtain ⟨n,N,k⟩ := hg
  refine ⟨m.mul n,M*N,fun p => ?_⟩
  rw [norm_mul]
  exact mul_le_mul (h p) (k p) (norm_nonneg _) ((norm_nonneg _).trans (h p))

theorem moment_bound (ht : 0 < t) (hg : IsBddMeasurableFun g) (n : ℕ) :
    IsBddMeasurableFun (moment t n g) := by
  apply multiplied _ hg
  refine ⟨(test_meas _ _).pow_const _,1,fun p => ?_⟩
  rw [norm_pow]
  exact pow_le_one₀ (norm_nonneg _) (test_one ht _ _)

def Quiet (E : FourBorelSet → BddOp H) (t : ℝ) (x y : H) (g : RealVec4 → ℂ)
    (c : ℝ) : Prop :=
  IsBddMeasurableFun g ∧ ∀ n : ℕ, ‖⟪x,pvmIntegral E (moment t n g) y⟫_ℂ‖ ≤ c * (1/16)^n

theorem mix_norm (z w : ℂ) : ‖3*z + (-2)*w‖ ≤ 3*‖z‖ + 2*‖w‖ := by
  apply (norm_add_le _ _).trans_eq
  rw [norm_mul,norm_mul,norm_neg]
  norm_num

include hE in
theorem quiet_step (ht : 0 < t) (j : ℕ) (hg : IsBddMeasurableFun g)
    (p : Quiet E t x y (fun p => test t j p * (test t j p * g p)) a)
    (q : Quiet E t x y (fun p => test t j p * (test t j p * (test t j p * g p))) b)
    (hc : 3*a + 2*b ≤ c) :
    Quiet E t x y (fun p => test t (j+1) p * g p) c := by
  refine ⟨multiplied (test_bound ht _) hg,fun n => ?_⟩
  have d := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 3 (-2)
    (moment_bound ht p.1 n) (moment_bound ht q.1 n)
  have eq : moment t n (fun p => test t (j+1) p * g p) =
      fun p => 3 * moment t n (fun p => test t j p * (test t j p * g p)) p +
        (-2) * moment t n (fun p => test t j p * (test t j p * (test t j p * g p))) p := by
    funext z
    simp only [moment,test_rec]
    ring
  rw [eq,d,_root_.add_apply,_root_.smul_apply,_root_.smul_apply,inner_add_right,
    inner_smul_right,inner_smul_right]
  apply (mix_norm _ _).trans
  exact (add_le_add (mul_le_mul_of_nonneg_left (p.2 n) (by norm_num : (0:ℝ) ≤ 3))
    (mul_le_mul_of_nonneg_left (q.2 n) (by norm_num : (0:ℝ) ≤ 2))).trans
    (le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_right hc (by positivity)))

def attenuation (j : ℕ) : ℝ := (1/16)*(1/2)^j

theorem damp (j : ℕ) (hc : 0 ≤ c) :
    3*(attenuation j * (attenuation j*c)) +
    2*(attenuation j * (attenuation j * (attenuation j*c))) ≤ attenuation (j+1) * c := by
  have p : 0 ≤ attenuation j := by unfold attenuation; positivity
  have q : attenuation j ≤ 1/16 :=
    mul_le_of_le_one_right (by norm_num) (pow_le_one₀ (by norm_num) (by norm_num))
  have h : 3*attenuation j + 2*attenuation j^2 ≤ 1/2 := by
    nlinarith [mul_le_mul_of_nonneg_left q p]
  rw [show attenuation (j+1) = attenuation j * (1/2) by unfold attenuation; rw [pow_succ]; ring]
  exact le_trans (le_of_eq (by ring)) ((mul_le_mul_of_nonneg_left h
    (mul_nonneg p hc)).trans_eq (by ring))

#print axioms moment_bound
#print axioms quiet_step
#print axioms damp
end StressCharge.Wightman

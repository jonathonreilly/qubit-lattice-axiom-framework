import WilsonPlaneUniform

/-! Test both signs of the error. The quadratic remainder is
bounded pointwise so no independence in the trial is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier)
  (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1)

theorem log_gain {x : ℝ} (small : |x| ≤ 1/2) :
    0 < 1+x ∧ x-2*x^2 ≤ Real.log (1+x) := by
  have a := (abs_le.mp small).1
  have p : 0 < 1+x := by linarith
  refine ⟨p,?_⟩
  have b := Real.log_le_sub_one_of_pos (inv_pos.mpr p)
  rw [Real.log_inv,le_sub_iff_add_le,← one_div,le_div_iff₀ p] at b
  apply le_of_mul_le_mul_right _ p
  linarith only [b,mul_nonneg (sq_nonneg x) (show 0 ≤ 1+2*x by linarith only [a])]

theorem stake {d M : ℝ} (h : |d| ≤ M) (p : 0 < M) :
    ∃ a : ℝ, |a| * M ≤ 1/2 ∧ a*d - 2*(a*M)^2 = d^2 / (8*M^2) := by
  refine ⟨d/(4*M^2),?_,?_⟩
  · rw [abs_div,abs_of_pos (by positivity : 0 < 4*M^2),div_mul_eq_mul_div,
      div_le_iff₀ (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right h p.le,sq_nonneg M]
  field_simp
  ring

include tr in
theorem error_bound (t : ℕ) : |errorAt ct β r N t| ≤ cap β := by
  let := probability (N:=N) G ct β
  let m := standard N t
  let x := Time.point (N:=N) t
  let f := 1 - relative ct β r x
  let a : Obs G N := cap β • (1 : Obs G N)
  have b (U : Field G N) : (-a) U ≤ f U ∧ f U ≤ a U := by
    simpa only [a,f,ContinuousMap.neg_apply,ContinuousMap.smul_apply,smul_eq_mul,
      ContinuousMap.one_apply,mul_one,ContinuousMap.sub_apply] using
        abs_le.mp (relative_bound ct β r x tr U)
  have l := ordered m ct β (fun U => (b U).1)
  have u := ordered m ct β (fun U => (b U).2)
  simp only [map_neg,a,f,map_smul,map_sub,mass,smul_eq_mul,mul_one] at l u
  exact abs_le.mpr ⟨l,u⟩

def charge (δ : ℝ) (x : Site N) : Obs G N :=
  δ • (1-relative ct β r x) - (2*(δ*cap β)^2) • (1 : Obs G N)

omit [SecondCountableTopology G.Carrier] in
include tr in
theorem lower {δ : ℝ} (h : |δ| * cap β ≤ 1/2) (x : Site N) (U : Field G N) :
    0 < factor ct β r δ x U ∧ charge ct β r δ x U ≤ Real.log (factor ct β r δ x U) := by
  let a := 1 - relative ct β r x U
  have b : |δ*a| ≤ |δ| * cap β := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (relative_bound ct β r x tr U) (abs_nonneg _)
  have c := pow_le_pow_left₀ (abs_nonneg _) b 2
  rw [sq_abs,mul_pow |δ|,sq_abs,← mul_pow] at c
  have j := log_gain (b.trans h)
  refine ⟨j.1,le_trans ?_ j.2⟩
  change δ*a - 2*(δ*cap β)^2 * 1 ≤ _
  linarith only [c]

include tr in
theorem many (A B : Slab N) (e : A.b = B.a) {t : ℕ} (a : A.b = A.a+t) (b : B.b = B.a+t)
    (D : Finset (Face N)) (on : ∀ p ∈ D, (p.val.1 2).val = A.b)
    {δ : ℝ} (h : |δ| * cap β ≤ 1/2) :
    (∀ U, 0 < (∏ p ∈ D, factor ct β r δ p.val.1) U) ∧
    (∀ U, (∑ p ∈ D, charge ct β r δ p.val.1) U ≤
      Real.log ((∏ p ∈ D, factor ct β r δ p.val.1) U)) ∧
    trial (cut A B e) ct β (∑ p ∈ D, charge ct β r δ p.val.1) =
      D.card * (δ*errorAt ct β r N t - 2*(δ*cap β)^2) := by
  let := probability (N:=N) G ct β
  refine ⟨?_,?_,?_⟩
  · intro U
    rw [ContinuousMap.prod_apply]
    exact prod_pos (fun p _ => (lower ct β r tr h p.val.1 U).1)
  · intro U
    rw [ContinuousMap.sum_apply,ContinuousMap.prod_apply,Real.log_prod
      (fun p _ => (lower ct β r tr h p.val.1 U).1.ne')]
    exact sum_le_sum (fun p _ => (lower ct β r tr h p.val.1 U).2)
  rw [map_sum,← nsmul_eq_mul,← sum_const]
  apply sum_congr rfl
  intro p hp
  rw [charge,map_sub,map_smul,map_sub,map_smul,mass,smul_eq_mul,smul_eq_mul,mul_one,
    uniform ct β r A B e a b _ (on p hp)]

#print axioms log_gain
#print axioms error_bound
#print axioms many
end ObliqueWilson.Time.Information.Junction

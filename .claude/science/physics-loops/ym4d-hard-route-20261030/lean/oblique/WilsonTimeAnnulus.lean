import WilsonTimeBump

/-!
Integration over the annulus is comparable to two values
of the positive heat transform. Only the three selected
integrands are needed.
-/
noncomputable section
open MeasureTheory Real StressCharge Finset
namespace ObliqueWilson.Time.Angular
open ObliqueWilson.Time.Dyadic

def radius (k : ℕ) (x : X) := R (k+7) * sqrt (S x)

theorem fits (k : ℕ) {x : X} (h : 1/4 < S x ∧ S x < 1) :
    R (k+6) ≤ radius k x ∧ radius k x ≤ R (k+7) := by
  obtain ⟨l,u⟩ := h
  have a : 1/2 ≤ sqrt (S x) :=
    (le_sqrt (by norm_num) (by linarith)).mpr (by linarith)
  have b : sqrt (S x) ≤ 1 := (sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩)
  rw [radius]
  refine ⟨?_,mul_le_of_le_one_right (R_pos _).le b⟩
  apply le_trans _ (mul_le_mul_of_nonneg_left a (R_pos _).le)
  rw [show R (k+7) = 2*R (k+6) from R_succ _]
  exact le_of_eq (by ring)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Window)

def sample (k : ℕ) (i : Fin 3) (x : X) := test L i x * F (p.u (radius k x)) x i
def value (k : ℕ) := ∑ i, ∫ x, sample p L k i x
def density (k : ℕ) (x : X) := weight L x * (p.u (radius k x)).V
def SummableAt (k : ℕ) := ∀ i, Integrable (sample p L k i)

theorem pointwise (k : ℕ) (x : X) : ∑ i, sample p L k i x = density p L k x := by
  by_cases e : L.f x = 0
  · simp [sample,test,density,weight,e]
  have v : 0 < S x := lt_trans (by norm_num) (L.admissible.2.2 x e).1
  simp only [sample,test,density,weight,mul_assoc,← mul_sum,project _ _ v]

theorem combined {k : ℕ} (h : SummableAt p L k) :
    Integrable (density p L k) ∧ value p L k = ∫ x, density p L k x := by
  have a := integral_finsetSum univ (μ:=volume) (fun i _ => h i)
  have b := integrable_finsetSum univ (fun i _ => h i)
  simp_rw [pointwise] at a b
  exact ⟨b,a.symm⟩

theorem fall {x y : ℝ} (l : 0 < x) (le : x ≤ y) : (p.u y).V ≤ (p.u x).V := by
  have u : 0 < y := l.trans_le le
  rw [p.heat _ l,p.heat _ u,CurlRay.heat,CurlRay.heat,exp_log l,exp_log u]
  apply integral_mono (p.law.finite y u) (p.law.finite x l)
  intro z
  exact exp_monotone (mul_le_mul_of_nonneg_right (neg_le_neg le) (p.law.positive _))

theorem bounds {k : ℕ} (h : SummableAt p L k) :
    mass L * (p.u (R (k+7))).V ≤ value p L k ∧
      value p L k ≤ mass L * (p.u (R (k+6))).V := by
  obtain ⟨a,e⟩ := combined p L h
  rw [mass,e,← integral_mul_const,← integral_mul_const]
  constructor
  · apply integral_mono ((finite L).mul_const _) a
    intro x
    by_cases b : L.f x = 0
    · simp [density,weight,b]
    obtain ⟨l,u⟩ := fits k (L.admissible.2.2 x b)
    exact mul_le_mul_of_nonneg_left (fall p ((R_pos _).trans_le l) u) (nonnegative L x)
  apply integral_mono a ((finite L).mul_const _)
  intro x
  by_cases b : L.f x = 0
  · simp [density,weight,b]
  exact mul_le_mul_of_nonneg_left (fall p (R_pos _) (fits k (L.admissible.2.2 x b)).1)
    (nonnegative L x)

theorem controls {k : ℕ} (h : SummableAt p L k) : mass L * Z p k ≤ value p L k :=
  (mul_le_mul_of_nonneg_left (le_of_mul_le_mul_left (dominates p k)
    (by positivity : (0:ℝ) < 256^k)) (positive L).le).trans (bounds p L h).1

#print axioms fits
#print axioms pointwise
#print axioms combined
#print axioms fall
#print axioms bounds
#print axioms controls
end ObliqueWilson.Time.Angular

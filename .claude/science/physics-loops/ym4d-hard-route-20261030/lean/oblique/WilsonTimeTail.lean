import WilsonTimeGrowth

/-!
Converse in the continuum. The heat spectrum must see only
positive physical energies. No assumption of nonzero matrix
elements in every channel is needed for this direction.
-/
noncomputable section
open MeasureTheory Real StressCharge Finset
namespace ObliqueWilson.Time.Dyadic

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (A : Axis)

def supported : Prop := ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy ∧ 0 < p.law.E z

def envelope (k : ℕ) := 256^k * (p.u (R (k+7))).V

theorem dominates (k : ℕ) : 256^k * Z p k ≤ envelope p k := by
  apply mul_le_mul_of_nonneg_left _ (by positivity : (0:ℝ) ≤ 256^k)
  let t := R (k+7)
  have tp : 0 < t := R_pos _
  have h := FaceRay.support p (a := 0) tp (show 0 < 2*t by positivity)
  rw [exp_zero,one_mul,sub_zero,one_mul] at h
  let v := p.u (2*t)
  have e : v.D = 2*t * CurlRay.moment p.law (log (2*t)) := p.derivative _ (by positivity)
  have f : Z p k = v.Z := by
    rw [Z,show R (k+8) = 2*t from R_succ _]
    simp [v,FaceRay.Shell.pair]
  rw [f]
  obtain ⟨a,b,c,d⟩ := v.bounds
  change v.Z ≤ (p.u t).V
  change (2*t-t)*CurlRay.moment p.law (log (2*t)) + v.V ≤ _ at h
  linarith only [a,b,d,e,h,v.cost]

theorem decay {c : ℝ} (mass : ∀ᵐ z ∂p.law.μ, c ≤ p.law.E z)
    {t : ℝ} (tp : 0 < t) : exp (t*c) * (p.u (2*t)).V ≤ (p.u t).V := by
  have vp : 0 < 2*t := by positivity
  rw [p.heat _ vp,p.heat _ tp,CurlRay.heat,CurlRay.heat,exp_log tp,exp_log vp,← integral_const_mul]
  apply integral_mono_ae ((p.law.finite _ vp).const_mul _) (p.law.finite _ tp)
  filter_upwards [mass] with z h
  rw [← exp_add]
  exact exp_monotone (by linarith only [mul_le_mul_of_nonneg_left h tp.le])

theorem geometric_tail (sup : supported p A) (gap : Gap A) :
    ∃ k, ∀ n ≥ k, 2*envelope p (n+1) ≤ envelope p n := by
  obtain ⟨c,cp,h⟩ := gap.2
  have mass : ∀ᵐ z ∂p.law.μ, c ≤ p.law.E z := by
    filter_upwards [sup] with z hz
    exact h _ hz.1 hz.2
  obtain ⟨k,hk⟩ := pow_unbounded_of_one_lt (512/c) (by norm_num : (1:ℝ) < 2)
  refine ⟨k,fun n hn => ?_⟩
  have t := R_pos (n+7)
  have e : 512 ≤ exp (R (n+7)*c) := by
    have a : 512/c ≤ R (n+7) := hk.le.trans (pow_le_pow_right₀ (by norm_num) (by omega))
    linarith only [(div_le_iff₀ cp).mp a,add_one_le_exp (R (n+7)*c)]
  have b := (mul_le_mul_of_nonneg_right e (p.u (2*R (n+7))).bounds.1).trans (decay p mass t)
  rw [envelope,envelope,show n+1+7=n+7+1 by omega,R_succ,pow_succ]
  linarith only [mul_le_mul_of_nonneg_left b (by positivity : (0:ℝ) ≤ 256^n)]

theorem bounded (sup : supported p A) (gap : Gap A) :
    ∃ B : ℝ, 0 < B ∧ ∀ m, cumulative p m < B := by
  obtain ⟨k,h⟩ := geometric_tail p A sup gap
  let B := cumulative p k + 2*envelope p k
  have nn (i : ℕ) : 0 ≤ 256^i * Z p i := mul_nonneg (by positivity) (Z_nn p i)
  have pos (n : ℕ) : 0 ≤ envelope p n := (nn n).trans (dominates p n)
  have tail (n : ℕ) (le : k ≤ n) : cumulative p n + 2*envelope p n ≤ B := by
    induction n,le using Nat.le_induction with
    | base => exact le_rfl
    | succ n hn ih =>
      rw [cumulative,sum_range_succ,← cumulative]
      linarith only [ih,h n hn,dominates p n]
  have cp : 0 ≤ cumulative p k := sum_nonneg fun i _ => nn i
  refine ⟨B+1,by unfold B; have := pos k; positivity,fun m => ?_⟩
  apply lt_add_of_le_of_pos _ one_pos
  rcases le_total k m with e|e
  · linarith only [tail m e,pos m]
  · have a : cumulative p m ≤ cumulative p k :=
      sum_le_sum_of_subset_of_nonneg (range_mono e) fun i _ _ => nn i
    unfold B
    linarith only [a,pos k]

#print axioms dominates
#print axioms decay
#print axioms geometric_tail
#print axioms bounded
end ObliqueWilson.Time.Dyadic

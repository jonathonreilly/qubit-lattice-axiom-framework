import StapleAngle

/-! The exclusive parts of the two regions lie on different
sides of a strip. Common observations anywhere have zero cost. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]
open scoped Classical

def rate (d : ℕ) : ℝ := 1 / (2:ℝ)^d

theorem rate_pos (d : ℕ) : 0 < rate d := by unfold rate; positivity

theorem rate_anti {a b : ℕ} (h : a ≤ b) : rate b ≤ rate a :=
  one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num) h)

variable {H A B : Region N}

def attenuate (H : Region N) (d : Site N → ℕ) (i : Site N) :=
  if H.has i then 0 else rate (d i)

omit [NeZero N] in
theorem good (a : H.sub A) (d : Site N → ℕ)
    (step : ∀ i j, j ∈ nbr i → d i ≤ d j + 2) :
    Weight A (attenuate H d) := by
  have pos (i : Site N) : 0 ≤ attenuate H d i := by
    unfold attenuate
    split
    · exact le_rfl
    exact (rate_pos _).le
  refine ⟨pos,?_⟩
  intro i hi
  have h : ¬ H.has i := fun t => hi (a i t)
  rw [attenuate,if_neg h]
  refine ⟨rate_pos _,?_⟩
  intro j hj
  rw [attenuate]
  split
  · exact mul_nonneg (by norm_num) (rate_pos _).le
  have m := mul_le_mul_of_nonneg_left (rate_anti (step i j hj)) (show (0:ℝ) ≤ 4 by norm_num)
  refine le_trans ?_ m
  rw [rate,rate,pow_add]
  apply le_of_eq
  field_simp
  ring

/-- The depth need not be the one used to encode either region. -/
def strip (D : Depth N) (ha : H.sub A) (hb : H.sub B) {a b : ℕ}
    (lo : ∀ i, A.has i → ¬ H.has i → D.r i ≤ a)
    (hi : ∀ i, B.has i → ¬ H.has i → b ≤ D.r i) :
    Bridge H A B (rate (b-a)) where
  left := attenuate H (fun i => D.r i - a)
  right := attenuate H (fun i => b - D.r i)
  lp := good ha _ (fun i j h => by have := Local.reach D j i (Band.back_nbr i j h); omega)
  rp := good hb _ (fun i j h => by have := Local.reach D i j h; omega)
  anchor i x h := by simp [attenuate,h,Nat.sub_eq_zero_of_le (lo i x h),rate]
  there i x := by
    by_cases h : H.has i
    · simp [attenuate,h]
    have p := hi i x h
    simp only [attenuate,if_neg h,Nat.sub_eq_zero_of_le p,show rate 0 = 1 by simp [rate],mul_one]
    exact rate_anti (by omega)
  back i x := by
    by_cases h : H.has i
    · simp [attenuate,h]
    have p := lo i x h
    simp only [attenuate,if_neg h,Nat.sub_eq_zero_of_le p,show rate 0 = 1 by simp [rate],mul_one]
    exact rate_anti (by omega)

#print axioms good
#print axioms strip
end ObliqueWilson.Time.Staple

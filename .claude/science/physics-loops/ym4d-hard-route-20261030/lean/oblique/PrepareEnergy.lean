import PrepareCayley

/-! The quantity used below can oscillate and need not converge.
Only differences must have limits. In particular no differentiability of
the final state under translations enters the lower energy bound. -/

noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open Finset

def rate (U : ℝ → Op H) (x : H) (t : ℝ) : ℝ := (⟪x,U t x⟫_ℂ).im / t

def Positive (U : ℝ → Op H) : Prop :=
  ∀ x, ∃ᶠ t in 𝓝[>] (0:ℝ), 0 ≤ rate U x t

structure Change (U : ℝ → Op H) (A B : Op H) : Prop where
  symm : Herm A
  norm : ‖A‖ ≤ 1
  cost : ‖B‖ ≤ 2
  diff : ∀ y : H, Tendsto (fun t : ℝ =>
    t⁻¹ • (U t (A y) - A (U t y))) (𝓝[>] 0) (𝓝 (B y))

variable {U : ℝ → Op H} {A B : Op H}

omit [CompleteSpace H] in
theorem price (f : Change U A B) (a : ℝ) (y : H) :
    Tendsto (fun t => rate U (y + spin a A y) t - rate U (y - spin a A y) t)
      (𝓝[>] 0) (𝓝 (2 * a * reading B y)) := by
  have e := (Complex.continuous_re.tendsto _).comp
    ((tendsto_const_nhds (x := y)).inner (𝕜 := ℂ) (f.diff y))
  refine (e.const_mul (2*a)).congr' ?_
  filter_upwards with t
  simp only [Function.comp_apply]
  rw [rate, rate, ← sub_div, ← Complex.sub_im, polarized, f.symm,
    ← Complex.coe_smul, inner_smul_right,inner_sub_right]
  simp [Complex.mul_im,Complex.mul_re]
  ring

theorem save {d r a : ℝ} (e : a = -d/8) (h : |r-d| ≤ 4 * |a|) :
    2*a*r + d^2/8 ≤ 0 := by
  have m := (abs_le.mp (show |a*(r-d)| ≤ 4*a^2 from by
    rw [abs_mul]
    exact (mul_le_mul_of_nonneg_left h (abs_nonneg _)).trans_eq
      (by rw [← sq_abs a]; ring))).2
  subst a
  linarith

theorem single (f : Change U A B) {v : H} (hv : ‖v‖ = 1) :
    ∃ (w : H) (r : ℝ), ‖w‖ = 1 ∧
      Tendsto (fun t => rate U w t - rate U v t) (𝓝[>] 0) (𝓝 r) ∧
      r + (reading B v)^2/8 ≤ 0 ∧
      ∀ C : Op H, (∀ x, C (A x) = A (C x)) → reading C w = reading C v := by
  let a := -(reading B v)/8
  have h : |a| < 1 := by
    unfold a
    rw [abs_div,abs_neg,abs_of_pos (by norm_num : (0:ℝ)<8),div_lt_iff₀ (by norm_num : (0:ℝ)<8)]
    linarith [(read_bound B hv).trans f.cost]
  obtain ⟨y,e⟩ := solve f.norm h v
  obtain ⟨b,c⟩ := near f.symm f.norm hv e
  refine ⟨y + spin a A y, 2*a*reading B y, ?_,?_,?_,?_⟩
  · rw [same_norm f.symm,← e,hv]
  · rw [e]
    exact price f a y
  · exact save rfl ((read_diff hv b f.cost).trans (by gcongr))
  · intro C hc
    rw [e,reading,reading,unchanged f.symm hc]

variable {ι : Type*} (A B : ι → Op H)
  (chg : ∀ i, Change U (A i) (B i))
  (comm : ∀ i j, i ≠ j → ∀ x, B j (A i x) = A i (B j x))

include chg comm

theorem sweep (s : Finset ι) (v : H) (hv : ‖v‖ = 1) :
    ∃ (w : H) (r : ℝ),
      Tendsto (fun t => rate U w t - rate U v t) (𝓝[>] 0) (𝓝 r) ∧
      8*r + ∑ i ∈ s, (reading (B i) v)^2 ≤ 0 := by
  classical
  induction s using Finset.induction_on generalizing v with
  | empty => exact ⟨v,0,by simp,by simp⟩
  | @insert i s hi ih =>
    obtain ⟨y,r,h,l,c,k⟩ := single (chg i) hv
    obtain ⟨w,d,m,e⟩ := ih y h
    refine ⟨w,d+r,?_,?_⟩
    · simpa only [sub_add_sub_cancel] using m.add l
    · have eq : ∑ j ∈ s, (reading (B j) y)^2 = ∑ j ∈ s, (reading (B j) v)^2 := by
        apply sum_congr rfl
        intro j hj
        rw [k (B j) (comm i j (by rintro rfl; exact hi hj))]
      rw [eq] at e
      rw [sum_insert hi]
      linarith only [c,e]

theorem budget (pos : Positive U) (s : Finset ι) (v : H) (hv : ‖v‖ = 1)
    {K : ℝ} (lim : ∀ᶠ t in 𝓝[>] (0:ℝ), rate U v t ≤ K) :
    ∑ i ∈ s, (reading (B i) v)^2 ≤ 8*K := by
  obtain ⟨w,r,h,e⟩ := sweep A B chg comm s v hv
  have low : -K ≤ r := ge_of_tendsto_of_frequently h
    (((pos w).and_eventually lim).mono fun t z => by linarith only [z.1,z.2])
  linarith only [low,e]

#print axioms price
#print axioms save
#print axioms single
#print axioms sweep
#print axioms budget
end StressCharge.Preparation

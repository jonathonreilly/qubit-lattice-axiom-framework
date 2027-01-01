import Thermal.StripScale

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter
noncomputable section

variable {β q : ℝ}

theorem strip_rate (hb : 0 < β) (hq : 0 < q) (h : (β*q+12*β)*q + β ≤ q) :
    -Real.log q ≤ best (torusData β hb) := by
  by_contra! hh
  obtain ⟨r,hr,hl⟩ := exists_between hh
  have hr₀ := (finite_rate hb).2.1.trans_lt hr
  obtain ⟨t,ht,hn⟩ := ((strip_cost_bound hb hq hr₀ hl h).and
    (period_large.eventually (eventually_ge_atTop 3))).exists
  exact hr.not_ge (boundary_rate hb hr₀ ⟨t,hn,ht (testCube t) (linkCount_eq t).le⟩)

theorem strip_ratio (hb : 0 < β) (hq : 0 < q) (h : (β*q+12*β)*q + β ≤ q)
    {R : Box} (hv : R.Valid) (i : ℕ) :
    ((torusData β hb).spectrum R).ratio i ≤ q := by
  let B := (torusData β hb).spectrum R
  by_contra! hh
  have hp : 0 < B.ratio i := hq.trans hh
  obtain ⟨r,hr,hl⟩ := exists_between (neg_lt_neg ((Real.log_lt_log hq hh)))
  have hr₀ : 0 < r := (neg_nonneg.mpr (Real.log_nonpos hp.le (B.le_one i))).trans_lt hr
  obtain ⟨t,ht,hn,hv'⟩ := ((strip_cost_bound hb hq hr₀ hl h).and
    ((period_large.eventually (eventually_ge_atTop 3)).and
      (period_large.eventually (eventually_ge_atTop (Fintype.card (Edge R)))))).exists
  have hd : (Fintype.card (Edge R) : ℝ) ≤ 24*(period t : ℝ)^3 := by
    have ha : (1:ℝ) ≤ period t := by exact_mod_cast (show 1 ≤ period t by omega)
    have h₀ : (Fintype.card (Edge R) : ℝ) ≤ period t := by exact_mod_cast hv'
    linarith only [h₀,ha,le_self_pow₀ ha (by decide : 3 ≠ 0)]
  obtain ⟨s,hs,u,hu,hc⟩ := ht R hd
  have he : Real.exp (-r * period t) ≤ 1 := Real.exp_le_one_iff.mpr
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hr₀.le) (period_pos t).le)
  have ha : B.thermal (period t) ≤ 5/2*(Real.exp (-r*period t)/400) := by
    refine trace_chain hb hv (t := t) hn hs hu (by positivity) (by linarith) ?_
    rw [cost_eq_Z hb]
    unfold period
    linarith only [hc]
  have hm : B.ratio i ^ period t ≤ Real.exp (-r*period t) := by
    linarith only [B.member_le hn i,ha,Real.exp_pos (-r*period t)]
  rw [← Real.exp_log hp,← Real.exp_nat_mul,Real.exp_le_exp] at hm
  change -Real.log (B.ratio i) < r at hr
  linarith only [hm,mul_lt_mul_of_pos_right hr (period_pos t)]

theorem strip_gap (hb : 0 < β) (hq : 0 < q) (h : (β*q+12*β)*q + β ≤ q)
    {R : Box} (hv : R.Valid) :
    ((-Real.log q : ℝ) : EReal) ≤ ((torusData β hb).spectrum R).gap := by
  have hg := ((torusData β hb).spectrum R).gap_of_pow_bound zero_lt_one
    (fun i => by rw [pow_one]; exact strip_ratio hb hq h hv i)
  simpa only [if_neg hq.ne',Nat.cast_one,div_one,one_div,Real.log_inv] using hg

def stripFactor (β : ℝ) := β / (1 - 13*β)

theorem strip_wilson (hb : 0 < β) (hu : β < 1/14) :
    0 < -Real.log (stripFactor β) ∧
    -Real.log (stripFactor β) ≤ best (torusData β hb) ∧
    ∀ R : Box, R.Valid → ((-Real.log (stripFactor β) : ℝ) : EReal) ≤
      ((torusData β hb).spectrum R).gap := by
  have hp : 0 < 1 - 13*β := by linarith
  have hq : 0 < stripFactor β := div_pos hb hp
  have hl : stripFactor β < 1 := (div_lt_iff₀ hp).mpr (by linarith)
  have h : (β*stripFactor β+12*β)*stripFactor β + β ≤ stripFactor β := by
    have he : stripFactor β * (1-13*β) = β := div_mul_cancel₀ _ hp.ne'
    linarith only [he,mul_le_mul_of_nonneg_left hl.le (mul_pos hb hq).le]
  exact ⟨neg_pos.mpr (Real.log_neg hq hl),strip_rate hb hq h,fun _ => strip_gap hb hq h⟩

#print axioms strip_rate
#print axioms strip_ratio
#print axioms strip_gap
#print axioms strip_wilson
end
end GapChain.Thermal

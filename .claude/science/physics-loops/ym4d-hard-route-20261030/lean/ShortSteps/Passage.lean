import Mathlib

namespace GapChain.ShortSteps
open Set
noncomputable section

/-- The first contact from the left, without a monotonicity assumption. -/
theorem first_hit {f : ℝ → ℝ} (hc : Continuous f) {a b h : ℝ}
    (hab : a ≤ b) (ha : f a < h) (hb : h ≤ f b) :
    ∃ t, a < t ∧ f t = h ∧ ∀ y, a ≤ y → y < t → f y < h := by
  let s := Icc a b ∩ {x | h ≤ f x}
  have hs : IsCompact s := isCompact_Icc.inter_right (isClosed_le continuous_const hc)
  obtain ⟨t,⟨ht,ht'⟩,hm⟩ := hs.exists_isMinOn ⟨b,⟨hab,le_rfl⟩,hb⟩ continuousOn_id
  change h ≤ f t at ht'
  have ha' : a < t := ht.1.lt_of_ne (by rintro rfl; exact ha.not_ge ht')
  have prev : ∀ y, a ≤ y → y < t → f y < h := by
    intro y hy hyt
    by_contra! hbad
    exact hyt.not_ge (hm (show y ∈ s from ⟨⟨hy,hyt.le.trans ht.2⟩,hbad⟩))
  obtain ⟨y,hy,he⟩ := intermediate_value_Icc ha'.le hc.continuousOn
    (show h ∈ Icc (f a) (f t) from ⟨ha.le,ht'⟩)
  have hyt : y = t := hy.2.eq_or_lt.resolve_right fun hlt => (prev y hy.1 hlt).ne he
  exact ⟨t,ha',hyt ▸ he,prev⟩

/-- Take the last visit to the lower level before the first contact
with the higher one. The derivative is tested strictly inside the band. -/
theorem band_point {f f' : ℝ → ℝ} (hd : ∀ x, HasDerivAt f (f' x) x)
    {a b l h : ℝ} (hab : a < b) (hlh : l < h) (ha : f a ≤ l) (hb : f b = h)
    (hbelow : ∀ y, a ≤ y → y < b → f y < h) :
    ∃ x, a < x ∧ x < b ∧ l < f x ∧ f x < h ∧ 0 < f' x ∧
      (h-l) / f' x ≤ b-a := by
  have hc : Continuous f := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  let s := Icc a b ∩ {x | f x ≤ l}
  have hs : IsCompact s := isCompact_Icc.inter_right (isClosed_le hc continuous_const)
  obtain ⟨t,⟨ht,ht'⟩,hm⟩ := hs.exists_isMaxOn ⟨a,⟨le_rfl,hab.le⟩,ha⟩ continuousOn_id
  change f t ≤ l at ht'
  have htb : t < b := ht.2.lt_of_ne (by rintro rfl; linarith)
  obtain ⟨x,⟨hxt,hxb⟩,he⟩ := exists_hasDerivAt_eq_slope f f' htb hc.continuousOn (fun y _ => hd y)
  have hax := ht.1.trans_lt hxt
  have hp : 0 < f' x := by rw [he, hb]; exact div_pos (by linarith) (by linarith)
  refine ⟨x,hax,hxb,?_,hbelow x hax.le hxb,hp,(div_le_iff₀ hp).mpr ?_⟩
  · by_contra! hbad
    exact hxt.not_ge (hm (show x ∈ s from ⟨⟨hax.le,hxb.le⟩,hbad⟩))
  · rw [eq_div_iff (by linarith : b-t ≠ 0)] at he
    nlinarith [ht.1]

#print axioms first_hit
#print axioms band_point
end
end GapChain.ShortSteps

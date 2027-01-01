import ChargeMorera

/-! Boundary uniqueness for the upper half-plane. Use the previously
proved Morera argument to glue to zero on a fixed annulus. -/

noncomputable section
open Filter Topology Complex Set
namespace StressCharge.Preparation
open StressCharge.Annulus

def roof : Set ℂ := {z | 0 ≤ z.im}
def sky : Set ℂ := {z | 0 < z.im}
theorem open_sky : IsOpen sky := isOpen_lt continuous_const continuous_im

theorem unique_ray {g : ℂ → ℂ} (c : ContinuousOn g roof) (d : DifferentiableOn ℂ g sky)
    (h : ∀ t : ℝ, |t| < 9 → g t = 0) (t : ℝ) : g t = 0 := by
  let j := joinOrders (fun _ => 0) g
  have s : Half (fun _ => 0) south := ⟨continuousOn_const,differentiableOn_const _⟩
  have n : Half g north := by
    refine ⟨c.mono inter_subset_right,d.mono ?_⟩
    simpa only [roof,sky,interior_setOfPred_le_im] using
      interior_mono (show north ⊆ roof from inter_subset_right)
  have a : AnalyticAt ℂ j 1 := by
    apply (glue_continuous s n ?_).analyticAt (open_wide.mem_nhds (by norm_num [wide]))
    intro w hw e
    have k : (w.re:ℂ) = w := Complex.ext rfl e.symm
    have r := h w.re ((abs_re_le_norm w).trans_lt hw.2)
    rwa [k,eq_comm] at r
  have b : ∀ᶠ z in 𝓝 (1:ℂ), j z = 0 := by
    apply a.frequently_zero_iff_eventually_zero.mp
    apply (mem_closure_ne_iff_frequently_within (s := {z : ℂ | j z = 0})).mp
    refine closure_mono (s := {z : ℂ | z.im < 0}) ?_ ?_
    · intro w hw
      have l : w.im < 0 := hw
      exact ⟨if_pos l.le,fun e => by rw [mem_singleton_iff.mp e,one_im] at l; exact l.false⟩
    · rw [closure_setOfPred_im_lt]
      exact one_im.le
  have r : (1:ℂ) ∈ closure sky := by rw [sky,closure_setOfPred_lt_im]; exact one_im.ge
  obtain ⟨w,hw,hw'⟩ := ((mem_closure_iff_frequently.mp r).and_eventually
    b.eventually_nhds).exists
  have e : g =ᶠ[𝓝 w] (fun _ => 0) := by
    filter_upwards [open_sky.mem_nhds hw,hw'] with z hz h'
    exact (if_neg (not_le.mpr (show 0 < z.im from hz)) : j z = g z).symm.trans h'
  have k : EqOn g (fun _ => 0) sky :=
    (d.analyticOnNhd open_sky).eqOn_of_preconnected_of_eventuallyEq
      analyticOnNhd_const (convex_halfSpace_im_gt 0).isPreconnected hw e
  have f : (t:ℂ) ∈ closure sky := by rw [sky,closure_setOfPred_lt_im]; exact (ofReal_im t).ge
  have := mem_closure_iff_nhdsWithin_neBot.mp f
  have p := c (t:ℂ) (ofReal_im t).ge
  exact tendsto_nhds_unique (p.mono (show sky ⊆ roof from fun _ hz =>
    (show (0:ℝ) < _ from hz).le)) (tendsto_const_nhds.congr'
      (eventually_mem_nhdsWithin.mono fun _ hz => (k hz).symm))

#print axioms unique_ray
end StressCharge.Preparation

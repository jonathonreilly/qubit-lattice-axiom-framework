import ChargeProject

/-! There is a positive open interval with zero spectral projection
and a larger finite interval with nonzero projection. No atom required. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def Moves (T : HermitianScalarTheory H) : Prop :=
  ∃ (t : ℝ) (x : H), T.rep (pureTranslation (time t)) x ≠ x

def SpectralGap (E : FourBorelSet → BddOp H) : Prop :=
  (∃ d : ℝ, 0 < d ∧ E (band d) = 0) ∧ (∃ b : ℝ, 0 < b ∧ E (band b) ≠ 0)

theorem phase_ne_one {v : ℝ} {p : RealVec4} (hp : p ∈ (band v).1) :
    wave (1/v) p ≠ 1 := by
  have h : 0 < p 0 ∧ p 0 < v := hp
  have vp := h.1.trans h.2
  have q : 0 < 1/v*p 0 := mul_pos (by positivity) h.1
  have r : 1/v*p 0 < 1 := by
    rw [div_mul_eq_mul_div,one_mul,div_lt_iff₀ vp,one_mul]
    exact h.2
  let z := (↑(1/v*p 0) : ℂ) * Complex.I
  have e : z.im = 1/v*p 0 := by simp only [z,Complex.mul_I_im,Complex.ofReal_re]
  intro w
  have a : Complex.exp z = Complex.exp 0 := w.trans Complex.exp_zero.symm
  have b := Complex.exp_inj_of_neg_pi_lt_of_le_pi
    (by rw [e]; linarith [Real.pi_pos]) (by rw [e]; linarith [Real.pi_gt_three])
    (by simp [Real.pi_pos]) (by simp [Real.pi_pos.le]) a
  rw [b,Complex.zero_im] at e
  exact q.ne e

include hE in
theorem projected_zero {u : ℝ} {x : H} (hx : E (band u) x = x)
    (sp : ∀ s : ℝ, T.rep (pureTranslation (space s)) x = x) : x = 0 := by
  have ht := fixed_time T x sp (1/u)
  refine hx.symm.trans ((project_iff hE (band u) x).mpr ?_)
  filter_upwards [(clock_iff hE _ _).mp ht] with p e
  exact fun hp => phase_ne_one hp e

include hE in
theorem excited_band (m : Moves T) : ∃ b : ℝ, 0 < b ∧ E (band b) ≠ 0 := by
  obtain ⟨t,x,hx⟩ := m
  by_contra! z
  have alln : ∀ᵐ p ∂diagPos hE.isPVM x, ∀ n : ℕ, p ∉ (band (n+1)).1 := by
    refine ae_all_iff.mpr fun n => (project_iff hE _ _).mp ?_
    rw [z _ (by positivity)]
    rfl
  have cone := (project_iff hE (FourBorelSet.compl closedFutureConeBorel) x).mp
    (by rw [show E (FourBorelSet.compl closedFutureConeBorel) = 0 from hE.supportedOn]; rfl)
  apply hx
  apply (clock_iff hE t x).mpr
  filter_upwards [alln,cone] with p hn hc
  have nonneg : 0 ≤ p 0 := by
    have k : 0 ≤ p 0 - spaceNorm (spacePart p) := not_not.mp hc
    exact (Real.sqrt_nonneg _).trans (sub_nonneg.mp k)
  have zer : p 0 = 0 := by
    obtain ⟨n,hn'⟩ := exists_nat_gt (p 0)
    exact le_antisymm (le_of_not_gt fun a => hn n ⟨a,by linarith⟩) nonneg
  simp [wave,zer]

include hE in
theorem empty_band {u : ℝ}
    (h : ∀ x : H, E (band u) x = x → ∀ s : ℝ,
      T.rep (pureTranslation (space s)) x = x) : E (band u) = 0 := by
  ext x
  have hx := subproject hE (B := band u) (C := band u) (Set.Subset.refl _) x
  exact projected_zero hE hx (h _ hx)

#print axioms phase_ne_one
#print axioms projected_zero
#print axioms excited_band
#print axioms empty_band
end StressCharge.Wightman

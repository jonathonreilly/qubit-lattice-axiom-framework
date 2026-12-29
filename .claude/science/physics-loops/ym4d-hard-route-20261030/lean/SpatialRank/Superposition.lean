import Rates
import Uniform

/-! Combine short-time and long-time inequalities at a finite list of
lags. The shift is common to all the components. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {σ : TupleFunctional}

theorem inhabited (ha : A.IsCanonical σ) : Nonempty A.space := by
  have := ha.isProb
  have h : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  exact ⟨h.exists.choose⟩

theorem scale (hs : HasUniqueVacuum σ) (a r : ℝ) (X : PositiveSpan) (t : ℕ) :
    Phase.defect σ r ((a:ℂ) • X) t = a^2 * Phase.defect σ r X t := by
  obtain ⟨p,hr,_⟩ := hs
  have he (i) : obs σ ((a:ℂ) • X) i = a^2 * obs σ X i := by
    simp only [readout hr,orbit,map_smul,norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs]
  rw [Phase.defect,he,he,Phase.defect]
  ring

theorem weigh {X : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]
    {f g : X → ℝ} (hf : Continuous f) (hg : Continuous g) (h : ∀ x, f x < 0) :
    ∀ᶠ a : ℝ in atTop, ∀ x, a^2 * f x + g x < 0 := by
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty hf.continuousOn
  obtain ⟨v,_,hv⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty hg.continuousOn
  have ht : Tendsto (fun a : ℝ => a^2) atTop atTop := tendsto_pow_atTop (by decide)
  filter_upwards [ht.eventually (eventually_gt_atTop (g v / (-f u)))] with a ha
  intro x
  have hl : g v < a^2 * (-f u) := (div_lt_iff₀ (neg_pos.mpr (h u))).mp ha
  have hx : f x ≤ f u := hu (Set.mem_univ x)
  have hy : g x ≤ g v := hv (Set.mem_univ x)
  linarith only [hl,hy,mul_le_mul_of_nonneg_left hx (sq_nonneg a)]

def joined (X Y : PositiveSpan) (n : ℕ) := X + translateTest (space n) Y

theorem joined_sign (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (X Y : PositiveSpan) (a r : ℝ) (t : ℕ)
    (h : ∀ x, 0 < a * (Phase.defect (A.comp x) r X t + Phase.defect (A.comp x) r Y t)) :
    ∀ᶠ n in atTop, ∀ x, 0 < a * Phase.defect (A.comp x) r (joined X Y n) t := by
  have := ha.compact
  have := inhabited ha
  have hh := Excitation.unique hs A ha
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  let f x := a * (Phase.defect (A.comp x) r X t + Phase.defect (A.comp x) r Y t)
  let g n x := a * Phase.defect (A.comp x) r (joined X Y n) t
  have hf : Continuous f := continuous_const.mul
    ((Phase.continuous_defect ha r X t).add (Phase.continuous_defect ha r Y t))
  have hg (n) : Continuous (g n) := continuous_const.mul (Phase.continuous_defect ha r _ t)
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty hf.continuousOn
  choose x _ hx using fun n =>
    isCompact_univ.exists_isMinOn Set.univ_nonempty (hg n).continuousOn
  let τ n := A.comp (x n)
  choose p hr _ using fun n => hh (x n)
  have he (k : ℕ) : Tendsto (fun n => obs (τ n) (joined X Y n) k -
      (obs (τ n) X k + obs (τ n) Y k)) atTop (𝓝 0) := by
    have ht := Phase.pulse_mix (σ := τ) (hp := p) hr (fun n => (hc A ha (x n)).clustering) X Y k
    have h₁ := ((Complex.continuous_re.tendsto _).comp ht).const_mul (2:ℝ)
    rw [Complex.zero_re,mul_zero] at h₁
    exact h₁.congr fun n => (Phase.add_error (hr n) X Y _ n k (shift_class (hr n) _ _)).symm
  have ht := ((he (t+1)).sub ((he t).const_mul r)).const_mul a
  rw [mul_zero,sub_zero,mul_zero] at ht
  have hd : Tendsto (fun n => g n (x n) - f (x n)) atTop (𝓝 0) := by
    apply ht.congr
    intro n
    unfold f g Phase.defect τ
    ring
  filter_upwards [hd.eventually_const_lt (neg_lt_zero.mpr (show 0 < f u from h u))] with n hn
  intro y
  have hu' : f u ≤ f (x n) := hu (Set.mem_univ _)
  have hy : g n (x n) ≤ g n y := hx n (Set.mem_univ _)
  change 0 < g n y
  linarith only [hu',hy,hn]

theorem late (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    {r s d : ℝ} (hr : 0 < r) (hu : r < s) (hd : 0 < d)
    (X Y : PositiveSpan) (hy : ∀ x, d ≤ Phase.defect (A.comp x) s Y 0) :
    ∀ᶠ k in atTop, ∀ x, 0 < Phase.defect (A.comp x) r X k + Phase.defect (A.comp x) r Y k := by
  have := ha.compact
  have := inhabited ha
  have hv := Excitation.unique hs A ha
  obtain ⟨u,_,hh⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty
    (Phase.continuous_defect ha r X 0).continuousOn
  let a := Phase.defect (A.comp u) r X 0
  have hp := hr.trans hu
  have ht := (tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg hr.le hp.le)
    ((div_lt_one hp).mpr hu)).const_mul (-a)
  rw [mul_zero] at ht
  filter_upwards [ht.eventually_lt_const hd] with k hk
  rw [div_pow,← mul_div_assoc,div_lt_iff₀ (pow_pos hp k)] at hk
  intro x
  have h₁ := Phase.persistent (hv x) (Z := X) (δ := a) hr (hh (Set.mem_univ x)) k
  have h₂ := Phase.persistent (hv x) hp (hy x) k
  have h₃ : 0 ≤ obs (A.comp x) Y k := by
    obtain ⟨_,hr',_⟩ := hv x
    rw [readout hr',orbit]
    exact sq_nonneg _
  have h₄ : Phase.defect (A.comp x) s Y k ≤ Phase.defect (A.comp x) r Y k :=
    sub_le_sub_left (mul_le_mul_of_nonneg_right hu.le h₃) _
  linarith only [hk,h₁,h₂,h₄]

theorem switch (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    {q r a : ℝ} (hq : Phase.Best A q) (hr : 0 < r) (hu : r < q) (X : PositiveSpan)
    (H : ℕ) (he : ∀ i : Fin H, ∀ x, Phase.defect (A.comp x) a X (i.val+1) < 0) :
    ∃ W : PositiveSpan, ∃ k : ℕ, H < k ∧
      (∀ i : Fin H, ∀ x, Phase.defect (A.comp x) a W (i.val+1) < 0) ∧
      ∀ x, 0 < Phase.defect (A.comp x) r W k := by
  have := ha.compact
  have := inhabited ha
  obtain ⟨s,hrs,hsq⟩ := exists_between hu
  obtain ⟨Y,d,hd,hy⟩ := Phase.below hs ha hq (hr.trans hrs) hsq
  have hb (i : Fin H) := weigh (Phase.continuous_defect ha a X (i.val+1))
    (Phase.continuous_defect ha a Y (i.val+1)) (he i)
  obtain ⟨b,hb'⟩ := (eventually_all.mpr hb).exists
  let P := (b:ℂ) • X
  have h₀ (i : Fin H) (x) : 0 < -1 * (Phase.defect (A.comp x) a P (i.val+1) +
      Phase.defect (A.comp x) a Y (i.val+1)) := by
    unfold P
    rw [scale (Excitation.unique hs A ha x),neg_one_mul,neg_pos]
    exact hb' i x
  obtain ⟨k,hk,hk'⟩ := ((eventually_gt_atTop H).and (late hs ha hr hrs hd P Y hy)).exists
  have he' (i : Fin H) := joined_sign hs ha P Y (-1) a (i.val+1) (h₀ i)
  have hl := joined_sign hs ha P Y 1 r k (fun x => by rw [one_mul]; exact hk' x)
  obtain ⟨n,hn,hn'⟩ := ((eventually_all.mpr he').and hl).exists
  exact ⟨joined P Y n,k,hk,fun i x => by simpa using hn i x,fun x => by simpa using hn' x⟩

#print axioms inhabited
#print axioms scale
#print axioms weigh
#print axioms joined_sign
#print axioms late
#print axioms switch
end
end SpatialRank

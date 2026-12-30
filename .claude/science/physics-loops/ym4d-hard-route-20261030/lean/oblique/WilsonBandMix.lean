import WilsonDecay
import WilsonBandL1

/-!
Finite-volume comparison for arbitrary separated masks, relative
to the absolute first moment on the first mask. The single-site
influence bound is only used for small plaquette coefficient.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Wave.Band
open Fold Local
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)]

include d ct s in
theorem odd_mean {f : Obs G N} (odd : antisymmetric f) :
    (∫ U, f U ∂law G N β) = 0 := by
  let K := fun _ : ℕ => false
  have z (U : Field G N) : project d K ct β f U = 0 := by
    have e := project_kept d K ct β f (turn U) U
    rw [show sew d K (turn U) U = U by ext; simp [sew,K],project_odd d ct β s K odd] at e
    linarith only [e]
  have e := project_test d K ct β f 1 (fun _ _ => rfl)
  change (∫ U, project d K ct β f U * (1:ℝ) ∂law G N β) = ∫ U, f U * 1 ∂law G N β at e
  simpa only [z,mul_one,integral_zero] using e.symm

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem off_mask {K : ℕ → Bool} {u : Obs G N} (ku : Kept d K u)
    {i : Site N} (off : ¬K (d.r i)) {U V : Field G N} (eq : agreeOff i U V) :
    u U = u V := by
  have e : sew d K U V = V := by
    funext x
    by_cases h : x = i
    · simp [sew,h,off]
    · simp [sew,eq x h]
  exact (ku U V).symm.trans (congrArg u e)

def volumeOn (K : ℕ → Bool) := (univ.filter (fun i : Site N => K (d.r i))).card

def initialOsc (K : ℕ → Bool) (i : Site N) : ℝ := if K (d.r i) then 2 else 0

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem osc_mask {K : ℕ → Bool} {g : Obs G N} (kg : Kept d K g) (b : ∀ U, |g U| ≤ 1) :
    Osc g (initialOsc d K) := by
  refine ⟨fun i => by unfold initialOsc; split <;> norm_num,?_⟩
  intro i U V h
  rw [initialOsc]
  split
  · exact (abs_sub (g U) (g V)).trans (by linarith only [b U,b V])
  next off => simp [off_mask d kg off h]

theorem rough_mask (f : Obs G N) (zero : (∫ U, f U ∂law G N β) = 0)
    {g : Field G N → ℝ} (cg : Continuous g) {c : Site N → ℝ} (o : Osc g c) :
    (∫ U, g U * f U ∂law G N β) ≤ (∑ i, c i) * ∫ U, |f U| ∂law G N β := by
  let μ := law G N β
  let W : Field G N := fun _ _ => 1
  have i := f.continuous.integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have j := (cg.mul f.continuous).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have h := integral_mono (j.sub (i.const_mul (g W))) (i.abs.const_mul (∑ t, c t))
    (fun U => show g U * f U - g W * f U ≤ (∑ t, c t) * |f U| by
      rw [← sub_mul]
      refine (le_abs_self _).trans ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_right (o.total U W) (abs_nonneg _))
  change (∫ U, f U ∂μ) = 0 at zero
  simp only [Pi.sub_apply] at h
  rw [integral_sub j (i.const_mul (g W)),integral_const_mul,integral_const_mul,zero,
    mul_zero,sub_zero] at h
  exact h

variable (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct s tr in
theorem relative_mix (small : |β| ≤ 1/64000) {E O : ℕ → Bool}
    (w : Site N → ℝ) (wp : ∀ i, 0 < w i)
    (anchor : ∀ i, E (d.r i) → 1 ≤ w i) (near : ∀ i j, j ∈ nbr i → w j ≤ 4*w i)
    (f g : Obs G N) (kf : Kept d E f) (kg : Kept d O g) (af : antisymmetric f)
    (bg : ∀ U, |g U| ≤ 1) :
    (∫ U, g U * f U ∂law G N β) ≤
      Local.cost w (initialOsc d O) * ∫ U, |f U| ∂law G N β := by
  let μ := law G N β
  let m := ∫ U, |f U| ∂μ
  let v := ∫ U, g U * f U ∂μ
  have z := odd_mean d ct s β af
  have o := osc_mask d kg bg
  by_cases p : 0 < m
  · apply (div_le_iff₀ p).mp
    let A (u : Field G N → ℝ) := Continuous u ∧ (∫ U, u U * f U ∂μ) = v
    apply comparison A w wp _ _ _ (f := g) ⟨g.continuous,rfl⟩ o
    · intro u c a h
      exact (div_le_iff₀ p).mpr (a.2.ge.trans (rough_mask β f z a.1 h))
    · intro u c a h i inside
      have off : ¬E (d.r i) := fun hi => (not_le.mpr inside) (anchor i hi)
      have keep (U V : Field G N) : f (put i U V) = f U :=
        (off_mask d kf off (put_off i U V)).symm
      refine ⟨update i β u,raised (nbr i) i c,⟨update_cont i β ct a.1,?_⟩,
        spread tr small ct a.1 h i, reduction wp h.pos (count_nbr i) i (near i)⟩
      exact (preserve i β ct a.1 f.continuous keep).trans a.2
  · have e : (∫ U, |f U| ∂μ) = 0 := le_antisymm (not_lt.mp p)
      (integral_nonneg fun _ => abs_nonneg _)
    have h := rough_mask β f z g.continuous o
    change v ≤ _ * (∫ U, |f U| ∂μ)
    change v ≤ (∑ i, initialOsc d O i) * (∫ U, |f U| ∂μ) at h
    rw [e,mul_zero] at h ⊢
    exact h

#print axioms odd_mean
#print axioms rough_mask
#print axioms relative_mix
end ObliqueWilson.Wave.Band

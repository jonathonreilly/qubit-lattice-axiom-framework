import WilsonPlaneRepeat
import WilsonTimeCold
import WilsonTimeFace

/-! The whole comparison costs at most the entropy of two slices
at the mean entropy per slice. This uses no convergence in volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem increasing {a b : ℕ} (le : a ≤ b) : J ct β N a ≤ J ct β N b := by
  let D := block N 0 a
  let A := block N 0 b
  have sub : D.sub A := by
    intro x hx
    unfold D at hx
    unfold A
    rw [in_block] at hx ⊢
    omega
  have h := Region.variational ct β D A sub 1 (fun _ _ => rfl) (fun _ => one_pos)
  have e : D.avg (1 : Obs G N) = 1 := by
    ext U
    change (∫ _ : Field G N, (1:ℝ) ∂base G N) = 1
    simp
  rw [e,sub_self] at h
  exact sub_nonneg.mp h

theorem surface (p : Partition N) :
    slack ct β p p.H ≤ 2*rate ct β p := by
  let := probability (N := N) G ct β
  have := p.per
  have := p.lengths
  have a := increasing ct β (N:=N) (show 0 ≤ 1 by omega)
  rw [J_zero] at a
  have b := increasing ct β (N:=N) (show N-2+1 ≤ N by omega)
  have c := increasing ct β (N:=N) (show 1 ≤ N-2+1 by omega)
  have k := full ct β p
  have r : (N:ℝ) = 2*p.H := by exact_mod_cast p.per
  have e : ((N-2:ℕ):ℝ) = 2*p.H-2 := by rw [Nat.cast_sub (by omega),r]; norm_num
  have z : 0 ≤ slack ct β p (N-2) → slack ct β p (N-2) ≤ 2 * rate ct β p := by
    intro _
    unfold slack rise
    rw [e]
    linarith only [a,b,k]
  have pos : 0 ≤ rate ct β p := by
    unfold rate
    exact div_nonneg (by linarith only [a,b,c]) (by positivity)
  by_cases v : 0 ≤ slack ct β p (N-2)
  · exact (Strip.monotone ct β p (by omega) (by omega) (by omega) v).trans (z v)
  have y := secant ct β (N:=N) (t:=N-2) (h:=p.H) (by omega) (by omega) (by omega)
  have x : 0 < ((N-2:ℕ):ℝ) := by exact_mod_cast (show 0 < N-2 by omega)
  apply le_trans _ (show 0 ≤ 2 * rate ct β p by positivity)
  apply le_of_mul_le_mul_left _ x
  unfold slack at *
  linarith only [y,mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α:=ℝ) p.H)
    (le_of_not_ge v)]

theorem area (s : SymmTrace G) (cy : Cyclic G) (p : Partition N)
    {t q : ℕ} {z : ℝ} (ht : 2 ≤ t) (d : earns (N:=N) ct β t z) (hq : 0 < q)
    (wide : p.H = q*(2*t)) :
    q*z ≤ 2 * rate ct β p := by
  have sz : p.H+1 < N := by have := p.lengths; have := p.per; omega
  have lo : t ≤ p.H := by
    have k := Nat.mul_le_mul_right (2*t) hq
    omega
  have a := secant ct β sz (show 0 < t by omega) lo
  have eq : (p.H:ℝ) = q * (2*(t:ℝ)) := by exact_mod_cast wide
  have b : 2*q * slack ct β p t ≤ slack ct β p p.H := by
    apply le_of_mul_le_mul_left _ (show 0 < (t:ℝ) by exact_mod_cast (show 0 < t by omega))
    unfold slack
    rw [eq] at a ⊢
    linarith only [a]
  exact (repeated ct β s cy p ht d hq wide).trans (b.trans (surface ct β p))

theorem density (p : Partition N) (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)
    (bp : 0 < β) : rate ct β p ≤ 32 * β * (N:ℝ)^3 := by
  let := probability (N := N) G ct β
  have h : Pressure.small G Set.univ 2 := by
    intro x _ y _ z _ w _
    linarith only [(abs_le.mp (tr (x*y*z⁻¹*w⁻¹))).1]
  have a := Real.log_le_log (Real.exp_pos _)
    (Pressure.lower (N:=N) ct bp h (by norm_num) isOpen_univ (Set.mem_univ _))
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  have count : Pressure.count N = (N:ℝ)^4 := by
    simp [Pressure.count,Site,ZMod.card]
  rw [Real.log_exp,count,probReal_univ,Real.log_one] at a
  have b : J ct β N N ≤ 0 := by
    rw [J_all]
    refine integral_nonpos (fun U => ?_)
    rw [weight,Real.log_exp]
    exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr bp.le)
      (sum_nonneg (fun f _ => Pressure.nonneg tr U f))
  have per : (N:ℝ) = 2*p.H := by exact_mod_cast p.per
  have r := full ct β p
  rw [← per] at r
  change _ ≤ Real.log (Split.Z G N β) at a
  apply le_of_mul_le_mul_left _ (show 0 < (N:ℝ) by exact_mod_cast NeZero.pos N)
  linarith only [a,b,r]

#print axioms increasing
#print axioms area
#print axioms density
end ObliqueWilson.Time.Information.Junction

import ChargeTube

/-! Identify the real seams with translations, and check their
spacelike margin uniformly on the larger annulus. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}

def point (u v : ℝ) : RealVec4 := ![u,v,0,0]
def clockCoord (s w : ℝ) := s/2 * (w-w⁻¹)
def spaceCoord (s w : ℝ) := s/2 * (w+w⁻¹)

theorem margin {w : ℝ} (hw : (1:ℝ)/9 < |w| ∧ |w| < 9) (hs : 0 ≤ s) :
    |clockCoord s w| + s/9 ≤ |spaceCoord s w| := by
  have h : 0 < |w| := (by norm_num : (0:ℝ) < 1/9).trans hw.1
  have h' : (1:ℝ)/9 ≤ |w|⁻¹ := by
    rw [← one_div]
    exact one_div_le_one_div_of_le h hw.2.le
  have q : |w+w⁻¹| = |w| + |w|⁻¹ := by
    rcases le_total 0 w with p|p
    · rw [abs_of_nonneg p,abs_of_nonneg (add_nonneg p (inv_nonneg.mpr p))]
    · rw [abs_of_nonpos p,abs_of_nonpos (add_nonpos p (inv_nonpos.mpr p)),inv_neg]
      ring
  have l : |w-w⁻¹| + 2/9 ≤ |w| + |w|⁻¹ := by
    have e : |w-w⁻¹| = abs (|w| - |w|⁻¹) := by
      rcases le_total 0 w with p|p
      · rw [abs_of_nonneg p]
      · rw [abs_of_nonpos p,inv_neg,neg_sub_neg,abs_sub_comm]
    rw [e,← le_sub_iff_add_le,abs_le]
    constructor <;> linarith [hw.1]
  rw [clockCoord,spaceCoord,abs_mul,abs_mul,abs_of_nonneg (by positivity : 0 ≤ s/2),q]
  linarith [mul_le_mul_of_nonneg_left l hs]

theorem real_phase (s w : ℝ) {p : RealVec4} (hp : p ∈ closedFutureCone) :
    hyper s (↑w) p = minkowskiPhase (point (clockCoord s w) (spaceCoord s w)) p := by
  obtain ⟨a,b⟩ := on_cone hp
  rw [hyper,a,b,phase_real]
  simp only [point,Matrix.cons_val_zero,Matrix.cons_val_one,Matrix.cons_val_two,
    Matrix.cons_val_three,clockCoord,spaceCoord]
  norm_num
  congr 1
  ring

theorem phase_bound (a : RealVec4) : IsBddMeasurableFun (minkowskiPhase a) := by
  refine ⟨?_,1,fun p => by rw [phase_real,Complex.norm_exp_ofReal_mul_I]⟩
  change Measurable (fun p => minkowskiPhase a p)
  simp_rw [phase_real]
  fun_prop

include hE in
theorem agree {f g : RealVec4 → ℂ} (hf : IsBddMeasurableFun f)
    (hg : IsBddMeasurableFun g) (h : ∀ p ∈ closedFutureCone, f p = g p) :
    pvmIntegral E f = pvmIntegral E g := by
  ext x
  have cone := (project_iff hE (FourBorelSet.compl closedFutureConeBorel) x).mp
    (by rw [show E (FourBorelSet.compl closedFutureConeBorel) = 0 from hE.supportedOn]; rfl)
  have b : IsBddMeasurableFun (fun p => f p - g p) := by
    obtain ⟨u,M,a⟩ := hf
    obtain ⟨v,N,c⟩ := hg
    exact ⟨u.sub v,M+N,fun p => (norm_sub_le _ _).trans (add_le_add (a p) (c p))⟩
  have k := (vanishes_iff hE b x).mpr (by
    filter_upwards [cone] with p hp using sub_eq_zero.mpr (h p (not_not.mp hp)))
  have q := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) hf hg
  simp only [one_mul,neg_one_mul,← sub_eq_add_neg,one_smul,neg_smul] at q
  rw [q,_root_.sub_apply,sub_eq_zero] at k
  exact k

include hE in
theorem tube_real (hs : 0 ≤ s) (w : ℝ) (x : H) :
    tube E s (↑w) x =
      T.rep (pureTranslation (point (clockCoord s w) (spaceCoord s w))) x := by
  let a := point (clockCoord s w) (spaceCoord s w)
  have g := phase_bound a
  rw [tube,agree hE (hyper_bdd hs (by simp : 0 ≤ (↑w : ℂ).im)) g
    (fun _ hp => real_phase s w hp)]
  rw [← eq_of_hasWeakIntegrals (hE.translation_eq a)
    (hasWeakIntegrals_pvmIntegral hE.isPVM facts calcFacts weakFacts g)]
  rfl

#print axioms margin
#print axioms real_phase
#print axioms agree
#print axioms tube_real
end StressCharge.Wightman

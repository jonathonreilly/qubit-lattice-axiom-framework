import ChargeReal

/-! Two translated matrix elements. On the real seams their equality
is a projected locality relation for bounded-energy extensions. -/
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
open HilbertToolkit

def bottom (E : FourBorelSet → BddOp H) (b s : ℝ) (Q : BddOp H)
    (x y : H) (z : ℂ) :=
  ⟪x,masked E b s z (adjointOp Q (tube E s (-z) y))⟫_ℂ

def topOrder (E : FourBorelSet → BddOp H) (b s : ℝ) (A : BddOp H)
    (x w : H) (z : ℂ) :=
  ⟪x,tube E s Complex.I (E (low b) (A (tube E s z w)))⟫_ℂ

include hE in
theorem at_center (Q : BddOp H) (hx : E (low b) x = x) (y : H) (n : ℕ) (t : ℝ) :
    bottom E b (n*t) Q x y (-Complex.I) = momentValue E t (Q x) y n := by
  have c : mask b (n*t) (-Complex.I) = mark (low b) := by
    funext p
    rw [mask,(at_i _ _).2,kernel,← Complex.ofReal_mul,← Real.exp_add,neg_mul,
      neg_add_cancel,Real.exp_zero,Complex.ofReal_one,mul_one]
  have a : hyper (n*t) Complex.I = fun p => test t 0 p ^ n := by
    funext p
    rw [(at_i _ _).1,test,poly,kernel,kernel,
      show -(n*t)*|p 0| = n*(-t*|p 0|) by ring,Real.exp_nat_mul,Complex.ofReal_pow]
  rw [bottom,neg_neg,masked,c,mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts,tube,a]
  let v := adjointOp Q (pvmIntegral E (fun p => test t 0 p ^ n) y)
  have d := isAdjointOp_adjointOp (E (low b)) x v
  rw [(hE.isPVM.isProj _).adjoint_self,hx] at d
  apply d.symm.trans
  have e := congrArg star (isAdjointOp_adjointOp Q
    (pvmIntegral E (fun p => test t 0 p ^ n) y) x)
  change (starRingEnd ℂ) _ = (starRingEnd ℂ) _ at e
  rw [inner_conj_symm,inner_conj_symm] at e
  exact e

include hE in
theorem mask_factor (hs : 0 ≤ s) (hz : z.im = 0) (b : ℝ) (x : H) :
    masked E b s z x = tube E s Complex.I (E (low b) (tube E s z x)) := by
  have w := hyper_bdd hs (show 0 ≤ Complex.I.im by simp)
  have v := hyper_bdd hs hz.ge
  have k := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1
  have a := k _ _ (mark_bound (low b)) v
  have q := k _ _ w (multiplied (mark_bound (low b)) v)
  have r : mask b s z = fun p => hyper s Complex.I p * (mark (low b) p * hyper s z p) := by
    funext p
    rw [mask,(at_i _ _).1]
    ring
  rw [masked,r,q,a]
  unfold mark
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts]
  rfl

def translate (T : HermitianScalarTheory H) (u v : ℝ) :=
  T.rep (pureTranslation (point u v))

def LocalPair (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (b : ℝ) (Q A : BddOp H) : Prop :=
  ∃ D : ℝ, ∀ u v : ℝ, |u| + D ≤ |v| →
    E (low b) (translate T u v (adjointOp Q (translate T (-u) (-v) (A T.vacuum)))) =
    E (low b) (A (translate T u v (Q T.vacuum)))

include hE in
theorem local_seam {Q A : BddOp H} (h : LocalPair T E b Q A) (ht : 0 < t) (x : H) :
    ∀ᶠ n : ℕ in atTop, ∀ z ∈ wide, z.im = 0 →
      bottom E b (n*t) Q x (A T.vacuum) z =
        topOrder E b (n*t) A x (Q T.vacuum) z := by
  obtain ⟨D,g⟩ := h
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop (9*D/t))]
    with n hn
  intro z hz he
  let w := z.re
  have ez : z = ↑w := Complex.ext rfl (by simp [he])
  rw [ez] at hz ⊢
  have hw : 1/9 < |w| ∧ |w| < 9 := by
    change ‖(↑w:ℂ)‖ ∈ Set.Ioo _ _ at hz
    rwa [Complex.norm_real,Real.norm_eq_abs,Set.mem_Ioo] at hz
  have hs : 0 ≤ n*t := by positivity
  have m := margin hw hs
  have d := g (clockCoord (n*t) w) (spaceCoord (n*t) w)
    (by linarith [(div_le_iff₀ ht).mp hn])
  rw [bottom,topOrder,mask_factor hE hs (by simp),← Complex.ofReal_neg,
    tube_real hE hs,tube_real hE hs,tube_real hE hs,
    show clockCoord (n*t) (-w) = -clockCoord (n*t) w by rw [clockCoord,clockCoord,inv_neg]; ring,
    show spaceCoord (n*t) (-w) = -spaceCoord (n*t) w by rw [spaceCoord,spaceCoord,inv_neg]; ring]
  unfold translate at d
  rw [d]

#print axioms at_center
#print axioms mask_factor
#print axioms local_seam
end StressCharge.Wightman

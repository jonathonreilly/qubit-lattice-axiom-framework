import ChargePreserve

/-! A fixed finite number of averages replaces a uniform derivative
estimate. All required identities are on finite time windows. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

structure Window (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (b : ℝ) where
  charge : ℕ → BddOp H
  k : ℕ
  growth : Tendsto (fun n => ‖charge n‖ / width n ^ k) atTop (𝓝 0)
  ops : Set (BddOp H)
  cyclic : Dense ((fun A : BddOp H => A T.vacuum) '' ops)
  implement : ∀ x, E (band b) x = x → ∀ A ∈ ops, ∀ s : ℝ, ∃ d : ℂ,
    HasDerivAt (reading T x A) d s ∧
      ∀ᶠ n in atTop, ∀ t : ℝ, 0 ≤ t → t ≤ k * width n →
        response T x A s (orbit T (charge n) t) = d

variable {b : ℝ} (W : Window T E b)

def Window.smears : Smears T := smooth T W.k W.charge W.growth

def Window.action : Action T E b W.smears where
  localOps := W.ops
  cyclic := W.cyclic
  ward x hx A hA s := by
    obtain ⟨d,e,h⟩ := W.implement x hx A hA s
    refine ⟨d,e,tendsto_const_nhds.congr' ?_⟩
    filter_upwards [h] with n hn
    exact (preserve_ward (width_pos n) _ _ _ _ _ _ hn).symm

include hE in
theorem preserve_zero {a : ℝ} (B : BddOp H) (k : ℕ) {r : ℝ}
    (hr : 0 < r) (z : ∀ y, E (low b) y = y → E (low a) (B y) = 0)
    (x : H) (hx : E (low b) x = x) :
    E (low a) (jet T r B k 0 x) = 0 := by
  let L := (E (low a)).restrictScalars ℝ
  have h : ∀ t : ℝ, 0 ≤ t → t ≤ k*r →
      L (orbit T B t x) - (0 : H →L[ℝ] H) (orbit T B t x) = 0 := by
    intro t _ _
    change E (low a) (orbit T B t x) - 0 = 0
    rw [sub_zero,orbit_apply,← commute hE,z _ (by rw [← commute hE,hx]),map_zero]
  have u := preserve hr B L 0 x x 0 k h
  rw [_root_.zero_apply,sub_zero] at u
  exact u

include hE in
theorem window_exclude {a : ℝ} (hb : 0 < b) (sep : b < a)
    (z : ∀ n, ∀ y, E (low b) y = y → E (low a) (W.charge n y) = 0) :
    E (band b) = 0 :=
  exclude_band hE W.action hb sep (fun n => preserve_zero hE _ _ (width_pos n) (z n))

omit [CompleteSpace H] in
theorem polynomial {A : ℕ → BddOp H} {k : ℕ} {C : ℝ}
    (h : ∀ n, ‖A n‖ ≤ C * width n ^ k) :
    Tendsto (fun n => ‖A n‖ / width n ^ (k+1)) atTop (𝓝 0) := by
  have l : Tendsto width atTop atTop := by
    refine tendsto_atTop_mono (f := fun n : ℕ => (n : ℝ)) ?_ tendsto_natCast_atTop_atTop
    exact fun n => le_add_of_nonneg_right zero_le_one
  refine squeeze_zero (fun n => div_nonneg (norm_nonneg _) (pow_nonneg (width_pos n).le _))
    (fun n => ?_) ((tendsto_const_nhds (x := C)).div_atTop l)
  have p := width_pos n
  refine (div_le_div_of_nonneg_right (h n) (by positivity)).trans_eq ?_
  rw [pow_succ]
  field_simp

#print axioms Window.action
#print axioms preserve_zero
#print axioms window_exclude
#print axioms polynomial
end StressCharge.Wightman

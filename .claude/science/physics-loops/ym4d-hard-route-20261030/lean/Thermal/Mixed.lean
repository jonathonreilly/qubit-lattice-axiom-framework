import Thermal.Separate

/-! Adapted from GapChain.Stage3 and GapChain.Stage3b. In the periodic
means we retain their Pfaffian gap as an auxiliary rate. Only the
vacuum covariance needs the requested rate. -/

namespace GapChain.Thermal
open Filter MeasureTheory Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
noncomputable section

def MixedSlab (L k : ℕ) (β : ℝ) (ν : Measure (GaugeField (PeriodicLattice.meshSize L (k : ℤ))))
    (T : TorusData) (r : ℝ) : Prop :=
  ∀ Z : PositiveSpan, ∃ C : ℝ, ∀ n : ℕ, ∃ D : ℝ, ∀ᶠ v : ℕ in atTop,
    let V := volumeSide L k v
    let B := T.spectrum (cube V)
    let d := 2 * (n : ℝ) + 1
    volumeU ν (liftedWilsonMeasure L v k β) Z (d * PeriodicLattice.meshSize L (k : ℤ)) ≤
        C * Real.exp (-r * d) + D * Real.sqrt (1 / (V : ℝ) + B.thermal (V / 2))

def MixedPair (L k : ℕ) (β : ℝ) (ν : Measure (GaugeField (PeriodicLattice.meshSize L (k : ℤ))))
    (T : TorusData) (r : ℝ) : Prop :=
  ∀ Z : PositiveSpan, ∀ X Y : ↥Z.val.support, ∃ C : ℝ, ∀ n : ℕ, ∃ D : ℝ, ∀ᶠ v : ℕ in atTop,
    let V := volumeSide L k v
    let B := T.spectrum (cube V)
    let d := 2 * (n : ℝ) + 1
    ‖windowCovariance ν (liftedWilsonMeasure L v k β) X.val Y.val
          (d * PeriodicLattice.meshSize L (k : ℤ))‖ ≤
        C * Real.exp (-r * d) + D * Real.sqrt (1/(V : ℝ) + B.thermal (V/2))

theorem mixed_slab {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k : ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) (T : TorusData) (r : ℝ) (h : MixedPair L k β ν T r) :
    MixedSlab L k β ν T r := by
  intro Z
  let J := ↥Z.val.support
  let w (x y : J) := ‖Z.val x.val‖ * ‖Z.val y.val‖
  have pos (x y : J) : 0 ≤ w x y := mul_nonneg (norm_nonneg _) (norm_nonneg _)
  choose C hc using h Z
  refine ⟨∑ x : J,∑ y : J,w x y * C x y,fun n => ?_⟩
  choose D hd using fun x y : J => hc x y n
  refine ⟨∑ x : J,∑ y : J,w x y * D x y,?_⟩
  have hall := Filter.eventually_all.2 (fun x : J => Filter.eventually_all.2 (hd x))
  filter_upwards [hall,eventually_ge_atTop 1] with v hv hpos
  let V := volumeSide L k v
  let B := T.spectrum (cube V)
  let d := 2 * (n : ℝ) + 1
  let t := d * PeriodicLattice.meshSize L ((k : ℕ) : ℤ)
  let μ := liftedWilsonMeasure L v k β
  let E := Real.exp (-r*d)
  let δ := Real.sqrt (1/(V : ℝ)+B.thermal (V/2))
  change volumeU ν μ Z t ≤ (∑ x : J,∑ y : J,w x y * C x y)*E + (∑ x : J,∑ y : J,w x y * D x y)*δ
  have hsum : volumeU ν μ Z t = (∑ x : J,∑ y : J,conj (Z.val x.val) * Z.val y.val *
      windowCovariance ν μ x.val y.val t).re := by
    let H (x y : SepTuple) := conj (Z.val x) * Z.val y * windowCovariance ν μ x y t
    let summed (s : ℝ) := (∑ x ∈ Z.val.support,∑ y ∈ Z.val.support,
      conj (Z.val x)*Z.val y*windowCovariance ν μ x y s).re
    let step := PeriodicLattice.meshSize L ((k : ℕ) : ℤ)
    have he : volumeU ν μ Z (((2*n+1 : ℕ) : ℝ)*step) = summed (((2*n+1 : ℕ) : ℝ)*step) :=
      volumeU_connected_sum hL k ⟨v,hpos⟩ hβ hν Z (2*n+1)
    rw [show ((2*n+1 : ℕ) : ℝ) = d by norm_num [d]] at he
    have hexp : volumeU ν μ Z t = (∑ x ∈ Z.val.support,∑ y ∈ Z.val.support,H x y).re := he
    rw [hexp]
    congr 1
    symm
    change (∑ x : J,∑ y : J,H x.val y.val) = ∑ x ∈ Z.val.support,∑ y ∈ Z.val.support,H x y
    calc
      _ = ∑ x : J,∑ y ∈ Z.val.support,H x.val y := Finset.sum_congr rfl fun x _ =>
        Finset.sum_coe_sort Z.val.support (H x.val)
      _ = _ := Finset.sum_coe_sort Z.val.support (fun x => ∑ y ∈ Z.val.support,H x y)
  rw [hsum]
  calc
    _ ≤ ∑ x : J,∑ y : J,w x y * ‖windowCovariance ν μ x.val y.val t‖ := by
      rw [Complex.re_sum]
      apply Finset.sum_le_sum
      intro x _
      rw [Complex.re_sum]
      apply Finset.sum_le_sum
      intro y _
      apply (Complex.re_le_norm _).trans_eq
      simp only [w,norm_mul,RingHomIsometric.norm_map]
    _ ≤ ∑ x : J,∑ y : J,w x y * (C x y * E + D x y * δ) := Finset.sum_le_sum fun x _ =>
      Finset.sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (hv x y) (pos x y)
    _ = _ := by simp only [mul_add,←mul_assoc,Finset.sum_add_distrib,Finset.sum_mul,E,δ,V,B,d]

theorem mixed_pair {L : ℕ} (k : ℕ+) {β : ℝ}
    (ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k : ℕ) : ℤ))))
    (hL : Conventions.IsAdmissibleBlockingFactor L) (hβ : 0 < β)
    (hν : IsInfiniteVolumeLimit L k β ν) (r : ℝ) (hr : 0 < r)
    {z : ℝ} (hz : 0 < z) {N : ℕ}
    (hgap : ∀ Γ : CubicPeriodSublattice, N ≤ Γ.side → (z : EReal) ≤ (spectrum hβ Γ).gap)
    (hslot : ∀ Γ : CubicPeriodSublattice, N ≤ Γ.side → Slots hβ Γ r) :
    MixedPair L k β ν (rectangularTorusData hβ).choose r := by
  intro Z X Y
  obtain ⟨I,fi,x,b,u,K,J,fj,y,c,w,M,hK,hM,all⟩ := cutoff_product_witness hL k hβ hν X.val Y.val
  let c₀ := (b-c).natAbs + u
  let C := 2*K*M * Real.exp (r*((c₀ : ℝ)+1))
  have Cpos : 0 ≤ C := by dsimp [C]; positivity
  refine ⟨C,fun n => ?_⟩
  let d := 2*n+1
  let g := (c+(d : ℤ)-b-u).toNat
  let D := covarianceError K M u w g z + 2*K*M
  have errpos := covarianceError_nonneg hK hM u w g z
  have Dpos : 0 ≤ D := add_nonneg errpos (by positivity)
  refine ⟨D,?_⟩
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (k : ℕ)
  filter_upwards [eventually_ge_atTop 1,grow (eventually_ge_atTop (4*(u+g+w+1)+6)),
    grow (eventually_ge_atTop N)] with v hv size hN
  let v' : ℕ+ := ⟨v,by omega⟩
  obtain ⟨Γ,E,F,H,side,origin,fc,hc,windows⟩ := all v'
  change Γ.side = volumeSide L k v at side
  have large : 4*(u+g+w+1)+6 ≤ Γ.side := side ▸ size
  let B := spectrum hβ Γ
  let a := PeriodicLattice.meshSize L ((k : ℕ) : ℤ)
  let G := monomial ν Γ E (pushList TimeAxis.timeReflection X.val.val)
  let P := monomial ν Γ E (gridShift a d Y.val.val)
  let τ := B.thermal (Γ.side/2)
  let δ := Real.sqrt (1/(Γ.side : ℝ)+τ)
  have castd : (d : ℝ) = 2*(n : ℝ)+1 := by dsimp [d]; push_cast; ring
  dsimp only
  rw [← castd, ← side]
  have hlarge : N ≤ Γ.side := side ▸ hN
  obtain ⟨hF,hH,_,cov⟩ := windows d
  change windowCovariance ν (liftedWilsonMeasure L v k β) X.val Y.val ((d : ℝ)*a) =
    periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P at cov
  change ‖windowCovariance ν (liftedWilsonMeasure L v k β) X.val Y.val ((d : ℝ)*a)‖ ≤ _
  rw [cov]
  change ‖periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P‖ ≤
    C*Real.exp (-r*d) + D*δ
  have boundF (z) : ‖G z‖ ≤ K := by
    rw [← Complex.norm_real,hF]
    exact (F.norm_value_le x _ (by omega) E origin z).trans (fc (by omega))
  have boundH (z) : ‖P z‖ ≤ M := by
    rw [← Complex.norm_real,hH]
    exact (H.norm_value_le y _ (by omega) E origin z).trans (hc (by omega))
  have trivial := trivial_covariance Γ β (by omega) G P boundF boundH hK
  have δpos : 0 ≤ δ := Real.sqrt_nonneg _
  by_cases close : d ≤ c₀
  · have bound := exponential_offset hK hM hr.le d c₀ 0 (by omega)
    simp only [Nat.cast_zero,mul_zero,Real.exp_zero,mul_one] at bound
    apply trivial.trans
    linarith only [bound,mul_nonneg Dpos δpos,show K*M*2 = 2*K*M by ring]
  by_cases small : τ ≤ 1
  · have place : (c : ZMod Γ.side)+(d : ZMod Γ.side) = (b : ZMod Γ.side)+((u+g : ℕ) : ZMod Γ.side) := by
      have eq : c+(d : ℤ) = b+((u+g : ℕ) : ℤ) := by
        dsimp only [c₀] at close
        dsimp only [g]
        omega
      simpa only [Int.cast_add,Int.cast_natCast] using congrArg (fun z : ℤ => (z : ZMod Γ.side)) eq
    have sep := mixed_covariance hβ Γ F H x y (b : ZMod Γ.side) g G P hF
      (fun z => (hH z).trans (congrArg (fun t => H.value y t z) place))
      (fc (by omega)) (hc (by omega)) (hslot Γ hlarge) hz (hgap Γ hlarge) large small
    apply sep.trans
    apply add_le_add (exponential_offset hK hM hr.le d c₀ g (by dsimp [c₀,g]; omega))
    exact mul_le_mul_of_nonneg_right (le_add_of_nonneg_right (by positivity)) δpos
  · have one : 1 ≤ δ := by
      apply Real.le_sqrt_of_sq_le
      have := one_div_nonneg.mpr (Nat.cast_nonneg Γ.side : (0 : ℝ) ≤ Γ.side)
      linarith
    apply trivial.trans
    have hD : 2*K*M ≤ D := le_add_of_nonneg_left errpos
    linarith only [mul_le_mul hD one zero_le_one Dpos, mul_nonneg Cpos (Real.exp_pos (-r*d)).le]

#print axioms mixed_slab
#print axioms mixed_pair
end
end GapChain.Thermal

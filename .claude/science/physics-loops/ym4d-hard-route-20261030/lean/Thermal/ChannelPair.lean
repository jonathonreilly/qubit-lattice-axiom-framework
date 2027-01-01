import Thermal.ChannelWindow

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1000000
open Filter Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice

def ChannelAt (L k : ℕ) (β r : ℝ) :=
  ∀ᶠ v : ℕ in atTop, Radial β (volumeSide L k v) (Real.exp r)

theorem channel_pair {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k:ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) {r : ℝ} (hr : 0 < r) (ht : ChannelAt L k β r)
    (X Y : SepTuple) :
    ∃ C : ℝ, ∀ d : ℕ, ∀ᶠ v : ℕ in atTop,
      let t := (d:ℝ) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
      ‖windowCovariance ν (liftedWilsonMeasure L v k β) X Y t‖ ≤ C*Real.exp (-r*d) := by
  obtain ⟨I,fi,x,b,u,K,J,fj,y,c,w,M,hK,hM,all⟩ := cutoff_product_witness hL k hβ hν X Y
  let D := (b-c).natAbs + u + 3
  refine ⟨(2*K*M + K*M/(Real.exp r-1))*Real.exp (r*D),fun d => ?_⟩
  let n := (c+(d:ℤ)-b-u-3).toNat
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (k : ℕ)
  filter_upwards [eventually_ge_atTop 1,grow (eventually_ge_atTop (2*(u+n+w+3))),ht] with v hv size hv'
  obtain ⟨Γ,E,F,H,side,origin,fc,hc,windows⟩ := all ⟨v,hv⟩
  change Γ.side = volumeSide L k v at side
  have large : 2*(u+n+w+3) ≤ Γ.side := side ▸ size
  have test : Radial β Γ.side (Real.exp r) := side ▸ hv'
  let a := PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
  let G := monomial ν Γ E (pushList TimeAxis.timeReflection X.val)
  let P := monomial ν Γ E (gridShift a d Y.val)
  obtain ⟨hF,hH,_,cov⟩ := windows d
  change windowCovariance ν (liftedWilsonMeasure L v k β) X Y ((d:ℝ)*a) =
    periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P at cov
  dsimp only
  rw [cov]
  have boundF (z) : ‖G z‖ ≤ K := by
    rw [← Complex.norm_real,hF]
    exact (F.norm_value_le x _ (by omega) E origin z).trans (fc (by omega))
  have boundH (z) : ‖P z‖ ≤ M := by
    rw [← Complex.norm_real,hH]
    exact (H.norm_value_le y _ (by omega) E origin z).trans (hc (by omega))
  obtain ⟨short,long⟩ := channel_shift hK hM hr d D
  by_cases h : d ≤ D
  · exact (trivial_covariance Γ β (by omega) G P boundF boundH hK).trans (short h)
  have place : (c : ZMod Γ.side)+(d : ZMod Γ.side) = (b : ZMod Γ.side)+((u+n+3:ℕ) : ZMod Γ.side) := by
    have eq : c+(d:ℤ) = b+((u+n+3:ℕ) : ℤ) := by dsimp [D] at h; dsimp [n]; omega
    simpa only [Int.cast_add,Int.cast_natCast] using congrArg (fun z : ℤ => (z : ZMod Γ.side)) eq
  exact (channel_windows hr Γ test large F H x y (b : ZMod Γ.side) hF
    (fun z => (hH z).trans (congrArg (fun t => H.value y t z) place)) boundF boundH).trans
      (long n (by dsimp [n,D]; omega))

#print axioms channel_pair
end
end GapChain.Thermal

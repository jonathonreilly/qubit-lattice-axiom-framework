import Thermal.ShellBlock

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Filter Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/- Adapt the windows in ChannelWindow and ChannelPair to an arbitrary
block length. The initial cost exp(r*N) is independent of separation. -/

def ShellAt (L k : ℕ) (β r : ℝ) :=
  ∃ N : ℕ, 0 < N ∧ ∀ᶠ v : ℕ in atTop, ShellBlock β (volumeSide L k v) N r

theorem shell_windows {I J : Type} [Fintype I] [Fintype J] {u w : ℕ}
    {r β : ℝ} (hr : 0 < r) (Γ : CubicPeriodSublattice)
    {N : ℕ} (hn : 0 < N) (ht : ShellBlock β Γ.side N r) {n : ℕ} (hv : 2*(u+n+w+3) ≤ Γ.side)
    {G P : ChannelSpace Γ.side → ℝ} {K M : ℝ}
    (F : WordFamily (fun _ => Γ.side) Γ.side I u) (H : WordFamily (fun _ => Γ.side) Γ.side J w)
    (x : I → ℂ) (y : J → ℂ) (b : ZMod Γ.side)
    (hG : ∀ z, (G z : ℂ) = F.value x b z)
    (hP : ∀ z, (P z : ℂ) = H.value y (b+((u+n+3 : ℕ) : ZMod Γ.side)) z)
    (hf : ∀ z, ‖G z‖ ≤ K) (hg : ∀ z, ‖P z‖ ≤ M) :
    ‖periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P‖ ≤
      K*M * Real.exp (r*N) * Real.exp (-r*n) := by
  obtain ⟨cG,sG⟩ := channel_word F x b hG
    (S := fun i => channelRadius b i ≤ u) (channel_near (w := u) b (by omega))
  obtain ⟨cP,sP⟩ := channel_word H y _ hP
    (S := fun i => u+(n+2) ≤ channelRadius b i) (channel_far (a := u) (n := n) (w := w) b (by omega))
  simp only [periodicMean,← Complex.ofReal_mul,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
  exact shell_cov (a := u) (n := n) (b := b) (by omega) hr hn ht
    (f := ⟨G,cG⟩) (g := ⟨P,cP⟩) sG sP hf hg

theorem shell_shift {K M r : ℝ} (hK : 0 ≤ K) (hM : 0 ≤ M) (hr : 0 < r)
    (d D N : ℕ) :
    let C := (2*K*M + K*M * Real.exp (r*N)) * Real.exp (r*D)
    (d ≤ D → 2*K*M ≤ C*Real.exp (-r*d)) ∧
    (∀ n : ℕ, d ≤ n + D → K*M * Real.exp (r*N) * Real.exp (-r*n) ≤ C*Real.exp (-r*d)) := by
  dsimp only
  rw [mul_assoc _ (Real.exp _),← Real.exp_add]
  constructor
  · intro h
    refine le_trans (le_add_of_nonneg_right (show 0 ≤ K*M * Real.exp (r*N) by positivity)) ?_
    apply le_mul_of_one_le_right (by positivity)
    exact Real.one_le_exp_iff.mpr (by nlinarith [(show (d:ℝ) ≤ D by exact_mod_cast h)])
  intro n h
  apply mul_le_mul (le_add_of_nonneg_left (by positivity)) _ (by positivity) (by positivity)
  apply Real.exp_le_exp.mpr
  have he : (d:ℝ) ≤ n+D := by exact_mod_cast h
  nlinarith

theorem shell_pair {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k:ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) {r : ℝ} (hr : 0 < r) (ht : ShellAt L k β r)
    (X Y : SepTuple) :
    ∃ C : ℝ, ∀ d : ℕ, ∀ᶠ v : ℕ in atTop,
      let t := (d:ℝ) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
      ‖windowCovariance ν (liftedWilsonMeasure L v k β) X Y t‖ ≤ C*Real.exp (-r*d) := by
  obtain ⟨N,hN,ht⟩ := ht
  obtain ⟨I,fi,x,b,u,K,J,fj,y,c,w,M,hK,hM,all⟩ := cutoff_product_witness hL k hβ hν X Y
  let D := (b-c).natAbs + u + 3
  refine ⟨(2*K*M + K*M*Real.exp (r*N))*Real.exp (r*D),fun d => ?_⟩
  let n := (c+(d:ℤ)-b-u-3).toNat
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (k : ℕ)
  filter_upwards [eventually_ge_atTop 1,grow (eventually_ge_atTop (2*(u+n+w+3))),ht] with v hv size hv'
  obtain ⟨Γ,E,F,H,side,origin,fc,hc,windows⟩ := all ⟨v,hv⟩
  change Γ.side = volumeSide L k v at side
  have large : 2*(u+n+w+3) ≤ Γ.side := side ▸ size
  have test : ShellBlock β Γ.side N r := side ▸ hv'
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
  obtain ⟨short,long⟩ := shell_shift hK hM hr d D N
  by_cases h : d ≤ D
  · exact (trivial_covariance Γ β (by omega) G P boundF boundH hK).trans (short h)
  have place : (c : ZMod Γ.side)+(d : ZMod Γ.side) = (b : ZMod Γ.side)+((u+n+3:ℕ) : ZMod Γ.side) := by
    have eq : c+(d:ℤ) = b+((u+n+3:ℕ) : ℤ) := by dsimp [D] at h; dsimp [n]; omega
    simpa only [Int.cast_add,Int.cast_natCast] using congrArg (fun z : ℤ => (z : ZMod Γ.side)) eq
  exact (shell_windows hr Γ hN test large F H x y (b : ZMod Γ.side) hF
    (fun z => (hH z).trans (congrArg (fun t => H.value y t z) place)) boundF boundH).trans
      (long n (by dsimp [n,D]; omega))

#print axioms shell_windows
#print axioms shell_shift
#print axioms shell_pair
end
end GapChain.Thermal

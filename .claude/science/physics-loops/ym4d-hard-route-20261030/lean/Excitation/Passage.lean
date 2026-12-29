import GapChain.PurIo

/-!
Keep the first-passage data at the *same* cutoffs as the fixed-reference
SU(2) witnesses. The calibration argument adapts Sussman and Alpoge's
Formulation.FixedObservableContinuum and the selection in GapChain.PurIo.
No purity or spectral hypothesis enters.
-/

noncomputable section
open Filter Set MeasureTheory
open scoped Topology
open YangMills YangMills.Construction YangMills.ContinuumLimit
open YangMills.BranchHot YangMills.Formulation
open TheStatementsProvedTogether ResponseInTheExpansion
open SeparatedTuples LimitTheorem LimitTheorem.ComponentConditions
open GapChain

namespace Excitation

def AtPassage (S : CumulantFamily) : Prop :=
  ∃ (p : TorusLumps.StepParameters) (Bs c₅ lam CT g : ℝ) (Nw : ℕ)
    (Q : SystemsWithFiveBounds.PairSequence p.side
      (TotalDensitySystem.IsFirstPassagePair p Bs g)),
    TotalDensitySystem.CouplingConditions p Bs c₅ lam Nw CT g ∧ Q.Defines S

/-- Recover a volume-first sequence without changing S, by reindexing
the *output* of the extraction. -/
theorem recover {p : TorusLumps.StepParameters} {Bs c₅ lam CT g : ℝ} {Nw : ℕ}
    (hc : TotalDensitySystem.CouplingConditions p Bs c₅ lam Nw CT g)
    {K v : ℕ → ℕ+} {M : ℕ} {g₀ : ℝ} {ν : CutoffStates p.side K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2}
    {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses p.side M g₀ K v ν S X₂ X₄)
    (hf : ∀ j, TotalDensitySystem.IsFirstPassagePair p Bs g (K j) (betaAt p.side M (K j) g₀)) :
    AtPassage S := by
  obtain ⟨hK, _, _, hν, _, _, hlim, _⟩ := hw
  let Q : SystemsWithFiveBounds.PairSequence p.side
      (TotalDensitySystem.IsFirstPassagePair p Bs g) :=
    ⟨fun i => K i.natPred,
      tendsto_PNat_val_atTop_atTop.comp
        (QuaternionicWilsonModel.TopLimitsRealNonzero.tendsto_of_strictMono_pnat
          (hK.comp PNat.natPred_strictMono)),
      fun i => betaAt p.side M (K i.natPred) g₀, fun i => hf i.natPred,
      fun i => ν i.natPred, fun i => hν i.natPred⟩
  exact ⟨p, Bs, c₅, lam, CT, g, Nw, Q, hc, fun n hn X =>
    (hlim n hn X).2.1.comp InfiniteLattice.PeriodicExtensions.tendsto_pnatNatPred_atTop⟩

def Selected (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ AtPassage S

theorem select : FixedObservableLimit Selected := by
  obtain ⟨L₀, head⟩ := bare_root_with_window_data
    ((noEscapingTables_of_stageDecay stopped_covariance_vanishes).and refined_tables)
  refine ⟨L₀, fun L ho hL => ?_⟩
  obtain ⟨T,y,Kr,lam,cr,Bs,γ,c₅,speed,CT,c,Nw,hside,havg,hRun,⟨hno,href⟩,hγ,_,conditions,root⟩ :=
    head L ho hL
  subst L
  let p := T.stepParameters y
  have hadm : Conventions.IsAdmissibleBlockingFactor p.side :=
    ⟨hRun.adm.L_odd, by have := hRun.adm.L_ge; change 13 ≤ T.side; omega⟩
  let s := CouplingFlow.slopeConst p.side
  have hs : 0 < s := by
    have hh : 1 < p.side := by have := hadm.2; omega
    have hl := Real.log_pos (show 1 < (p.side:ℝ) by exact_mod_cast hh)
    dsimp only [s, CouplingFlow.slopeConst]
    positivity
  obtain ⟨X,hrec⟩ := uniform_record_gap hs havg hRun href
  let H := max X (Bs + (γ⁻¹)^2 + 1)
  obtain ⟨M,δ,hM,hδ,hroots⟩ := root H
  refine ⟨M,δ,hM,hδ,hroots.mono (fun _ hj g₀ hg₀ => (hj g₀ hg₀).1),fun g₀ hg => ?_⟩
  obtain ⟨w,hw,hboth⟩ := extraction_of_frequently_atTop
    ((hrec.and_eventually hroots).and_eventually (eventually_ge_atTop 1))
  let K (j : ℕ) : ℕ+ := ⟨w j, (hboth j).2⟩
  let b (j : ℕ) := betaAt p.side M (K j) g₀
  let P (j : ℕ) := TotalDensityFlow.coupling p (b j) (K j)
  have data (j : ℕ) := (hboth j).1.2 g₀ hg
  have hb (j : ℕ) : 0 < b j := inv_pos.mpr (sq_pos_of_pos (data j).1.1.1)
  let f (j : ℕ) := referenceResponse p.side M (K j) (b j)
  have heq j : f j = fixedPhysicalLevel g₀ := (data j).1.1.2
  have hpos := fixedPhysicalLevel_pos hg.1
  have cold := hno Kr lam cr hRun M
  have hzero (e : ℕ → ℕ) (he : StrictMono e) (hesc : Tendsto (P ∘ e) atTop atTop) :
      Tendsto (f ∘ e) atTop (𝓝 0) :=
    (cold _ hpos (w ∘ e) (b ∘ e) (hw.comp he) (fun i => hb (e i))
      (fun i => (data (e i)).2.1) (fun i => (data (e i)).2.2.1)
      (fun i => heq (e i)) hesc).elim
  obtain ⟨W,hW,hwin⟩ := ReferenceCalibration.fixed_window_of_positive_reference P f hpos
    (show 0 < s/4 by positivity) (fun j => (data j).2.2.2) heq hzero
  obtain ⟨G,hG,hth⟩ := PurIo.exists_coupling_at_threshold hγ ((le_max_right _ _).trans hW)
  have hp : ∃ᶠ j in atTop, TotalDensitySystem.IsFirstPassagePair p Bs G (K j) (b j) := by
    refine hwin.mono fun j hj => ?_
    have hd := (data j).2.2.1
    have hdef := (total_flow_of_above_total expansion_gives_total_flow total_density_flow_unique
      hRun hd.1).1
    have hgap := (hboth j).1.1 (b j) (P j) ((le_max_left ..).trans (data j).2.2.2) hd
    have hprior (i : ℕ) (hi : i < K j) : W < TotalDensityFlow.coupling p (b j) i :=
      hj.2.trans_le (hgap i hi)
    change TotalDensityFlow.IsDefinedUpTo p (b j) (K j) ∧
      SequencePassage.passageThreshold Bs G ≤ b j ∧ P j ≤ SequencePassage.passageThreshold Bs G ∧
        ∀ i < (K j:ℕ), SequencePassage.passageThreshold Bs G < TotalDensityFlow.coupling p (b j) i
    rw [hth]
    exact ⟨hdef,(hprior 0 (K j).pos).le,hj.1,hprior⟩
  obtain ⟨φ,m,ν,S,X₂,X₄,hφ,hpair,hν,hm,hslope,htail⟩ :=
    su2_continuum_limit_of_frequent_passage os_axioms_for_components hadm
      (conditions G hG) K b hw.tendsto_atTop hb hp
  have hKs : StrictMono K := fun _ _ hij => hw hij
  have hlimit : FixedObservableWitnesses p.side M g₀ (K ∘ φ) m ν S X₂ X₄ :=
    ⟨hKs.comp hφ, fun j => (data (φ j)).1, PurIo.coupling_limit_of_beta_limit
      (K := K ∘ φ) hslope, hν, hm, hslope, htail⟩
  exact ⟨_,m,ν,S,X₂,X₄,hlimit,recover (conditions G hG) hlimit hpair⟩

#print axioms recover
#print axioms select

end Excitation
end

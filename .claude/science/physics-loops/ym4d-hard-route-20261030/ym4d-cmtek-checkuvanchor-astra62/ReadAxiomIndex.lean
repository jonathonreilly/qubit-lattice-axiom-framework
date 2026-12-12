import Lean

open Lean

/- Read the build's stored axiom lists without importing project modules.
   This is an IO diagnostic. It makes no declarations about Yang–Mills.
   Schema: lean4 v4.33.1, src/lean/Lean/Util/CollectAxioms.lean:120–145. -/
private def requests : List (String × List String) :=
  let construction := "YangMills/Construction/"
  let stepDir := construction ++ "ClusterExpansionOfAStep/"
  let together := construction ++ "TheStatementsProvedTogether/"
  let freeEnergy := construction ++ "FreeEnergiesOfTheFlow/"
  let response := construction ++ "ResponseInTheExpansion/"
  let total := construction ++ "TotalDensitiesGiveASystem/"
  let continuum := "YangMills/ContinuumLimit/"
  [("Challenge", ["wilson_subsequence"]),
   ("Formulation/WilsonSubsequence", ["wilson_subsequence"]),
   ("Formulation/FixedObservableContinuum",
    ["su2_fixed_observable_continuum_limit", "fixed_observable_continuum_of_no_escape"]),
   (together ++ "FromSimilarityCarriesTheInfiniteLatticeProof",
    ["free_energy_volume_growth", "free_energy_upper_bound", "free_energy_lower_bound",
     "free_energy_trivial_field_two_tori", "flow_functional_integral"]),
   (freeEnergy ++ "FreeEnergyDefs",
    ["torusPartition", "ExpansionHolds", "CouplingsAboveFloor", "HoldsForAdmissibleParameters"]),
   (freeEnergy ++ "GrowthOfTheFreeEnergy", ["freeEnergyVolumeScaling"]),
   (freeEnergy ++ "GrowthOfTheFreeEnergyProof", ["freeEnergyVolumeScaling_of_bounds"]),
   (freeEnergy ++ "FreeEnergyFromAbove", ["freeEnergyUpperBound"]),
   (freeEnergy ++ "FreeEnergyFromBelow", ["freeEnergyLowerBound"]),
   (freeEnergy ++ "ValuesAtFlatOnTwoTori", ["scaleRate", "logFlowAtTrivialTwoTori"]),
   (stepDir ++ "FieldsOnATorus",
    ["haarUnit", "TorusSite", "TorusField", "holonomy", "fieldHaar", "plaquetteEnergy", "plaquettesIn", "wilsonAction"]),
   (stepDir ++ "WilsonWeightHasAnExpansion", ["wilsonWeight"]),
   (stepDir ++ "TheFlowIsTheLawOfTheChain", ["wilsonPartition", "flowCoupling"]),
   (stepDir ++ "UnitQuaternionsAreTheMatrixGroupProof", ["unitQuaternionHaarTraceNorm_holds"]),
   (response ++ "WeightsOfAnExpansion", ["fineSide", "fineSide_eq"]),
   (stepDir ++ "EffectiveDensityOfAStep", ["IsBlockTorusSide"]),
   (stepDir ++ "ParametersOfARenormalizationStep", ["stepParameters", "floorMin"]),
   (continuum ++ "ReferenceRoots", ["bare_root_with_window_data"]),
   ("Formulation/ReferenceCoupling", ["leastBareAt", "referenceResponse", "renormalizedBareCoupling"]),
   (construction ++ "Lattice/PeriodicLattices", ["torusSide", "meshSize"]),
   (continuum ++ "RunAboveTheFloor", ["Run", "runDomain", "RunTable", "total_flow_of_above_total", "run_of_mem_domain"]),
   (continuum ++ "FirstPassageOfATunedPair", ["IsTunedAt"]),
   (together ++ "FromConcentrationInOneBoxProof", ["expansion_gives_total_flow", "total_density_flow_unique"]),
   (continuum ++ "FixedReferenceLevelBound",
    ["NoEscapingLevel", "NoEscapingAtTables", "noEscapingLevel_of_stageDecay", "noEscapingTables_of_stageDecay"]),
   (continuum ++ "CovarianceAtTheStoppingLevel", ["stopped_covariance_vanishes"]),
   (continuum ++ "ScoredTowerSelection", ["onScoredTowers"]),
   (continuum ++ "RecordCutoffs", ["refined_tables", "uniform_record_gap"]),
   ("Formulation/FixedReferenceBump", ["fixedPhysicalLevel", "fixedPhysicalLevel_pos"]),
   (response ++ "TowerAtTheParameters", ["HoldsOnParameterFamilies", "flowCouplings"]),
   (total ++ "TheParametersAreDrawnParameters", ["ResponseParametersToAdmissibleParameters"]),
   (total ++ "FirstExitPathDefs", ["HoldsAtAdmissibleParameters"]),
   (together ++ "FromTheParametersAreDrawnParametersProof", ["response_parameters_admissible"]),
   (total ++ "GlueAtDrawnParameters", ["HoldsAtAdmissibleParameters.and"])]

-- Only a named serialized extension is decoded. Its registered element
-- type is Name × Array Name. No cast is used in a theorem or a proof.
private unsafe def readIndex (data : ModuleData) : IO (Array (Name × Array Name)) := do
  let indexFields := data.entries.filter fun e => e.1.toString.endsWith ".exportedAxiomsExt"
  let #[(_, entries)] := indexFields
    | throw <| IO.userError s!"Expected exactly one exportedAxiomsExt; got {indexFields.size}"
  return unsafeCast entries

private unsafe def inspect : IO Unit := do
  let some root ← IO.getEnv "ROW2306_OLEAN_DIR"
    | throw <| IO.userError "Set ROW2306_OLEAN_DIR to the release's built lib/lean directory."
  let standard := ["propext", "Classical.choice", "Quot.sound"]
  for (modPath, requested) in requests do
    let (data, _) ← readModuleData (System.FilePath.mk root / (modPath ++ ".olean"))
    let index ← readIndex data
    for suffix in requested do
      let #[decl] := data.constNames.filter (fun n => n.toString.endsWith ("." ++ suffix))
        | throw <| IO.userError s!"Missing or ambiguous declaration {modPath} {suffix}"
      let #[(_, deps)] := index.filter (fun e => e.1 == decl)
        | throw <| IO.userError s!"Missing or ambiguous index entry {modPath} {decl}"
      let names := deps.toList.map toString
      IO.println s!"{modPath} | {decl} | {names}"
      if modPath == "Challenge" then
        unless names.contains "sorryAx" do throw <| IO.userError "Challenge control failed"
      else
        unless names.all standard.contains do throw <| IO.userError s!"Unexpected dependency for {decl}"
        if suffix == "wilson_subsequence" || suffix == "su2_fixed_observable_continuum_limit" then
          unless names == standard do throw <| IO.userError s!"Headline control failed for {decl}"

#eval inspect

"""Check the thermal results on top of the pinned ShortSteps source."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from subprocess import run
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ShortSteps"))
from bundle import assemble
from verify import check

BASE = "3e96f09664125eb94b7a2f91f14405b8f317281394ee5d17e8478d654a5f8b9d"
ORDER = (
    "Difference", "Window", "Regularity", "Decay", "Bands", "Contacts",
    "Frontier", "Sublinear", "Scale", "Physical", "Neutral", "Separate",
    "Mixed", "Rates", "Envelope", "Exclusion", "Tail",
    "Sharp", "Comparison", "OrderScale", "SignCheck",
    "Propagation", "Extremum", "RatioLimit", "PressureLimit", "Sparse", "Extraction",
    "Counting", "Aspect", "WilsonCount", "OneBox", "CountRate",
    "RankBound", "RankRate", "LogRank", "CountPhysical",
    "SeparateTop", "Minorant", "GaugeMean", "WilsonGap",
    "Square", "CubeMoment", "GaugeMatch", "GaugeUpper", "Strong", "FixedRank",
    "Mismatch", "Alternating", "Toll", "Near", "FactorLimit", "Pointwise",
    "Centre", "Traces", "Orbit", "UniformOrbit", "Travel", "Cylinder",
    "Swap", "Shifted", "ShiftSum", "SpectralMass", "Cold", "Crossings",
    "LinkGrid", "LinkBall", "GridPartition", "LogVolume", "Slow", "BoxLimit",
    "Winding", "LineCost", "Holonomy", "SideCost", "Growing", "FirstBound",
    "Complement", "Vacuum", "RealPair", "VacuumForm", "Energy",
    "KernelBudget", "FamilyBound", "OrbitDistance", "OddTests", "LineTests",
    "WindingBound", "WindingScale", "CubicBound",
    "GaussianShift", "GaussianBound", "LinkCoordinates", "PairExpectation", "ActionMean",
    "InvariantFamily", "WindingAction", "QuadraticGap",
    "SheetAverage", "MovingSheet", "LayerLoss", "OddRow", "OddDecay",
    "RealMode", "ModeSymmetry", "EvenSpectrum", "EvenGap",
    "FrameBound", "FiveWords", "WordCost", "WordTests", "ConcreteGap",
    "ConcretePressure",
    "GramBudget", "GramEntries", "GramSeries", "LocalTemporal", "OneLink",
    "OneRatio", "HaarVariance", "Variance", "LocalForm", "Plaquette",
    "Centering", "LocalLevel", "LocalCeiling", "LocalLimit",
    "SixGraph", "SixSigns", "SixDiagonal", "CoshRemainder", "SixMoment",
    "SixRemainder", "RelativeSquare", "RelativeTrace", "FourthSeed", "DyadicRate",
    "FourthRate", "FourthLimit",
    "Erase", "EraseAll", "EraseMean", "EntropyChain", "EntropyBound",
    "EntropyPositive", "EntropyRow", "EntropySpectral", "EntropyTrace", "EntropyUpper",
    "PickRow", "ChainRow", "CrossRatio", "ChainThermal", "BoundaryRate",
    "BoundaryBelow", "BoundaryGap",
    "Marginal", "Mutual", "LinkRatio", "LinkCeiling", "LinkSignal",
    "Peak", "PeakLimit", "PeakScale", "Prefix", "PeakGap",
    "Front", "PairCost", "Recouple", "Interaction", "Additive",
    "BothLinks", "ReverseEnergy", "PairFit", "PairRate", "Rectangle",
    "PairGap",
    "OrderedSum", "TotalError", "TotalRate", "TotalGap",
    "GramArray", "ArrayExp", "ArraySlope", "LinkJet", "ArrayForm",
    "Replacements", "WordChange", "WordGram", "MatrixWord", "MatrixCap",
    "DistinctPath", "PathVariance", "WindingVariance", "LinearGap", "QuadraticCrossing",
    "EntropyScale", "TimeSplit", "EntropySandwich", "BoxInformation", "ScaleInformation",
    "InfoGap",
    "Refresh", "SamePeriod",
    "Tilt", "LogIntegral", "FreeSquare", "Influence", "Eliminate",
    "SlabMoves", "SlabIntegral", "FaceRows", "ElectricRows", "StripCost", "StripWeights", "StripStep", "StripGauge", "StripProjection", "StripDecay", "StripEntropy", "StripScale", "StripGap",
    "FlatFlip", "FlipBands", "BandTrace", "CylinderFlip", "BridgeRows",
    "TiltCost", "CapMean", "PolarLink", "PolarRows", "LinkVariation",
    "StarCut", "BlockCut", "BlockExit", "BlockWeight",
    "LinkFrame", "GaugeForest", "TreeOrder", "ForestCost", "TreeGap",
    "ForestPairs", "ForestTest",
    "TailPenalty", "PenaltyIntegral", "PairProjection", "PenaltySum",
    "Triangular", "SquareErase", "ConditionalSquare", "SquareOrders", "SquareProduct",
    "SquareTrace", "SquareGap", "SquareReverse", "SquareRate",
    "SwapAverage", "SwapNorm", "SwapPair", "SwapSide", "SwapTest", "SwapBound", "SwapGap", "SwapScale",
    "FaceOrder", "FacePath", "FaceCount", "FaceLoss",
    "SwapShare", "SwapEnvelope", "DirectCharge",
    "FaceVisible", "FaceMoment", "FaceCharge", "FaceBudget", "FaceGap",
    "MarkedCycle", "MarkedTrace", "MarkedGauge", "FourthShift", "MarkedLink",
    "MarkedLoss", "MarkedLayer", "MarkedTime", "MarkedMove", "MarkedSpace",
    "MarkedPair", "MarkedSlice", "SpatialSecond", "LocalScale", "ResponseBound", "ResponseGap",
    "LineAngle", "LineRoot", "DyadicTurn", "TwoTurns", "TurnAction",
    "TurnFace", "TurnCost", "TurnMean", "TurnKernel", "TurnHidden",
    "TurnAxis", "TurnFrame", "TurnTop", "TurnPrefix", "TurnMove",
    "TurnPeak", "TurnRange", "SquareSwapEnds", "SpreadCost", "SpreadSum",
    "WindingSum", "LocalResponse", "LocalGap",
    "TurnFit", "WindingTail", "TurnWindow", "LocalFloor",
    "PatchJet", "PatchKernel", "PatchMean", "PatchLayer", "PatchAxes", "PatchSlice",
    "TrimOrder", "TrimSquare", "TrimPatch", "TrimSum",
    "PatchOrder", "ReflectPair", "ReflectWord", "ReflectIndex", "ReflectPath",
    "ReflectWeights", "ReflectWilson", "MaskLayers", "MaskErase",
    "OddWord", "OddPath", "OddRing", "OddMask",
    "MaskPermute", "MaskMoment", "RestrictedWilson", "RestrictedRatio",
    "PatchWalk", "WalkBudget", "WalkRegion", "WalkGap", "FaceWalk",
    "SignRegion", "SignBox",
    "FluxSweep", "FluxReduce", "FluxFill", "FluxGraph", "FluxCluster",
    "LiftAction", "LiftPair", "LiftSwitch", "LiftTail", "LiftCost",
    "LiftMean", "LiftCorrelation", "LiftDistance", "LiftPhysical",
    "LiftObservable", "LiftReplace", "LiftProducts", "LiftNeighbour", "LiftPenalty",
    "LiftCompare", "LiftStability", "LiftWindow", "LiftLocal", "LiftApprox",
    "LiftScale", "LiftGauge",
    "LiftBlock", "LiftBlockSwap", "LiftBlockCost", "LiftMixing",
    "LiftBlockWindow", "LiftBlockLocal", "LiftBlockGauge",
    "LiftBlockMean", "LiftBlockCov", "LiftRate", "LiftSeparation", "LiftReduction",
    "RibbonProduct", "RibbonExchange", "RibbonCancel", "RibbonCost", "RibbonMean",
    "RibbonFaces", "RibbonSeam", "RibbonAnchor", "RibbonSum", "RibbonBudget",
    "RibbonPair", "RibbonIntegral", "RibbonMajorant", "RibbonEnvelope", "RibbonMixing",
    "Collar", "CollarScore", "CollarPair", "CollarEnds", "CollarSieve",
    "CollarMajorant", "CollarDefect", "CollarLog", "CollarRatio", "CollarTilt", "CollarMarginal",
    "BulkFill", "BulkWeight", "BulkIntegral", "BulkRatio",
    "BulkPins", "BulkProject", "BulkCov", "BulkReduction",
    "StripApart", "StripPartial", "StripFubini", "StripLog",
    "StripRatio", "StripFamily", "StripCollection",
    "StripColumn", "StripParity", "StripGrid",
    "PinMean", "PinCalc", "PinTest", "PinRatio",
    "PinLog", "PinScore", "PinGrid",
    "PinCycle", "PinLayer", "PinEnds", "PinCover", "PinApprox",
    "PinLikelihood", "PinInformation", "PinProduct", "PinIndependent",
    "PinWitness", "PinTransfer", "PinGap",
    "PinThickness", "PinPhysical", "PinFloor", "PinSeparation", "PinLimit",
    "RoomSwap", "RoomPlan", "RoomCancel", "RoomMean",
    "RoomTest", "RoomPair", "RoomBound", "RoomCut",
    "RoomFace", "RoomRise", "RoomSwitch", "RoomPath",
    "RoomEnergy", "RoomSum", "RoomRail", "RoomCharge",
    "RoomTail", "RoomReverse", "RoomMove", "RoomTwo",
    "RoomLaw", "RoomAffinity", "RoomPass", "RoomGrid",
    "RoomSize", "RoomCube", "RoomDepth", "RoomPhysical",
    "RoomFloor", "RoomLimit", "RoomGauge", "RoomEndpoints",
    "RoomWalls", "RoomStatistic", "RoomBorders", "RoomSparse",
    "RoomSignal", "RoomFold", "RoomComplement", "RoomCompare",
    "RoomPressure", "RoomWindow", "RoomExponent", "RoomAtCutoff",
    "RoomConclusion",
    "ChannelForm", "ChannelTrain", "ChannelSwap", "ChannelMean",
    "ChannelProject", "ChannelShell", "ChannelBound", "ChannelRadius",
    "ChannelWord", "ChannelCenter", "ChannelDecay", "ChannelWindow",
    "ChannelPair", "ChannelLimit", "ChannelScale", "ChannelConclusion",
    "ChannelParity", "ChannelUpdate", "ChannelSlow", "ChannelDynamics",
    "ChannelQuadratic", "ChannelRelay", "ChannelBounds", "ChannelMinor",
    "ChannelMoment", "ChannelPredict", "ChannelCuts", "ChannelFaces",
    "ChannelContact", "ChannelArea", "ChannelSigns", "ChannelTight",
    "ChannelEnd", "ChannelPDF", "ChannelScore", "ChannelFrame",
    "ChannelMotion", "ChannelRate", "ChannelScoreSize", "ChannelSingle",
    "ChannelEdge", "ChannelColumn", "ChannelRows", "ChannelWitness",
    "ChannelResult", "ChannelBorder", "ChannelSupport", "ChannelExtent",
    "RotateLink", "RotateDegree", "RotateSpread", "RotateDistance",
    "RotateFace", "RotateField", "RotatePoincare", "RotateWord",
    "RotateSums", "RotateScale", "RotateRate", "RotateError",
    "RotateCompare", "RotateBill", "RotateSpatial", "RotateLayer",
    "RotateDensity", "RotateBalance", "RotateProbe", "RotateAverage",
    "RotateHaar", "RotateLoopProbe", "RotateSeparation", "RotatePredict",
    "RotateMargin", "RotateLimit", "RotateFlip", "RotateCover",
    "RotateExamples", "RotateStep", "RotateContract", "ShellRun",
    "ShellBlock", "ShellPair", "ShellLimit", "ShellCount",
    "ShellLoss", "ShellPersistence",
)


def build():
    source, expected = assemble()
    if sha256(source).hexdigest() != BASE:
        raise ValueError("review changed ShortSteps source")
    if {p.stem for p in HERE.glob("*.lean")} != set(ORDER):
        raise ValueError("review proof order")
    imports = {"Mathlib"} | {
        "ShortSteps." + p.stem for p in (HERE.parent / "ShortSteps").glob("*.lean")
    }
    declared = set()
    for name in ORDER:
        text = (HERE / (name + ".lean")).read_text(encoding="utf-8")
        header = re.match(r"(?:import [\w.]+\n)+", text)
        if not header or set(re.findall(r"import ([\w.]+)", header[0])) - imports:
            raise ValueError(f"review imports of {name}")
        imports.add("Thermal." + name)
        body = text[header.end():]
        for symbol in re.findall(r"^(?:theorem|def|abbrev|structure) ([\w']+)", body, re.M):
            if symbol in declared:
                raise ValueError(f"duplicate declaration {symbol} in {name}")
            declared.add(symbol)
        proofs = re.findall(r"^theorem (\w+)", body, re.M)
        reports = re.findall(r"^#print axioms (\w+)$", body, re.M)
        if not proofs or sorted(proofs) != sorted(reports):
            raise ValueError(f"missing axiom reports in {name}")
        if re.search(r"\b(sorry|admit|axiom|native_decide|sorryAx|unsafe|extern|lemma|opaque|import)\b"
                     r"|type_of%|^#(?!print axioms )", body, re.M):
            raise ValueError(f"review source of {name}")
        expected.extend("GapChain.Thermal." + n for n in proofs)
        source += ("section\n" + body + "\nend\n").encode()
    if len(expected) != len(set(expected)):
        raise ValueError("duplicate names")
    return source, expected


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="new directory for Check.lean and Check.log")
    parser.add_argument("--memory", type=int, help="optional Lean memory limit in MiB")
    args = parser.parse_args()
    command = ["lean"]
    if args.memory is not None:
        if args.memory <= 0:
            parser.error("--memory requires a positive number of MiB")
        command.extend(["-j1", f"-M{args.memory}"])
    work = args.work.resolve()
    source, expected = build()
    work.mkdir(parents=True, exist_ok=False)
    (work / "Check.lean").write_bytes(source)
    print("source", sha256(source).hexdigest(), flush=True)
    log = work / "Check.log"
    with log.open("wb") as out:
        result = run([*command, "Check.lean"], cwd=work, stdout=out, stderr=out)
    data = log.read_bytes()
    print("log", sha256(data).hexdigest(), flush=True)
    result.check_returncode()
    check(data, expected)


if __name__ == "__main__":
    main()

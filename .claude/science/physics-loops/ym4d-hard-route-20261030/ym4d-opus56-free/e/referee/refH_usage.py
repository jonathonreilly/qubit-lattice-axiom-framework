# Looks up the status (used / outside) of the declarations cited in refH.md in the release's usage table.
# Usage: python3 -I refH_usage.py "<folder opus-free-e>"
import sys, os
p = os.path.join(sys.argv[1], "_releases/OpenAI-YM-20261028/verification/declaration-usage.tsv")
want = """Extraction.Center:Wcmain
Extraction.Center:Wcmain.projects
Cells.Packing:CellHyp
Cells.Packing:CellHyp.centered
Cells.Packing:center
Cells.Certificate:Seam
Cells.Certificate:Seam.inequality
Cells.Certificate:laws
Cells.Tiling:Tiling
Cells.Tiling:rootTest
MergeProof.Gardens:gardena
SharpGram.Assembly.SameFactory:havens_log
UVExtension.Harvest.Barn:Barn
OPE.Eye.Fast:admitted
OPE.Eye.Fast:viewer_cost
Lattice.Scale:side_four
Lattice.Scale:toDepth_odd
OS.Train:QRead
OS.Train:producer
OS.Slabs:Spread.Laws
OS.Slabs:Laws.regular
OPE.Cards.Pressure:variation
OPE.Cards.Pressure:carrying
RG.History:Gentle
RG.History:Fits.mesh
OPE.Log.Plans:LogPackage
OPE.Log.Plans:OnBudget
OPE.Log.Fees:ShortPrice
OPE.Log.Fees:cost_funding
OPE.Log.PricePlot:Dress
OPE.Log.PricePlot:price_plot_M
OPE.Exchange.Arrangement:Services
OPE.Exchange.Arrangement:arrangement_cost
OPE.Orbits.Separated:all_rate
OPE.Orbits.Separated:algebra_rate
EveryPhase.Pack:sameBound
EveryPhase.Pack:storeys
EveryPhase.Pack:almanac
EveryPhase.Pack:Almanac.priced
EveryPhase.Pack:Almanac.copy
EveryPhase.Projection:bHeat_pair
EveryPhase.Projection:reaches
Next.BOUNDARY.Core:Attachment.measures
Phase.Mixture:Selection.Certificate
Euclid.Table:Capped
Euclid.Words:RP
Euclid.OtherPlanes:transported
Euclid.Stress:StressLaws
Euclid.Stress:Conserved
Euclid.Stress:Tensorial
Euclid.Stress:Oriented
Nonperturbative.HeadlineSpec:SeparatedOPE
Nonperturbative.HeadlineSpec:WightmanAxioms
Nonperturbative.HeadlineSpec:TraceExclusions
TraceExtension.Endpoint:Result
TraceExtension.Endpoint:FieldComparison
TraceExtension.Endpoint:HighEnergy
TraceExtension.Endpoint:assembled
TraceExtension.Endpoint:main
TraceExtension.Atlas.Global:Bliss
TraceExtension.Atlas.Global:picks
TraceExtension.Chart.Time:Scribe
TraceExtension.Prom.Zoom.Running:approach
Next.UV_STRESS.Focus:comparison_jets
Pert.FirstTarget:FirstExtension
R2I.Campaign.Accepted:logPackage
R2I.Campaign.Accepted:fromFunded
Independent.Core:Core
Independent.ConstructionRun:fundedRun
Independent.ConstructionRun:constructionRun""".split("\n")
rows = {}
with open(p, encoding="utf-8", errors="replace") as h:
    next(h)
    for line in h:
        c = line.rstrip("\n").split("\t")
        if len(c) < 3: continue
        rows.setdefault(c[0].replace("YM.", "", 1), []).append((c[1], c[2], c[3] if len(c) > 3 else "", c[5] if len(c) > 5 else ""))
for w in want:
    mod, name = w.split(":")
    hits = [r for r in rows.get(mod, []) if r[0].endswith("." + name)]
    hits.sort(key=lambda r: len(r[0]))
    if not hits: print(f"{'NO ENTRY':9s} {mod}:{name}"); continue
    n, st, wit, ln = hits[0]
    print(f"{st:9s} {n}  line {ln}  via {wit}")

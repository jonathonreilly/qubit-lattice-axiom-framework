p = "work/pass3/P5/report.md"
s = open(p, encoding="utf-8").read()
a = s.index("Read in SA: the files cited in these passages")
s = s[:a] + """Read in SA: the files cited in these passages, at the cited lines. Seventeen cited files were missing and were fetched on 2026-12-24 with the command of the task sheet (all "ID OK", new files only): FarObservablesSplitOverAStep,
GroundOfAMirror, ColdHalfOfTheResponse, HatsOfAgreeingGroundsProof, ForgettingOfTheResponseReturnsProof, SizeOfTheResponseReturnsProof, SizeOfAGasBlockProof, ResponseLessTheShareReturnsProof, SharesAreACurvatureFamily,
FormOfTheShares, WilsonSharesAreACurvatureFamily, FormsOfAFamily, FamiliesAtConstantCurvature (all for XXXVI and X.2), ActionOfAColdFieldProof, FromConcentrationInOneBoxProof, FromTheParametersAreDrawnParametersProof,
TheParametersAreDrawnParametersProof (for VI.1-VI.2). They say what T56 quotes them for.
Not read: SA proofs in general (only the statements and the proof lines cited); the definition files GasIsAWeight, LawOfAWeightOnSpins, ColumnsOfAWeightWithCores, OffsetsOfABlock, MarksOfAStep (absent, and not cited by these passages, so
not fetched; what `gibbsLaw`, `singleSiteKernel` and `IsAdmissible` mean was inferred from their use); (84), X.7, XXXIII, XXXIX and everything else in T56; `review.md` and the rest of `work/`.
Kept in this folder: `.edit.py`, `.edit2.py`, `.edit3.py`, small scripts that only edited this report.
"""
open(p, "w", encoding="utf-8").write(s)

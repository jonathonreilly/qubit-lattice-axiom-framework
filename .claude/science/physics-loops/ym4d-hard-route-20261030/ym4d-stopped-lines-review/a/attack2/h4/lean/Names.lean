/- The three names in the text of record/library/check-witness-reselection-carbon.md L437, L439, L512, L516
(repeated in record/ym4d-lean-replay-astra63/draft-proposed.patch L48, L50, L66, L70) against the places where the
release declares them:
  raging  YM/FullVolume/Roll/Fiscal.lean L12, L18
  raise   YM/PhysicalNext/UNMASKED_THROUGH_LAUNCH/Merchant.lean L30, L36
  Delays  YM/Price/Intent.lean L17, L115;   namespace YM.Push.PriceCompiler only OPENS RG.Supply (Post.lean L27-28)
The user file is YM/Integration/WilsonGraphPaperCorrelations.lean (namespace and opens as in its L6-25). -/
namespace YM.PhysicalNext.ThroughLaunch
def raging : Nat := 0
def raise : Nat := 0
end YM.PhysicalNext.ThroughLaunch
namespace YM.RG.Supply
structure Delays where
  x : Nat
end YM.RG.Supply
namespace YM.Push.PriceCompiler
open RG RG.Supply
def here : Delays := ⟨0⟩
end YM.Push.PriceCompiler
namespace YM.Integration.WilsonGraphPaperPublication
open YM PhysicalNext RG RG.Supply Push
#check_failure YM.ThroughLaunch.raging
#check_failure YM.ThroughLaunch.raise
#check_failure YM.Push.PriceCompiler.Delays
example : Nat := YM.PhysicalNext.ThroughLaunch.raging
example : Nat := YM.PhysicalNext.ThroughLaunch.raise
example : Type := YM.RG.Supply.Delays
end YM.Integration.WilsonGraphPaperPublication

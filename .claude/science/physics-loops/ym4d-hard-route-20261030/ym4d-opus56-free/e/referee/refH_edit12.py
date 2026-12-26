# One-time edit of refH.md (section 3.3) and refH_check.py: two more exported statements examined.
import sys
rep, chk = sys.argv[1], sys.argv[2]
s = open(rep, encoding='utf-8').read()
anchor = "and cites `Broad.trace` \"for every `Final` on this funded family\").\n"
add = ("Two other exported statements could be thought to close this gap; they do not. "
       "`Independent.Core.trace` is the structure `Tests` (`Integration/ManuscriptTraceTests.lean` 62-75): it takes from `Result` the centering, the identity for the trace field, the trace asymptotics, the trace measure and the exclusions, but not the field `stress`. "
       "`Pert.Position.FourMeters` (`Pert/Position/Four.lean` 23-47, with `Crest.lean` 45-48) speaks about correlations without stress slots and only about limits k → ∞ along the same X. "
       "Nor does the field `fit : Stable ...` of `FirstExtension` bound the ratios of the scales (`Next/UV_STRESS/Invert.lean` 121-125: only reality, inclusions and units of the frames). "
       "The release states the limitation itself, `Pert/FirstTarget.lean` 60-61: \"No claim that the measured weak sequence values interpolate to all sufficiently large real UV scales.\"\n")
if s.count(anchor) != 1:
    print("ANCHOR", s.count(anchor)); sys.exit(1)
s = s.replace(anchor, anchor + add)
open(rep, 'w', encoding='utf-8').write(s)
c = open(chk, encoding='utf-8').read()
a2 = ' (T, "transfer.md", 19195, 19195, ["successive translates are separated in time"]),\n]'
if c.count(a2) != 1:
    print("CHECK ANCHOR", c.count(a2)); sys.exit(1)
new = (' (T, "transfer.md", 19195, 19195, ["successive translates are separated in time"]),\n'
 ' (OCT, "YM/Independent/Core.lean", 22, 22, ["trace : Integration.ManuscriptTraceTests.Tests"]),\n'
 ' (OCT, "YM/Integration/ManuscriptTraceTests.lean", 62, 75, ["structure Tests", "centered", "identified", "shortDistance", "spectrum", "wick", "maxwell", "invariant"]),\n'
 ' (OCT, "YM/Pert/Position/Four.lean", 23, 47, ["structure Resident", "leads", "structure FourMeters", "meter"]),\n'
 ' (OCT, "YM/Pert/Position/Crest.lean", 45, 48, ["structure Crest", "raw (d t", "position (d t"]),\n'
 ' (OCT, "YM/Pert/FirstTarget.lean", 60, 61, ["No claim that the measured weak sequence", "values interpolate to all sufficiently large real UV scales"]),\n'
 ' (OCT, "YM/Climb/Cells.lean", 24, 31, ["structure Scaling", "positive k : 0 < r k", "later : StrictAnti r", "drips"]),\n'
 ' (OCT, "YM/Next/UV_STRESS/Invert.lean", 121, 125, ["structure Stable", "hsym d", "rises", "units d"]),\n'
 ']')
c = c.replace(a2, new)
open(chk, 'w', encoding='utf-8').write(c)
print("ok")

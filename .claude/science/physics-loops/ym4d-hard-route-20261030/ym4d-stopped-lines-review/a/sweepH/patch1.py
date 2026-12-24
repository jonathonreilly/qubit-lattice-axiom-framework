# one-time corrections of data1.py / data2.py ; every replacement must match exactly once
import io
def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:70]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)

rep('data1.py',[
 # adjoint
 ('"Rounds 17-30. adjoint17.md, marks29.md (MA29), R29-REPLAY.md, thermal30 (TH30), CT25, DC26."',
  '"Rounds 17-30. adjoint17.md, eta25.md (CT25), decoded26.md (DC26), marks29.md (MA29), thermo30.md (TH30)."'),
 # memory
 ('"Rounds 26-28. heat26, heat27 (HJ27), KB27, kinetic27/28 (KT), BR27."',
  '"Rounds 26-28. heat26.md, heat27.md (HJ27), kinetic27.md (KB27), kinetic28.md (KT28), bridge27.md (BR27)."'),
 # reverse
 ('"Rounds 25, 29, 49, 50. lift25-phase.md (LP25), L29, RQ26, SEAM50, HAT50, RAD50."',
  '"Rounds 25, 26, 29, 49, 50. lift25-phase.md (LP25), reverse26.md (RQ26), lift29.md (L29), seam50.md, hat50.md, radial50.md (RAD50)."'),
 # zeros
 ('"The step after round 36 was taken once (FZ132). The cancellation estimate was not done."',
  '"The step after round 36 was taken once. FZ132 (2) bounds the heat by C n [beta^2 (r/beta)^(4n) + beta sqrt(D)], where D measures how far the zeros at periods n and 2n differ (F/outside132.md:24-36). The target (4) is D <= exp(-(2g/m) n) (F/outside132.md:80-84). It was not attacked. The record has a related negative result on another path: exact cancellation of the zeros of two periods fails (record/library/gap-newmath-astra62-max3-check-fable.md:157)."'),
 ('"A bound for the signed sum at late periods is false for photons. Counting zeros is not a test either way: "',
  '"The target is false for photons: a massless law needs D of order at least n^-8 (F/outside132.md:97). Counting zeros is not a test either way: "'),
 # twist
 ('"Rounds 36, 37, 43, 44, 136, 178i-180i. sector36.md (ES36), gas37.md, twist37 (TW37), NT43, VT44, OT44, DW136, EW179i, FP179i."',
  '"Rounds 36, 37, 43, 44, 136, 178i-180i. sector36.md (ES36), gas37.md, twist37.md (TW37), neutral43.md (NT43), vortex44.md (VT44), outside44.md (OT44)."'),
 ('"No. Rounds 178i-180i return to flux but only show that projecting on flux does not change the heat density."',
  '"No. Best bound: twist ratio at least c exp(-C n^2 log(2 beta)) for n >= sqrt(beta) (VT44 (1), F/vortex44.md:7-18). That cost still grows with the box. Rounds 178i-180i return to flux but only show that projecting on flux does not change the heat density."'),
 ('"Sound but narrow. The obstruction is for one class of transformations (full trajectory of links). The marginal law after integrating the interior is not covered. See section 3.")',
  '"Sound but narrow. The obstruction covers only changes of variables that leave whole planes unread: "+q("F/outside44.md",22,"In particular no bound is claimed for an unrestricted transport.")+" and "+q("F/outside44.md",20,"It does not bound the overlap **after marginalizing to endpoints**.")+" So the wide version was left untested, and no method for it is named.")'),
 # aw54
 ('"Rounds 54, 55. angular54.md (AW54), lightray54 (ST54), modulated54.md (MW54), SL54, LA55."',
  '"Rounds 54, 55. strict54.md (ST54), angular54.md (AW54), slice54.md (SL54), modulated54.md (MW54), late55.md (LA55)."'),
 ('+" "+q("G",240,"Seek control uniform in both."),',
  '+" "+q("G",240,"Seek control uniform in both.")+" MW54 (5) narrows it to one momentum component between 1/(4l) and (log 2)/l at one physical length l (F/modulated54.md:5, 61-66).",'),
 ('"Not done. Round 55 bounded the saving on strips only ("',
  '"Not done: "+q("F/modulated54.md",84,"In particular (5) remains an unproved Wilson estimate.")+" Round 55 bounded the saving on strips only ("'),
])

rep('data2.py',[
 ('force62.md, circle62.md, endpoint64.md. Main live line (P:1507, 1533, 1545)."',
  'force62.md (FR62), circle62.md (CI62), detect64.md (DE64), flow64.md (FL64). Main live line (P:1507, 1533, 1545)."'),
 ('"Rounds 60-66, 99-115. outside60.md, outside64.md, BX64, SG65, SP103i, DP103i, AP106, AR106, PW111i, VS111i, RM111i, IN111i, CB115. Open as pressure-complement (P:1515)."',
  '"Rounds 60-66, 99-117i. outside60.md, outside64.md, boxes64.md, sources103i.md, remainder111i.md (RM111i), sources114i.md, cubes115.md (DC115), sources116-slow.md (SC116). Open as pressure-complement (P:1515)."'),
 ('"The two-cube sum was not carried out: \\"Neither calculation controls that sum.\\" (F/sources114i.md:52). CB115 looked at the same difference in another form (see section 3)."',
  '"Partly. Round 114i did not do it: "+q("F/sources114i.md",52,"Neither calculation controls that sum.")+" DC115 then did it for the restricted graphs: rate c/L for each pair at separation at least C L, and the sum becomes a signed difference of susceptibilities of the three-dimensional row law. "+q("F/cubes115.md",36,"Uniform control of these quantities as $s\\\\to\\\\infty$ at fixed $\\\\beta$ remains open.")+" The next test named there is the sign of chi(A_B)-chi(A_2B) for identical cubes (P:2155, S:150). SC116 did it for elementary squares only, with an error that grows with the volume (F/sources116-slow.md:36)."'),
 ('So the untried sum cannot by itself give the rate.")',
  'So the open sum of the local pieces cannot by itself give the rate.")'),
 ('"Rounds 132i, 133, 138i. power132i.md, separated133.md, strong138i files."',
  '"Rounds 132i, 133, 138i. Proposed in F/sources132i.md:34 and P:302. Refuted at small beta in F/sources138i.md:5-12. Files power132i.md, uniform132i.md, dispersion138i.md."'),
 ('"With p<1/11 it is false for every gapped theory with an ordinary particle (ratio grows like n^(3/2)). With 3/2 <= p < 3 it is false for photons (their ratio grows like n^3) and allowed for a gapped theory. So the corrected form carries the gap."',
  '"With p<1/11 it is false for every gapped theory with an ordinary particle, since the ratio a(2n)/a(n)^2 then grows like n^(3/2). "+q("F/sources138i.md",12,"It also contradicts every $p<3/2$ in that regime.")+" With 3/2 <= p < 3 it is false for photons (their ratio grows like n^3) and allowed for a gapped theory. So the corrected form carries the gap."'),
 ('"It is a wrong constant in the test, not a failure of the idea.','"The error was a wrong constant in the test, not a failure of the idea.') if False else
 ('It is a wrong constant in the test, not a failure of the idea.','What was wrong is the constant in the test, not the idea.'),
 ('"Rounds 133-135. separated133.md, crossing134.md, return135.md."',
  '"Rounds 133-135. delay133.md (DL133), stopped134.md (ST134), signed135.md (GS135), local135.md (LC135). Decisions in L/parts/gap--separated133.md, gap--crossing134.md, gap--return135.md."'),
])

from lib import q
E=[]
def e(key,title,aim,where,left,nxt,done,photon,reason): E.append(dict(key=key,title=title,aim=aim,where=where,left=left,nxt=nxt,done=done,photon=photon,reason=reason))

e("oneform",
  "One inequality on a finite box, for all boundary values (OL97c)",
  "One strict inequality for vector fields on a finite box of links, tested with every possible boundary value, gives contraction e^(-h) per step on all larger tori ((1)-(3), F/outside97c.md:26-40). With h = g a and a box of physical size this would be the gap.",
  "Round 97 (20 Dec). outside97c.md. Listed open as local-Hessian (S:781), not among the 13. A sibling is the stationary divergence test CP57 (3)-(7) (F/critic57.md:35-75, round 57).",
  q("S",592,"The uniform collar inequality there is unproved.")+" No later round returns to it. Round 98 tested another idea (F/outside98.md:5).",
  q("S",781,"Test OL97c (2) with integer bases, $q=\\beta$, $h=ga$ and region side of order $1/a$. Keep signed mixed terms and seek an adverse pin before attempting the uniform bound."),
  "No. A word search finds OL97c only in S:592, 780-781, 931-933, in the search note F/outside98.md:81 and in its own file. The record has a related obstruction: mixing that is uniform over all volumes and all boundary values fails above beta about 1.01 (Proposition CA-FAIL, record/library/gap-bridge-exercise-opus.md:337). That proof uses a thin slab with pinned sides, so it does not decide the test on cubes.",
  "Carries the gap: a massless field fails it (F/outside97c.md:181), because the test would give a rate on all larger tori.",
  "No reason is given; the line was simply not taken up again. This is the one last step in the thread that is an explicit inequality with a stated first move. I expect the inequality to be false for SU(2) at large beta, for a reason the file does not mention (the topological charge is almost conserved by the local dynamics). See section 3, point a.")

e("terminal",
  "Slowest level: a finite list of periods plus a bound at the end",
  "Exclude one slow level after all waits. Bound the excited trace on periods B, 2B, 4B, ... up to a last one, and after that use a crude bound such as 1-r_1 >= exp(-C(s^3+beta)).",
  "Rounds 97, 104, 105. period97a.md (PE97a), terminal97b.md (TE97b), improved97b.md (TW97b), theta104.md (TL104), theta104power.md (TP104), wilson105.md (WR105).",
  q("S",602,"Retire further isolated improvements to the terminal exponent. Attack the ratio of two bridges before the volume cost is incurred.")+" Later: "+q("S",470,"Increasing path length alone still pays an extensive fluctuation cost."),
  q("S",797,"In TW97b (7), compare two paths before Jensen with and without interchanging the terminals.")+" "+q("S",478,"Try to cancel the cost of both short interpolations relative to the stationary mean.")+" Listed open as last-crossing (S:831), paired-bridges (S:797), longer-block (S:804).",
  "The bound at the end was improved once, to -log(1-r_1) = o(s^3) (TL104, S:476). The bounds at the earlier, physical periods were not done.",
  "The bounds at the end are true for photons and for any slow level. The bounds at the earlier periods carry the gap.",
  "Sound. The thread says itself: "+q("S",478,"A level at physical energy $e^{-\\sqrt{s^3}}$ still passes the new estimate in §5."))

e("faces",
  "Matching and nontriviality tests for the continuum limit",
  "Show that a limit along a chosen coupling is nontrivial and has a simple vacuum: face tests, alternating columns, ordered words, a radial contrast of plaquette spectra.",
  "Rounds 97-106. faces97b.md (FA97b), smear97a.md (SM97a), matching97c.md (MC97c), matching98.md, matching100.md (MC100), match104.md (MC104), wick104.md (WC104), and MC106.",
  "At the short couplings where the tests can be carried out they give a gapless limit: "+q("S",406,"Keep this as an adverse calibration.")+" "+q("S",594,"A massless scalar passes the column test but fails the heat test."),
  q("S",576,"At the intended running seek (1) for actual renormalized fields through two marks with nonvanishing centered norm.")+" "+q("S",506,"seek a positive radial contrast at the new normalization (2) on a specified running"),
  "Not at a physical running. Listed open as face-match, ordered-Wilson, separated-column (S:784, 794, 807).",
  "Photon-true. Free photons have a nontrivial limit and a simple vacuum.",
  "Sound. These tests are needed for the full problem, but they are not estimates of the gap.")

e("noisefield",
  "A noisy field shared by both arcs, with links or labels removed",
  "Show that the information left in the common noisy field of the two arcs vanishes per site at fixed noise. Means: deleting links, labels or walls, or a signed comparison of two redraws at the same precision.",
  "Rounds 94-104. signed97a.md (SE97a), entropy100.md (ES100), bridge100.md (LB100), profile100.md (PF100), locality101.md (SD101), tensor101.md (DE101), wall101.md (SW101), tail102.md (RT102), caps103.md (CP103).",
  q("S",564,"Positivity, locality and the Gaussian sum by themselves cannot prove the strict comparison."),
  q("S",580,"At fixed coupling estimate the signed difference of conditional log densities in LB100 (6) for two redraws at the same precision, keeping the local action.")+" Also "+q("S",568,"Test arbitrarily small fixed $u$ at fixed coupling first, space then period, then ask for a physical exponential rate at shrinking $u$."),
  "The first part (zero residual at fixed noise) was made unnecessary by UC129i (entry «residual»). The exponential version at shrinking noise was not done.",
  "At fixed noise the statement is true for photons. With a physical rate at shrinking noise it carries the gap.",
  "Sound. The obstructions are proved for comparison models (Ising spins, nonlocal weights), and the texts say so.")

e("twowindow",
  "Two heat tests at one local crossing (an early and a late time)",
  "Fix the coupling by the first crossing of a bounded local reading on a cube of side s = m^12. Put S = s/m. Two bounds then give a simple vacuum and an edge: the log heat at a time of about C m log S is at most S^delta with delta < 3, and the trace at a later time m S^a stays below 2. The edge is at least (3-2a-delta)/C (TL122 (1), S:54; AP118, S:106).",
  "Rounds 110-126. calibrate111.md (CQ111), refine111.md (RL111), match112.md (MP112), fourier112.md (FT112), motion113.md (LM113), robust113.md (RC113), rectangles114.md (SA114), packing118.md (AP118), neutral119.md (NZ119), matching119.md (GM119), transport121.md (TR121), quarter121.md (QT121), gate121.md (PG121), lifts122.md (TL122), lifts125.md (TL125).",
  q("S",64,"Retire this choice for a logarithmic calibration.")+" "+q("S",60,"Retire the gated and ungated single-tree marks for logarithmic calibration.")+" The two tests themselves stayed open: "+q("S",54,"Neither physical input, nontrivial total matching nor independent verification follows."),
  q("S",110,"For joint-heat estimate the signed middle integral of TC116 (2) on a factor-of-two band, tracking any cancellation between bands.")+" "+q("S",64,"seek a moving mark using alternative paths"),
  "The two bounds were not proved. From round 132 on the thread asked for one seed on a cube instead (entries «fullseed», «j9»).",
  "The early test carries the gap: free photons give S^3 up to logarithms. "+q("S",54,"The zero-deleted massless gas fails and a hidden slow sign defeats the late test."),
  "Sound. The obstruction concerns the marks that were tested, and the text says so: "+q("S",60,"No conclusion about arbitrary readings, the full continuum match or the physical gap.")+" The two bounds are numbers without a method.")

e("digits",
  "Heat as a sum over angles and binary digits on one history",
  "Reveal the links of one row angle by angle and digit by digit. Write the log heat as a sum of nonnegative charges on the ordinary circle. Show that the fine digits and most links cost little. Then bound the rest.",
  "Rounds 107-121. openai107x.md (DS107x), agreement108.md (HA108), balance109.md (BA109), period110.md (CP110), shear110.md (SH110), tensor110.md (OP110), shared111.md (SI111), euclid111.md (EO111), period111.md (RP111), period114.md (RP114), prefix115.md (PF115), affine116.md (AC116), external116.md (SE116), blocks116.md (TC116), openai119.md (MP119), score121.md (PS121).",
  q("S",318,"A control with a single arbitrarily slow state passes all the early tests.")+" "+q("S",314,"The local exponential moment pays for discarded tails but gives no cancellation across the physical interval."),
  q("S",346,"Attack the conditional six-face force difference in HA108 (3) on the coarse angles with the common prefix retained."),
  "In part. The fine digits and a growing share of the links were priced. The coarse middle part was not. The same question comes back in entries «dense» and «labels».",
  "The proved part (fine digits, short chords) is true for photons. The part that is left contains the heat and carries the gap.",
  "Sound. The remaining sum is the heat again, and no method for it is named.")

e("count",
  "Counting states at small energy density (DB130)",
  "At each fine cutoff, bound the number of states with total energy at most x per site by exp[V (m/g) x log(1/x)], for some x going to 0. This is equivalent to a decay rate of at least g for the heat density ((2) and (4), F/doubling130.md:50-68).",
  "Rounds 130-132i. doubling130.md (DB130), count132i.md (CN132i), band132i.md (BL132i).",
  q("F/sources132i.md",27,"The coefficient of $x\\log(1/x)$ required in DB130 (4) remains uncontrolled from above at large coupling."),
  q("F/doubling130.md",90,"it suffices by (2)–(4) to upper bound the count on selected energy-density windows")+". The obstacle is named too: "+q("F/doubling130.md",90,"Reversing it by deleting spatial plaquettes leaves representations on cut edges and a changed gauge constraint at their endpoints."),
  "No. Only lower bounds for the count were proved (BL132i, uniform for beta >= 1).",
  "Carries the gap. A free massless gas has a heat density of order n^-3, so it has too many states (F/doubling130.md:94).",
  "Sound. It is an exact reformulation of the decay rate. No method for the upper bound is named.")

import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)
# wording that looked like a quotation, and one inexact quotation
rep('NE:285 "for EVERY compact simple G (including center-trivial G_2, F_4, E_8 and SO(3))"',
    'NE:285 "written for EVERY compact simple Lie group G (including center-trivial G_2, F_4, E_8 and SO(3))"')
rep('The claim "drift chain closes" is right only at this strong coupling;',
    'The claim that the drift chain closes is right only at this strong coupling;')
rep('So the "confirmed negative remainder" is the electric bracket',
    'So the negative remainder that the note confirms is the electric bracket')
rep('| dropped with Alt-B, "a restatement" |',
    '| dropped with Alt-B, which Carbon itself flags as a restatement (CB:345; CS:411, 545–546) |')
rep('| restatements (CS:545–546) |', '| restatements by Carbon\'s own flag (CB:340, 345; CS:411, 545–546) |')
rep('`review.md` was opened only after the sections Candidates and Near misses were written; what it changed in my text is marked "after review.md".',
    '`review.md` was opened only after the sections Candidates and Near misses were written; what it changed in my text is marked (after review.md). Of the other files in `work/` I saw the opening lines of `pass2/R01.md` and `pass2/R04.md` and two small quote scripts, for the layout only.')
# new Table check
i = s.index('## Table check')
s = s[:i] + '''## Table check

`review.md` was read in two versions, because it changed while I was reading: 16:32 (md5 f2d0ac0a…, 779 lines) and 16:39 (md5 cd710921…, 780 lines). The second one cites this file and already contains most of the corrections that stood here after the first reading. Line numbers below are those of the second version. **Done** = now right in `review.md`. **Open** = still to be corrected. "Agree" = I came to the same verdict from the notes. In `review.md` I read the parts that speak about this batch; not read: lines 201–382, 476–540 and 673–744, and of the table rows of other batches only what the search showed.

1. **`review.md:651` (rows 2033–2056, drift condition).** Verdict (not worth a run): agree.
   - *Done:* both recorded reasons for leaving (F); the limits of guide 2056; the label ARGUED at "should be false".
   - *Open:* `review.md:127` ("Why it stopped") and `review.md:184` (table of stops for a bad reason, "Change of plan, withdrawn later") still give only the reason that was withdrawn. The second one was never withdrawn and is sound: "(F) at one b_0 is nearly as strong as the gap (N's own note), and the hierarchical form (CORE-L5) is not yet stated exactly. Wait for GUIDE 2056." (CS:439–440), repeated in CS:1016–1020. So this stop was not made for a bad reason alone.
   - *Open, small:* the quotation stands at CS:439–440, not 439–441.
   - *Can be sharpened:* the guide "decides nothing", and it could not have. At its lengths, b√σ of 0.36 to 0.40, (F) forces every neutral level above 2.39/b, that is 6.0√σ, while the lightest mass is 3.78√σ (section 9). So (F) fails there also without any bad end slice.
2. **`review.md:652` (rows 2029–2058, 2191, weak signed step).** "Rightly stopped", "Weak end only": agree (WC:391–404; SU:944–947, 967).
   - *Done:* the positive residual of row 2058 is the constant 3d/u³ put in by hand.
   - *Open:* the second resolved number of row 2058 is just as empty. The negative average of the magnetic remainder, [−770.07, −720.72] (PG:136), is the frozen electric value −744 of boxes far smaller than β (section 11). It must not be read as a sign of the interacting part. The same holds for row 2051: +49.61 at β = 2.2 "neither supports nor refutes (A) on the tail" (WC:324).
   - *Open:* (P) is "finite but not effective as written" (WC:311). No computation at one cutoff can decide it.
3. **`review.md:653` (rows 2043–2048, 2059, sketches and merge).** "Not lines of attack": agree. *Done:* "Most live parts"; the three confirmed proofs; the two unused ideas of rows 2045 and 2047. *Open, small:* "each is ultraviolet, a form of the seed, or not precise" leaves out the consumer and existence steps (SLAB-PER, collar test, quotients), which are precise but hold with or without a gap.
4. **`review.md:662` (rows 2045, 2066, 2069, 2073, one-cell factorization).** Agree. *Done:* the half at the physical scale was never reached and is a stronger form of the seed. *Open:* the criterion is not necessary for a gap (AS:194; CS:436–437). So the refutation of product references closes this method and says nothing about the gap.
5. **`review.md:648` (row 2019).** Agree. *Done:* the doubling map of row 2431 and its missing input.
6. **`review.md:562–588` (N3, every open leaf).** *Done:* M2c and SLAB-PER are in the list, and the count of leaves never attacked is seven, as I find. *Open, small:* "L2 is ultraviolet" is not exact. M3-L2 is an enclosure of the open cell at the physical size b, with an error bound (AS:150: "From there a finite number of block contractions reaches $b$"). It is true or false without regard to a gap, so the state "none" and the verdict stand.
7. **`review.md:383–402` (test T5).** Agree. I recomputed the table for free photons (`work/pass2/R17/free_photon_16.py`: 1.155, 0.582, 0.363, 0.262, 0.205, 0.169 for b = 1 to 6). *Done:* the sentence that compared it with the falling numbers of guide 2056 is gone; those were lower bounds from four links (FG:93, 100, 103, 106).
8. **`review.md:423–474` (test T7).** Outside my notes; I did not re-derive it. Nothing in rows 2050, 2053 or 2056 contradicts it. It also hits the first open input of check 2053, the marked velocity bound at β_K (DC:294–301), if that is asked at every pair of pins. My verdict on (F) does not rest on T7: (F) contains the neutral half of the seed.
9. **`review.md:404–421` (test T6, leaf M3-C1).** Agree with "dropped" and with both corrections to the leaf (CS:782; CK:132). See N9.
10. **`review.md:199` ("No stop at the crux rests only on a weaker model").** Holds for this batch. Two ideas were dropped on the word of a Gemini note alone, Alt-A and Alt-B: "C flags both itself" (CS:545–546). I looked at both; dropping them was right (2.g, 2.h).
'''
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))

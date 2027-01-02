import io
P='work/new/'
def rd(f): return io.open(P+f,encoding='utf-8').read()
def wr(f,s): io.open(P+f,'w',encoding='utf-8').write(s)
s=rd('sec7.md').rstrip('\n')
assert 'Round 17, on the whole file' not in s
s+="""

**Round 17, on the whole file.**

*Referee W* (files in `work/refW/`; a fresh subagent, asked to read the whole file as a hostile expert, to find the first step that does not hold, to look for circular dependence and for summaries that claim more than is proved, and to compare the transcription with the Lean source once more). Verdict: no theorem fails, there is no circle in the dependence, and up to Theorem 7 there is no sentence at which he would stop. But several status labels and summaries claimed more than is proved. All points were accepted:
1. The main one. Theorem 8 and everything after it use Lemma B.0 (calendars with short periods). Its proof was "take the proof of a lemma of the release and change one thing", so the lemma was a modified external proof, and this was not in the list of inputs. Repair: the conditions on a calendar are now written out as (P1) to (P6), as part of the transcription, and the lemma has a complete proof.
2. Corollary 9.2 with the number 1/100 uses the doubling step of the brief; this was missing in the statuses.
3. "For every coupling" in the summary of Proposition 7.4 was wrong; it needs one box with Phi_+ <= 1/50.
4. "Node T4 (N4) for small s" hid that every pair (B,s) has its own sequence of couplings.
5. The summary of Theorem 8 did not say for which B, s and calendars it holds.
6. (CONV), (FB) and (INS) were called CITED, although for the calendars used here they are read off from proofs or general lemmas of the release. They now have the label READ OFF.
7. The remark after Theorem 11 combined Theorems 8 to 11 without saying that one and the same history has to carry all inputs. This is now said, with the lemmas that give it.
8. An improvement: the release normalises the rows at momentum zero (`metric_zero`). So the number w_N in Theorem 11, which "might depend on the cutoff", is 1 up to a tiny error, and the constant in (B.22) depends only on B. I checked the clause in the source; it is now part of (R2).
9. Small points: the interval for beta_34 in Corollary 3.2 shrinks with the cutoff, which the summary did not say; "uniform in the base" for base sides >= 4sm only; two textbook facts were not named; a second place in the release that can raise the least period (not on the way that is used); three meanings of the letter K; two stale sentences.
His tests: he derived five steps again (Lemma 7.3 with Step 5, Step 3 of Section 5.3, Lemma B.8 with B.3 to B.6, Lemma B.10 with Steps 1 to 3 of Theorem 9, (B.21) with its use in Theorem 11), and all of them passed; the numbers 13, 57 and 244 in Theorem 1 (12.76, 56.40, 243.65) and FF(t) for s = 16 with his own programs; Theorem R, (CONV), (FB) and (INS) clause by clause against the Lean statements; Z.minLength = 0 on the three routes that are used.
Not checked by him: nothing was compiled; the proofs inside the release and the cited papers; the draft of row 2453; my scripts were not run again; the claims about the literature in Sections 6 and 8.
"""
wr('sec7.md',s+'\n')
print('ok')

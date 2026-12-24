p='work/new/sec7.md'
s=open(p,encoding='utf-8').read().rstrip('\n')
assert 'Round 13, on' not in s
s+='''

**Round 13, on Section 5.5 with Corollaries 8.3 and 8.4.**

*Referee Q* (files in `work/refQ/`; a fresh subagent, asked for the first step that does not follow in Section 5.5, in the repaired Corollary 8.3 and in Corollary 8.4, and for a check of the comparison with Misumi's conjecture). Verdict: no failing step; repairs of wording and scope, all accepted:
1. "Neutral" was defined by C_1 = C_2 = 1 alone. Then Corollary 7.6 (a) would be false on a finite base, because of a flip-odd state that is almost degenerate with the vacuum. The definition now says flip-even.
2. "Uniformly in the base" is proved for the lower bound only; the text says now where the upper bounds hold. The proof of Corollary 8.4 gives the neutral upper bound for the lattice theories in the infinite base, which the comparison with the conjecture needs; a sentence was added.
3. "Any twist" was used in Section 5.2 before it was defined.
4. "The coupling at the thin scale is B + O(log log B)" is perturbation theory and is now marked ARGUED.
5. Four harmless places were missing in the list of the places where the twist enters the proof of Proposition 7.5.
6. The script tests 4 box shapes, not 7; the correction to the rate is of the order (log m)/(omega M), not C/m.
7. Labels: results that rest on Theorem R are now called PROVED FROM CITED THEOREM R in Section 0.
His tests: Proposition 7.4 on the two-dimensional Ising model, exactly (29 035 inequalities), and on random two-frame models with a search for violations (about 103 000 inequalities), no violation; (5.11) and (5.12) in an exact gauge theory with the group Q_8; the prefactor of (5.14) for SU(2) by Monte Carlo at n = 1, within 0.03 in log Z; the lift of V^g. For U(1): Proposition 7.4 stays true, its hypothesis fails.
Not checked by him: Theorem R and its source, B.2 to B.8, Steps 2 (d), 2 (f) and 3 of Theorem 7 in detail, Misumi's proofs.
'''
open(p,'w',encoding='utf-8').write(s)
print('ok')

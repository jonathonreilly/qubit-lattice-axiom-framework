import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a))
    s = s.replace(a, b)
T56 = 'record/ym4d-method-transfer-astra63/transfer.md'
B53 = 'record/ym4d-fresh-attack-astra63/build.md'
T63 = 'record/ym4d-method-transfer-1214-astra63/transfer.md'
# header
rep('for the layout only.',
    'for the layout only. After the Table check I searched the eight large run files once more, this time with words for the ideas instead of the names of the leaves; what that added is marked (second search).')
# 1.a
rep('The line ends in the ultraviolet part.\n',
    'The line ends in the ultraviolet part. (Second search) Row 2456 claims the ultraviolet half in another distance: local maps in both directions between the fine field and the pair (coarse symbols, independent uniforms), of range O(log n), with total-variation error n^−p at every late cutoff (' + T56 + ':6290–6295, (334); author only, on cited statements of the release). What is left there is a test on the coarse symbols, (338), which is proved there to be equivalent to the seed (' + T56 + ':6374–6388).\n')
# 2.h
rep('Later: not found. Mine: the remark is right but buys nothing alone. Without a rate one needs a lower function ψ > 0 for all levels above the seed, at the physical length, and that is the seed.',
    'Later (second search): row 2456 claims this convergence. Φ₂ at every fixed physical size has one limit along all large couplings, without a rate and up to one change of units ((483), ' + T56 + ':9037–9051; author only, conditional on cited statements of the release). It adds: "Nothing yet identifies a value of $\\Psi$ below the small entrance threshold." (line 9051). Mine: so the first half of Alt-B is claimed. The second half, a lower function ψ > 0 for all levels above the seed at the physical length, is the seed.')
# 2.k
rep('the known bound grows like the fourth power of the size, cmtev-skeleton-r1.md:108). That is not the seed.',
    'the known bound grows like the fourth power of the size, cmtev-skeleton-r1.md:108). That is not the seed. (Second search) Row 2456 bounds the size of the change, |∂Φ₂/∂β| ≤ C(D/ℓ(β))⁴, and says: "I have not proved a sign for this difference." (' + T56 + ':8590–8599, (460); author only.)')
# 3.f
i = s.index('- 3.f *CORE-L5'); j = s.index('\n', i)
line = s[i:j]
assert line.endswith('Killed.')
s = s[:j] + ' (Second search) For the neutral trace, not for the flux bounds, a doubling statement was proved in row 2463, Theorem 48 (' + T63 + ':6380–6386; author only). It starts from a small trace at one size, that is, from a neutral seed.' + s[j:]
# 3.g
rep('Mine: along the flow the needed curvature bound at the physical scale is again a mass statement; no precise first lemma is on file.',
    '(Second search) The idea was taken up in the run of row 2453, author only. *Consumer:* the ordinary Poincaré inequality (1467), with any finite constant, for gauge-invariant functions of one infinite coarse law on one fixed physical grid gives the full gap (Theorem 689, ' + B53 + ':23154–23168; before it Theorems 657 and 661 with a log-Sobolev inequality, lines 21923 and 22065). *Curvature:* Theorem 667, (1408), uses the extra curvature forced by the gauge orbits, which U(1) does not have; "I have no proof of (1408)." (line 22327). *On the bare Wilson law:* a variance test (2970) at the diffusive time a⁻² would suffice (Theorem 1387, lines 45512–45518). A stronger test compares the action along shortest paths between gauge orbits, (2980); it fails for SU(2) on every fine mesh (Theorem 1394, lines 45767–45772), and "No conclusion against (2970) follows." (line 45772). Mine: so the curvature of the orbit space does not beat the concave places of the Wilson action, path by path. (1408) without its added squares is a pointwise bound in disguise (test it on a density that is narrow in one gauge-invariant direction), so it should fail at weak coupling for the same reason (argued, not in the record). What survives, (1467) and (2970), are forms of the whole target. See N10.')
# section 4
rep('**U(1) test.** For U(1) the coefficient d is zero and the step is not negative.',
    '**What became of the target** (second search). Row 2456, (66), computes Φ₂ in small boxes up to o(1): 15·[(3/2)·log(γu) + log log(γu) + constant], with u = log(1/physical side) (' + T56 + ':1990–2005; author only, conditional on cited statements of the release). So Φ₂ drops by about 22.5·log(u/u′) between two weak boxes with u > u′ at every late cutoff. This is the purpose of the chain of rows 2029 to 2058 in a coarser form, over many steps L instead of one. The sign of one single step, and (S) with it, stays open.\n\n**U(1) test.** For U(1) the coefficient d is zero and the step is not negative.')
# section 8
rep('A negative step between two weak boxes would not lower the seed\'s value at a size of order one.',
    'A negative step between two weak boxes would not lower the seed\'s value at a size of order one. And a drop between weak boxes, over many steps, is claimed in row 2456 by another method (section 4).')
# section 13
rep('| Convergence without a rate is enough at a fixed physical length | CB:343 (2.h) |', '| Convergence without a rate is enough at a fixed physical length | CB:343 (2.h) |')
i = s.index('| Convergence without a rate is enough'); j = s.index('\n', i)
s = s[:i] + '| Convergence without a rate is enough at a fixed physical length | CB:343 (2.h) | dropped with Alt-B, which Carbon itself flags as a restatement (CB:345; CS:411, 545–546) | the convergence is claimed in row 2456, (483), author only | true, but without use until a lower function is known |' + s[j:]
i = s.index('| Gauge-covariant heat flow on the orbit space'); j = s.index('\n', i)
s = s[:i] + '| Gauge-covariant heat flow, curvature of the orbit space | NE:269–271 (3.g) | none; three words kept (CS:875) | yes, in row 2453 (Theorems 667, 689, 1387, 1390, 1394) and for one scale in rows 2114, 2476, 2481 | the curvature test along paths is refuted; the surviving inequalities are forms of the target (N10) |' + s[j:]
rep('Result: the merge lost no idea that would move the seed. The two it should have listed as tests at the physical length are N1 and N2.',
    'Result: the merge lost no idea that would move the seed. The two it should have listed as tests at the physical length are N1 and N2. Two lost ideas came back later on their own, in rows 2453 and 2456, and ended in forms of the target.')
rep('condition (F) (9), Alt-B lower function (2.h).', 'condition (F) (9), Alt-B lower function (2.h), variance or curvature inequality on the orbit space (3.g).')
# near misses
rep('compared with r√σ of about 3 for the cubic seed.',
    'compared with r√σ of about 3 for the cubic seed. (Second search) Its relative in total variation, test (338) of row 2456, is proved there to be equivalent to the seed (1.a).')
rep('Fails: ultraviolet only, and equally hard for U(1) and for SU(2) in five dimensions.',
    'Fails: ultraviolet only, and equally hard for U(1) and for SU(2) in five dimensions. (Second search) Row 2456 claims such maps in both directions with total-variation error n^−p (1.a). That is weaker than the L^16 bound asked for here, and enough for its own test (338).')
i = s.index('- **N9.'); j = s.index('\n', i)
s = s[:j] + ' (Second search) Row 2456 has the bound on its size but not the sign (2.k).\n- **N10. Variance inequality for gauge-invariant functions on one physical grid, or the variance test on the bare Wilson law at the diffusive time** (what is left of NE:269–271 after row 2453: (1467) at ' + B53 + ':23165, (2970) at line 45514; second search). Both act at the physical length for β_K → ∞, and free photons violate both, so they see a gap. Not proved, not refuted. Fails: each is a sufficient condition for the full gap, at least as strong as the target, and no first step is named. The one version that could be tested by hand, (2980), is refuted (Theorem 1394).' + s[j:]
# table check
rep('   - *Open:* (P) is "finite but not effective as written" (WC:311). No computation at one cutoff can decide it.',
    '   - *Open:* (P) is "finite but not effective as written" (WC:311). No computation at one cutoff can decide it.\n   - *Open (second search):* the purpose of the chain, a drop of Φ between weak boxes, is claimed in row 2456 over many steps by another method, (66) (T56 L1990–2005; section 4 above). `review.md:152` lists that result for row 2339 only.')
rep('which are precise but hold with or without a gap.',
    'which are precise but hold with or without a gap. *Open (second search):* one more idea of the drafts was carried on later without being named, the curvature of the orbit space (NE:269–271): row 2453, B53 L22257–22327, L23152–23191 and L45475–45788. Its path test is refuted there, and what survives is a form of the target (3.g, N10). `review.md` does not mention these passages.')
rep('4. **`review.md:662` (rows 2045, 2066, 2069, 2073, one-cell factorization).** Agree.',
    '4. **`review.md:662` and `review.md:663` (rows 2045, 2066 to 2293, one-cell factorization).** Agree, also with the pointer to the local maps of row 2456, which my section 1 lacked before the second search.')
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))

# Simultaneous spectral compression of the neutral Wilson transfer

OpenAI GPT-6.2 research lead, 15 December 2026. Working estimate for the pure isotropic four-dimensional Wilson SU(2) model. We use the unseeded plaquette bound (H17.3) of [heat17](heat17.md); its dependency chain is not independently verified. This is an operator comparison on the actual neutral transfer, not a new transfer built by dropping the center variables and not a passing heat seed.

## One projection, all powers

Let the spatial cube have integer side \(n\ge4\), \(N=n^3\), probability Haar on links, and \(\beta\ge2\). Let \(R\) be the positive compact Wilson transfer, including the vertex gauge average, divided by its actual Perron eigenvalue. Use \(T=R\Pi\) with \(\Pi\) the average of the eight flat center flips. We may work on full Haar \(L^2\), leaving zero eigenvalues in the complement of the gauge and neutral ranges. Then \(T\) is positive in both senses: positive semidefinite and a strictly positive integral kernel. It has the same simple unit top eigenfunction \(\Omega\) as \(R\), by uniqueness and the symmetries. Its trace for integer \(u\ge4\) is \(M_0(u)=1+\theta(u)\) as in [joint9](joint9.md), and \(M_0(u)\le\operatorname{Tr}R^u\le8M_0(u)\) by the positive twisted partition formula.

Put \(p_*=\min(1,C e^{-\beta/2})\) using (H17.3). For \(p_*\le a\le1/2\), let \(G=G_a\) be multiplication by the indicator that the number of nonpositive spatial plaquettes of the slice is at most \(3Na\). It commutes with \(\Pi\) and gauge action, but need not commute with \(T\). Write \(\delta=p_*/a\). Then in the ordinary periodic law of any temporal length \(u\ge4\), the mean number of nonpositive spatial plaquettes is at most \(3Np_*\), so the one-slice probability of \(1-G\) is at most \(\delta\). There is no independence claim. It also holds in the ordinary stationary cylinder by the long-time transfer limit at fixed \(n,\beta\), hence \(d=\|(1-G)\Omega\|^2\le\delta\).

Because \(0\le T^u=\Pi R^u\le R^u\) in operator order, taking the trace against \(1-G\) gives
\[
 \operatorname{Tr}((1-G)T^u)\le8\delta M_0(u).                     \tag{C18.1}
\]
This inequality uses the full trace of the insertion in the ordinary law, not its norm in the vacuum. The periodic \(T\)-kernel path measure is positive and has equal marginal at every slice. Its expectation of \(1-G\) at one slice is precisely the left side divided by \(M_0(u)\). Multiplying the *same* \(G\) at each slice just selects paths in that measure. Use the union bound to obtain
\[
 \max(0,1-8u\delta)\le
 \frac{\operatorname{Tr}(GTG)^u}{M_0(u)}\le1.                      \tag{C18.2}
\]
There is no comparison to independently sampled slices.

Let \(T_a=GTG\), \(r_a=\|T_a\|\). When \(\delta<1\), the Rayleigh quotient on \(G\Omega\) is at least \(1-d\) since \(T\ge|\Omega\rangle\langle\Omega|\). Thus \(1-\delta\le r_a\le1\). Normalizing by the *compressed* top now gives the two-sided comparison
\[
 \max(0,1-8u\delta)\le
 \frac{r_a^{-u}\operatorname{Tr}T_a^u}{M_0(u)}
 \le(1-\delta)^{-u}.                                               \tag{C18.3}
\]
In particular for absolute trace tolerances on bounded-heat sequences, the trace error tends to zero if \(u\delta\to0\). This conclusion does not require a bounded trace to prove the relative comparison.

Let \(q_i,\widetilde q_i\) be the nonincreasing eigenvalues of \(T,T_a\), padded with zeros as needed. By the min-max principle on the compressed subspace, \(0\le\widetilde q_i\le q_i\). It follows from (C18.2) that
\[
 \sum_i(q_i^u-\widetilde q_i^u)\le8u\delta M_0(u).                  \tag{C18.4}
\]
On every bounded-heat sequence with \(u\delta\to0\), this controls each finite-energy eigenvalue in units \(1/u\) (on \(q_i^u\ge\epsilon>0\), use continuity of the logarithm uniformly away from zero). Renormalizing \(T_a\) costs at most \(-u\log(1-\delta)\) in these units. There is also the direct subspace-weight bound, for \(E\ge0\) and \(P_E=1_{[e^{-E/u},1]}(T)\),
\[
 \|(1-G)P_E\|_{\rm HS}^2\le 8 e^E\delta M_0(u).                   \tag{C18.5}
\]
Indeed \(T^u\ge e^{-E}P_E\). Even a low-energy state far from the stationary seed must obey this bound; vacuum concentration alone could not show it.

## Fiber and exact normalization

Choose any measurable lifts of spatial adjoint links \(B\) from SO(3) to SU(2). The reference Haar fiber is uniform on \(3N\) independent bits. Invariance under vertex central gauges and the three neutral winding flips identifies bits modulo all flat 1-cochains. This subgroup has dimension \(N+2\) over \(\mathbb F_2\) (vertex gradients have dimension \(N-1\), three winding classes remain). The quotient is represented exactly by the spatial face coboundaries, of dimension \(2N-2\). At each fixed \(B\), the preferred face signs make the real parts nonnegative, apart from measure-zero ties. There are at most
\[
 D_a=\sum_{j=0}^{\lfloor 3Na\rfloor}\binom{3N}{j}
       \le \exp(3N h(a)),\qquad h(a)=-a\log a-(1-a)\log(1-a)
\]
allowed quotient labels in the range of \(G\). The estimate follows from the Bernoulli-\(a\) weight lower bound \(e^{-3Nh(a)}\) per allowed vector. Thus the gauge-invariant neutral compressed space is a subspace of a measurable fiber bundle of rank at most \(D_a\) over the continuous spatial adjoint record. Its fiber reference masses are \(2^{-(2N-2)}\) per allowed label. Multiplying by the square root of this constant gives the isometry to counting mass per label. Nothing makes this operator finite rank; the base record is continuous and may carry all slow modes.

Taking \(a=e^{-\beta/4}\) gives log fiber dimension \(O(N(1+\beta)e^{-\beta/4})\), and vanishing relative error for \(u=o(e^{\beta/4})\). No bound on \(N\) is needed for that *relative* comparison. Alternatively impose all positive spatial faces (\(G=G_0\)). Then \(D_0=1\), the same proof applies with \(\delta=3Np_*\), and the comparison is effective if \(uN p_*\to0\). A slice may have no allowed lift; no arbitrary substitute state is inserted. These regimes include many subexponential box sequences but not all possible matched ones.

It is instructive to compute the actual rank-one-fiber crossing on \(G_0\), before Perron normalization. Let \(x,y\) be good lifts at the two spatial endpoints, \(H_v\) be independent adjoint time links with chosen SU(2) lifts \(h_v\), and \(J_e=\beta|\operatorname{Re}(x_e h_{\mathrm{head}(e)}y_e^{-1}h_{\mathrm{tail}(e)}^{-1})|\). At each \(H\) let \(\widehat b\) be the preferred temporal edge sign record. The vertex time-link signs, modulo their common global sign, and the three neutral flips give a **uniform flat spatial 1-cochain** \(b\). The average crossing weight over these signs is exactly
\[
 e^{-\sum_e(\beta-J_e)}
 2^{-(N+2)}
 \sum_{b\ {\rm flat}}\exp[-2\sum_{e:b_e\ne\widehat b_e}J_e].        \tag{C18.6}
\]
Integrate this over probability Haar on \(H\) and multiply by the usual two spatial half-action weights of \(x,y\). In the rank-one-fiber isometry the integral kernel has the additional common factor \(2^{-(2N-2)}\) from the slice Haar mass (and the actual Perron division). The loop with one preferred flat choice per crossing would therefore charge \(2^{-3N}\) per layer, not a factor that can be freely suppressed in a pressure comparison. The normalized physical eigenvalues are unchanged by scalar rescaling **only when done consistently at every power and in the top**.

The preferred sign record need not be flat even when both endpoints are good: choose Abelian pure-gauge \(y\) on a face with successive vertex angles \(0,0.6\pi,0.3\pi,0\), \(x=1\) and \(H=1\); all spatial faces of \(x,y\) are identity, but exactly one crossing trace on this face is negative. An open neighborhood retains the sign pattern. Thus one cannot replace (C18.6) by the kernel of the adjoint absolute-trace action with universal coefficient. Even if imposing positivity of every crossing, the sign sum would be exactly the indicator that \(\widehat b\) is flat; such a sharp temporal restriction is not the positive-semidefinite compression \(GTG\) and there is no positivity proof here for it. If \(\widehat b\) is flat and \(\min J_e\ge c\beta\), the sum in (C18.6) lies between 1 and \((1+e^{-2c\beta})^{3N}\); this bound specifically requires compatibility and a minimum magnitude, not their typicality without further estimates.

## What this does and does not achieve

This is a spectral-weight version of the amplitude argument of [adjoint17](adjoint17.md); the new insertion bound retains the actual periodic thermal law and yields a simultaneous comparison of powers and individual low eigenvalues. The binary residual is negligible under the stated scale regimes, including after Perron normalization, but the resulting kernel retains continuous coupled adjoint variables. One still needs an upper bound on the **adjoint-dominated** normalized neutral trace at a candidate passing scale, or another means to construct a matched positive gap. The projection does not control such a trace on its own.

For independent replicas of the entire neutral path, costs add in log fiber size, and the discarded probability is at most the sum across all slices of all replicas; one must use the actual replicated laws. Independent endpoint sampling is not the positive kernel path law. A massless Gaussian transfer with trivial sign fiber has \(G=1\), so all compression errors are exactly zero and rates may tend to zero. More subtly a symmetric positive two-state transfer, stationary rarity \(d\to0\), second eigenvalue \(q\uparrow1\), has \(M_0=1+q^u\); projecting out the rare state can remove an order-one thermal weight even when \(ud\to0\). This contradicts no claim: its periodic deleted mass is not of order \(d\). Equation (C18.1), rather than a stationary rarity assertion, is essential. The [diagnostic](compress18.py) checks these distinctions, Hamming counts and the incompatible preferred cochain.

## Source follow-up

Reuse the exact reading locations and archive limitations of [reading-openai](reading-openai.md), [reading-alpoge](reading-alpoge.md), and adjoint17. On the pinned OpenAI release d8a83… we revisited Euclidean 12–118, arithmetic 432–520, 2013–2064 and 6991–7084 (near-identity rank, replication charges and binary code cuts), adelic 368–459, simultaneous 683–864 (the common law across extensions and scales and its support/convexity), and Dedekind 444–512 and 5813–5970 (auxiliary residues, activation and sector-height charges, including Vandermonde bounds). The Wilson counterpart is one common projection on all cuts and the actual trace cost per deleted path. There is no divisibility, arithmetic height or inferred tensor theorem for the Wilson edge.

Separately reread Alpöge's [November original](https://alpo.ge/remark.pdf), pp. 1,4, items 8–10,12,14–16 (iteration of theta lifts, multiplicity, common-period and extra averaging). The distinct December [project-zeros](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) page reports passing Lean checks. We revisited selected source from the unofficial mirror pinned in reading-alpoge: M40988 w155627/w873176, M29208 w238839/w536640, M71675, M56340 w621260, M62381 w525077, M98999 w979540, M13249 w528948/w442776, M58923 w085564, M87040 w937773, M80051 w012975. For example, M71675's predicate w327258 requires a finite Galois number field, constrained character patterns, a specified local congruence, bounded label alphabets and approximation failures at most sc.τ/4 before comparing the local norms. In M98999 the w938360 subset enlargement uses nonnegative weighted prime differences; w774344 removes weights only using their bound by one and then invokes the integral estimate w075831 with a logarithmic price. The number field and integral-ideal controls, prime-dependent weighted sum and Galois reduction are not Wilson assumptions. In particular the common averaging period here is one periodic \(T\) path and there is an explicit factor \(u\) in (C18.2), rather than independently distributing losses. Official archive matching, full dependency review and local kernel replay remain incomplete. No independence or formal mathematical standing is claimed for the physics comparison.

The starting evidence is adjoint17, heat17, joint9 and reading-openai (O1)–(O4). The scoped connector open-PR search for positive plaquette and Wilson found no matching result. A web search of positive-plaquette models and transfer positivity returned standard Wilson-transfer discussions, including [hep-lat/0211038](https://arxiv.org/abs/hep-lat/0211038), §2 in 2+1 dimensions, not a proof for the sharp crossing restriction in (C18.6). The general compact simple-group problem is not treated by this SU(2)-specific binary argument.

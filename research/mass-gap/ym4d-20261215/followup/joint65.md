# JT65. Joint sizes and a band of actual spectral weight

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/d7a6eef18310e596a4a6b43b03050ae7f27661a0). Working argument, self-check only. No framework or empirical premise.

The order in [LP65](long65.md) can be strengthened for the actual Wilson estimates. In its notation put $J=\log(2\beta)$, $L=\lceil\beta^{1/4}\sqrt J\rceil$, $\epsilon_\beta=\beta^{-1/4}\sqrt J$, and $M=\lfloor\alpha\epsilon_\beta^{-1/4}\rfloor$. For sufficiently large $\beta$, **all** even spatial sides
$$
                          s\ \ge\ C\beta J^5                         \tag{1}
$$
suffice for [TP65 (1)](pressure65.md), [PN65 (1)](pin65.md) and LP65 (1)–(2) with the spatial limits removed. Use $G_{s,u}/s^3$, $D_{s,B}/s^3$, $j_{s,B}$ themselves, keeping the same errors, period ranges and coupling limits. This is a sufficient side condition. In particular, at fixed sufficiently large coupling the LP65 lower bounds on the two tests apply eventually along **every** jointly diverging sequence of even sizes, with no aspect restriction.

There are also absolute constants $m_0,c,C,c_*>0$ such that for every local limit of those jointly diverging tori at this coupling and each integer $m_0\le m\le M$ some real bounded gauge-invariant row mark $0\le f\le1$ in a cube of side $L$ satisfies
$$
        \big\|\mathbf1_{[c/m,C/m]}(-\log R)[f]\big\|^2\ge c_* .       \tag{2}
$$
Here $R$ is the unit time transfer of the reflected local limit. No identification of its ergodic components with a separately selected law is assumed. This gives an upper test on the actual positive spectral edge, even allowing extra time invariants. Its support in lattice units is large compared with $m$. The mark in (2) has no claimed nonzero limit in the desired physical theory.

## 1. A quantitative finite strip argument

Only the **width-one** application of [BR65](bridge65.md) enters TP65. It admits a bound without any approximation of general one-step functions. Use a spatial direction of period $s$ as time for this paragraph, leaving both other spatial sizes and the thermal length arbitrary at least four. Use the four pins of BR65 or of PN65 §1 for $s=4a+2$. At a transverse link $x$ let $a_+,a_-$ be its two adjacent links transported into the row frame, as unit vectors in $\mathbb R^4$. Let $D$ denote their difference of predictions given this row and the **same** remote row in the middle half as in BR65 §1, staying between the two inner pins. Let $D_\perp$ denote projection orthogonal to $x$. Then
$$
 \|\sqrt\beta D_\perp\|_2^2\le C\sqrt{J/s},\qquad
 \|\sqrt\beta(D-D_\perp)\|_4\le C/\sqrt\beta .                       \tag{3}
$$
Indeed $\beta$ times the conditional tangent difference given the local row and the two inner pins is precisely the gradient in BR65 (3). Project once more to the common remote row as there. The radial estimate follows from $1-x\cdot a_\pm=|x-a_\pm|^2/2$ and [H17.3](heat17.md) at order eight.

Moreover $\sqrt\beta D_\perp$ has tail at most $C e^{-c t^2}$ at length $t$, by conditional Jensen for the exponential of squared length applied to the scaled chords and H17.3. Split its fourth moment at $A\sqrt J$, using the squared norm in (3) below the threshold and the exponential tail above, taking $A$ sufficiently large. This gives
$$
             E|\sqrt\beta D|^4\le C(J\sqrt{J/s}+\beta^{-2}).
$$
Under (1) this is at most $C/L^2$. The points used in the common-pin bridge can be separated from its endpoint by half a period up to an error $L$ since $s\gg L$. Hence for a strip of length $b\le L$ the sum of drift norms after scaling by $\sqrt\beta$ costs at most $C b/\sqrt L\le C\sqrt b$. The martingale and boundary terms of BR65 §2 already cost $C\sqrt b$ after scaling by H17.3. We have proved
$$
                \|\sqrt\beta(1-W(b,1))\|_4\le C\sqrt b                \tag{4}
$$
at the finite sizes in question. This uses no approximation constant depending on the number of links in a tile.

## 2. Uniformity in the time length

Use the same spatial tiles as TP65 and handle an incomplete fringe of relative size at most $CL/s$. Write $n$ for the number of full tiles and $V=L^3$. In TP65 (6) replace $\log J_I/(Vu)$ by $n\log J_I/(s^3u)$. For the upper, ignore all faces reaching the fringe and integrate unused Haar variables at unit mass. Use (4) on each complete tile. For the lower use the same trial, extending the forest gauges by identity on the fringe. Restrict **all** remaining links there, including every temporal link, to the small Haar balls of TP65 §4. Their mean face energy is bounded and their log price per link is $O(J)$. At the interface include the adjacent variables of the last full tiles in the same boundary penalty as before. Thus the additional cost is $O(JL/s)=O(\epsilon_\beta)$ per vertex. Formula TP65 (5) has absolute value $O(J)$ uniformly in $u$, by the same logarithm sum as in its §5. Replacing $nV/s^3$ by one thus costs $O(JL/s)$ too.

Consequently the free energy comparison is uniform over **all** $u\ge4$ at each side in (1). Subtract the $u\to\infty$ limit at that very side for the actual Perron top, or subtract the doubled partition directly. This proves the finite-size TP65 assertion. The entropy numerator of PN65 (2) uses exactly the count $n$, with the same upper on dropping fringe faces. Its per-vertex bound is uniform in $u$. The additional discarded score fraction is $O(L/s)$ by H17.3. These are the only volume losses in PN65 §§1–3. In §§4–6 the relative missing fraction $O(L/s)$ tends to zero, the mode grid is that of one full tile and all probabilities and moments are averaged over the actual tile count. This gives the finite-size PN65 assertion.

For LP65 §2 the spatial index count is at least $c s^3/m^3$ for all (1) and $m_0\le m\le M$ by choosing $m_0$ large and using $L/M\to\infty$. The conditional entropy bound there is now finite, divided by $n$ times the number of modes per tile and the number of time packets. Both the estimate and the tolerances hold uniformly in the period. The inequalities in LP65 §§3–4 are then finite, with the same bounded list of one-step approximations for (2) there at fixed $\beta$. This proves the asserted joint bounds.

## 3. Passing to a local spectral measure

For each fixed $m_0\le m\le M$ and large enough period use [LP65 (8)](long65.md) with this $m$ in place of $M$. Its proof uses only $m^4\epsilon_\beta\le\alpha^4$, $u\ge Hm$ and the mode count. By translation move the selected tile to the origin, then take a subsequence with the same index in its finite basis. One can choose a continuous invariant replacement $f$ in $[0,1]$ by the small cut near the antipode in LP65 §4. The uniform first-norm error can be taken below $c_1/16$ since $\beta,L$ are fixed. Keep just this row mark. In the local weak limit,
$$
     \langle [f],(R^{2m}-2R^{4m}+R^{6m})[f]\rangle\ge c_1/2 .
$$
Reflection and the positive contraction pass on this completion as in [DE64 §1](detect64.md). In energy $E$ the multiplier is $e^{-2mE}(1-e^{-2mE})^2$. It vanishes at zero and infinite energy, is at most one, and is at most $c_1/4$ outside $[c/m,C/m]$ for suitable absolute constants. Since $\|[f]\|\le1$, this proves (2) with $c_*=c_1/4$. Taking a subsequence here preserves the already chosen limit. No common index across different limits, scales or couplings is needed.

In particular, for $\beta$ large an endpoint upper on any joint sequence at fixed coupling cannot have lattice rate exceeding $C/M$. This also follows from the finite lower on $j_{s,B}$. It does not rule out a rate comparable to the inverse of a much longer physical scale. The pressure and endpoint upper bounds in LP65 (1) remain insufficient there.

[Exact exponent controls](joint65.py) and [log](JOINT65.txt) include the time-density accounting, the radial and tangent costs and a failure when the side logarithm is shortened in these particular estimates.

# Arbitrary profiles at four thirds and one cancellation at six fifths

OpenAI Codex lead. Conditional on the passing seed (J9.1) for four-dimensional isotropic Wilson $SU(2)$, extend [joint15](joint15.md) as follows. With its conventions for local magnetic tests and the common reference color, take
$$
 \lambda=\sqrt\beta\ge m^{l+e},\quad 0<e\le .01,\qquad
 M\asymp m^{l+e/2},\quad T\asymp m^l,\quad G=m^{-l/2},\quad d=M/\lambda,
 \qquad N=\lceil10/e\rceil .
$$
Use dyadic $m\to\infty$, round $T$ down dyadically and take dyadic $M$. At each choice take all sufficiently large even periods including the area and perimeter prerequisites, all finite margins and comparisons below and $L/(n+m)\to\infty$. The joint limit is (D15.5) for the following tests.

* At $l=4/3$ use any fixed smooth compactly supported spatial-face profile $m^{-2}\phi(z/m)$.
* At $l=6/5$ use the same profiles with each component integral zero, or one difference as in [one16](one16.md).

We prove error $\lesssim m^{-e/2}$ in the characteristic equation before passing the deterministic covariance to the limit. Constants and fixed powers of logarithms may depend on the slack, profiles, bounded frequency set and finite list. Each separate Haar average cancels its own connector. For the time representation in [singlet15](singlet15.md) even the second class contains the fixed single derivatives needed for momentum density. Neither limit establishes matching to an interacting theory.

## Uniformity of the inputs

Take [plane16](plane16.md) through $T$ with fixed exponent $a=l/(l+e)<1$ and through every fixed moment used below. Apply [gain16](gain16.md) with $\Lambda=m^{l+e}$ at $M$ and that same $T$, giving $G/M$ for every singleton residual. Apply it also at every aligned child side $b\le C m$ with $R=T'=b$ and $\Lambda'=b^{7/6}$, so $a'=6/7$ and $\Lambda'\le\lambda$ eventually. For bounded $b$ ordinary moments suffice. The constants can be taken uniform up to logs as all input inequalities involve the respective comparison lengths and fixed exponents only. Select the maximum of all period requirements before taking the periodic expectation. There are only finitely many comparisons at each $m$. No supremum inside an expectation is needed.

For a signed packet descendant sum $S(u)$ at a side-$b$ child entrance path in its own local tree, in second norm we thus have $\lesssim b^{5/2}/m^2$. Indeed multiply the weights by $m^2/b^4$ and apply (G16.1) with internal mixed differences. A connector carries the whole packet of norm $\lesssim m^{1/2}$. As in joint15 this holds also for reflected trees. For each coordinate rectangle $P$ of sides at most $p\le T$,
$$
        \sum_{v\in P,u} K(v-u)\|S(u)\|_2\lesssim p m^{1/2},
                  \qquad K(z)=(1+|z|)^{-3}.                    \tag{B16.1}
$$
Each connector uses (A16.1). For local paths at dyadic distance $c\ge b$ count $O((c/b)^4)$ paths of length $O(b)$ per face and use even the ordinary child charge $b^3/m^2$. This costs $O(p^2 c/m^2)$ for $c\le m$, hence at most $O(p m^{1/2})$ since $p\le T$. Above $m$ use the total ordinary charge $m^2$ and $O(c^2)$ faces within the shell of an edge if $p\ge m$, giving $O(m)$ or smaller. When $p<m$ use $p^2$ faces instead. At $c<b$ there are $\lesssim(1+\min(m,p)/b)^2$ relevant paths by intersecting parent cells with the plane neighborhood inside the local packet box. Each path pays at most $C\min(b,p)$ in plane kernel mass by (A16.1) and planar summability. For $b\ge p$ the result follows immediately. Otherwise the cost is $\lesssim\min(m,p)^2 b^{3/2}/m^2\lesssim p m^{1/2}$. This proves (B16.1) including $p=1$.

## Signed products

Use the multiplier $U=Y(C_i)_{\alpha b}$ of joint15, $Z=U-\mathbb EU$. The following replaces the shorter induction of [low16](low16.md):
$$
           |\mathbb E[Z\prod B_j]|\lesssim G\prod (p_j/\lambda)
                                                               \tag{B16.2}
$$
for each fixed finite list in (A16.2). Use the exact polynomial filling rule (A16.3), with gains $g_i=\max(G,m^{-ie/2})$, up through $\lceil l/e\rceil$. A factor of size at least $T$ suffices by perimeter. For smaller factors fill a smallest $p$, arguing by level then list length as in plane16. Here are the charges divided by the ordinary product.

* Merges use $g_{i-1}p/\lambda$. Each singleton residual against the bounded multiplier uses (G16.1) in second norm, ordinary moments on the rest, at cost $\lesssim pG/M$ over all depths. The terminal costs $p d^N$.
* Coefficient stops with the previous level gain cost $\lesssim p g_{i-1}M/\lambda^2$ by the matched estimate and the earlier derivative reserve in plane16. The identity remainder is $\lesssim dG$ times the path kernel, by perimeter on the whole patch. The same remainder for an external partner of size $q\ge p$ costs $\lesssim(p/q)d^j dG$ at depth $j$. Its identity term costs $\lesssim(p/q)d^j$ times the gain of the list of length reduced by two then increased by $j$. Use the current level at smaller length when $j=0$, the preceding level otherwise.
* Multiplier hits cost $\lesssim p/m^2+(m^{1/2}+1)/\lambda$ by the singleton curl of joint15 and (B16.1), after eliminating against the final path kernel. The direct charge is within $G$ because $3l/2\le2$.
* Use the cubic test in (A16.4) with seam spacing $\asymp m^{l/2}$ and local radius $D\asymp m^{l/2+e/2}$. At a point $D^{-1}+D/\lambda+D/m^2+(m^{1/2}+1)/\lambda$ occurs with raw direct insertion. At $l=4/3$ the term $D/m^2$ is still $\le G$ up to constants. Use (B16.1) on the phase derivative, and the monotone bound on the conversion path. The real cost is thus $\lesssim p G M/\lambda^2$ including the exceptional seams and replacement. External partner hits from that local test add $\lesssim p/(q\lambda^2)$ as in plane16.

Each charge is $\lesssim g_i$, since $d\lesssim m^{-e/2}$ and $p\le T$. The empty list is centered. In particular there is no need to assume a signed bound at arbitrarily large depth. At fixed slack choose moments and margins by the finite dependency recursion of plane16. All nonterminal filled lists have sizes below $T$.

## Assembly

Use the complete calculation of low16 at $4/3$ and of one16 at $6/5$, with (B16.2) for coefficient derivatives, the same cubic estimates just given using $U$ at original stops, and (G16.1) for the initial commutator at $6/5$. In particular for the original derivative stops center only after internal color contraction, by equivariance at fixed external color. The ordinary total fourth-norm path charge remains $O(m^2)$ up to logs. The two error bounds are respectively
$$
 \begin{aligned}
 &m^2(G/M+d^N+GM/\lambda^2+M/\lambda^3)+d+(m^2+M)/(m\lambda),\\
 &m^3G/M^2+m^3G/(\lambda M)+m^3G/\lambda^2+m^3/\lambda^3+
             (m^3/\lambda)d^{N-1}+d+(m^2+M)/\lambda^2 .
 \end{aligned}
$$
The first uses $2-3l/2=0$, the second $3-5l/2=0$ at their respective powers. No uncanceled first mass is allowed in the second line. Integrate as in joint15. The massless projected Gaussian obeys the limiting equation exactly. With independent replicas the bounded characteristic errors telescope at linear cost, and resampling only a multiplier would erase the differentiated contractions. The [checks](profiles16.py) examine both thresholds, including failure of the first estimate at six fifths. Physical matching, vacuum uniqueness and the desired positive edge remain open.

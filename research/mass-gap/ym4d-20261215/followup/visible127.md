# VR127. Discard every redraw trap that loses its reflected signal

21 December 2026 UTC. Working argument on [PR127 §§1–4](period127.md) and [SH127 (1)](sharper127.md). Use their phase, event classes and hypotheses on the pure isotropic four-dimensional Wilson SU(2) law, with probability Haar and cost $\beta_m(1-\operatorname{ReTr}U_p/2)$. All returns are under the original phase, with both spatial half-weights, temporal integrations and actual Perron normalization. The redraw sweep is a separate conditional experiment. Independent checks remain open.

## The restricted test

Fix $a>0$, $n=\lceil a m^2\rceil$ and **one fixed positive** physical gap $h$. For each eligible shell event $A$ of probability $p>0$, put its earliest support time at $\lceil mh/2\rceil$ above a site reflection and define
$$
               r_h(A)=\mu(A\cap\theta A)/p .
$$
Use the same declared box and time placement for all levels of a given reading. For each fixed physical box bound $R$ replace the inner infimum of PR127 (3) by the infimum over events satisfying also
$$
                            r_h(A)\ge\delta .                      \tag{1}
$$
Take the $\delta\downarrow0$ limit **after** the cutoff and rare-probability limits and before the infimum over $R$. A common positive lower $c$ in this weaker test still gives the entire edge in SH127 (1) on the rare summand. In particular a positive estimate on events with probability bounded below would not suffice. The test allows the escape to be arbitrarily poor on any sequence with vanishing physical signal.

The same restriction works with PR127's moving upper cutoff $p\le J_m^{-2}$, under its heat and matching hypotheses. In that version take the cutoff limit then $\delta\downarrow0$ for each $R$, without the rare-probability limit. It also works in the separate median argument through $p\le1/2$ with no heat input. Keep the contact with the original spectral question explicit. A very rare mode with long physical persistence and a very small overlap on the bounded readings cannot be discarded by (1).

## A uniform estimate for arbitrary heights

For a real shell mark $f$ take $A_t=\{|f|>t\}$, $p_t=\mu(A_t)$, $t>0$. Use only positive masses. Suppose a measurable set $D$ of levels satisfies $r_h(A_t)<\delta$ throughout. At the stated placement or any later translation define
$$
 u=\operatorname{sgn}(f)\int_D 1_{A_t}\,dt,\qquad g=f-u .
$$
The ordinary transfer is a positive contraction, so no individual reflected return can increase with extra clearance. Then
$$
 \boxed{\quad \|[u]\|^2\le C\delta(1+\log(1/\delta))\,E f^2,
                 \qquad 0<\delta<1/2 .\quad}                        \tag{2}
$$
In fact positivity of the probability measure bounds the absolute value of each signed pairing by the corresponding unsigned one. The latter is at most
$\min(p_t,p_v,\delta\sqrt{p_t p_v})$ for $t,v\in D$, by both marginal bounds and reflection Cauchy on the **unsigned** levels. These arguments use the same translated mark at both ends. For $i\ge0$ let $a_i$ be the Lebesgue length of $D$ where $2^{-i-1}<p_t\le2^{-i}$ and $b_i=2^{-i/2}a_i$. Then
$$
 \sum_i b_i^2\le2 E f^2,\qquad
 \|[u]\|^2\le\sum_{i,j\ge0} b_i b_j\min(2^{-|i-j|/2},\delta).
$$
Indeed integrating $2t$ over any set of length $a_i$ gives at least $a_i^2$. The second bound uses Tonelli on the unsigned integral. Each matrix row sums to $O(\delta(1+\log(1/\delta)))$ by splitting at $2\log_2(1/\delta)$. Use $2b_i b_j\le b_i^2+b_j^2$. No factor involving the number of different heights or the smallest mass appears. Simply integrating the individual reflected norms need not have this property.

## Why the new levels are legitimate

For any $c'<c$, at fixed box size use a diagonal $\delta_m\to_\omega0$ slowly enough that the escape lower $c'$ holds for all levels satisfying (1) in the chosen mass range. More explicitly in the rare version, for each $j$ take $\delta=1/(j+2)$, then an $\epsilon_j>0$ so the inner limiting infimum exceeds $c'$. The full shell support probability is at most $\epsilon_j$ on an $\omega$-large set. Intersect this with the set on which the escape infimum exceeds $c'$, and take the largest $j\le m$ passing all tests through $j$, using an arbitrary default if none pass. The other versions have a predetermined upper mass. A finite number of iterations can use the largest box they need.

Take $D$ to be the levels failing (1) at this threshold. Then $g$ has raw norm at most that of $f$, the same limiting reflected vector by (2), and no larger support probability. Write $G(t)=\int_0^t1_{D^c}(v)\,dv$. We have $|g|=G(|f|)$. For almost every $y$ between zero and the maximum range of $G$, the set $\{|g|>y\}$ agrees with $A_t$ for a retained level $t$. Indeed constant intervals give at most countably many exceptional values, and $G(D)$ has measure zero since $G$ is absolutely continuous with derivative zero a.e. on $D$. Apply this on bounded intervals and take their union. Thus the coarea inequality of PR127 applies directly to $g$. Equivalently integrate the good-level inequalities against $2G(t)G'(t)dt$. This proves the same contraction of squared raw norm after SH127's polynomial, replacing $f$ by $g$ first.

For each launch of the iteration take initial time clearance larger than $h/2$. Such translated generators suffice. If the projection onto any forbidden low interval kills their translates, it kills the original generators by commutation and injectivity of every fixed positive-time operator. Each iteration retains that clearance by SH127's translation and support bound, with the shell padding inside the strict slack. In the rare version apply the same soft threshold after each polynomial. In the median version of PR127 apply the deletion separately to the positive and negative parts after removing failures. They stay disjoint. Their difference is a nondecreasing 1-Lipschitz transform of the original centered variable off failure, with the median mapped to zero. Recenter the compressed difference. To check the norm price, before deleting failures the variance of a 1-Lipschitz transform is no larger, by the independent-pair formula. On failure the old centered value and the median are bounded, so deleting failures changes that estimate by $o(1)$. The discarded parts have vanishing reflected norm, hence also vanishing mean by pairing against the constant. Consequently the recentered difference represents the initial centered vector. Its Dirichlet form dominates the sum for the two disjoint parts. Proceed as in PR127 §4 and SH127. This proves the assertions in all three versions.

## A lower probability cutoff from Wilson dynamics

On [PX114i (2)–(3)](pins114i.md) and [MF114i (2)](minimum114i.md)'s additional inputs, for each fixed $R,h$ set
$$
 W_m=\min\{\beta_m+m^3\beta_m^{17/80}\log^{3/4}\beta_m,\,
                  m^{80/21}\log^{20/21}(2m)\}.
$$
For sufficiently large $m$ these inputs give
$$
                   r_h(A)\le C_{R,h}e^{C_{R,h} W_m}p^{\sigma_{R,h}},
 \qquad \sigma_{R,h}>0 .                                           \tag{3}
$$
At the larger separation admitting a concentric containing box use the pointwise pin comparison with the other event unrestricted, or Hölder at order four against the independent product in PX114i (3). For the latter the joint mass is at most $e^{C W_m}p^{3/2}$ when its term is selected. To reduce to the specified gap interpolate the reflected spectral moment between lag zero, bounded by $p$, and that larger separation. The ratio of lags stays bounded below at fixed $R,h$. This is the same positive-transfer interpolation as MF114i. In particular there is a finite $K_{R,h}$ such that
$$
                         p\le e^{-K_{R,h} W_m}
$$
can be left out completely. At each fixed $\delta$ such events eventually fail (1) uniformly. They need not escape rapidly under the artificial sweep. On MP112's coupling range $W_m=o(\beta_m m^3)$, improving the exponent of the one-sweep price for shells of full order $m^3$ in the **physical** test.

The remaining test at even one fixed $a$ is open. A route to falsification is a family of rare sign-invariant shell events in the intervening window, keeping nonvanishing reflected probability after normalization while becoming nearly absorbing under the symmetric sweep. For (1) with an infimum over growing fixed boxes the visibility threshold may decrease with the box. A static hidden bit can pass any test restricted to common masses. A bit redrawn physically independently between observations has $r_h=p$ and is harmless even for an artificial update which freezes it. These controls are statistical examples, not Wilson realizations. The result uses no physical rate inferred from a redraw count alone.

[Finite tests](visible127.py) check the level-set comparison and a failure of a height-independent bound by the sum of individual norms. No uniform escape estimate, interacting construction or unconditional gap follows.

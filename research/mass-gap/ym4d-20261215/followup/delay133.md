# DL133. Six delayed comparisons on one Wilson cube

21 December 2026 UTC. Same-family working argument. The six comparisons below are **open**. They concern a finite set of periods at each cutoff, with no hypothesis about the heat at longer times. They would imply a bound on every survivor even before the volume limit. A positive edge in the required nontrivial interacting theory is not established.

## 1. Statement and price

Use the ordinary pure isotropic four-dimensional Wilson SU(2) theory with probability Haar and plaquette action $\beta(1-\operatorname{ReTr}U_f/2)$. Choose inverse spacing $m\to\infty$ with $\log(1+\beta_m)=O(\log m)$, as on the inputs of [MP112 (1)–(2)](match112.md). Fix $A>0$. Round $m$ and $A m\log m$ up to multiples of four to obtain $n_0$ and $D$. Set
$$
 n_{j+1}=2n_j+D,\quad 0\le j<6,\qquad
 M=n_6=64 n_0+63 D,\qquad N=2M,\quad V=N^3.
$$
On the **same periodic spatial cube** of side $N$ at every step put
$$
 P=T_N/\|T_N\|,\quad G(n)=\log\operatorname{Tr}P^n,\quad
 x(n)=G(n)/V,\quad x_j=x(n_j).
$$
Use the full gauge projection, time transports and both spatial half weights. No spin or momentum selection. The initial estimate is supplied by [JH132i (1)](joint132i.md) with its short-period and reflection inputs,
$$
 x_0\le w_{\beta_m}/V+C n_0^{-1/11}=O(m^{-1/11}).                  \tag{1}
$$
This is a bound on the density even when the total log trace diverges. The specific test is, for some $A,K>0$ independent of $m$, at all sufficiently fine cutoffs,
$$
 \boxed{\quad x_{j+1}\le K m^{1/32} x_j^2+K m^{-4},\qquad j=0,\ldots,5.\quad} \tag{2}
$$
An earlier successful step does not purport to prove a later one. A failure of (2) is not evidence of gaplessness by itself.

**Conclusion.** Write $\gamma=64/11-63/32-3=299/352$. Then for each $0<g<\gamma/(63A)$, at every sufficiently fine cutoff and **every** periodic cube of side $b\ge N$, the operator norm of its own normalized transfer on the complement of its own vacuum is at most $e^{-g/m}$. Thus for an arbitrary initial centered vector, after any number of steps, the norm falls by a factor at most $e^{-g\lceil mu\rceil/m}$ in a further $\lceil mu\rceil$ steps at fixed physical $u>0$. Tiny weights and multiplicities get no exemption.

Indeed for $p=1/32$ put $r_j=2^j/11-(2^j-1)p$. Then $r_{j+1}=2r_j-p$, $r_6=3+\gamma<4$. Induction gives $x_j=O(m^{-r_j})$. Hence
$$
 S(M;(2M)^3)=e^{G(M)}-1=O(m^{-\gamma}\log^3 m).
$$
Use [HD54 (1), §3](hard54.md) at this cube. The seed is eventually below $1/44$, and the lattice rate $d_m$ from that argument satisfies
$$
 d_m\ge [\gamma\log m-3\log\log m-O(1)]/M .                      \tag{3}
$$
If the seed vanishes, use a positive bound of the displayed order. Since $M/(m\log m)\to63A$, (3) gives the asserted rate.

**Passage to the selected phases.** The cube norm alone would not bound the bulk heat. HD54 §3 gives the stronger $S(q;(2q)^3)\le e^{-q d_m-3.775}$ for every integer $q\ge M$. Use HD54 (2) at $t=u=q$, increasing each spatial side from $2q$ to $b$ in turn, dropping the favorable terms. Each enlargement costs at most $(b-q)/q$ on the log trace. At fixed cutoff and even $q\ge M$ take $b\to\infty$ first. Thus
$$
 a_{\beta_m}(q)=\lim_{b\to\infty} b^{-3}\log\operatorname{Tr}(T_b/\|T_b\|)^q
                  \le q^{-3}e^{-q d_m-3.775}.                         \tag{4}
$$
Now take arbitrarily late $q$ **at this cutoff**. On the phase, information, tail and density inputs of [DB130 (3)](doubling130.md), the entire centered phase has physical edge at least $m d_m$. In particular use a fixed local mark and pitch first, take late periods in that bound, then let the pitch increase. There is no uniform raw height requirement for this fixed-cutoff inference. Pass the resulting norm inequality on each centered Gram combination at fixed physical windows through one common refinement, then complete. This applies also to [CF133 §4](contact133.md) on the selected ergodic phases, without its single-period raw growth condition. An unrelated mixture would retain the exact invariant projections of CF133 (8)–(9). A matching of all the fields to a nontrivial interacting continuum, the quoted inputs and independent verification remain separate.

## 2. How large a failure is required

With power $s$ in (1) and $k$ steps, exponent $p$ in (2), one needs $2^k s-(2^k-1)p>3$. The additive-error exponent may be any fixed number greater than three if $p<3$, by clipping the recurrence at that exponent. The rate numerator is then clipped accordingly. With the additional mixed-vector estimate [RP132](pinned132.md) giving $s=1/10$ in JH132i, **five** steps with $p=1/256$ work. In that case take $M=n_5$, $N=2M$ and replace $63A$ by $31A$.

Conversely, if there is no common positive physical lower bound on these larger finite cubes, some sequence has $G(M)\ge m^{-o(1)}$, by (3)'s seed argument. The same necessity holds if the selected centered limiting edge is zero on the named inputs, passing to a suitable subsequence of the defining refinement. For the six-step test with positive densities put $B_j=x_{j+1}/x_j^2$. Then
$$
 x_6=x_0^{64}\prod_{j=0}^5 B_j^{2^{5-j}},\qquad
 \max_{j<6} B_j\ge m^{31/693-o(1)}                                \tag{5}
$$
there, by (1) and $V=m^{3+o(1)}$. Vanishing of an earlier $x_j$ forces vanishing at $M$ by monotonicity. The same test detects a zero-energy sector on the selected centered space if the other premises permit one.

## 3. Tests with positive terms

One may impose (2) on any **one** of the following arrays $u_j$ instead of $x_j$. It suffices that $u_0=O(m^{-1/11})$, $x_6\le C(u_6+m^{-4})$.

* For $u_j=S(P^{n_j}/\operatorname{Tr}P^{n_j})/V$ use [the positive mask comparison (1)](entropy133.md). Convexity gives $u_0\le 2x(n_0/2)$ by taking the secant from $n_0/2$, so (1) applies again, and $x_6\le u_6$. Equivalently test the averaged conditional mutual information of a single qubit there, including its factor $3q/2$ in that note's notation. Use degree cutoff $J=\lceil m^7\rceil$ under MP112 (2), or any fixed power exceeding the polynomial growth exponent of $1+\beta_m$. Its (4)–(5) give additive error $o(m^{-4})$ uniformly. The reference and preceding links remain exact.
* For the $9V$ ordered link forecasts of [CA133 (1)](cap133.md) take $u_j$ equal to the average of $E_Q D(f\Vert h)$, using $p=n_j/2$ in that note. Then $3u_j\le x_j\le 9u_j$. Test this directly with [the pinned comparison](score133.md) or use the shrinking-cap divergence CA133 (5) with $\delta=m^{-4}$ on its Fisher input. A uniform fixed cap with an exponential comparison cost in $\beta$ need not retain a polynomial margin in (2).

In both cases squaring the mean uses **two independent experiments**, including the choice of location and all history data. Squaring an individual term averages its second moment. This can be much larger if a few terms carry all the information.

## 4. Why delay and why a finite cube

At fixed positive lattice mass $\mu$, even the isotropic nearest-neighbor free scalar after infinite spatial volume has $a(2n)/a(n)^2\sim (\pi n/\sinh\mu)^{3/2}$, as derived in [the control calculation](entropy133.md#5-controls-and-a-doubling-obstruction). This rules out a general argument from a gap to the small-power comparison proposed in [132i §3](sources132i.md). It does not refute that inequality specifically for Wilson. On Wilson itself, [TP65 (2)](pressure65.md) forces $a(q)/a(n)^2\sim 15 n^6/(\pi^2 q^3)$ when $n,q\to\infty$ in its growing short-period window. Thus a bound there with price $K n^p$ would require $q\gtrsim n^{2-p/3}$, excluding any bounded stretch if $p<3$. The finite test above starts outside that window on MP112 (2).

On the proposed finite cube, the same free scalar with lattice gap $\mu=g_*/m$ has $G(n)=\sum_k -\log(1-e^{-nE_k})$, $E_k\ge\mu$. Once $e^{-D\mu}\le1/2$,
$$
 G(2n+D)\le2 e^{-D\mu}\sum_k e^{-2nE_k}
            \le 2 e^{-D\mu}G(n)^2 .
$$
So (2) holds for every $A g_*>3$, since $V=m^{3+o(1)}$. The argument includes the zero momentum of the massive theory. In the massless case delete only the zero oscillator. The first nonzero momentum has $M E_{\min}=2M\operatorname{arsinh}(\sin(\pi/N))\to\pi$, hence $G(M)$ is bounded below away from zero. Its entry $x_0=O(m^{-3})$ follows by summing $-\log(1-e^{-c m |k|/N})$ over integer momentum shells $|k|\ge1$, with $O(|k|^2)$ points per shell, using the radial integral. Thus the massless control must fail (2).

Even a **single** extra binary mode of physical energy $\epsilon_m\to0$ adds $\log(1+e^{-M\epsilon_m/m})\ge\tfrac12 m^{-o(1)}$ to $G(M)$, violating the conclusion of the six bounds while preserving the entry price. Its overlap with a chosen witness can be as small as desired. For instance a weight $p_m$ in a two-point return with a faster rate $g_*$ dominates that return for waits exceeding $\log((1-p_m)/p_m)/(g_*-\epsilon_m)$ when $0<p_m<1/2$. The spatial density at infinite volume would miss the isolated binary mode entirely. The finite test is deliberately stronger than the selected-phase requirement and may also reject states with no local continuum representative.

**Search and decision.** Compared [GA30](activation30.md), [DS52 §5](discrimination52.md), [HD54](hard54.md), [DB75](doubling75.md), [TL122](lifts122.md), [DB130](doubling130.md) and [132i](sources132i.md). A search of main and open PRs for Wilson heat doubling found no matching six-step argument. Jens Langelage, Gernot Münster and Owe Philipsen [arXiv:0805.1163](https://arxiv.org/abs/0805.1163) compare a finite-order strong-coupling expansion with a glueball gas. Such a comparison supplies no estimate for (2). No expansion is used. [Finite controls](delay133.py) exercise the powers, delays, bad scale and hidden-level tests. Next try (2) first at the last step, where the difference between a massless and a gapped finite heat cannot be hidden by the volume normalization. Keep (4)'s spatial-first alternative alive if unobservable global sectors defeat the finite comparison.

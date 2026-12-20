# LR114i. Likelihood moments of separated Wilson records

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument using [SG114i (3)](surface114i.md) 0b5064793, the action estimate of [EN55 §1](entropy55.md) and the exchange in [SW58](swap58.md). Independent verification open.

Use the ordinary four-dimensional isotropic SU(2) Wilson weight $\exp(-\beta\sum h)$, probability Haar, $h(g)=1-\operatorname{Re}g$, quaternion real part. Let $\mu$ be any infinite-volume stationary Wilson Gibbs law with axial site and bond reflection positivity and symmetry as used in EN55, at any $\beta\ge2$. In particular one can take a limit of even periodic four-cubes. For those limits site cuts condition on two fixed planes. For bond cuts on gauge invariants gauge the two seams to identity and expand the crossing exponentials as positive dot-product kernels as in [OA64 §2](outside64.md). Only gauge-invariant tests need the reflections. The exchange itself uses the local conditional rule.

## 1. The full likelihood

Let $X$ be all links of a closed cube of radius $m\ge1$ and $Y$ any record on or outside the surface of the concentric cube of radius $D m$ (both endpoints exterior or on the surface). Write $P$ for their joint law and $Q$ for the product of the true marginals. For every fixed $1<p<\infty$ there are constants $D_p,C_p$ independent of $m,\beta,\mu$ such that for integer $D\ge D_p$,
$$
       \boxed{\qquad
       \left\|\frac{dP}{dQ}\right\|_{L^p(Q)}
                 \le \exp(C_p m^4).
       \qquad}                                                     \tag{1}
$$
In particular at arbitrarily large inverse coupling the log cost is bounded in terms of the box alone. The bound applies also after separate measurable functions of the records. It does not estimate a supremum over exterior pins.

For every finite plaquette set $S$, use
$$
 \log E_\mu e^{(\beta/12)\sum_{a\in S}h_a}\le C |S| .                \tag{2}
$$
Here are details of the needed action input. For one orientation on an even periodic cube of side $n$, halve the coefficient on a specified subset in that orientation. Along a direction of its faces the successive crossing kernels are positive by the tensor series for each link and the commuting gauge projection between equal spatial half weights. In a transverse direction use instead the positive factors $T^{1/2}M_jT^{1/2}$ with the unchanged positive transfer and a layer multiplier. These operators are trace class on the finite row by their continuous Gram expansions, or by two half powers in the latter case. Trace Hölder repeats one layer at a time, as in [EN55 (2)](entropy55.md), so the log ratio costs at most the fraction of changed faces in that orientation times $\log(Z(\beta/2)/Z(\beta))$. Repetition in each new axis preserves the preceding repetitions. With $V=n^4$ the last log is at most $CV+C\log\beta$. Indeed the lower integral follows by gauging a tree and restricting $3V+1$ other links to identity caps of radius $\beta^{-1/2}$. For the upper retain $3V-3$ independent Haar faces as in [RC55 §3](rare55.md). To see the count in dimension $d$, condition on nonwrapping normal links and the base layer, expose every higher tangential layer by its mixed plaquettes, then expose the normal wrap links along a spanning tree of the base by wrap squares leaving one root, and recurse on the base. This adds $(d-1)(n-1)n^{d-1}+n^{d-1}-1$ to the base count. Each exposure integrates a fresh Haar variable in reverse order, at cost $O(\beta^{-3/2})$. For periodic limits pass at fixed $\beta$. For the stated infinite laws repeatedly double the pattern across site cuts in face directions and bond cuts transversely, with base coordinates $j\mapsto2l-1-j$ for a block ending at $l-1$. Reflection Cauchy with 1 bounds the squared expectation by the doubled one. Compare the large block of side $N$ with a torus of side $N+2$ by the local Gibbs rule, losing $O_\beta(N^3)$ in log from boundary faces. Divide by the number of copies and let $N$ grow at fixed $\beta$. Finally use Hölder on six orientations to obtain (2).

### Charge the action under the tested event

Take an arbitrary measurable set $A$ of **pairs**, with $u=P(A)>0$. Draw one field conditional on $(X,Y)\in A$ and one independent ordinary field. Denote expectation by $E_A$. At an annulus of radii $r,R=r+4\lfloor r/100\rfloor$ between the two records write $z_i,y_i$ for its inner and outer surface links on copy $i$. Then
$$
 \frac{Q(A)}{u}
  =E_A\,\frac{K(y_1,z_2)K(y_2,z_1)}
              {K(y_1,z_1)K(y_2,z_2)}.                            \tag{3}
$$
Indeed condition on both exteriors, integrate out the two open annuli and interchange the two closed interiors. Their product weights, including pure surface weights, stay unchanged. The two conditional normalizers depend only on the exteriors. The tested pair becomes an independent pair. This proves (3) for general pair events, including a likelihood threshold. No conditional independence across one of the individual spatial faces has been assumed.

Let $S_l$ consist of the surface faces of **all** integer radii in $[l,2l)$, and take $l\ge 200$. Use SG114i (3) in (3), canceling the two identical Haar powers. Take logs and Jensen first, then average over $l\le r\le\lfloor3l/2\rfloor$. Each surface occurs at most twice because $R(r)$ is strictly increasing. The same two sampled laws apply at all these radii. Thus
$$
 \log\frac{u}{Q(A)}
 \le C l^4+C\beta E_A\sum_{i=1}^2\sum_{a\in S_l} h_a^{(i)} .       \tag{4}
$$
The initial factor $r$ in front of surface action has been paid by the number of radii. Now average (4) over $k$ bands with $l=256m\,2^j$, $0\le j<k$, taking $D\ge256\cdot 2^k$. The sets of faces are disjoint and their union has size $O_k(m^4)$. Under the conditioning, (2) and Jensen cost at most $C|\bigcup S_l|+C\log(1/u)$ for the expected total scaled action of both fields. The surprise of the event is charged **once**. Hence
$$
 \log\frac{u}{Q(A)}\le C_k m^4+\frac{C}{k}\log(1/u),\qquad
 P(A)\le e^{C_k m^4}Q(A)^{1/(1+C/k)} .                            \tag{5}
$$
Choose $k$ with $k/C>p-1$. Then $P\ll Q$ and on $A=\{dP/dQ>t\}$, $Q(A)\le u/t$ gives $u\le e^{C'_k m^4} t^{-k/C}$. Integrate this tail against $(p-1)t^{p-2}$ above 1 under $P$ to prove (1). A second use of the original event probability per band would have forfeited the free choice of $p$.

## 2. All fixed positive gaps

Take any gauge-invariant event of probability $a$ in a future box of widths at most $A m$ in all directions, $A$ fixed. Reflect across an empty time gap $n\ge b m$, $b>0$ fixed. Let $u_n$ denote the joint probability of the event and its reflected copy. For constants $C,\sigma>0$ depending only on $A,b$,
$$
                    u_n/a\le\min(1,e^{C m^4} a^\sigma)
                         \qquad (a>0).                            \tag{6}
$$
Indeed choose a fixed integer $T>b$ large enough that (1) with $p=4$ applies at $N=T m$, with a containing cube of radius $O_A(m)$ (one may use $\lceil A+2\rceil m$). Hölder gives $u_N\le e^{C_A m^4}a^{3/2}$. The reflected pairing is a moment of the positive time contraction by site and bond positivity. Explicitly, positive-time translation by one is symmetric on the reflection form, contractive by iterated reflection Cauchy with the raw norm bound, and positive by bond reflection. Thus $u_0\le a$, $u_n$ decreases and for $0<n<N$,
$$
                        u_n\le a^{1-n/N}u_N^{n/N}.
$$
Use the same containing cube with the start of the event at time zero. A later start only increases the gap. This proves (6) with $\sigma=b/(2T)$. In the notation of [CR60 §2](critic60.md) even a single artificial lag has vanishing return uniformly on $a\le e^{-K m^4}$ for $m\to\infty$ and sufficiently large fixed $K$. Every larger integer lag has the same bound by positivity and contraction of the artificial transition.

## 3. Truncating in reflected norm

For a gauge-invariant complex local reading $F$ on the same box with $E|F|^2\le1$, set $F_H=F1_{\{|F|\le H\}}$, $H\ge1$. With $R$ the time contraction in §2,
$$
            \|R^{n/2}[F-F_H]\|^2\le C e^{C m^4}H^{-2\sigma}.       \tag{7}
$$
Use dyadic levels $2^j H<|F|\le2^{j+1}H$ for $j\ge0$. Their probabilities are at most $(2^j H)^{-2}$. The squared reflected norm of each discarded piece after the gap is at most $(2^{j+1}H)^2$ times its own reflected joint probability, by the ordinary integral. Apply (6), sum the **norms** geometrically and use raw convergence. Centering the difference can only reduce this norm. A buffer $n/2$ in the support suffices for the same estimate at zero further wait, by translation.

The earlier worst-case bound of SW58 can be cheaper when $m$ is large compared with $\beta^{1/4}$. The result here does not use that bound and leaves a growing interval of probabilities to test at a general last crossing. In particular $m^4$ in (6) is still too large for CR60's full order of limits. The next argument handles this interval at a short scaling.

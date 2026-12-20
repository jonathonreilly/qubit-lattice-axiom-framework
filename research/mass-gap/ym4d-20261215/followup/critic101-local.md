# CL101. A finite-range spatial weight with one slow SU(2) sector

20 December 2026 UTC. Same-family working argument on [CR101](critic101.md), [NL99](control99.md), [ES100](entropy100.md) and [CP100](period100.md), from 843ec5851. Independent review open. No framework premises. **The spatial plaquette action is changed.** This is a test of the redraw interface, with no inference about the spectrum of ordinary isotropic Wilson theory.

## 1. Result

Keep the spatial torus, all SU(2) links with probability Haar, every temporal Wilson face at a sufficiently large **fixed** $\beta$, all vertex gauge projections and the Gaussian readings of [OC99 §1](opposite99.md). Let $s=4l$, $l\ge8$, $V=s^3$, $N=l^3$. In each spatial cube of side four take the unit plaquette in directions 1 and 2 at its lower corner. These $N$ active plaquettes are vertex-disjoint. Write $a_i$ for the half trace of their holonomies, indexed by $i$ on the side-$l$ torus. The **whole** new spatial weight of one row is
$$
  w=\exp\left\{M\sum_i a_i^2+K\sum_{i\sim j}a_i a_j\right\},            \tag{1}
$$
with undirected nearest neighbors on the coarse torus. Suitable finite $M,K$ are fixed once at this $\beta$. The weight is smooth, strictly positive, gauge invariant and of fixed finite range. It is periodic under translations by four and anisotropic. All other spatial edges remain dynamical under the original temporal faces.

For this model the normalized transfer $R=T/\|T\|$ satisfies, at **all** integer $b\ge6$,
$$
 \left|h_b-\log 2\right|\le C_\beta V b\big(e^{-c_\beta b}+e^{-10N}\big),
 \qquad h_b=\log\operatorname{Tr}R^b,\qquad c_\beta>0.                 \tag{2}
$$
In particular there is a single slowly decaying nonvacuum line. The comparison between the two costs in [CR101 (1)](critic101.md) fails for all sufficiently small fixed $u>0$ on a sequence of finite sizes, and also for exponentially small $u$ on a logarithmic aspect. There is no disproof here of a comparison with unspecified vanishing error density after space first.

## 2. Exact temporal convolution, with the twist retained

Write $T=w^{1/2} C P w^{1/2}$ where $C$ is the product of temporal convolution kernels $\exp[\beta(x_e\cdot y_e-1)]$, $P$ averages the row vertex gauges. These commute with $P$, and $T$ is positive semidefinite, trace class with strictly positive kernel by the same expansion as [NL99 §1](control99.md). In the trace of the $b$th power there is just **one** remaining average over a common gauge twist at the last crossing. Fix that twist before doing integrations. The active edge groups consist of four edges each. The other groups are single spectator edges.

For the active group with product Haar $dx$ and four-edge convolution $C_4$, let $\xi$ be the distribution of the half trace and $\nu_a$ the conditional law of the four links at half trace $a$. This is the invariant probability on a single vertex-gauge orbit. Indeed gauging a spanning path to identity leaves just a holonomy up to conjugation, characterized by its real part. The orbit measure can also be constructed at the endpoints $\pm1$ by gauging the representative with three identities and the last entry $a+\mathbf i\sqrt{1-a^2}$ in the loop orientation. Thus
$$
 k(a,a')=\int C_4(x,y)\,d\nu_a(x)\,d\nu_{a'}(y)
$$
is continuous and strictly positive. The integrand averaged in either variable alone gives that same value on the other orbit by transitivity. Flipping a distinguished edge by $-1$ in both rows gives $k(-a,-a')=k(a,a')$. For a spectator the orbit is the full group and its one-edge average is a constant $k_0$.

Conditional on the real traces at all times, normalize each orbital transition by $k$ or $k_0$. This applies also at the final twisted crossing. Each resulting density between consecutive orbit probabilities integrates to one in each argument and lies between $e^{-8\beta}$ and $e^{8\beta}$. Therefore the cyclic integral of one group lies in $\exp[\pm C_\beta e^{-c_\beta b}]$ uniformly in traces and twist. To see this, subtract the constant kernel of mass $\epsilon=e^{-8\beta}$ at each step and normalize by $1-\epsilon$. The residual kernels are doubly stochastic with bounded densities. Any composition containing the constant kernel has constant density one after normalization. The composition of residual kernels has uniformly bounded density by averaging the last one. Thus the full kernel differs from one pointwise by at most $C_\beta(1-\epsilon)^b$. For small $b$ use its positive lower bound $\epsilon$ to take logs. This argument also works with the global sign flip inserted in the trace. In that case the last comparison uses $k(a,-a')$ and the flip maps the target orbit to the required one.

There are $3V-4N$ spectators. At each fixed twist the group integrals factor once all the real traces are specified, even when different groups use the same vertex twist. The uniform bounds survive the final twist average. With $Z_b^{\rm sc}$ the scalar partition with spatial weight (1), vertex reference $\xi$, and temporal weight $k$, this proves
$$
 \log\operatorname{Tr}T^b
   =b(3V-4N)\log k_0 + \log Z_b^{\rm sc}
                    + O_\beta(V e^{-c_\beta b}).                     \tag{3}
$$
The analogous formula holds with the flip and the corresponding time twist of the scalar partition. There is no claim of independence under the integrated twist.

## 3. A scalar expansion at finite couplings

Choose $\beta$ so large that $k(1,-1)/k(1,1)<e^{-45}$. Indeed if the holonomies are opposite central elements, the sum of the four chords between corresponding edges is at least two, by telescoping. Their temporal action is at least $1/2$ by Cauchy, so $k(1,-1)\le e^{-\beta/2}$. For $k(1,1)$ keep the first orbit representative fixed and generate the second by four independent vertex gauges within chord $\beta^{-1/2}$ of identity. Haar ball volume is bounded below by a constant times radius cubed, by the three-sphere measure. This gives $k(1,1)\ge c\beta^{-6}$.

Write $a=\sigma v$ with $\sigma\in\{-1,1\}$ fair and $v\in[0,1]$ independent before interactions. The holonomy is Haar, so the real part has density proportional to $\sqrt{1-a^2}$. Absorb $e^{M v^2}$ into a normalized law $\mu_M$, recording its integral as a one-site factor. Divide every spatial bond by $e^K$, every temporal bond by $k(1,1)$. For either bond type write $1+f_e(v,v')$ for the equal-sign normalized interaction and $g_e(v,v')$ for its opposite-sign version. These functions are continuous and $f_e(1,1)=0$. Take $K=24$, so $g_e(1,1)<e^{-45}$ on both types. Since $\mu_M\to\delta_1$ weakly as $M\to\infty$, choose a fixed finite $M$ so that all $f_e,g_e$ have $L^{15}(\mu_M\otimes\mu_M)$ norms at most $\eta=e^{-40}$. For any product on distinct bonds of their respective $f_e$ or $g_e$ the absolute expectation under the independent $v$ laws is at most $\eta$ to the number of bonds. Indeed the bond graph has vertex degree eight, so its edges can be greedily colored by 15 matchings. Use Hölder on the colors and independence within each matching.

As in CR101 §2, the set $D$ of negative bonds is flat (even on each elementary square), and its four parities $p(D)$ around the coordinate circles specify the twist. For each fixed parity every such set has two corresponding sign arrays with that twist. Expand the equal-sign factors, selecting a set $F$ of bonds disjoint from $D$ where $f_e$ is used. For any character $\chi$ of $\{0,1\}^4$ introduce
$$
 \Xi_\chi(z)=\sum_{D\text{ flat},\ F\cap D=\varnothing}
 z^{|D|+|F|}\chi(p(D))\,
 E\left[\prod_{e\in D}g_e\prod_{e\in F}f_e\right].                    \tag{4}
$$
At $z=1$, the average over the 16 characters selects zero parity. Thus
$$
 Z_b^{\rm sc}=2\exp(b A_N)\,\frac1{16}\sum_\chi\Xi_\chi(1),            \tag{5}
$$
where $A_N$ is the sum per time of logs of the removed site and bond constants, **minus** $N\log2$ for the fair signs. For the time twist multiply each summand by $\chi(p_t)$, with $p_t$ nonzero only in time. The factors $f_e$ may have either sign, so a positive contour probability argument would not suffice here.

### Uniform log estimates

Join bonds sharing a square or a vertex. The degree is at most $18+14=32$. The weights in (4) factor on the connected components of the selected support $D\cup F$. Indeed the flat constraint holds separately, parities add, and the $v$ variables used by different components are disjoint. Restrict allowed supports to any subset of the edges while testing all squares as before. On $|z|\le e^{10}$ the deletion ratios of each such gas differ from one by less than $1/20$. The induction of CR101 §2 applies with absolute sum bounded by
$$
 \sum_{j\ge1}32^{2(j-1)}
       \left[2\eta e^{10}(20/19)^{33}\right]^j<1/20 .
$$
There are at most $2^j$ assignments of a connected support to $D,F$, and its closed neighborhood uses at most $33j$ edges. This proves nonvanishing and gives $|\log\Xi_\chi|\le4Nb$ on the disk, with the branch at zero. On the real interval through one the partition is positive by continuity.

Only degrees $\ge m=\min(N,bl^2)$ can distinguish the characters, since lower degrees have zero winding. Cauchy thus gives
$$
 \big|\log\Xi_\chi(1)-\log\Xi_{1}(1)\big|\le C Nb e^{-10m},             \tag{6}
$$
where $1$ denotes the trivial character. For that character the coefficients of $b^{-1}\log\Xi_1$ of degrees $j<b/3$ are independent of $b$. The rooted monomial proof of CR101 applies verbatim with the new adjacency. Adjacent bond bases still differ by at most one in time, and all local expectations in a connected lifted support use the same independent amplitude laws. Consequently for a number $p_N$ independent of $b$,
$$
       |\log\Xi_1(1)-b p_N|\le C Nb e^{-10 b/3}.
$$
Use (6) in the **positive** average (5). Together with (3) this gives some $a_N$ independent of $b$ and, reducing $c_\beta$ if needed,
$$
     |\log\operatorname{Tr}T^b-b a_N-\log 2|
        \le C_\beta V b (e^{-c_\beta b}+e^{-10N}).
$$
At fixed side divide by $b$ and let $b\to\infty$ to see $|\log\|T\|-a_N|\le C_\beta V e^{-10N}$. Subtract the actual norm pressure to obtain (2). This allows the winding term to grow linearly in time at fixed volume.

## 4. What the redraw misses

For even $l$ take $B=N$, then $2N$. As in CR101 §3 the ratio of the two excited traces gives
$$
     -\log r_1\le C_\beta N e^{-c'_\beta N},\qquad
     -\log r_2\ge c'_\beta-o(1),\qquad c'_\beta=\min(c_\beta,10)>0 .
$$
The sign flip of one specified edge of each active plaquette commutes with the transfer and vertex projection. Its normalized trace at $b=N$ is $O_\beta(N^2 e^{-10N})$ by cancellation in (5) with the time twist, using (6) and the multiplicative estimate (3). Thus the slow line is odd, since the top vector is even by positivity. The normalized survival of that line at increment $j$ is $r_1^j$ after any prior wait.

Write $J(u)$ for the independent redraw integral and $K_{\rm sh}(u)$ for the shared-neighbor integral as in CR101 §1. The all-seam argument of ES100 §5 still holds because (1) is a gauge-invariant row weight, split into its square roots as in NL99. There are $3V$ unit-quaternion links at the start. With $l_0=\lfloor B/4\rfloor$, use (1) of CR101 with $4N$ replaced in the tilt cost by $12V$, as $|A|^2\le12V$. Then
$$
   J(u)\ge 4(1-u/\beta)e^{-12Vu}h_B,\qquad
   K_{\rm sh}(u)\le 8(h_{l_0}-h_B)/(B/2-l_0).
$$
At $B=N=V/64$, $K_{\rm sh}\le C_\beta V e^{-c'_\beta N/4}$ after absorbing the integer rounding. Thus at each fixed $0<u<c'_\beta/3072$ the ratio to $J(u)$ tends to zero. At even $B\sim C_*\log s$ with $C_*>12/c'_\beta$ and $u=e^{-\alpha B}$ with $\alpha C_*>3$, the shared cost vanishes but $J(u)\ge4\log 2-o(1)$. This is a single collective sector at fixed coupling. The estimates do not imply an extensive residual after the spatial limit. They do not exclude a theory-specific bound using the isotropic Wilson spatial action or supply a matched continuum example.

## Inputs

[NL99 §§1–3](control99.md) provided the temporal convolution and twist comparison, with a nonlocal spatial label. [CR101 §2](critic101.md) gives the deletion and coefficient arguments and its search record. Further default-branch and open PR searches for plaquette and double well found no match. Literature searches for fundamental and adjoint SU(2) plaquette actions led to [Giuseppe Burgio and Hugo Reinhardt, §II](https://arxiv.org/pdf/1412.1762#page=7). That model differs from (1). No result on its phases is used. No priority claim. [Finite controls](critic101-local.py) and [output](CRITIC101-LOCAL.txt) test sign twisting and signed projection on a discrete amplitude law. The SU(2) orbital and limiting arguments require separate review.

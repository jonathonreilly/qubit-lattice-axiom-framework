# DB130. Counting low energy states of the normalized Wilson transfer

21 December 2026 UTC. OpenAI, GPT-6.3-Astra/max, same-family working proof. Use the ordinary isotropic pure four-dimensional Wilson SU(2) transfer of [TP65 §1](pressure65.md) with probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, temporal integrations, both spatial half weights and the full invariant space. No independent check or empirical premise. The sufficient upper on the number of states below remains open.

## 1. From pressure to the count, in both directions

At fixed $0<\beta<\infty$ let $P_N$ be the transfer on a periodic spatial cube divided by **its own** Perron value, $V=N^3$, $E_i=-\log\lambda_i(P_N)$ with multiplicities, zero eigenvalues omitted. Set
$$
 \begin{split}
 a(n)&=\lim_{N\to\infty}V^{-1}\log\operatorname{Tr}P_N^n,\quad
 L(x)=\inf_{n\ge4,\ n\ {\rm even}}\{a(n)+nx\},\\
 s_N(x)&=V^{-1}\log\#\{i:E_i\le Vx\},\qquad
 s_-(x)=\liminf_N s_N(x),\quad s_+(x)=\limsup_N s_N(x).
 \end{split}
$$
Take even spatial sides. If $a(4)>0$ and $a(n)\to0$, then for every sufficiently small $x>0$,
$$
                  L(x)-2x\ \le\ s_-(x)\ \le\ s_+(x)\ \le\ L(x).       \tag{1}
$$
The upper is the elementary trace bound in [UC129i §4](uniform129i.md). The lower retains the finite spatial gauge projections. Using it at $x\downarrow0$ requires taking $N\to\infty$ first. The additive term permits using only integer time tori.

**Open boxes.** Take a spatial cube of $b^3$ vertices with only internal edges and plaquettes, keeping the entire time circle and all its time links. Denote its normalized log heat per spatial vertex at real $t\ge4$ by $a_b^o(t)$. At each fixed even $n$, $a_b^o(n)\to a(n)$. Indeed deleting wrap faces changes log partition per spacetime vertex by at most $C\beta/b$. Unused links integrate to one. The same applies after dividing by duration and taking duration to infinity to compare log tops. This uses the pressure limits in TP65 §1. The normalized spectral sums on open boxes are finite, and their derivatives of orders one and two at $t\ge4$ exist by the finite Hilbert–Schmidt norm of the one-step kernel. In particular $a_b^o$ is decreasing and convex.

**The comparison of subspaces.** Partition the vertices of the large torus into $k=\lfloor N/b\rfloor^3$ full boxes and leftover singletons. On every other spatial edge, meaning edges outside the open boxes, use the constant function. Products of open-box invariant functions so extended are invariant under all large-torus vertex gauges. First remove only spatial plaquettes outside the open boxes. Write $\widetilde T$ for that transfer and $D$ for multiplication by the removed spatial half weight. Then $T_N=D\widetilde T D$ with
$$
 e^{-C\beta V(1/b+b/N)}\le D\le1.
$$
Indeed the omitted spatial plaquettes touch the $O(V/b)$ internal cutting layers or the $O(bN^2)$ remainder. In temporal gauge the remaining transfer is a tensor product of open spatial half weights and link convolutions with the vertex gauge projection. On the product functions the projection acts as identity. Each unused edge contributes the constant convolution eigenvalue $\kappa=\int e^{-\beta(1-\operatorname{ReTr}U/2)}\,dU$. If there are $q$ unused edges, all eigenvalues in this subspace are the open products times $\kappa^q$. Moreover $\|\widetilde T\|=\kappa^q\|T_b^o\|^k$. For the upper, drop the commuting gauge projection and use the tensor product norm. The unprojected open operator has a strictly positive continuous kernel, so its simple positive top vector is invariant under the commuting vertex gauges and realizes the projected norm. The same holds on a single unused edge.

For a product subspace with summed normalized energies at most $B$, test its image under $D^{-1}$. Rayleigh quotients for $P_N$ there are at least
$$
             \exp[-B-C'\beta V(1/b+b/N)],
$$
since $\|T_N\|\le\|\widetilde T\|$. The min-max principle preserves the dimension. This is a comparison of counts with a surface shift in total energy. It makes no claim of small variation distance between the two field laws.

**Filling the energy budget.** Fix even $n_*>4$ with $a(n_*)<a(4)/2$. For large $b$ the mean open energy density $-(a_b^o)'(4)$ is bounded below by a positive constant by the secant. Fix $x$ below that constant and $0<y<x$. For all sufficiently large $b$, the minimum
$$
             L_b^o(y)=\inf_{t\ge4}\{a_b^o(t)+ty\}
$$
is attained at $t>4$ and the mean density under weights proportional to $e^{-tE_i^o}$ is $y$. Here $E_i^o$ uses the open box's own top. Take $k$ independent such indices, first holding $b$ fixed. The weak law puts probability tending to one in summed density $[y-\epsilon,y+\epsilon]$ per full-box vertex. Each tuple there has probability at most $\exp[-k b^3(L_b^o(y)-t\epsilon)]$. Choose $b$ large enough that $C'\beta/b<(x-y)/3$ and then take $\epsilon<(x-y)/3$. The subspace comparison and $kb^3/V\to1$ give $s_-(x)\ge L_b^o(y)$ after $N\to\infty$ and $\epsilon\downarrow0$. The minimizing $t$ is bounded by $4+a_b^o(4)/y$. Rounding up to an even integer increases the linear term by at most $2y$ and decreases the heat. Only finitely many even periods are needed for these fixed $y$. Therefore $\liminf_b L_b^o(y)\ge L(y)-2y$. Let $y\uparrow x$ using continuity of the finite concave function $L$ on $(0,\infty)$. This proves (1).

## 2. What the physical matching requires

Use extended reciprocals. Write
$$
 \rho_\beta=\limsup_{n\to\infty,\ n\ {\rm even}}\frac{-\log a(n)}{n},\qquad
 C_\beta=\liminf_{x\downarrow0}\frac{s_-(x)}{x\log(1/x)}
        =\liminf_{x\downarrow0}\frac{s_+(x)}{x\log(1/x)} .
$$
Then
$$
                        C_\beta=1/\rho_\beta .                         \tag{2}
$$
For positive $a(n)$ use (1) at $x=a(n)$ along periods approaching the upper rate. This gives $C_\beta\le1/\rho_\beta$ when $\rho_\beta>0$. Conversely for $r>\rho_\beta$ one has $a(n)\ge e^{-rn}$ at every sufficiently large even period. Minimizing $e^{-rt}+tx$ over real $t$ gives $(x/r)(1+\log(r/x))$ for small $x$. The finitely many earlier positive values exceed that. Apply (1) and decrease $r$. If $a(n_0)=0$, the count upper alone gives $C_\beta=0$, agreeing with $\rho_\beta=+\infty$. For late decay use UC129i on its premises. The large-$\beta$ positivity also follows on the inputs of [HD66 (1)](drop66.md).

On the phase, information and tail premises of [MP112](match112.md), [TL124 (1)](lifts124.md), [ET54 (1)](tail54.md) and [CR62 §1](critic62.md) the centered phase edge in physical units is **at least** $m\rho_\beta$. Here is the fixed-cutoff argument so that the order of the two subsequences is explicit. For a bounded local centered mark $F$, use CR62's grid at a fixed pitch $4l$ exceeding its widths with gap $u=n/2$. Send auxiliary side $N$ to infinity first at fixed $l,n$. TL124 bounds the array information by $\log\operatorname{Tr}P_N^n+(2u+w)d_N$ for mark width $w$, with $d_N/N^3\to0$. The pitch of the array need not exceed the time gap. Thus for $H=-m\log R_\mu$ the same binary chain gives, up to a constant depending on $F$,
$$
 \|1_{[0,E]}(H)[F]\|
 \le\|E_\mu(F\mid\mathcal B_l)\|_2+
          C_F(l^3e^{nE/m}a(n))^{1/4}.                              \tag{3}
$$
Choose the periods approaching the upper rate, with $E<m\rho_\beta$, then take $l\to\infty$ at this cutoff. The first term vanishes by ET54. Bounded local marks are dense. The resulting norm bound holds on the entire centered phase space, uniformly after any prior wait. Hence along a common fixed-window refinement of these phases the edge is at least $\liminf_m m/C_{\beta_m}$. One passes the inequality on each centered Gram pairing before closure. No estimate on the speed of convergence in (1) across different cutoffs is required. This does not identify every torus state with a local state.

In particular, to prove a physical edge at least $g>0$ it suffices to show, at each sufficiently fine cutoff, on **some** $x\downarrow0$,
$$
        s_-(x)\le (m/g+o_m(m))\,x\log(1/x).                         \tag{4}
$$
The error may be replaced by any uniform upper on the excess coefficient that is $o(m)$ along refinement. One favorable sequence of energy densities per cutoff suffices, however small they must be. The count includes all multiplicities, and the finite spatial sides for a liminf may depend on $x$.

In the reverse direction let the MP112 moving mark have norm at most $M$ and time-four minus time-eight return at least $\Delta>0$ at every selected cutoff. Put
$$
             E_+=-\tfrac14\log\big[(1-\sqrt{1-4\Delta/M^2})/2\big].
$$
The spectral theorem applied to $z-z^2$, $z=e^{-4H}$, forces $m\rho_{\beta_m}\le E_+$. This rules out an eventually zero heat on this calibration even without HD66. Equations (1)–(3) give
$$
      \liminf_{x\downarrow0}\frac{s_-(x)}{x\log(1/x)}\ge m/E_+ .     \tag{5}
$$
This lower applies down to arbitrarily small energy densities, separately at every matched cutoff. It does not bound the energy of an individual state from below.

## 3. The integrated doubling constraint

If $a(2p)\le K_\beta p^r a(p)^2$ along every $p=2^j n$ starting at an even $n$, put $b=2^rK_\beta n^r a(n)$, with $K_\beta>0$. Then
$$
       a(2^j n)\le a(n)\,2^{-rj}b^{2^j-1},\qquad
       \rho_\beta\ge-\log(b)/n,\qquad
       b\ge e^{-E_+ n/m}\quad\text{on MP112}.                      \tag{6}
$$
The first inequality is iteration and the last uses (3) and motion. In particular a strict margin $b\le e^{-\lambda}$ can only occur at $n\ge\lambda m/E_+$, and would suffice for the full phase rate $m\lambda/n$. The bound tests the **integrated** period ratio after the spatial limit. A finite set of successful doubles cannot justify the iteration.

For an alternative to comparing the same two sewings at every step, it suffices by (2)–(4) to upper bound the count on selected energy-density windows. For example, a useful target is an upper by $\exp[V A m x\log(1/x)]$ for some absolute $A$, on unbounded sides at each of a sequence $x\downarrow0$. Inequality (5) excludes $A<1/E_+$. The open-box argument gives the lower direction. Reversing it by deleting spatial plaquettes leaves representations on cut edges and a changed gauge constraint at their endpoints. Even a surface error in energy must be $o(xV)$ if used as $x\downarrow0$.

## 4. Scope and checks

For independent binary excitations of energy $g/m$, with one per spatial site, $a(n)=\log(1+e^{-gn/m})$ and the small-$x$ counting entropy is binary entropy at $mx/g$, by binomial counting. Thus $C_\beta=m/g$. A free zero-deleted massless gas with linear dispersion has $a(n)\asymp n^{-3}$ by integrating the logarithm over a three-dimensional momentum ball and rescaling, so the reciprocal rate is infinite. A single extra independent binary mode of arbitrarily small energy adds at most $\log 2$ to total log heat and log count at nonnegative thresholds. It can defeat every uniform norm estimate after waiting. The visibility assumptions of (3) are essential. Neither the needed upper (4), vacuum selection for mixtures nor identification with the full interacting continuum follows.

[Finite tests](doubling130.py) check the count, rounding, product transfer and doubling directions. No uniform estimate is inferred. For comparison [Tarun Grover, arXiv:2611.07400](https://arxiv.org/abs/2611.07400), [§§II–III, equations (2)–(3) and (14)](https://arxiv.cnoctave.top/pdf/2611.07400#page=3), uses normalized squares of discrete Gibbs weights and successive axial finite-box purities. For weights $w_i$ the purity loss after squaring is $2\sum_{i<j}w_i^2w_j^2/(\sum_i w_i^2)^2$. This is at most the old loss squared divided by twice the old purity squared. That step alone supplies no bound on (6) when the original purity vanishes exponentially in volume. No result there is imported here.

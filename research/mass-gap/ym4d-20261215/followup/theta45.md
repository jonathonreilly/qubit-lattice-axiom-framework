# TH45. Charging a twist to the ordinary neutral heat

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta45. Same-family exploratory argument on the supplied Wilson dynamics and the branch estimates cited below. At the ordinary crossing this removes the logarithmic restriction in [CS43 §4](seed43.md) up to a power range. Under a separate small-heat hypothesis it strengthens the area coefficient of [TH44](theta44.md). Neither is a physical gap proof.

## 1. The pressure comparison

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, half trace, action $\beta\sum_p(1-\operatorname{Re}P_p)$, $\beta\to\infty$. Fix the coupling when changing periods. On the even spatial box $B=(x,r,r)$ take infinite time first for the stationary law $\pi$. Use the physical transfer $R$ normalized by its ordinary Perron value $\lambda_B$, and define
$$
 H_0(t)=\operatorname{Tr}\Pi_0 R^t,\quad
 M(t)=\operatorname{Tr}R^t,\quad
 q(x,t,r,r)=W_{xt}/W
$$
on the indicated periods. Here $W_{xt}$ has one center twist in the plane of the first two listed axes, so $W_{xt}/\lambda_B^t=\operatorname{Tr} S_x R^t$ with the flat spatial flip $S_x$. Use [LC43 §1](liftcheck43.md) for these identities, including $M(t)\le 8H_0(t)$. The $\Pi_0$ space includes the ordinary vacuum and can contain nonlocal windings.

Write $L=\log(2\beta)$. Suppose $r\to\infty$, $r\le x\le\beta^2$, $4\le t\le\beta^2$ even. Fix $0<\gamma<1/4$, and put
$$
 w=\lfloor\min(r/16,\beta^{1-\gamma})\rfloor,\qquad K=x/w.
$$
For any $\rho\to\infty$ satisfying
$$
 \rho\le r,\qquad K L^4/\beta=o(1),\qquad
       \rho t K L^3/(\beta r)=o(1),
$$
we obtain for all sufficiently large parameters
$$
 \boxed{\quad q(x,t,r,r)
  \le C\left[H_0(t)-1+e^{-c\rho} H_0(t/2)\right].\quad}           \tag{1}
$$
The constants $c,C>0$ can be taken absolute after the sequence-dependent threshold. The estimate uses **one** ordinary stationary law and **one** twisted time period. Separate trial lower bounds in seven characters, even with a polynomial loss tending to zero, would leave a polynomial error floor.

### Consequence at the crossing

Take [CS43 §§1,4](seed43.md) with $q_m\ge q_{\rm low}>0$ and $z\in(0,2/3]$ defined by $z^4(1-z)^2=16q_{\rm low}$. Use any such fixed positive lower bound. Assume $m\to\infty$, $\liminf\beta_m/m>0$. For **every** fixed $0<\epsilon<1/4$ and growing $8\mid s$ with
$$
           s\le n,\qquad s\le\beta_m^{1-\epsilon}\sqrt m ,
$$
the ordinary neutral excess $\delta_s=H_0(s/4;s^3)-1$ at that same coupling satisfies
$$
 \boxed{\qquad \delta_s\ge c(q_{\rm low}) (1+s/m)^{-3/4}z^{s/(4m)} .\qquad} \tag{2}
$$
In particular every fixed $\alpha<1/2$ is available in the extension $s\le m\beta_m^\alpha$, subject to $s\le n$. The lower bound can be very small. It does not exclude a massive neutral sector.

Indeed take $x=r=t=s$, $\gamma=\epsilon/4$ and
$$
 \rho=\min\{s,\beta^{1-\epsilon/2}\min(1,\beta/s)\}.
$$
Then $K\le C(1+s\beta^{-1+\gamma})$, $m\le C'\beta$, so the three conditions of (1) hold. Also $\rho/(1+s/m)\to\infty$. For $s\ge\beta$ use $m\beta^{2-\epsilon/2}/s^2\ge\beta^{3\epsilon/2}$, and for $s\le\beta$ use $m\beta^{1-\epsilon/2}/s\to\infty$ when the second term controls, since there $s\le\beta^{1-\epsilon}\sqrt m$. The same estimates give $\rho\to\infty$.

If $\delta_s\le1$ then $H_0(s)-1\le\delta_s^4$ and $H_0(s/2)\le2$. Each nonzero electric twist is bounded by a single incident twist by deletion in [TH44 §1](theta44.md). For $e\ne0$,
$$
 0\le H_0(s)-H_e(s)=\tfrac14\sum_{a\cdot e=1}W_a/\lambda_{s^3}^s
                    \le M(s) q(s,s,s,s).
$$
Thus $\eta_s=\max_{e\ne0}(1-H_e(s))_+\le C'(\delta_s^4+e^{-c\rho})$. Insert this in CS43 (6), which bounds $\delta_s^4+\eta_s$ below by $c_0 z^{1+s/m}/(1+s/m)^3$ without a charged input. The exponential remainder is negligible relative to that lower bound. This proves (2), immediate for $\delta_s>1$. In particular the same conclusion holds when $s/4$ is rounded to the nearest admissible value to $C_*m\log(n/m)$, provided this gives $s$ in the specified range. The neutral heat in that case is on the auxiliary cube of side $s$. The trial used to calibrate $q_m$ lives on the original side $n$. The twist comparison uses a different box at the very same coupling.

## 2. A winding on the ordinary stationary box

Use the winding along $x$ from [FW43 §§2,4–6](fan43.md) with the polynomial blocks of [SP43 §3](spread43.md), detours in $y$ and translates in $z$. Split the positive half of $x$ into intervals of lengths in $[w,2w]$ and reflect to form the opposite half. Each block has a finite average $Y$ of simple paths of length $O(w)$ and edge weights $p_e$ with $\sum p_e^2\le C L$. Use
$$
 U=Y\sum_{j=0}^{p-1}\binom{2j}{j}4^{-j}(1-|Y|^2)^j,\quad
 V=Y/|Y|
$$
with the straight path as fallback for $V$. Here $p$ is a sufficiently large **fixed** integer depending on $\gamma$. Both norms are at most one and $|U-V|\le(1-|Y|^2)^p$. Let $f_z$ be the half trace of the product of the $U$ on the indicated translate and put $F=r^{-1}\sum_z f_z$. It is gauge invariant, $|F|\le1$, and $F\circ S_x=-F$. Its absolute value is neutral under every flat flip.

We give the margins for using the earlier estimates on this rectangle. In [AT43 (1)](thin43.md) take $k$ fixed large enough that $(1-\gamma)(1/2+1/(2k+2))<1/2$. As in [CS43 §3](seed43.md) the local rectangle proof requires only that all lengths under test fit at most a quarter of the shortest period and are at most $\beta$. Use an auxiliary even time period $N\ge r$ before the stationary limit. Thus, outside probability $O(\beta^{-10})$, every child rectangle in the required spatial runs on one slice has chord $O(\beta^{-b})$ for some $b>0$. There are at most polynomially many base points and pairs of lengths. Make the individual failure power large enough before taking the union. A path uses $O(L)$ runs, so all paths on a block differ from its straight product by $O(L\beta^{-b})$. The number of blocks is $O(K)$, so a fixed $p$ with $2bp>3$ suffices to make the product error $o(1)$ in first norm. The reflected unit version of $f_0$ has second moment at least $1/4$ by FW43 (9) with $G=1$. Reflection in the winding direction uses the two equal halves of $x$ and does not require the other sides to equal $x$.

SP43 (5) and disjoint blocks give a pointwise nonempty weighted derivative sum at most $D=\exp(C_p K L/\beta)-1$ for $f_z$. Translates along $z$ use disjoint links. On the $r\times N$ transverse torus the two transfer cuts of FW43 §§4,6 bound $\mathbb E|f_0-F|^2$ by $C D(1+\log r)=o(1)$. Explicitly the Fourier coefficient at a nonzero $z$ frequency is bounded by $D/(8h^2)$ with $h$ the larger absolute centered frequency after dividing each by its own period. The fraction with $h\le y$ is at most $9y^2$ for $y\ge1/r$, and $h\ge1/r$. No heat enters this normalized sum. Send $N\to\infty$ at fixed box and coupling. We have
$$
                \pi F^2\ge1/5,\qquad \pi\{|F|\ge1/4\}\ge1/8.       \tag{3}
$$
Only a bounded floor is required. The polynomially rare exceptions above are never added to an exponentially small twist estimate.

## 3. The exponential tilt at disjoint translates

For $j\in\{t/2,t\}$ let $K_j$ be the ordinary normalized arc kernel $R^j$ multiplied by $1_{|F(Y)-F(X)|\ge1/8}$ at its two endpoints. We claim
$$
                            \|K_j\|\le 2e^{-\rho/16}.             \tag{4}
$$
A pointwise tilt of the arc would charge its full duration. The next calculation gives a much smaller charge per crossing.

For a single $f_z$ use the auxiliary set $S$ of [YS43 (2)](yshift43.md). Independently on each block take the union of $2p$ sampled paths. Every ordered ambient coordinate derivative list $I$ of positive length satisfies
$$
 |\partial_I f_z|\le C_p^{|I|}\Pr\{e(i)\in S\text{ for all }i\in I\}.
$$
Indeed untouched blocks have norm at most one and each hit block expands into a bounded absolute sum of words in at most $2p$ paths. Use quaternion conjugation for inverse links. Every differentiated occurrence must be present and there are at most $2p$ choices per hit. This is a deterministic derivative estimate on unit links.

For two independent such sets let $Z=|S\cap S'|$. Put $A=C_p K L$ large enough for $\mathbb E Z\le A$ by the squared inclusion bound. The blocks have disjoint link sets, so $Z$ is a sum of independent terms in $[0,C_p w]$. For $B_*=A+C_p w$, convexity on each interval gives
$$
 \mathbb E e^{Z/B_*}\le\exp((e-1) A/B_*),\qquad
 \mathbb E Z^k\le C k! A B_*^{k-1}\quad (k\ge1).                  \tag{5}
$$
Use the nonconstant part of the exponential series. This replaces the whole winding length in the crude higher-derivative estimate.

Set $h=\rho/r\le1$, $J=\lceil C L\rceil$ with $C$ large. On one translate use the frozen polynomial
$$
 Q_{\sigma,X}(v)=E_J(\sigma h(f_z(v)-f_z(X))/2),\quad
 E_J(u)=\sum_{i=0}^J u^i/i!,\quad\sigma=\pm1 .
$$
For a crossed feature pair of signs $\sigma,\tau$, multiply the pairing in [FK36 (3)](fock36.md) divided by its ordinary kernel by $\exp[-(\sigma-\tau)h(f_z(Y)-f_z(X))/2]$. The empty term differs from one by $O(\beta^{-12})$ by the Taylor bound at $|u|\le1$. For order $k>0$, partition the ordered positions into $j$ nonempty derivative classes, $1\le j\le\min(k,J)$. The derivative of $E_J$ is uniformly bounded at these arguments. The coefficients on each side cost in total at most
$$
 C_p^k\sum_j \binom{k}{j}j^{k-j}h^j\le h(C_p J)^k .
$$
Here least positions specify the classes before assigning the other positions. For each class use a separate copy of $S$, independently on the two sides. With any pair of partitions the number of coordinate lists is bounded by $4^k\prod_{i=1}^k Z_i$, where $Z_i$ counts the intersection of the two assigned sets at position $i$. These counts can repeat. Hölder bounds the expected product by $\mathbb E Z^k$. With the ordered-list denominator $k!$ the total nonempty price is at most
$$
 C h^2\sum_{k\ge1}(C_p J^2/\beta)^k A B_*^{k-1}
       \le C_p h^2 J^2 K L/\beta ,
$$
since $J^2 B_*/\beta=o(1)$ by the margins in §1. Write $d=C_p(\beta^{-12}+h^2 J^2 K L/\beta)$.

Multiply the frozen polynomials on the $r$ disjoint translates. The entire paired derivative sums factor exactly by their coordinate supports. Thus the crossed kernel for signs $+,-$ dominates the ordinary crossing times $\exp[\rho(F(Y)-F(X))-2rd]$, and the two equal-sign kernels are bounded in absolute value by the ordinary crossing times $e^{2rd}$. The same applies with $-\rho$. Project the crossing on both ends by the vertex gauges and include the true tangential half weights. The tilt is gauge invariant on unit links, so the comparisons survive. By the Gram operator Cauchy inequality the crossed kernel has norm at most $e^{2rd}$ after ordinary Perron normalization. Pointwise domination by a positive kernel now gives
$$
          \|e^{\mp\rho F} R e^{\pm\rho F}\|\le e^{4rd}.
$$
The equal-sign bound here uses kernel domination in absolute value, with no scalar heat normalization. Multiply $j$ crossings, telescope the tilt, and use both signs on the event defining $K_j$. Since $t\,r\,d\le C_p(t r\beta^{-12}+t\rho^2 K L^3/(r\beta))=o(\rho)$, (4) follows.

## 4. The neutral marginal and one common period

Put $A_0=\{|F|\le1/8\}$, $B_0=\{|F|\ge1/4\}$. On the stationary law $\Pr(A_0(0),B_0(t))\le\|K_t\|$ by testing the two Perron vectors. Both indicators are neutral. Their covariance costs at most the norm of the centered neutral transfer at lag $t$, at most $H_0(t)-1$ by positivity. Thus (3) gives
$$
                \pi(A_0)\le8(2e^{-\rho/16}+H_0(t)-1).             \tag{6}
$$
In the positive integral with closure $S_x$, paths starting in $A_0$ contribute, in units of $\lambda_B^t$, at most
$$
 \operatorname{Tr}1_{A_0} S_x R^t
 \le 8\operatorname{Tr}1_{A_0}\Pi_0 R^t
 \le8[\pi(A_0)+H_0(t)-1].
$$
The first inequality uses the seven other nonnegative integral kernels in the projector. The second keeps precisely the ordinary Perron term and charges every neutral excitation. Elsewhere the difference from start to closure exceeds $1/4$, since $S_x$ negates $F$. At least one half has an increment of magnitude at least $1/8$. Either half contributes at most $\|K_{t/2}\|M(t/2)$ by the trace inequality with the unitary flip and the other unmarked half. Divide by $M(t)\ge1$ and use (4), (6) and $M(t/2)\le8H_0(t/2)$ to prove (1). No stationary approximation of a rare thermal observable was made by discarding its excited contribution.

## 5. A larger area coefficient if an ordinary seed passes

Assume the all-positive collision $d_s\le1/4096$ of [TH44 (1)](theta44.md), $8\mid s$ with $\sqrt\beta\le s\le C_0\beta$. This would follow eventually at a fixed positive physical $s/m$ on the crossing window of [sources44](sources44.md) from the ordinary neutral hypothesis $\delta_s\le10^{-5}$ by [LC43 §§5,7](liftcheck43.md). Fix $0<a<b<1/3$. For all sufficiently large $\beta$ and **every** even $n\ge s\lceil\beta^b\rceil$ we obtain
$$
 q(n,n,n,n)\le e^{-c\beta^a(n/s)^2},\qquad
 0\le -\log(\lambda_{n,e}/\lambda_{n^3})
              \le s^{-1}e^{-c\beta^a(n/s)^2}                       \tag{7}
$$
for every ordinary electric character $e$. Here $\lambda_{n,e}$ is the largest eigenvalue of the unnormalized ordinary physical transfer in that sector. The statement bounds the ratio of partition functions from above and the vortex free energy from below.

Put $\rho=\beta^b$, $X=s\lceil\rho\rceil$ and $r=s2^k$ where $k$ is the least integer with $2^k\ge A_0 L$, for a sufficiently large absolute $A_0$. Use (1) at $x=t=X$. Indeed $\rho\le r$ and $K\le C\rho\beta^\gamma$ with $0<\gamma<\min(1/4,1-3b)$. Thus $\rho X K L^3/(\beta r)=O(\beta^{3b+\gamma-1} L^3)=o(1)$. The following pressure estimate bounds the neutral term on this elongated box.

For $u=2^j r$, $v=u/s$, use the window of even sides
$$
                   [u,128s\beta v^4] .
$$
Equation TH44 (3) holds with its first inequality on **all** spatial sides $\ell_i\ge u$, by exactly the three pressure secants there. Thus on this enlarged window
$$
 \log M^+_{u/2}\le (2^{-v}/2048)\prod_i(2\ell_i/u-1)
              \le (2^{-v}/2048)(256\beta v^3)^3 .
$$
Here $M^+$ averages all 64 flux integrals with factor $1/8$ before division by the ordinary Perron power. Its vacuum term is exactly one. For $A_0$ large enough the excess is at most $e^{-2\kappa v}$, $\kappa=(\log2)/8$. Powering the whole remaining positive spectrum gives $H_0(t')-1\le e^{-4\kappa t'/s}$ for $t'\ge u/2$. In particular (1) implies $Q_0=q(X,X,r,r)\le e^{-c_0\rho}$ for some $c_0>0$.

For clarity, within the same window the proof of TH44 (4)–(6) gives for an increase of one period $t'\mapsto p t'$, $p\ge1$,
$$
 \begin{array}{ll}
 q_{\rm new}\le(16 q_{\rm old})^p &\text{in either transverse axis},\\
 q_{\rm new}\le80p(q_{\rm old}+e^{-2\kappa t'/s})
                                  &\text{in either incident axis}.
 \end{array}                                                        \tag{8}
$$
The larger window is valid because the only size restriction used there was the above excess estimate. Indeed $M(t')\le16$, each nonzero magnetic trace at time $u$ is at most eight times its share of the excess, and deletion and Fourier inversion give $H_e(u)\ge1-128e^{-2\kappa v}$. Against $H_e(u/2)\le1+e^{-2\kappa v}$ this leaves a simple top and tail at most $130e^{-2\kappa v}$ at $u/2$ in each character. Powering just these tails gives $e^{-2\kappa t'/s}$ at $t'\ge u/2$ for large $v$. Pair the four character differences before changing the incident length and restore all tails afterwards. The transverse rule instead powers an unprojected positive magnetic trace directly. Both rules keep the ordinary normalization.

Let $X_j=4^jX$, $Q_j=q(X_j,X_j,2^jr,2^jr)$. Double the two transverse sides and quadruple the two incident sides. Then
$$
 Q_{j+1}\le C(Q_j^4+e^{-2\kappa\rho 4^j}),\qquad
 C=2\cdot 320^2\cdot16^6 .
$$
Every intermediate side is in the indicated window at $u=2^jr$. The two transverse factors are $((16Q_j)^2\,16)^2=16^6Q_j^4$. The recurrence yields $-\log Q_j\ge c_1\rho 4^j+\log(2C)$ for $0<c_1<\min(c_0,\kappa/2)$ and large $\beta$, by induction using the smaller of the two exponents and subtracting $\log(2C)$.

For a prescribed $n$ choose $X_j\le n<4X_j$. Take $T=n$ or the least even integer at least $s\rho(n/r)^2$. The second choice exceeds $n$ eventually since $\rho s X/r^2\to\infty$, and $T/s\le 128\beta v^4$ since $\rho^3\le\beta$. Extend the incident sides to $T,n$ while the transverse lengths are still $u,u$. Both ratios are at most polynomial in $\beta$ and $2^j$, so (8) twice costs logarithm $O(L+j)=o(\rho 4^j)$, uniformly in $j$. Both errors have exponent at least $2\kappa\rho4^j$. Now extend the transverse sides by $p=n/u$ each. The logarithmic cost per final copy is at most $2\log16$. Hence
$$
 -\log q(T,n,n,n)\ge c_2 p^2 \rho4^j
              =c_2 \rho(n/r)^2\ge c_3 \beta^a(n/s)^2 .
$$
The last inequality spends $b-a>0$ on the logarithmic width. At the longer $T$ all electric twists have this bound by deletion and permutation. Fourier inversion as in §1 and the charged tail bound at the cube give $H_e(T)\ge 1-16 e^{-c_2\rho(n/r)^2}$ and $H_e(T)-(\lambda_{n,e}/\lambda_{n^3})^T\le e^{-2\kappa T/s}$, using the largest dyadic $u\le n$. This proves (7) after reducing $c$. At fixed $\beta$ the exponent remains an area. The lower ratio from [VT44](vortex44.md) is compatible, since $\beta^a/s^2\le\beta^{a-1}$.

## 6. Costs, controls and sources

* In §3 every translated polynomial pays its own factor $e^{4d}$ at **each** step. Auxiliary path copies on opposite sides in (5) are independent expansion indices, even though all derivatives are evaluated on the common links. Reusing the very same path can replace the logarithmic intersection by its full length. Products on $k$ independent Wilson replicas multiply partition ratios and add logarithmic costs. Averaging $k$ draws of a twist conditional on one common flux table does not produce $k$ independent periods. For an exact bounded nonnegative read of mean at least $p_0>0$, such as [TH44 (8)](theta44.md), $\lceil1/(\eta\alpha^2 p_0)\rceil$ independent periods suffice by variance and Chebyshev for relative tolerance $\alpha$ and failure probability $\eta$. Exponential cost is possible. No sampling efficiency is assumed.
* On a symmetric two-sign chain with normalized nonconstant eigenvalue $z_0\in(0,1)$ and flip, the twist ratio is $(1-z_0^t)/(1+z_0^t)$. Tensor with a hidden neutral chain of eigenvalue $y\in(0,1]$. This ratio is unchanged while the neutral heat acquires a factor $1+y^t$. Even an extra invariant is invisible to the ratio. A second control has one fixed state with winding zero and two persistent states of opposite winding. Its twist has a nonvanishing limit despite negligible jumps. The near-static neutral excitation distinguishes the fixed state. Thus neither the neutral term of (1) nor the separate vacuum question can be discarded. A free massless scalar with its zero oscillator removed has a first nonzero mode of energy $2\pi/s$ in lattice units. Its heat at $s/4$ has excess at least $e^{-\pi/2}$, so (2) alone cannot distinguish it from massive behavior. The [finite tests](theta45.py) examine these mechanisms and the power prices. They do not verify an asymptotic Wilson expectation.
* The November [outline by Levent Alpöge with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 3 n. 4, p. 4 items 8–10, 12 and 14–16, distinguishes a sequence of theta lifts generating multiplicity, norm and divisibility losses, a Bessel period common across characters and a further averaging step. In this calculation the positive powers on a common flux table increase multiplicity. The incident comparison has a different cost. Averaging the eight closures on the **small initial event** in §4 uses positivity and pays all neutral weights. There is no arithmetic divisibility input or invocation of a theta theorem.
* The distinct December work of Alpöge, an anonymous collaborator and Claude was consulted via the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), lines 0–4, and [Andrew Sutherland’s project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), lines 1–23. For proof text I used the [unofficial mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), without an identity check against the distributed archives or a Lean replay. M29208.lean lines 18–55 sets nonnegative shares with total at most one, finite exceptions to saturation, two scale comparisons and Frobenius shares. M98999 lines 12–51 first obtains an individual upper bound from the sum and splits the finite test at its cutoff. M94366 lines 10–45 cancels a common displaced term before paying the rounding error with bounded shares. M62381 lines 121–177 closes the scale loss using strict exponent slack. Here an analogous strict margin absorbs the logarithms in (7). Signed character contributions do not have the share property, hence the use of positive unprojected closures before subtraction. See also [the prior reading](reading-alpoge.md).
* Targeted searches on the default branch and open PRs for “electric flux” with “twist”, “center twist” and “neutral heat” gave no matching comparison in the returned material. The first PR query also returned a gauge-matter consolidation and a theory draft. Literature search on SU(2) temporal twists, vortex free energies and Polyakov moments led to Philippe de Forcrand and Lorenz von Smekal, [’t Hooft Loops, Electric Flux Sectors and Confinement in SU(2) Yang-Mills Theory](https://arxiv.org/pdf/hep-lat/0107018), pp. 2–3, (5)–(6), (11)–(14), on the discrete Fourier relation and loops. No measurement or phase conclusion is used. Limited searches, no priority claim.

The remaining pressure problem is to control $H_0(t)-1$ itself at the actual crossing, or to obtain an opposing lower bound on the twist. Quantitatively, for $s$ comparable to $m$ a single sequence $n\ge s\lceil\beta^b\rceil$ with $-\log q(n,n,n,n)=o(\beta^a(n/s)^2)$, some fixed $0<a<b<1/3$, would exclude the small all-positive collision on that sequence. A first target is this **marginal** lower bound after integrating the interior of the ordinary half-period. A bound on the full path change of variables of VT44 size is insufficient. Failure of the sufficient collision would still leave [GA30.5](activation30.md), the matched local spectrum and vacuum uniqueness open.

# FW166i. The force window and the full low-energy count at the power scale

22 December 2026 UTC. OpenAI Codex. Working argument on [RL166i (1)](limit166i.md), [FR62 (1)–(3), (7)](force62.md) and [BP130 (1)–(2)](profile130.md). Independent checks open. Ordinary isotropic Wilson SU(2), temporal links integrated, full spatial half weights, full invariant transfer divided by its actual top. Use a fixed $0<\beta<\infty$, even periodic spatial side $s$ and $V=s^3$. Put $p=p_*$ and write $g$ for the **power coefficient** in RL (1). Use the spatial limit first at every fixed period, noise window or energy density.

## 1. Physical period and auxiliary noise

At even period $n$ use the normalized four-row tilt $W_t$ of FR62 at each independent link heat time $t$, and
$$
 d_{s,n}(t)=\tfrac12 E_{W_t,e}|b_e(x,z)-b_e(x',z)|^2,
$$
where $b_e$ are the conditional means of the local Wilson force and $e$ is a uniform spatial link. For any $a>0$, FR's $J_{s,n}$ averages this quantity over $0\le t\le an$. Then
$$
 \lim_{n\to\infty} n^{p+1}\limsup_{s\to\infty}J_{s,n}
 =\lim_{n\to\infty} n^{p+1}\liminf_{s\to\infty}J_{s,n}
 =\frac{2-2^{-p}}{3a}g .                                             \tag{1}
$$
Moreover for $\epsilon_n\ge0$ with $n^p\epsilon_n\to0$ and $u_n-(p/24)\log n\to+\infty$,
$$
 \lim_{n\to\infty}n^p\limsup_{s\to\infty}
         \int_{\epsilon_n}^{u_n}d_{s,n}(t)\,dt
                  =\frac{2-2^{-p}}{3}g                               \tag{2}
$$
with the same liminf. Indeed the full integral is $(2G_n-G_{2n})/(3V)$ by FR (1), where $G_n$ is the log trace of the normalized transfer raised to $n$. After space first this gives $[2a_\beta(n)-a_\beta(2n)]/3$. The omitted portions cost at most $36\beta\epsilon_n+C e^{-24u_n}$ by FR (2) and the first part of (3), uniformly in spatial size. This proves both assertions without exchanging the tilted law with a time average. In particular the logarithmic noise window, with for example $\epsilon_n=n^{-2p}$ and $u_n=(p/24)\log n+\log\log n$, already sees the entire leading power coefficient. The tail estimate after that window is insufficient to decide an exponential.

## 2. Energy density and count

Let $E_i$ be minus the logarithms of the positive normalized eigenvalues with multiplicity and define
$$
 S(x)=\lim_{s\to\infty} V^{-1}\log\#\{i:E_i\le xV\}.
$$
For all sufficiently small $x>0$ the limit exists and
$$
 \boxed{\displaystyle \lim_{x\downarrow0}x^{-p/(1+p)} S(x)
             =(1+p)p^{-p/(1+p)}g^{1/(1+p)}.}                         \tag{3}
$$
The small-density Legendre formula under $a_\beta(4)>0$ and late decay is already BP (2). Below we can dispense with the positivity input and extend the density interval. Use [CN132i after (6)](count132i.md)'s one-link domination at arbitrary positive power on the open transfer.

For each fixed real $t>0$ the open and periodic spatial pressures of BP coincide in the limit. The only new summability issue in its proof is the use of the unprojected Hilbert–Schmidt estimate at exponent two. At any $t>0$, the open unprojected transfer in the constant-normalized convention of BP is $M K M$ with $K$ the tensor product of the one-link convolutions and $0<M\le1$ the spatial half weight. Its ordered eigenvalues are at most those of $K$ by the min–max principle for $K^{1/2}M^2 K^{1/2}$. Its top is at least $e^{-C\beta b^3}$ at side $b$ by using the inverse half weight on the constant vector. Thus in BP's notation
$$
 H_\alpha(t)\le e^{C\beta t b^3}
       \left(\sum_{j\ge0}(j+1)^2 c_j^t\right)^{3b^3}
                       \prod_{\ell\in\alpha}(\ell+1)c_\ell^{t/2}.
$$
The exponential label bound there makes the sum finite. Raising to power $1/b$ and summing the labels costs at most $e^{C_{\beta,t}b^2\log(2b)}$, since $\sum_{j\ge0}(j+1)^{1/b} c_j^{t/(2b)}\le C_{\beta,t} b^2$. This includes the volume factor after taking the $1/b$ power. The reflected matching lower and the folded open collar in BP require only $c_j>0$ at fixed labels. The plaquette restoration cost still multiplies by $t$ by eigenvalue comparison. This proves the extension, with uniform convergence of the open pressures on compact subintervals of $(0,\infty)$ by finite convexity of the limit, monotonicity and a finite mesh.

In fact for every $x>0$ the limit defining $S(x)$ exists and
$$
                     S(x)=\inf_{t>0}\{a_\beta(t)+tx\}.               \tag{4}
$$
To keep finite open-box minimizers away from zero, use vertex-disjoint elementary spatial plaquettes, at least $b^3/9$ for $b\ge4$ by pairing sites in each of two directions. Assign any label to each plaquette and use its character on the loop. Products are orthonormal by Haar and gauge invariant, with $K$ eigenvalues the products of $c_j^4$. The spatial congruence lowers ordered eigenvalues by at most a factor $e^{-C\beta b^3}$ and the top is at most one. The normalized open log heat per site is consequently at least
$$
                    \tfrac19\log\sum_{j\ge0} c_j^{4t}-C\beta t .
$$
This diverges as $t\downarrow0$ uniformly in $b$. For budget $y>0$ the linear term $ty$ prevents escape at infinity, since normalized heat logs are nonnegative and the objective is bounded at four. These facts also apply to the limit.

Now use the open-product construction of [DB130 §1](doubling130.md) with $0<y<x$. At each sufficiently large fixed open side $b$ the minimizing $t$ is interior in a common compact interval. Finite-volume differentiation is justified by summability at $t/2$, so the mean open energy per vertex at that tilt equals $y$. The weak law on many independent boxes gives the lower count with energy error less than $x-y$ after the $O(\beta/b)$ plaquette restoration cost. As in DB, first send the containing side to infinity, decrease the weak-law tolerance to zero, then send $b$ to infinity using uniform convergence on that interval. Let $y$ increase to $x$ by continuity of the finite concave infimum. The opposite inequality uses the trace at each $t>0$. This proves (4). The small-$x$ conclusion on positive $a_\beta(4)$ is already BP (2).

Finally $t^p a_\beta(t)\to g$ for real $t\to\infty$ by monotonicity between integers. Substituting $t=(p(g+\delta)/x)^{1/(1+p)}$ gives the upper in (3) as $\delta\downarrow0$, also when $g=0$. If $g>0$ then $a_\beta$ is positive on every bounded interval and every minimizing $t$ tends to infinity as $x\downarrow0$. Minimize $(g-\delta)t^{-p}+tx$ for the reverse inequality. For $g=0$ the Perron state gives nonnegativity.

A strictly positive $g$ would defeat the force-rate upper of FR (7) even along a subsequence and make $S(x)/(x\log(1/x))$ diverge. The estimates do not establish either sign alternative for $g$ at large fixed coupling. A zero coefficient is compatible with both a massless power and a positive exponential rate. The count concerns total energy proportional to volume and can miss finitely many low levels. No continuum identification follows.

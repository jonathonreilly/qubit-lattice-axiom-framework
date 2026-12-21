# FM130. The cost of fixing one marginal

21 December 2026. Working comparison and [finite controls](frozen130.py), no empirical or framework premise, independent check or formal verification. Use [SD130 §1](adelic130.md)'s two complete noisy antipodal rows on the specified four-dimensional isotropic Wilson SU(2) law. Thus $F$ is the true observed law, $D=F_X\otimes F_Y$ and for every selected law $T$ write $U=D_{\rm KL}(T\Vert D)$, $V=D_{\rm KL}(T\Vert F)$. Costs are in nats.

## 1. An exact distinction for Wilson readings

At the common period, with no change of measurement channel, put
$$
 a(x)=\sum_y\sqrt{F(y\mid x)F_Y(y)}.
$$
Then
$$
 \begin{aligned}
 \inf_T (U+V)&=-2\log E_{F_X}a(X),\\
 \inf_{T:T_X=F_X}(U+V)&=-2 E_{F_X}\log a(X).                      \tag{1}
 \end{aligned}
$$
Indeed the normalized conditional geometric mean $G_x(y)=\sqrt{F(y\mid x)F_Y(y)}/a(x)$ gives
$$
 U+V=2D_{\rm KL}(T_X\Vert F_X)+2E_{T_X}\{D_{\rm KL}(T_{Y|X}\Vert G_X)-\log a(X)\}.
$$
The free minimum takes $T_X$ proportional to $a F_X$, the constrained one keeps the original $F_X$. Both take $G_X$ as the conditional law. This proves (1) by positivity of the two divergences, after combining the first divergence with the $-\log a$ term in the free case. In particular even unrestricted changes of the second word cannot avoid the second price if the first marginal stays fixed. Both the synchronized sampler of SD130 (2b) and tilting only the second marginal have this restriction.

At the stated complete-row resolution,
$$
      g_p-h^{-a_0}\le -2\log E_{F_X}a(X)\le 3g_p                   \tag{2}
$$
for any fixed accuracy exponent $a_0>0$ with SD130's corresponding constants. The lower bound follows from its square-root operator bound. For the upper, use the normalized positive Perron vector $v$ in Haar coordinates. The neutral half-period kernel $K=P_0 R^{p/2}$ preserves $v$ by symmetry and simplicity. Its raw single-row density is $\mu(x)=\|K(x,\cdot)\|_2^2 e^{-g_p}\ge v(x)^2 e^{-g_p}$ by Cauchy. Thus the raw affinity against its product of marginals is
$$
    e^{-g_p/2}\langle\sqrt\mu,K\sqrt\mu\rangle\ge e^{-3g_p/2}
$$
by kernel positivity. Passing to the private readings increases affinity by Cauchy over channel fibers. This proves (2). The estimate on the actual Wilson conditional log tail remains open.

## 2. Even a vanishing exceptional mass may carry the entire obstruction

There are strictly positive symmetric positive-definite comparison transfers with $g_p=o(1)$ and diverging first positive physical energy, for which
$$
   \inf_{T:T_X=F_X}(U+V)\ge c s,\qquad
   \inf_T(U+V)\le(3+o(1))/s .                                      \tag{3}
$$
In fact $U+V=o(s)$ forces removal of nearly all of a specific exceptional set of mass $(1+o(1))/s$ from **each** marginal, and then $U+V\ge(3-o(1))/s$. Here the projection is identity. No Wilson realization is claimed.

Take $s=m^{12}$, $S=s/m$, $p\sim Cm\log S$ even, $N=s^2$, and one vacuum symbol together with all $2^N$ binary words. Before perturbation use the diagonal transfer with entry one for the vacuum and $r=(s2^N)^{-1/p}$ on every word. Thus $g_p=\log(1+1/s)$. Encode one flag and $N$ payload bits per row, using zeros for the vacuum payload. As in [SD130 §2](adelic130.md) repeat each bit an odd number of order $\log s$ times with independent $1/16$ flips, taking the constant large enough for the root Gram comparison. The first readings alone will suffice for the lower.

Let $A_X$ say the first readings of the first payload have fraction of ones in $[.4,.6]$ and $B$ that the two first-read payloads have Hamming distance at most $N/4$. The nonvacuum mass is $1/(s+1)$ and its first word is fair. Thus $F_X(A_X)=1/(s+1)+O(e^{-c_0N})$ for some $c_0>0$. Under $F$ the mismatch bits are independent of one another with mean $30/256$, since the underlying words agree. Thus $F(A_X\cap B^c)\le e^{-c_0 N}$. Under $D$ given a first word in $A_X$, the second is either independent fair or a flipped zero word. In both cases the mismatch sum is a sum of independent bits conditional on that choice and the first word, with mean at least $.4N$, so $D(A_X\cap B)\le e^{-c_0N}$, decreasing $c_0$ if needed. These estimates use the bounded independent sum inequality.

Project $U$ onto the indicator of $A_X\cap B$ and $V$ onto that of $A_X\cap B^c$. Each binary entropy is at most $\log 2$, giving
$$
    U+V\ge c_0 N T_X(A_X)-2\log 2.
$$
This already gives the constrained lower. Sublinear cost forces $T_X(A_X)=o(1/s)$ and likewise $T_Y(A_Y)=o(1/s)$. Projecting each marginal divergence against its true marginal onto this event now costs at least $(1-o(1))/s$. Indeed for $b\sim1/s$, $d=o(1/s)$ the binary divergence $\operatorname{kl}(d\Vert b)=b+o(b)$ since $(d/b)\log(d/b)\to0$. Thus $U$ pays for both marginals and $V$ pays for at least one. Conversely choosing $T$ as the independent noisy vacuum output on both sides costs $U+V\le3\log(1+1/s)$ by vacuum domination.

Finally add $e^{-N^2}(I+\Pi)$ for uniform redraw $\Pi$ and divide by the new Perron value. Telescoping powers as in SD130 §2 changes trace and probabilities by at most $e^{-N^2+O(N)}$, preserving every event bound above with a reduced exponent. The added matrix is nonnegative entrywise, so the normalized vacuum contribution to the pair still has mass at least $(1+1/s+e^{-N^2+O(N)})^{-1}$ using the trace before Perron division. The first positive physical energy diverges since the second normalized eigenvalue is at most $r+2e^{-N^2}$.

**Decision.** Retain the free marginal in (1) as a separate test. Failure of synchronized sampling, or even of the one-marginal minimum, is compatible with vanishing heat. For the Wilson rows first bound the mass and cost of removing a tail of $-\log a(X)$ before estimating an average conditional cost. Neither (3) nor the small enumerations are evidence for that bound in Wilson theory. The controls compute the first payload laws with omitted flags and repetitions integrated out and distinguish a shared-noise error, an independent-pair substitution and the two variational costs.

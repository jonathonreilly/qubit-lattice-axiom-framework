# FE299. A fixed endpoint after arbitrary Wilson waits

30 December 2026 UTC. Working argument on [ST227 (2)](tilt227.md), [LS299 §§2–5](latent299.md) and [IR299 §§2–3](interior299.md). [Exact diagnostics](fixed299.py). The estimate averages over the stationary start. It keeps the final row at the higher cost reached in IR299 by moving the display. The error here is **additive** on unit signals.

## 1. The actual loss at the original horizon

Use pure isotropic four-dimensional Wilson SU(2), Haar probability, $\beta d_p$ per positive face with $d_p=1-\operatorname{Tr}U_p/2$. Take stationary time first at periodic spatial side $8\mid s$, $V=s^3$, Perron vector $\Omega$, $\pi=\Omega^2\,dX$, and $P=\Omega^{-1}(T/\|T\|)\Omega$ with time links integrated and both spatial half weights. Suppose
$$
 \beta\to\infty,\quad \beta=O(\log s),\quad
 \rho=(5/8)^q,\quad V\rho^4=o(\beta^2),\quad
 \beta^2\ll\ell\ll M
$$
where the last two ratios tend to zero. Take $X\sim\pi$, $Y\sim P_X^M$ and give the [BR298](bridge298.md) unordered pairs and residues $D$ at **$Y$**. Uniformly over centered invariant unit vectors $v$, put $f=P^\ell v$. Then
$$
 \boxed{\begin{aligned}
 E_X\operatorname{Var}_X(E[f(Y)\mid X,D])&=o(1),\\
 1-\|P^M v\|^2&=(1-\|P^\ell v\|^2)
               +E\operatorname{Var}(f(Y)\mid X,D)+o(1).
 \end{aligned}}                                                   \tag{1}
$$
The first variance is over $D$ at fixed $X$. In particular $v$ may be the normalization of any nonzero signal after any previous wait. There is one path and one display, $6qV$ independent auxiliary Haar matrices. The true conditional averages still require the path law and up to $2^{3qV}$ joint bit choices.

At inverse spacing $m$, $\beta_m\asymp\log m$, $M/m\to A>0$, take $\ell=\lceil\beta^3\rceil$. This interval costs vanishing physical time. For fixed $0<b<1$ on the band $P^M\ge b$ the first estimate also holds for the **unfiltered** reading $f=v$, since $\|v-P^\ell v\|\le1-b^{\ell/M}$. Thus a uniform positive lower on the posterior spread of the unfiltered signal on that entire centered band suffices for fixed fractional loss on the whole complement by the spectral theorem. There is no lower bound on the packet weight of an eigenvector. A lower on the sum in (1) for all units would also suffice. No such lower is assumed.

## 2. Using an average for a fixed test

For large absolute $C$ let $H$ be the row event $\sum d_p^2>C V/\beta^2$ on positive spatial faces. For $k/\beta^2\to\infty$ one has
$$
    \sup_x\frac1k\sum_{i=1}^k P^i1_H(x)=o(1).
$$
Use IR299 §2 at the first $k$ strictly interior times of a bridge of length $k+1$, with arbitrary pins. The boundary cost $e^{C'\beta V}$ is unchanged, and all marked faces are interior spatial faces. For any fixed $\delta>0$, $j=\lceil\delta k\rceil$ specified hot times cost at most $\exp(-c jV/\beta)$ eventually. Sum over at most $2^k$ choices and average the far pin with its true transition law. This does not give a pointwise bound at the final time.

For every unit $v$, $a\ge\ell$, $n\ge0$, $u=P^a v$,
$$
               \int |u|^2 P^n1_H\,d\pi=o(1)                         \tag{2}
$$
uniformly. Choose $\beta^2\ll k\ll\ell$. For $1\le j\le k$,
$$
 \int |u|^2 P^n1_H\,d\pi
 \le 2\|(1-P^j)u\|^2+2\int |u|^2 P^{n+j}1_H\,d\pi .
$$
Use conditional Jensen on $P^j u$ and self-adjointness. Spectral calculus on $[0,1]$ bounds the norm by $j/(a+1)$, since $1-x^j\le j(1-x)$ and $(a+1)x^a(1-x)\le1$. Average over $j$ and apply the preceding uniform result after $P^n$. Neither the observation nor the horizon in (1) is randomized.

## 3. Tiny good priors

Condition on $X$ and use LS299's positive splitting for $Y$, writing $z$ for the center. Let $G$ be IR299's good-center set with cutoff $C_2 V/\beta^2$, $C_2>2C$. By the Lipschitz bound of IR299 §2 and $E[\sum_e\|Y_e-z_e\|^2\mid X,z]\le C'\beta^{-4}V$,
$$
 \Pr(Y\notin H\mid X,z)\le C'\beta^{-2}\quad(z\notin G),\qquad
 p_X:=\Pr(z\notin G\mid X)\le2P^M1_H(X) .                         \tag{3}
$$
Write $g(z)=E[f(Y)\mid X,z]$, $m_X=P^M f(X)$, $h=g-m_X$. By LS299 §3 the residual $f-g$ predicts with squared norm $o(1)$ even given $X,z,D$, by the independent one-link centered bound applied conditionally then averaged. For $g$ randomize the gauge frame of $z$ as in LS299 §4, preserving the joint law of $(X,g,D)$. The good-center display laws have TV diameter $o(1)$ by IR299 (3).

Split $g$ according to $Y\in H$ and its complement. On bad centers the latter term squared is at most $C'\beta^{-2}E[|f|^2\mid X,z]$ by (3) and Cauchy. Hence
$$
 E[1_{G^c}|h|^2]\le
 4E[1_H(Y)|f(Y)|^2]+O(\beta^{-2})+2E[p_X|m_X|^2]=o(1)
$$
by (2) at $n=0,M$. It would be unsafe to divide by a tiny good prior. For $A=\{X:p_X>1/2\}$, (3) gives $1_A\le4P^M1_H$, so
$$
 E[1_A |h|^2]\le E[1_A |f(Y)|^2]
 \le4\int |f|^2 P^{2M}1_H\,d\pi=o(1).
$$
Use the conditional centered variance, then reversibility and (2). Outside $A$, the constant part of $1_G h$ on $G$ costs
$$
 (1-p_X)|E[h\mid X,G]|^2
 \le \frac{p_X}{1-p_X} E[1_{G^c}|h|^2\mid X]
 \le E[1_{G^c}|h|^2\mid X].
$$
The remaining centered part on $G$ has squared prediction bounded by $o(1)$ times its squared norm, even revealing membership of $G$. Indeed follow display by posterior resampling within the good prior. Its rows are within $o(1)$ in TV of stationarity by the diameter bound. Reversibility and the absolute row and column estimate give centered operator norm $o(1)$ as in IR299 §4. Contraction on all discarded pieces proves the first line of (1).

Total variance adds the two conditional terms to $\|f\|^2-\|P^M f\|^2$. The change from $M+\ell$ back to $M$ is at most $\sup_{0\le x\le1}x^{2M}(1-x^{2\ell})\le\ell/(eM)$ by $x=e^{-t}$. This proves (1).

**Decision.** Keep the fixed endpoint at logarithmic running. A single display can forget the least-changing input even when its underlying loss vanishes. The upper in (1) controls prediction error only. A nearly stationary extra two-state degree of freedom with eigenratio $e^{-o(1/m)}$ omitted from the observation has zero explained variance after conditioning on the start but vanishing true loss. A fixed physical mass on the same degree of freedom has the same zero prediction increment and strictly positive loss. See the separate fixed-slab test for a comparison on Wilson itself. The nontrivial matched construction, simple limiting vacuum and physical lower remain open. No general-group claim or independent verification.

# BC201. Two thermal copies with a common energy resolution

26 December 2026 UTC. Working argument on the supplied isotropic pure four-dimensional SU(2) Wilson model with probability Haar and action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$. Use [EF201](outside201.md) and [TA200](thermal200.md) conventions, including both spatial half weights, integrated time links and division by the actual Perron value. The test below allows **every bounded spacetime word**, including products, without a real-time locality assumption or a bounded energy-compensated insertion. The new upper bound on two copies and the interacting heat bound are open.

## 1. Which two copies

Write $h=1/m$, $L=s/m$, $H=-m\log R$ on the support, $Z_u=\operatorname{Tr} e^{-uH}$ and $G=\log Z$. A gauge-invariant mark of modulus at most one inside a slab of physical width $b$ gives its ordinary marked transfer $A$ between the faces, including the same normalization as $R^{mb}$. Thus
$$
             |A(x,y)|\le R^{mb}(x,y)
$$
pointwise for $b>0$. Gauge averaging at the two faces preserves this bound. At $b=0$ use a row multiplier. The reflected conjugate uses $A^*$. Let $P_d$ be the projection at energy $d$. Work at mesh lengths, with positive $u-2b$ large enough for the needed traces. Put
$$
 p_u^A(d,f)=\frac{e^{-(u-2b)d}}{Z_u}\|P_f A P_d\|_{HS}^2,\qquad
 \sum_{d,f}p_u^A(d,f)=\frac{\operatorname{Tr}(e^{-(u-2b)H} A^* A)}{Z_u}\le1 .    \tag{1}
$$
Indeed integrate the three kernels and dominate by the unmarked circle. This uses positivity at **integer** powers. It needs no such positivity on fractional powers. At zero width use $A^*A\le1$. Complete this subprobability with a failure symbol.

Fix $0<e<E$ and take $0\le g\le1$ supported in $(e,E)$, for example $|\chi|^2$ in EF201. Accept a transition independently with probability $g(f-d)$, rejecting failures. Write
$$
 \mu(d)=\sum_f p_u^A(d,f)g(f-d),\qquad w=\sum_d\mu(d),\qquad
 \mathcal C_\Delta=\sum_{I}\mu(I)^2 .                              \tag{2}
$$
Use intervals $I=[k\Delta,(k+1)\Delta)$ of **fixed positive** width and any common origin. The last cost is the probability that two independent draws are both accepted and have the same input bin. A translated mark has exactly the same energy weights. This costs two copies of the partition function. There is no conditioning on success or division by $w^2$. In particular a low-probability event has its full original weight.

## 2. What the one-sided heat already controls

Take $T/\log L\to C>0$, $\tau/T\to B>1$, $m,L\to\infty$, and
$$
 J=G(T)-G(\tau)+(\tau-T)G'(\tau)
    =\int_T^\tau(v-T)G''(v)\,dv.
$$
Let $l=h\lceil(1+J)^{-1/2}/h\rceil$ and choose one mesh period $u\in[T+2,T+3]$ minimizing
$$
 K=G(u-l)+G(u+l)-2G(u),\qquad c=\frac{G(u-l)-G(u+l)}{2l}.
$$
Use all marks at this same period with $u-l-2b$ admissible. Then
$$
 K\le C_0 l^2 J,\qquad
 \boxed{\quad w\le 2e^{K/2-lr}+\sqrt{(2+2r/\Delta)\mathcal C_\Delta}\quad(r>0).\quad}       \tag{3}
$$
Indeed the tents of height $l$ centered at successive candidate periods sum to at most $l^2/h$ and stay in $v\ge T+1/2$ eventually. Average over at least $1/(2h)$ centers. For the marked inputs,
$$
 \sum_d e^{\pm l(d-c)}\mu(d)\le
       \exp(G(u\mp l)-G(u)\mp lc)=e^{K/2}.
$$
Here (1) holds at **both** displaced ordinary periods with exactly the same marked slab. This controls high absolute energies even if $c$ is very large. Outside $[c-r,c+r]$ use both exponential tails. Inside, use Cauchy on at most $2+2r/\Delta$ bins (or its integer part). This proves (3).

Thus for $J\le L^{\delta+o(1)}$, $m\ge L^{a+o(1)}$, $a,\delta\ge0$, set $\gamma=\max(\delta/2,\delta-a)$. One can take $r=(K/2+\log L)/l\le L^{\gamma+o(1)}$ including when $h^2J$ grows. If $w$ stays bounded below on a subsequence then $\mathcal C_\Delta\ge L^{-\gamma-o(1)}$ there. In particular an upper
$$
 \mathcal C_\Delta\le L^{-(3-\kappa-CE)/2+o(1)}\qquad (\kappa\ge0)              \tag{4}
$$
suffices for exclusion when $CE+\kappa+2\gamma<3$. The exponent three here is a **target**, not a deduction of spatial independence. Any exponent strictly greater than $\gamma$ works.

For row marks this really weakens the signed score requirement at the same chosen period. In [EF201 (3)](outside201.md) with $n=L^{3+o(1)}$ translates let $g=|\chi|^2$ and $\Delta<e$. At each bin's upper boundary the total flow from lower bins to higher bins is the sum of the net inflows on the upper side. No flow travels back. It dominates $n\mu(I)$ and is at most $\tfrac12\sum_I\pi_I |x_I|\le\sqrt{S_u}/2$. Thus $\mathcal C_\Delta\le w\sqrt{S_u}/(2n)$, giving (4) under EF201 (5). More generally it suffices to bound the cumulative flow at each cut. The chosen period can differ from EF201's period. Its estimate must be made here.

## 3. Returning to the actual matched words

At a gap $s_0>0$ between the facing boundaries, the ordinary reflected return is
$$
 \frac{\operatorname{Tr}(e^{-(u-2b-s_0)H}A^* e^{-s_0H} A)}{Z_u}
     =\sum_{d,f} p_u^A(d,f)e^{-s_0(f-d)}.                            \tag{5}
$$
Take $u-2b\to\infty$. The positive differences have law from (1). The negative ones instead give the positive differences for **$A^*$**, with time $u-2b-s_0$. Their limit at fixed positive gaps contributes only a constant, since the part above any $\eta>0$ vanishes and below $\eta$ the variation between two fixed gaps is $O(\eta)$ by (1). Hence on any match of (5) to a finite Laplace measure, the latter on the strictly positive axis agrees with every weak sublimit of the positive differences there. Use compactification at infinity, convergence at fixed positive gaps and uniqueness of Laplace transforms. This works with gaps rounded to mesh. A fixed forward buffer only multiplies by a positive exponential on finite energies.

If (4) holds for a covering by continuous filters positive on open neighborhoods up to
$$
                     M_*=(3-\kappa-2\gamma)/C>0,
$$
for every member of a **total** matched family of these bounded words, the spectral projection on $(0,M_*)$ vanishes on that completion. Take the joint limit at fixed gaps before any growing wait. With a separate proof of vacuum simplicity there, every vector perpendicular to the vacuum loses a factor at most $e^{-M_* v}$ in norm for each fixed additional physical time $v>0$ after every wait. No common lower bound on the overlap is required. Thermal identification, totality beyond a chosen completion, nontrivial interacting matching and simplicity remain separate. Static labels can evade all the filters.

## 4. A positive frequency average and the cost of replication

The same test can use a single bounded interval of Fourier times for the **input** energy. For fixed $D>0$,
$$
 \mathcal A_D=\frac1D\int_{-D}^D(1-|t|/D)
      \left|\sum_d \mu(d)e^{itd}\right|^2dt
   =\sum_{d,d'}\mu(d)\mu(d')\operatorname{sinc}^2(D(d-d')/2).
$$
Use $\operatorname{sinc}(x)=\sin(x)/x$ extended by one. At $D=1/\Delta$, $\mathcal A_D\asymp\mathcal C_\Delta$ with numerical constants. The same-bin kernel is bounded below by $\operatorname{sinc}^2(1/2)$. For bin separation $k\ge2$ bound it above by $4/(k-1)^2$, and use $\sum_I\mu(I)\mu(I+k)\le\mathcal C_\Delta$. Thus the asymptotic test tolerates shifts of the origin and constant factors in the width. This does not supply a classical sampler of the spectral data.

For $p\ge2$ independent copies the all-accepted coincidence is $\sum_I\mu(I)^p$. With $N$ central bins and tail bound $\epsilon$ the same argument gives $(w-\epsilon)_+^p/N^{p-1}$ as a lower bound. It costs $Z_u^p$ in the denominator and independent acceptance at each copy. Copying a single accepted label in every slot gives probability $w$ instead. Testing all $p$ coincident successes from independent groups with relative tolerance $\eta$ and failure probability at most $\zeta$ requires at most $\lceil1/(\eta^2\zeta P)\rceil$ groups by Chebyshev at known lower probability $P>0$, assuming exact draws. Allowing $k$ unspecified successful positions among $p$ can cost $\binom pk$ by a union bound. No sampler complexity is inferred.

## 5. Adverse tests and decision

**A false shortcut through conditional entropy.** On a circle of length $2j=2(t+r)$ use [CI198 §2](critic198.md) and $c(l)=E\log K_l(X_0,X_l)$ in stationary coordinates (here $c$ is a function). With pins just before and after a segment the exact conditional information is
$$
 I(X_0;X_t\mid X_{-r},X_{t+r})=c(t)+c(t+2r)-2c(t+r).
$$
Indeed in the conditional density ratio the surviving kernels are $K_t(X_0,X_t)K_{t+2r}(X_{-r},X_{t+r})$ over $K_{t+r}(X_0,X_{t+r})K_{t+r}(X_{-r},X_t)$. This is also the entropy of the opposite row pair minus that of the pair at distance $t$, with entropy relative to the same product base. Both this difference and $G_{2t}+G_{2t+4r}-2G_{2t+2r}$ cancel affine terms. There is **no universal constant** bounding the first by the second on positive reversible transfers.

Take $r=t=1$ and the two-state stochastic matrix switching with probability $p\downarrow0$. The probability of unequal rows at separation $l$ on the four-cycle is $l(4-l)p^2+O(p^3)$ by the two arcs. The entropy difference is $2p^2\log(1/p)+O(p^2)$ by binary entropy and uniform row marginals. The heat difference is $4p^2+O(p^3)$ by $G_k=\log(1+(1-2p)^k)$. This refutes the constant comparison. It leaves logarithmic losses and Wilson-specific bounds undecided.

**False multiplicity from spectral splitting.** For a row mark flipping an energy bit of fixed gap $\mu\in(e,E)$ with $g(\mu)=1$, append an independent spectator with $N$ distinct levels in $[0,\varepsilon]$, $u\varepsilon=o(1)$, $\varepsilon<\Delta<e$, intervals starting at zero. Then $w=(1+e^{-u\mu})^{-1}$ and $\mathcal C_\Delta=w^2$. Exact-level coincidences instead have order $w^2/N$. The spectator changes $J$ by at most $(\tau-T)\varepsilon$ by the exponential moment formula. These spectra can even be obtained with strictly positive reversible transfers. For dimension $N$ start from the generator $\varepsilon(I-P)/2$ with $P$ uniform averaging, then add distinct positive numbers below $\varepsilon/(4N)$ on an orthonormal basis perpendicular to constants. The off-diagonal entries stay negative, the row sums zero. Use the analogous two-state generator and a sign multiplier on its rows for the flip. Thus counting distinct labels could pass an arbitrarily strong power upper on this example. The actual resolution in (2) detects its common signal.

**Separation from the score.** For abstract exact Gibbs levels take $N$ disjoint pairs at energies $kD,kD+\mu$, $k=0,\ldots,N-1$, with $D>2\mu$ and $\Delta<\mu$. Give both levels of pair $k$ multiplicity $\lceil e^{ukD}\rceil$, and take the direct sum of unit flips inside the pairs. Repeat that mark $n$ times. Each input mass is of order $1/N$, hence $\mathcal C_\Delta\asymp1/N$. Yet the net inflow has total absolute value $2nw$ since there is no incoming flow on the lower levels and no outgoing flow on the upper ones. This separates the costs before any heat comparison.

On the massless power calibration of [TA200 (5)](thermal200.md), $J\asymp (L/T)^3$ under its chart and pressure inputs. It fails the required strict heat saving before (4) is applied. Independent bits of a fixed mass above the tested interval have zero accepted flow for the single flips, with $J\le n e^{-T\mu}$. A decoupled static label cancels from all these tests. [Finite checks](bridge201.py) include a nonsymmetric mark on an ordinary positive transfer, the exponential tails, a wrong reverse mark, the two-state entropy ratio and the splitting control.

**Decision.** Try (4) first on genuine spacetime marks at the common minimizing period. Estimate the triangular frequency average there or the cumulative signed imbalance across fixed energy cuts. Dispense with exact coincidences and with an absolute constant in the conditional entropy comparison. A surviving marked weight hidden in one narrow interval defeats (4), even when the full unmarked spectrum is spread out. No proof of (4), of the interacting heat improvement, or of a gap is claimed. Same-lineage working derivation only.

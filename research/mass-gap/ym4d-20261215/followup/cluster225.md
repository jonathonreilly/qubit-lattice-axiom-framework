# CL225. Removing long rough sets from a positive-energy window

27 December 2026 UTC. Working argument on pure isotropic Wilson SU(2) in four dimensions, Haar probability and $H_p=\beta(1-\operatorname{Tr}U_p/2)$. Use $\beta\ge2$, spatial side $s$ divisible by eight, $V=s^3$, stationary time and the physical Hilbert space. We obtain an operator estimate on **all** row states, including directions of very small vacuum probability. It allows one to remove certain space-time configurations in testing [SR225 (12)](scalar-rank225.md). It does not bound the remaining scalar count.

## 1. From repeated action insertions to the entire operator

Use the symmetric Perron-normalized Wilson kernel $R_s$, including both spatial halves and temporal Haar integrations. For any positive integer $n$ denote by $D_n(G)$ the same path integral as $R_s^n$, with the mark $G$ on the slab, divided by the same Perron factor to power $n$. Marks here are gauge invariant and can include endpoint spatial faces. For any set $F$ of distinct plaquettes of the slab,
$$
       \boxed{\quad\|D_n(\exp(c\sum_{p\in F}H_p))\|\le e^{C|F|}.\quad} \tag{1}
$$
Constants are absolute, independent even of $n$. Let $D$ denote the marked operator. In the trace of $(DD^*)^k$ the insertions alternate with their time reflections. Divide by $\operatorname{Tr} R_s^{2nk}$. This gives the ordinary torus mean of the product of all $2k$ marks. The Perron factors cancel, and any face appears at most twice since adjacent slabs share only their boundary rows. Take $k$ through multiples of four so all periods satisfy [OL222 (5)](link222.md). Use half its simultaneous exponent as $c$. The ratio is at most $\exp(2Ck|F|)$ by applying that estimate to the union. The kernels are Hilbert–Schmidt at each fixed side and coupling. Take roots of order $2k$ and send $k$ to infinity at **fixed** $s,n,\beta$. The unmarked trace has root tending to one, while the first root gives the top singular value. No independence of the slab marks was assumed.

In particular for spatial faces $F$ of just one row, $W=\exp(c\sum_F H_p)$ and $0<\lambda\le1$,
$$
 \|\sqrt W\,1_{[\lambda,1]}(R_s)\|^2\le\lambda^{-1}e^{C|F|}.        \tag{2}
$$
For one bond insert $W^{1/2}$ on both boundary rows. Its norm is at most $e^{C|F|}$ by (1), enlarging $C$. This is $\|\sqrt W R_s^{1/2}\|^2$. Invert the half power on the indicated band. Unlike the conditional Schur argument of [AG193 (6)](green193.md) there is no uniform exterior moment premise. In particular (2) applies after any prior waiting time to the normalized surviving part of a vector in the band.

For an arbitrary space-time mark (1) controls a product of two separated endpoint weights. It need not give the same moment under the square of just one endpoint. For a real unit vector $f$ in stationary Markov coordinates and a slab event $B$, there is the useful bound
$$
 E[f(X_0)^2 1_B]\le 2\|D_n(1_B)\|+
                   2\langle f,(1-P^n)f\rangle,                    \tag{3}
$$
where $P$ is $R_s$ conjugated by the positive vacuum. Indeed use $f_0^2\le2|f_0 f_n|+(f_0-f_n)^2$ and take absolute values **before** the operator estimate. On the physical band $[0,E]$ with energy $-m\log R_s$ the correction is at most $2nE/m$, regardless of the size of the event list making up $B$. This is small for $n=o(m)$, not the needed contraction at a fixed physical separation.

## 2. A simultaneous restriction and an adversarial control

Join faces of the slab sharing a vertex, with spatial wrap and no time wrap. This graph has absolute maximum degree $\Delta$. For an integer $\ell\ge1$ and $b>0$ discard any path admitting a connected set $F$ of size $k\ge\ell$ on which $\sum_F H_p\ge bk$. Write $B$ for this event. From a given first face a depth-first walk on a spanning tree has length $2(k-1)$ and visits precisely the set. Hence at most $\max(2,\Delta)^{2k}$ choices suffice. By positive kernel domination, the union bound and (1),
$$
  \|D_n(1_B)\|\le C V(n+1)
      \sum_{k\ge\ell} \exp\{-[cb-C-2\log\max(2,\Delta)]k\}.         \tag{4}
$$
Indeed on each event use $e^{-cbk}\exp(c\sum_F H_p)$. Entrywise domination suffices by testing against absolute values. Positivity here means nonnegative kernels, without any assertion that the event operator has nonnegative spectrum. The selection may search the whole slab after seeing it. Charging a single prescribed set in place of the sum would fail.

Choose a fixed sufficiently large $b$ so the exponent coefficient $d=cb-C-2\log\max(2,\Delta)$ is positive. On the retained paths every connected set of at least $\ell$ faces has fraction less than $b/t$ at actions above $t$. For example $t=\sqrt\beta$ corresponds to chords larger than $\sqrt2\beta^{-1/4}$ and the permitted fraction tends to zero at logarithmic running. This still permits isolated large faces and extensive smooth regions. An alternative is to discard paths with fraction at least $\eta$ above $t$ using $b=\eta t$ in (4), including growing $b$.

To test a one-endpoint shortcut, take instead independent copies of a two-state symmetric transfer with entries $1,\epsilon,\epsilon,r$ in row order, $\epsilon=e^{-\beta}$, $r=e^{-1/\beta}$, divided by its true Perron root $\rho$. It is positive definite at $\beta\ge2$ and its other ratio tends to one. Mark a crossing by $H=\beta 1_{\rm change}$. Inserting $e^{\theta H}$ for any fixed $0<\theta<1$ only replaces $\epsilon$ by $e^{-(1-\theta)\beta}$, so the marked norm is at most two per marked site per bond. The stationary mass of state one (the second state) is $p\sim\beta^2e^{-2\beta}$ by the Perron equation, and its probability of moving to zero is $(\rho-r)/\rho\sim1/\beta$. The centered unit eigenfunction $f=(1_{\{1\}}-p)/\sqrt{p(1-p)}$ therefore gives
$$
             E[f(X_0)^2 e^{\theta H}]
                   \ge(1-p)(\rho-r)e^{\theta\beta}/\rho\to\infty .
$$
This defeats the replacement from operator estimates alone, even for an increasingly slow eigenvector. It is not an isotropic Wilson field. Similarly a moment of a mark averaged given a mixed context and then multiplied by an arbitrary squared endpoint uses a new conditional branch. The alternating trace in (1) would no longer be the ordinary period. This is an obstacle to removing the context price in [EC225](entropy225.md).


### A bounded reading under a slow squared endpoint

There is a useful partial answer for the context tail. At one stationary crossing let $Y=X_0$, $W$ the transported next row, $T=(W_{<i},Y_{>i})$ **without** the earlier pin. Take a normalized real gauge-invariant $f$ on $Y$ at physical energies at most $E_0$, and $a=E[f\mid T]$. Apply [MX224 (2)](mixed224.md) at this single crossing with the earlier mark replaced by $f(Y)$, which leaves the same factorization. Projection onto the mixed row just before step $i$ loses at most the total. Dropping $Y_i$ then costs at most $\cosh^2\beta$ times this step's loss. Thus
$$
 \|f-a\|_2^2\le(1+\cosh^2\beta)(1-\|Pf\|_2^2)
                \le2(1+\cosh^2\beta)E_0/m .
$$
For any $0\le b\le1$,
$$
 |E f^2(b-E[b\mid T])|\le2\|f-a\|_2
$$
by subtracting $a^2$. For $S$ the sum of the 109 actual face actions of [EC225 §2](entropy225.md) around the crossing, there are absolute constants such that
$$
 E f(Y)^2 1_{\{\Pr(S>z\mid T)>\eta\}}
 \le \eta^{-1}\left(C e^{-cz}+C E_0/m+
                           C e^\beta\sqrt{E_0/m}\right),
 \qquad 0<\eta\le1.                                              \tag{7}
$$
To see this use $b=1_{\{S>z\}}$ and (1) over the slab from time $-2$ to 2. For the squared interior insertion use $u^2\le 2vw+(u-v)^2+(u-w)^2$, obtained by dropping $(u-v-w)^2$, with $u=f(Y)$ and $v,w$ its two endpoint values. The error terms together cost at most $8E_0/m$ by stationarity. Apply Markov to the conditional probability. For $\limsup\beta_m/\log m<1/2$ the two error terms vanish. The bounded reading matters. An $S$ far in this tail with tiny conditional probability can still dominate the near-critical exponential moment in EC225. Nor is the score in that note assumed to be a squared slow eigenstate.

## 3. The scalar filter on these slabs

Take integer $m\to\infty$ with $\beta_m\asymp\log m$ and $s\to\infty$ **first** at each cutoff. Write $W=(s/m)^3$, fix $A>0$, $0<a<b_1<\infty$ in physical energies, and take
$$
 n=m\lceil A\log W\rceil,\qquad
 \ell=\left\lceil(D+3)\log W/d\right\rceil,\qquad D>A b_1.
$$
At fixed $m$, (4) gives
$$
     \|R_s^n-L\|=o_m(W^{-D}),\qquad L=D_n(1_{B^c}).                 \tag{5}
$$
Here $o_m$ denotes little-oh in side with a cutoff-dependent rate. This retains a restriction on the **whole** slab of logarithmic physical length. Use the scalar projection $P_s$ of SR225. The event is translation, cubic and time-reflection invariant, so $L$ is symmetric and commutes with $P_s$. If also using the center projection, change the spatial links through a fixed wrapping sheet on every time row, leaving all faces invariant. Negative eigenvalues of $L$ are allowed.

For $0<a'<a<b_1<b'<\infty$ the number of eigenvalues of the true $H_s=-m\log R_s$ in $(a,b_1)$ in this sector is bounded above for all sufficiently large sides by the number of positive scalar eigenvalues of $L/\|L\|$ in
$$
                  (e^{-b'n/m},\, e^{-a'n/m}).                     \tag{6}
$$
Indeed $\|L\|=1+o_m(W^{-D})$ by (5). Normalization therefore changes (5) by at most a factor two. The ordered positive eigenvalues, padded by zeros if needed, change by at most the operator error by min-max. The lower endpoint of the original transfer window is at least $e^{-b_1} W^{-A b_1}$ and the two margins dominate the error. The norm can also be used without knowledge of the Perron divisor by forming the raw restricted kernel and dividing by its own norm. No semigroup law for $L$ is assumed.

Thus a polynomial rank upper on **one** enlarged band (6) with a common degree suffices in [SR225 (12)](scalar-rank225.md). This is insensitive to exponentially small overlaps. It also shows that if the positive local spectrum accumulates at zero then removing these path defects cannot restore polynomial counts on any such window. The operator error alone does **not** control a trace over infinitely many small eigenvalues or justify replacing all the alternating terms of SR225 (13). A massless Bose control tensored with a deterministic clean auxiliary field has no discarded paths and fails the count bound on every fixed positive band by SR225 §8. A massive Bose control with that same field has a polynomial count by bounding particle number. Neither control has Wilson dynamics. Local cleanliness alone gives no discrimination.

**Decision.** Retire paths with a sufficiently large connected average of face action as a necessary carrier of superpolynomial counts. Seek the scalar upper in (6) with the small and isolated defects still integrated and the exact interacting weights on the complement. An upper exponential in a positive power of volume would still allow the massless case. Keep the unselected zero sector and nontrivial matching separate. [Finite checks](cluster225.py) exercise the repeated transfer normalization, the one-endpoint counterexample and the two spectral margins. No independent or formal verification.

# EC310. Bounding the cost of a finite Wilson record even on a rare late unit

31 December 2026 UTC. Working argument on [FB310 §§1–3](band310.md) and the one-link comparison in [OM308 §1](omit308.md). [Exact controls](code310.py). Same-family analysis, without empirical input or independent verification.

## 1. Truncation

In the same ordinary isotropic four-dimensional Wilson SU(2) model, keep the notation of FB310. In particular $N=3s^3$, $b\ge2$ is the width in steps, $r=1/(4\sqrt\beta)$, $\beta\ge2$, and $Z$ gives the cells at all $b+1$ times in a common frame. Use a maximal $r/2$-separated net and its nearest-center cells with fixed ties, repeated in every row. Let $c_{i,e}$ denote the centers in the record. Define
$$
 B=\sum_{i=0}^{b-1}\sum_e\beta |c_{i+1,e}-c_{i,e}|^2,\qquad
 H=\sum_{i=0}^{b-1}\sum_e\beta(1-x_{i+1,e}\cdot x_{i,e}),
$$
using the actual transported links in $H$. Declare the record bad when $B>(4h+1/8)Nb$ and replace the whole bad record by a single erasure, producing $\widehat Z$. Indeed $B\le4H+Nb/8$ since each endpoint misses its center by at most $r/2$. Thus bad implies $H>hNb$. The event is reversal symmetric in the common frame.

Take any $h>2\log C_0$, where $C_0\ge1$ is the absolute convolution constant from OM308 for $\beta/2$ versus $\beta$. Write $\eta=\exp[-(h/2-\log C_0)Nb]$. For every real stationary unit $v$, including every normalized late unit, $M\ge1$, $f=P^M v$, $Q=\|f\|^2$,
$$
 \boxed{\quad E\operatorname{Var}(f(X_0)\mid\widehat Z)
 \le (e^\Delta+1)\frac b{2M}(1-Q)+\eta Q .\quad}                  \tag{1}
$$
In the two-band ordinary circle with $t=2(b+d)$, $d\ge1$, let $\widehat A$ use both erased records. Then
$$
 \boxed{\quad e^{-D_t}\ge e^{-2\Delta}(\widehat A-4\eta).\quad}    \tag{2}
$$
For fixed $h$, the log of the number of possible values per band is
$$
                        O_h(N(\log(2+\beta)+b)),                    \tag{3}
$$
in place of $O(N(b+1)\log(2+\beta))$ from separate grids. This is a support bound after erasure, including every retained rare history. It is not an entropy claim.

## 2. Keep both ends of a bad path

For the one-step operator in the common frame, halve **only** the temporal coupling, leaving both spatial half actions and the original Perron divisor unchanged. Call the result $S_*$. The kinetic convolution comparison of OM308 gives $0\le S_*\le C_0^N S$ in quadratic form by tensoring, followed by the same spatial sandwich. The norm of $S$ is one. Indeed its strictly positive kernel has a unique positive top eigenfunction which is invariant by commutation with simultaneous gauge change, so the top agrees with that of $R=\Gamma S$. For the band operator $L_{\rm bad}=\sum_{z\ {\rm bad}}L_z$, the pointwise kernel bound is
$$
       L_{\rm bad}\le e^{-hNb/2} S_*^b,\qquad
       \|L_{\rm bad}\|\le e^{-hNb/2}\|S_*\|^b\le\eta.               \tag{4}
$$
Use the first inequality on absolute values. No form domination of arbitrary powers is assumed.

In the stationary law $|E[f(X_0)f(X_b)1_{\rm bad}]|\le\eta Q$ by (4) applied to $\Omega f$. Reversal gives
$$
 E[f(X_0)^2 1_{\rm bad}]
 = E[f(X_0)f(X_b)1_{\rm bad}]+\tfrac12 E[(f(X_0)-f(X_b))^2 1_{\rm bad}]
 \le\eta Q+\tfrac b{2M}(1-Q).
$$
This step is essential for arbitrary large amplitudes. A small unconditional probability gives no such bound on its own. Use FB310 (2) on the retained records by dropping nonnegative contributions, and the zero predictor on erasure. This proves (1).

On the ordinary circle the marginal probability of a bad band is at most $\eta$. To verify this, dominate its integrand by the first bound of (4) and insert the gauge projections using the unobserved gap. Let $R_*=\Gamma S_*$. This operator is positive semidefinite and $R_*\le C_0^N R$ in quadratic form. By Schatten Hölder on the $t$ steps and eigenvalue monotonicity,
$$
 e^{-hNb/2}\operatorname{Tr}(R_*^b R^{t-b})
 \le e^{-hNb/2}\|R_*\|_t^b\|R\|_t^{t-b}\le\eta Z_t .
$$
Under both pairings the event that one of four bands is erased has probability at most $4\eta$. Hence its contribution to affinity is at most $4\eta$ by Cauchy. Every other term is unchanged from FB310. This proves (2). The upper on $-\log\widehat A$ in [RB310 (1)](reflect310.md) also survives, by data processing.

## 3. Count once, then compare with the smallest possible loss

The net packing bound gives
$$
 \sup_c \sum_{c'} e^{-\beta|c-c'|^2}\le C_1<\infty
$$
over centers $c,c'$. Indeed the shell $j/\sqrt\beta\le|c-c'|<(j+1)/\sqrt\beta$ contains at most $C(j+2)^4$ centers by disjoint ambient four-balls of radius $1/(16\sqrt\beta)$. Hence the number of retained arrays is at most
$$
   (C\beta^{3/2})^N\,
   \exp((4h+1/8)Nb)\,C_1^{Nb}.
$$
Sum $e^{-B}$ along each link path after choosing its first center. Add one erasure value. This proves (3) without assuming independence of the paths under Wilson.

For a version with relative error let $l=\exp(-4\beta N)$. The raw one-step kernel before Perron division lies between $l$ and one by the face count. Its Perron value is at least $l$ by the constant trial, hence $G_1\le4\beta N$ by the diagonal trace. Also $\sup\Omega\le1/l$ for the Haar unit top by its eigen-equation and Cauchy. The Markov transition density against stationary measure is therefore at least $l^3$. Subtracting that constant part leaves a stationary probability operator after rescaling. For $v$ orthogonal to constants, $1-Q\ge l^3$. Take
$$
                 h=2(\log C_0+1+12\beta/b).
$$
Then $\eta=e^{-Nb}l^3$, $\eta Q\le e^{-Nb}(1-Q)$ and $\eta e^{D_t}\le e^{-Nb}$ since $D_t\le 2G_1$. Thus
$$
 \begin{split}
 E\operatorname{Var}(f(X_0)\mid\widehat Z)
    &\le [(e^\Delta+1)b/(2M)+e^{-Nb}](1-Q),\\
 D_t &\le-\log\widehat A+2\Delta+4e^{-Nb}.                          \tag{5}
 \end{split}
$$
For the second use $\widehat A e^{D_t}\le e^{2\Delta}+4e^{-Nb}$ and $\log(1+x)\le x$. This very small one-step loss is used only to price the erasure. On $\beta=O(\log m)$, $s\ge c m$ for fixed $c>0$, and $b$ as in FB310, the chosen $h$ stays bounded, giving log alphabet $O(s^3\log s)$ on **both** physical tests, including rapidly growing volumes. The conclusion about stationarity in (5) still costs $b/M$.

A rare erasure of probability $p$ can carry a normalized square of total mass one for a general joint law. For a centered example let the erasure hide a fair sign on that event, multiplied by $p^{-1/2}$ and zero elsewhere. If the event and sign persist, (4) cannot hold with $\eta<1$ on this part. The bilinear test rejects this failure mechanism even when $p$ vanishes. Signs recorded on the retained arrays remain a counterexample to inferring a gap solely from (5).

**Decision.** Work on the retained array table, including its smallest masses. At $s=2t$, $t/m\to A_0>0$ seek $\widehat A\ge41/50+\epsilon$ uniformly. For the early GA30 test seek the sublinear log upper in FB310. These estimates are open. The reduction does not bound the information carried by the retained arrays or supply a nontrivial match or vacuum simplicity.

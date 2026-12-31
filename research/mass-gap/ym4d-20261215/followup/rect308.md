# RA308. One smaller four-cube pays for all three spatial insertions

31 December 2026 UTC. Working argument and same-family reading on [PE55 §1](period55.md), [TL124 §1](lifts124.md), [TT62 §§3–4](tensor62.md) and [AR60 §1](array60.md). [Finite controls](rect308.py). Same family, no independent check or empirical input.

Use the translation-invariant infinite-volume Gibbs law at each cutoff with the axial and diagonal reflection, swap, positivity and transfer inputs of TT62. No ergodicity or phase choice is required. Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ on each positive face at one common $0<\beta<\infty$ throughout each comparison. For any even spatial rectangle $L$ of volume $V$, divide the time transfer, with integrated temporal links and both spatial half weights, by its own Perron value $\lambda_L$. Put
$$
 R_L=T_L/\lambda_L,\qquad G_L(t)=\log\operatorname{Tr} R_L^t,\qquad
 d_L=\log\lambda_L-VP_\infty,\qquad
 A(a)=\log Z(a^4)-a^4P_\infty .
$$
Here $Z$ is the full unnormalized integral and $P_\infty$ its bulk log pressure per site. A single side denotes a cube.

Let integer inverse spacing $m\to\infty$, $D=\lceil\log^2 m\rceil$, $n=\lfloor m^{1/3}\rfloor$, $b=2mDn$. Take any even side $s\ge64 b$, $S=s/m$, $2u/m\sim C_*\log S$, $C_*>0$. Suppose
$$
 G_s(2u)\le S^{\delta+o(1)},\qquad 0\le\delta<3,\qquad
 \boxed{A(2b)=o(n^3).}                                               \tag{1}
$$
Then every matched bounded local reading has zero spectral weight in $(0,(3-\delta)/C_*)$. Only the early heat uses $s$. In particular $G_{2b}(b)=o(n^3)$ suffices for the other test by PE55 (1), since $A(2b)=2b d_{2b}+G_{2b}(2b)\le15G_{2b}(b)$. At $s=m^{12}$ this permits a compact excess of order $m^{1-\epsilon}$ for any fixed $0<\epsilon<1$, even if the later heat on side $s$ is large. The power on the compact **physical** side $2b/m$ can be any fixed power below three.

## 1. The cost against an arbitrarily long past

Use an even rectangle $L=(L_1,L_2,L_3)$ with $L_i\ge2b$. In its strict inner half-side box take gauge invariant records $U$ through time zero with arbitrary finite past depth, and $W$ on $[b,2b]$. Allow independent private coins. In the original infinite law,
$$
 I(U;W)\le G_L(2b)+3bd_L
 \le \frac{3V}{2(2b)^3} A(2b).                                    \tag{2}
$$
For the first inequality use the rectangular PE55 extension. In its tiling take spatial cells $L_i/2$ wide, time cells of length $N+1$, the large side a common multiple of all $L_i,N+1$. Use the same $1/8$ test. The three Hilbert–Schmidt folds give lengths $L_i$ and overall exponent equal to the large spatial volume divided by $V$. The eight-image Hölder step, free transition comparison and bulk subtraction therefore give entropy at most $(N+1)d_L+O_{L,\beta}(1)$ for the inner history against the stationary rectangular law. Lifting with its true conditional exterior and time averaging as in PE55 yields one stationary extension with conditional path entropy at most $td_L$ for every $t$. Nonnegativity of $d_L$ follows also by pressure monotonicity in each inverse length.

Here is the part of TL124 needed on that extension. The expected one-step conditional relative entropy given the last $k$ steps and the current row, against the reference Markov transition, is nondecreasing in $k$ by convexity. Its first $t$ values sum to at most $td_L$, so every value is at most $d_L$. Thus the next $b$ steps given $U,X_0$ cost at most $bd_L$ in mean, as do the $b$ steps after $X_b$ given $U,X_b$. The reference is Markov. The extension need not be.

Write $l^2\pi$ for the extension row law in reference stationary coordinates. Take finite letters $i$ of $U$ with $c_i(x)=\Pr(U=i\mid X_0=x)$ and masses $p_i>0$. Replace the reference start factor $l(X_0)^2$ by $l(X_0)l(X_b)$ in the first comparison, leaving the expected log ratio unchanged by stationarity and finite row entropy. The latter follows from bounded transition density at fixed rectangle and the one-step comparison. Project to $(U,X_b)$ with true law $P$. Its relative entropy against $Q(i,dy)=l(y)R_L^b(lc_i)(y)\pi(dy)$ is at most $bd_L$. Against $M(i,dy)=p_i l^2(y)\pi(dy)$, Jensen gives
$$
 I(U;X_b)\le 2D(P\Vert Q)+\log\int(dQ/dM)^2 dM
 \le 2bd_L+G_L(2b).
$$
Indeed the columns $lc_i/\sqrt{p_i}$ form a contraction by weighted Cauchy, so the summed squared norms after $R_L^b$ are at most $\operatorname{Tr} R_L^{2b}$. Zero densities may be dropped. Work on raw rows with the integrated reference transfer, whose nonzero spectrum is physical. The second comparison bounds the conditional information of the remaining steps given $X_b$ by $bd_L$. Projection and finite partition refinement give the first inequality in (2). For the second, $G_L(2b)+2bd_L=\log Z(2b,L)-2bVP_\infty\le V A(2b)/(2b)^3$ by shrinking each transverse period to $2b$. Ordinary log pressure per site increases upon shortening a side by the positive transfer trace and sequence norm monotonicity. Both summands are nonnegative.

## 2. Insert whole rows of copies

Rescale a real gauge invariant future word $F$ with bounded physical widths so $|F|\le1/4$, and take $f=F-\tau_{m e_0}F$. Then $|f|\le1/2$ and its expectation is zero. Both time orders satisfy TT62 (1) uniformly as the physical return delay $h\to\infty$, because the reversed word is the negative difference of the reversed original up to positioning, and $\sup_{x\in[0,1]}x^{mh}(1-x^m)\le1/(1+h)$ for integral $h$.

On one spatial $b$-cube place $n^3$ translates of $f$ at pitch $mD$ in each axis. Draw independent signs conditional on the field with these means. In TT62 notation use the word $2f$ and $B=2$. Within this base array let $\eta_m$ be the largest mean squared prediction from earlier signs in lexicographic order. Then $\eta_m=o(1)$ by TT62 §§3–4. Indeed one first-coordinate plane has $n^2=o(mD)$ signs, and the physical pitch exceeds the squared logarithm of $64Dn$ for large $m$. Use $64mDn$ as the auxiliary size parameter in that interpolation only. The prediction uses the infinite law. No heat on that auxiliary side is invoked. Hence entropy per sign is at least $\log 2-\eta_m$ by the elementary binary entropy bound.

Take $k=\lfloor s/(64b)\rfloor$. In each spatial direction successively make $k$ translated copies separated by pitch $2b$. Before insertion number $q+1$, $q=0,1,2$, each copy has $n^3 k^q$ signs. A new copy lies in a slab of width $b$ in the insertion direction and is at distance at least $b$ from all earlier copies. Use (2) in that direction with transverse periods $8bk$ on the $q$ filled axes and $8b$ on the others, including physical time. The transverse spans are below $2bk$ and $b$ respectively. The entire past fits regardless of its longitudinal length. Thus each copy costs at most $96 k^q A(2b)$ information against its predecessors. The entropy chain over the $k$ copies divides this cost by $n^3 k^q$ per sign. No independence between copies is presumed. The three insertions together give, for $N=(nk)^3$ signs $X_i$ in any fixed order and $p_i=E[X_i\mid X_{<i}]$,
$$
 \frac1N\sum_i E p_i^2\le 2\eta_m+576 A(2b)/n^3 .                    \tag{3}
$$
Use binary Pinsker after all insertions. Enlarging all three transverse sides at the first cut, or charging for the entire temporal depth of the past, would lose the cancellation of $k^q$.

## 3. The positive band

Write $P_i$ for the average of $p_i$ over all private coins at fixed field, and $D_i=f_i-P_i$. Then $E D_i^2\le1$ by conditional expectation and $E P_i^2\le E p_i^2$. The opposite array $Y$ of **real** reflected marks across time gap $u$ determines every opposite $D'_i$. The whole array fits in the strict spatial half-side box for $s$. As in (2) with gap $u$ and future width $w=O(m)$, $I(X;Y)\le G_s(2u)+(2u+w)d_s\le29G_s(2u)$ eventually, by PE55 (1) and $2u\le s/2$. In (2) take the past record to be $Y$ and the future record to be $X$. The proof there charges $2u$ steps for the gap and $w$ for the future, independently of the duration of the past. With $H_m=-m\log R_\mu$ the infinite-law physical Hamiltonian, AR60's chain gives
$$
 \begin{aligned}
 \sum_i\langle[D_i],R_\mu^u[D_i]\rangle
 &=\sum_i E[(X_i-p_i)D'_i]\le\sqrt{2N I(X;Y)},\\
 \|1_{[0,E]}(H_m)[f]\|
 &\le \sqrt{2\eta_m+576 A(2b)/n^3}
   +\left(58e^{2uE/m}G_s(2u)/N\right)^{1/4}.                    \tag{4}
 \end{aligned}
$$
In the first line use conditional expectation on $Y,X_{<i}$, binary Pinsker and Cauchy. In the second use the averaged direct sum norm, spectral restriction and raw contraction. Since $k\ge s/(128 b)$, $N\ge(S/(256 D))^3=S^{3-o(1)}$. This proves the exclusion for $f$ below every $E<(3-\delta)/C_*$. The multiplier $1-e^{-H_m}$ of the original word is bounded below on every closed positive subinterval. With convergence of positive-buffer reflected Grams at fixed delays to a strongly continuous positive semigroup, continuous cutoffs there pass by polynomial approximation in $e^{-H_m}$. Totality gives the edge above the full kernel, including all normalized surviving states after any limiting wait. Clipping gives the same for uniformly integrable raw squares. No convergence at growing physical times or normalization of disappearing cutoff outputs is used.

For a bounded $F$ scaled as above with a fixed positive lower bound on its buffered energy weight in $[e,E]$, $e>0$, the same argument gives a lower bound $G_s(2u)\ge c N e^{-2uE/m}$ under the compact test alone. No such interacting witness is proved here. Compare [ET41](et41.md) with sublinear pressure at a subpower side and [TL125](lifts125.md) with later estimates on the large cube. The two sizes in (1) can be very different. For example as algebraic heat data on $s=m^{12}$, $G_s(t)=\Theta(S^2)$ on all tested periods and $A(2b)=\Theta(m^{1/2})$ meet (1) with $\delta=2$ but fail $G_s(t)=o(s)$. These figures are not a construction.

For a massless control on physical width $R$, independent two-level factors with energies $2\pi|j|/R$, $0<|j|_\infty\le R$, have bounded log heat at period $R/2$ by summing $Ck^2e^{-\pi k}$ over shells. They fail the early upper for every $\delta<3$ by counting the cube $0<|j|_\infty\le c S/\log S$ at physical period $C_*\log S$. Adding fixed energy $g>3/C_*$ to every excitation passes both heat tests. A separate sign with energy $S^{-2}$ changes the early log heat by at most $\log 2$ yet collapses to zero. These spectral controls test the heat conditions only. Vacuum simplicity still needs a separate argument, for instance [HV307 (7)](vacuum307.md) under its additional hypotheses.

**Decision.** Test $G_{2b}(b)=o(m)$ on one intermediate cube at the same tuning as the early subcubic upper. The argument gives neither upper, a total nontrivial interacting match, vacuum simplicity nor uniform relative loss on arbitrary cutoff survivors. Searches of main and open PRs for Wilson rectangular entropy phase packing, arbitrary past and rectangular pressure returned no matches. A targeted literature search for Wilson SU(2) pressure, transfer mutual information and reflection positivity turned up finite-temperature chessboard bounds. No external theorem from those results enters this argument.

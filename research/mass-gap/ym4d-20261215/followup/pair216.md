# PM216. Opposite momenta in two copies of the ordinary circle

27 December 2026 UTC. Working finite-volume comparison for the pure isotropic four-dimensional SU(2) Wilson theory of [AH216](adhesion216.md). A single product fit in AH216 (2) asks for affinity tending to one. Here the original affinity can tend to zero. The price is a second copy, a doubled period in the conclusion, and, for fixed-error approximations, independent repetitions. The interacting upper is open.

## 1. Project the amplitudes before squaring

Keep AH216 notation $K=T/\|T\|$, $G_b=\log H_b$, $H_b=\operatorname{Tr}K^b$, spatial volume $V=s^3$ and ordinary period $B=2t\ge4$ with $s\ge4$. Write $\Gamma$ for the $V$ spatial translations, acting by permutations $U_g$ of whole rows. For each momentum character $p$ put $h_p=\operatorname{Tr}_p K^B$, including the Perron state at zero. Use **only two rows**, at $0,t$. On each link use identical positive-Haar bins of chord diameter at most $d$. Let $J$ be the joint probability matrix of these two binned rows. Define
$$
 A_{ij}=\sqrt{J_{ij}},\quad F=\|A\|_{\rm op},\qquad
 W=\frac1V\sum_{g\in\Gamma}\langle A,U_g A\rangle_{\rm HS}^2,\qquad
 S=\sum_p h_p^2 .
$$
The action on the matrix translates only its first argument. For $q=C\beta Vd$ with an absolute $C$,
$$
 H_{2B}\ \le\ S,\qquad
 e^{-2q} S\ \le\ W/F^4\ \le\ e^{2q} S,\qquad
 S\ \le\ H_B^2.                                                    \tag{1}
$$

Indeed the exact pair density against row Haar is $K^t(x,y)^2/H_B$. The operator norm of its square root is $H_B^{-1/2}$, and the one-sided translated overlap is $\operatorname{Tr}(K^B U_g)/H_B\ge0$ by direct integration. Squaring and averaging gives $S/H_B^2$ by character orthogonality and $h_p=h_{-p}$ by reality. Each squared sector sum includes the sum of the squared eigenvalue powers. Lifting the binned probabilities by independent Haar in each bin gives the same finite operator norm and overlaps, since normalized bin indicators are orthonormal. The original log density oscillates by at most $q$ per bin rectangle by changing the incident faces before integrating, so the lift is within $e^{\pm q}$ pointwise. Binning increases both product affinity and translated overlaps. Thus $H_B^{-1/2}\le F\le e^{q/2}H_B^{-1/2}$, and each overlap increases by at most $e^q$. This proves (1).

Define the finite nonnegative matrix and probability
$$
 C_2=\left(V^{-1}\sum_{g\in\Gamma}U_g\otimes U_g\right)(A\otimes A),
                  \qquad D_{ij}=(C_2)_{ij}^2/W .                     \tag{2}
$$
The projection averages **one common translation**, hence pairs opposite momenta. Its squared Hilbert–Schmidt output norm is exactly $W$ by expanding the projection once. The matrix $A$ is symmetric and entrywise positive. Its positive semidefiniteness is unnecessary. It commutes with translations by homogeneity, so its unit positive top vector is translation invariant by simplicity. Tensoring the vector proves $\|C_2\|_{\rm op}=F^2$. In particular $W\ge F^4$ and $\mathcal F(D)=F^2/\sqrt W$ in AH216 notation. Always $W\ge1/V$ by its identity term. A bound on the excess relative to $W$ can therefore cost up to $V$ times the corresponding absolute error. No unknown Perron factor enters (2).

## 2. How much approximation error is admissible?

Take $n$ independent copies of the **whole probability** $D$, with all first arguments on one side of the matrix. If an ordinary real or complex rank-$r$ matrix approximates $D^{\otimes n}$ to total entrywise $\ell^1$ error $\epsilon<1$, then
$$
 \boxed{\qquad G_{2B}\le\log S\le
        2q+\frac1n\log\frac{r(1+\epsilon)}{(1-\epsilon)^2}.\qquad}    \tag{3}
$$
This is [AH216 (3)](adhesion216.md) applied with product affinity $(F^2/\sqrt W)^n$, then (1). Conversely the best product affinity gives a rank-one probability approximation with error at most $2\sqrt{1-(F^4/W)^n}$ by Cauchy on the sum and difference of square roots. In particular a fixed tolerance below one at rank one is possible once $n\log(W/F^4)$ is sufficiently small. Thus repetition incurs a precision price. Reusing the same two copies $n$ times does not implement the tensor power.

Let $B\sim C_*m\log L$, $L=s/m$, $\beta\asymp\log m$, spatial limit first at each sufficiently large $m$. For $\gamma>0$ take $n=\lceil L^\gamma\rceil$ and $d=L^{-\gamma-1}/((1+\beta)V)$. A separated net gives $O(d^{-3})$ bins. Storing the two rows costs $O(\log L)$ bits per read link and $O(1/m)$ per original space-time site at fixed $C_*,\gamma$ in the iterated order, before copies. Allow $r$ polynomial in $L$ and $\epsilon$ bounded away from one. Then $S-1\le L^{-\gamma+o(1)}$. This yields a full centered physical norm upper $e^{-\gamma u/(2C_*)}$ at every fixed increment $u>0$ in the iterated upper limit, also after any wait. On exact zero momentum use $h_0-1\le\sqrt S-1$, giving $e^{-\gamma u/C_*}$. There is no missing spectral multiplicity. At the original period (3) gives only
$$
 H_B-1\le \sqrt S-1+\sqrt{(V-1)(S-1)}                              \tag{4}
$$
by Cauchy. The second term loses $L^{3/2}$ and halves the decay exponent. A large polynomial rank on one unrepeated pair only gives the logarithmic allowance of [GA30.5](activation30.md), with its separate hypotheses.

## 3. Discrimination and failure tests

* On $N=L^3$ states with regular spatial translations take the refresh kernel $K=\Pi+\rho(I-\Pi)$, $\Pi$ uniform averaging, with $\rho^B=L^{-a}$ and $3/2<a<3$. Use exact rows. Then $H_B=1+(N-1)L^{-a}$ diverges, $F\to0$, while $S=H_{2B}=1+(N-1)L^{-2a}$. The rank-one fit to the repeated $D$ succeeds with vanishing error for $\gamma<2a-3$. The single ordinary joint $J$ admits no rank-one fit at any fixed error below one by AH216 (3). The massive example has physical energy tending to $a/C_*$ and shows the loss in (4) is real. This is a finite transfer control, not a Wilson dispersion claim.
* Tensor any system with a two-state stationary bit on which translations act trivially, with either stationary mass in $(0,1)$ and physical energy $L^{-2}$. It multiplies $S$ by $(1+e^{-B/(mL^2)})^2\to4$, however small the stationary mass. On the bit alone one copy of $D$ has rank at most four even with zero error. Alternatively take a fair bit and let an order-two translation character exchange its states. The one-copy zero-momentum heat is then exactly one, but $S=1+e^{-2B/(mL^2)}\to2$. Independent translations in (2) would miss this state. These examples use exact bit readings. A fixed tolerance in (3) requires rank exponential in $n$ in both hidden tests.
* A massless Bose cube with the zero oscillator omitted has $\log H_{2B}\gtrsim(L/\log L)^3$ by counting the modes with physical energy at most $m/(2B)$. The polynomial rank and fixed error budgets above cannot cover it. [DG216](diagonal216.md) gives a physical momentum cone on a local completion. It does not control the finite-torus density of levels at momenta tending to zero, or enforce uniqueness at zero. No finite-volume cone was inserted in (1).

**Decision.** Try an ordinary signed approximation of powers of (2), preserving the common translation constraint. The required estimate is on the normalized matrix including the factor $W$, with (3)'s rank and error budgets. Compare [TH145 (1)–(3)](theta145.md), where a translated closure reads a limiting momentum law under separate heat and matching assumptions, and [SEAM50](seam50.md), where exact spatial averaging is on a stationary density. The present test uses ordinary thermal data, pairs all opposite momenta and keeps static sectors. Applying the original heat test directly at $2B$ also detects every state. The gain here is to use only period-$B$ input and tolerate a large population dispersed across momenta there. Main and open-PR searches for “thermal momentum collision” and “Wilson translation affinity” returned no matches. [Finite checks](pair216.py) test the projected probability, rates and obstructions. No physical upper, independent verification or interacting construction is claimed.

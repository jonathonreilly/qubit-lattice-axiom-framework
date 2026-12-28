# TP237. Signed thermal pairs and a Wilson obstruction to taking absolute values

28 December 2026 UTC. Working argument on the supplied model. A ratio of two binary tests bounds the entire second level without a heat promise. Taking absolute values after integrating any fixed number of periods loses that bound on Wilson itself in the spatial-first limit, on the stated input from [SP235](shuffle235.md). No successful physical upper on the signed test is proved.

## 1. The two readings

Use [TG236 §1](gram236.md) with the ordinary isotropic pure SU(2) action in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$, even spatial side $s\ge6$. Keep both spatial half weights and integrate time links. Write $T$ for the transfer in Haar space, $\lambda$ for its Perron root, $\psi$ for its positive unit eigenfunction, $P$ for its ground-state Markov conjugate in Perron units and $q_m=\|P^m|_{\mathbf1^\perp}\|$. For integers $m,n\ge1$, $b=nm$, read one row per ordinary Wilson circle of period $2b$. Put
$$
 D(y)=T^{2b}(y,y),\quad \nu(dy)=D(y)\,dy/\operatorname{Tr} T^{2b},
 \quad K(y,z)=\frac{T^{2b}(y,z)}{\sqrt{D(y)D(z)}}.
$$
Every entry is positive and at most one by Gram Cauchy. Multiplication by $\sqrt{d\nu/dy}$ conjugates $K$ on $L^2(\nu)$ to $T^{2b}/\operatorname{Tr} T^{2b}$. Its top eigenvalue is $a=1/Z_b$ with $Z_b=\operatorname{Tr}(T/\lambda)^{2b}$, the next is $ar$ with $r=q_m^{2n}$. The top unit eigenfunction is $u=\psi/\sqrt{d\nu/dy}$. On two independent rows per endpoint use
$$
 W((y,h),(z,k))=
 \tfrac12[K(y,z)K(h,k)-K(y,k)K(h,z)].                             \tag{1}
$$
For the swap $S$ of a row pair, $W=(K\otimes K)(I-S)/2$ is positive semidefinite. Its eigenvalues on antisymmetric tensors are the pairwise products of distinct eigenvalue slots of $K$. It vanishes on symmetric tensors. Thus $\|W\|=a^2r$. Both kernels have Gram diagonal at most one. Zero second level gives $W=0$.

Here is the binary test on a real kernel $H$ on either one row or one pair with the indicated probability law. Use $d$ independent copies at each of two independent endpoints $X,Y$. Use the same bounded measurable real score $f$ on each copy. For any $c>0$ let
$$
 E=\{c\le\prod_{i=1}^d f(X_i)<4c\},\qquad
 B_d(H)=\sup_{f,c}
 \frac{E_{X,Y}\big[1_E(X)1_E(Y)\prod_{i=1}^d H(X_i,Y_i)\big]}
 {\Pr(E)} .                                                        \tag{2}
$$
Use only positive denominators. Here $E$ as a function of an endpoint denotes the same event at either end. For $K$ take nonnegative scores. For $W$ take antisymmetric scores. The tests cost $2d$ or $4d$ independent ordinary circles per draw of a numerator with a predetermined event. They also require the exact marginalized arcs. This is a population supremum, with neither a sampling budget to optimize it nor a relative error guarantee for rare events.

For $0<z\le1$ set $J_d(z)=2+\lfloor(d/2)\log_2(1/z)\rfloor$. For $H=K,W$ and $\rho=\|H\|>0$,
$$
 \frac{\rho^d}{16J_d(\rho)}\le B_d(H)\le\rho^d .                   \tag{3}
$$
Indeed choose a top real unit eigenfunction $f$ with the required symmetry. In the $W$ case it can even be restricted to $u(y)u(h)(v(h)-v(y))/\sqrt2$ with $v$ a second eigenfunction of $K$ divided by $u$. At finite Wilson size all these functions are bounded by continuity and strict positivity of $u$. Gram Cauchy gives $\rho f^2\le H(x,x)\le1$, by writing $H(x,y)=\langle w_x,w_y\rangle$ and applying Cauchy to $\int f w$. The product $F=\prod_i f(X_i)$ is unit in second norm and its positive side carries at least half the squared mass, by sign symmetry for $W$. Dropping $F<1/2$ from the positive side loses at most $1/4$. Among dyadic intervals $[2^j,2^{j+1})$, $-1\le j\le J_d(\rho)-2$, some interval carries squared mass at least $1/(4J_d(\rho))$. Take $c$ equal to its left endpoint. Enlarging to $[c,4c)$ preserves this lower. On any interval $[c,4c)$,
$$
 \frac{(E[F1_E])^2}{\Pr(E)}\ge \frac14 E[F^2 1_E],
$$
since $F^2\le4cF$ and $E[F1_E]\ge c\Pr(E)$. Positive semidefiniteness gives a lower by projecting onto $F$, whose eigenvalue is $\rho^d$. This proves (3), with the upper by the operator norm.

There is an extra factor for the signed test. If $F=\prod f$, take $G=\operatorname{sign}(F)1_{c\le |F|<4c}$. Projection of $1_E$ onto the subspace antisymmetric in each pair is $G/2$. Indeed any single swap reverses $F$, so the even part $1_{c\le |F|<4c}/2$ is killed and the odd part survives every such projection. Since $\|G\|_2^2=2\Pr(E)$ and $W^{\otimes d}$ is supported on that subspace, the quotient in (2) equals $\langle G,W^{\otimes d}G\rangle/(2\|G\|_2^2)$. In particular $B_d(W)\le(a^2r)^d/2$. The sign must be kept through the integration.

## 2. No heat premise for the relative upper

Put $R_d=(B_d(W)/B_d(K)^2)^{1/d}$. For $r>0$,
$$
 \frac{r}{(16J_d(a^2r))^{1/d}}\le R_d
                \le r(16J_d(a))^{2/d}.                            \tag{4}
$$
At $r=0$ use $R_d=0$. The heat itself obeys $B_d(K)^{-1/d}/(16J_d(a))^{1/d}\le Z_b\le B_d(K)^{-1/d}$. Even without any useful heat information, $a\ge a_*=\exp(-24\beta s^3)$. Indeed $e^{-12\beta s^3}\le T(y,z)\le1$ by the count of the two half spatial weights and the crossing. Thus $\lambda\ge e^{-12\beta s^3}$, $\operatorname{Tr}T^2\le1$, and $Z_b\le Z_1$ in the notation for $Z_b$. For $0<x\le1$ this gives the unconditional estimate
$$
 r\le \max\{x,R_d(16J_d(a_*^2x))^{1/d}\}.                         \tag{5}
$$
For $r\ge x$ the logarithm of the factor in (5) is $O((1+\log d+\log(2+\beta s^3+|\log x|))/d)$. Taking $d$ growing faster than $\log(2+\beta s^3+|\log x|)$ makes it $o(1)$, also for the factor in the upper in (4). No auxiliary time longer than the chosen period enters.

For example at $b=m$ and fixed $0<x<1$, a uniform upper strictly below one for $R_d$ with this choice of $d$ suffices for a uniform strict bound on $q_m^2$. At $L=s/m\to\infty$, $2n\sim C_*\log L$, $x=L^{-p}$ with $p>0$, $d$ of order $1+\log(2+\beta s^3+\log L)$ suffices for bounded factors. Then $R_d\le L^{-p+o(1)}$ implies $q_m^2\le\exp(-2p/C_*+o(1))$. If $\log Z_b\le L^{\delta+o(1)}$, $0\le\delta<1$ as in [GA30.5](activation30.md), even fixed $d$ costs only $L^{\delta/d+o(1)}$ in (5) with the given ceiling replacing $a_*$ and $L^{2\delta/d+o(1)}$ in the other direction. Thus $d>\delta/p$ suffices for a positive rate given that upper on $R_d$. All scores and copy counts may depend on the cutoff. The exponential rates concern the complete cylinder complement. A continuum inference additionally needs a common total unselected strongly continuous match at fixed physical times. A joint limit does not by itself identify the spatial-first theory.

## 3. A positive majorant fails on Wilson itself

First integrate any $\ell\ge1$ periods, retaining the same endpoint probability $\nu$. Put $A=|W^\ell|$ with absolute value **entrywise on the integrated kernel**. Let $V_t$ be the total variation distance, in $[0,1]$, of the direct and crossed assignments of two independent stationary row pairs at lag $t$. Then
$$
 V_{2b\ell}\ \le\ \|A\|/a^{2\ell}\ \le\ 1 .                       \tag{6}
$$
In fact $W^\ell=(K^\ell\otimes K^\ell)(I-S)/2$. For the upper, the entrywise majorant $(K^\ell\otimes K^\ell)(I+S)/2$ has norm $a^{2\ell}$ and one can test on absolute values of vectors. For the lower, test $A$ on the positive unit $u\otimes u$. The single direct factor $u(y)K^\ell(y,z)u(z)\,\nu(dy)\nu(dz)/a^\ell$ is exactly $\psi(y)(T/\lambda)^{2b\ell}(y,z)\psi(z)\,dy\,dz$. The absolute difference divided by two gives the TV distance. Every bounded operator with nonnegative kernel majorizing $A$ pointwise must pay at least the same amount. A positive weight for a Schur bound cannot reduce this spectral lower.

Use [SP235 §2 and Appendix (L1)–(L3)](shuffle235.md) on their inputs, including [QR129i (1)](rigidity129i.md). For $N=2$ the optimal success in assigning two labels with equal prior is $(1+V_t)/2$. Thus $V_{2b\ell}\to1$ as even $s\to\infty$ at fixed $\beta,b,\ell$. The same holds at fixed $\beta$ for $2b\ell=o(\log\log\log s)$, since the score length in (L3) can be a small constant times $\log\log s$ and the inverse signal is $\exp(O_\beta(2b\ell))$. This covers the spatial limit first for any finite $m$ and fixed $b=m$, also when $\ell$ is chosen separately at each cutoff before this limit. It gives no such conclusion at logarithmic physical period along a joint sequence. The ratio in (6) tends to one regardless of the unknown behavior of $r$. Even taking a root of order $\ell$ cannot repair the loss.

This obstruction also holds for the binary supremum itself with the same antisymmetric score class in (2). For even $d=2h$, $\rho=\|A\|>0$ and $J=2+\lfloor h\log_2(1/\rho)\rfloor$,
$$
          \frac{\rho^d}{128J^4}\le B_d(A)\le \rho^d .              \tag{7}
$$
Here $0\le A\le1$ by composing kernels with entries bounded by one against probabilities. The compact symmetric nonnegative kernel has a nonnegative unit eigenfunction $f$ at $\rho$, by taking absolute values in a maximizing Rayleigh quotient. Also $f\le1/\rho$ and $f$ is invariant under the within-pair swap, since the output of $A$ is. No quadratic positivity of $A$ is required.

For $h$ independent slots at each end write $F=\prod f$. Weight the independent endpoints by $F(X)\prod_i A(X_i,Y_i) F(Y)/\rho^h$. This is a symmetric probability with either marginal density $F^2$. Some two dyadic intervals indexed by $j,k$ in $-1,\dots,J-2$ carry joint mass at least $1/(2J^2)$ since the omitted marginal mass is at most $1/4$ per end. Take two independent copies, the first in the indicated intervals and the second in the reverse order. The two products of length $d$ then both belong to $[c,4c)$ with $c=2^{j+k}$, with joint probability at least $1/(4J^4)$ under the weighted law. Removing the two product factors costs at most $16c^2$ in the denominator of the lower bound. The event under the original marginal has probability at most $1/c^2$ by the unit second moment. The resulting cut is at least $\rho^d/(64J^4)$ for the symmetric score $f$. Multiply $f$ by the sign of the difference of a single plaquette half trace in its two rows. Ties have measure zero since the law has positive density against independent Haar and a Haar half trace has no atoms. Swapping the first pair at either endpoint preserves the entire unsigned integrand except for reversing the product sign there. Thus restricting to the positive sign at both ends divides the numerator by four and the denominator by two. This proves (7).

In the preceding spatial regime take even $d$ with $d/\log(2+\beta s^3\ell)\to\infty$. Then (3), (6), (7) imply
$$
 \left(\frac{B_d(A)}{B_d(K^\ell)^2}\right)^{1/d}\longrightarrow1 .
$$
Use (3) for $K^\ell$, still positive semidefinite with diagonal at most one, and $\log(1/\rho)\le48\ell\beta s^3+o(1)$ from (6). The obstruction is to taking absolute values inside this supremum or dominating the integrated determinant pointwise. It leaves the signed Wilson estimate open.

## 4. Controls and reading

A stationary bit with arbitrary mass $0<p_0<1$ and transfer $q I+(1-q)\mathbf1\pi$, $0<q\le1$, has $r=q^{2b}$, $a=1/(1+r)$. Its first thermal mass is $[r+(1-r)p_0]/(1+r)$. The pair eigenvector lives on the two opposite ordered labels with equal magnitude and opposite sign. A positive product sign event takes exactly half the squared mass for any $d$. Thus $B_d(W)=(a^2r)^d/2$ even if $p_0$ tends to zero arbitrarily fast. Indeed $W$ is rank one, and either sign part of its tensor eigenvector gives an upper on the squared correlation of any indicator by Cauchy. A bit with physical energy $L^{-2}$ or $2\pi/L$ has $r\to1$ at the logarithmic period. A static bit is a limiting example outside finite Wilson positivity.

For a gapped control at that period, take $j=\lfloor L^{\delta+p}\rfloor$ independent fair bits with fixed physical energy $p/C_*$, $0<p<\delta<1$. Then $r=L^{-p+o(1)}$, $\log Z_b=j\log(1+r)=L^{\delta+o(1)}$. The unsigned norm still fails. In the direct and crossed laws of (6) at $\ell=1$, the sum of $(Y_i-H_i)(Z_i-K_i)$ over the $j$ coordinates in sign notation has means $\pm2jr$ and variance at most $16j$. A sign decision gives $V_{2b}\ge1-8/(jr^2)\to1$. Therefore the obstruction can coexist with both the true gap and the requested heat ceiling. The product serves as a separate comparison model.

[Finite checks](upper237.py) use rational arithmetic for the bit, shell and sign controls, including a nonnegative kernel with a negative eigenvalue. Logarithms for dyadic indices are checked against exact inequalities. The decimal display of the final TV is rounded. Run with Python 3. Same-family work, no independent verification. For the comparison to finite binary norms see [Vsevolod F. Lev, Discrete norms of a matrix and the converse to the expander mixing lemma, Lemmas 3–4, pp. 10–11](https://math.haifa.ac.il/seva/Papers/DNorm.pdf#page=10). Lev splits the signs and discards small coordinates to control the size range of a finite vector. Here we truncate one tensor eigenfunction under its own probability and use a separate two-block argument for an indefinite kernel. For a distinct subtraction see [Aida Abiad and Sjanne Zeijlemaker, A unified framework for the Expander Mixing Lemma for irregular graphs and its applications, §6, Corollary 32, pp. 41–42](https://pure.tue.nl/ws/portalfiles/portal/346760304/1-s2.0-S0024379524003136-main.pdf#page=24). Their proof subtracts the Perron eigenvalue times the normalized Perron projector and identifies its action on the other eigenvectors. The determinant in (1) avoids supplying the projector to the test. Neither external estimate is assumed.

Default-branch searches for Wilson thermal cut discrepancy, Bilu Linial kernel, Wilson exterior square, Wilson tensor Gram and Lev discrete norm returned no hits. The corresponding open PR searches returned only broad consolidation or recovery PRs #10124 and #10172, with no matching result identified. No novelty claim. The physical signed upper, simple unselected vacuum and nontrivial total construction remain open.

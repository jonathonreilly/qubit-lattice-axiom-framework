# CH298. A common random factor cancels from two Wilson heat readings

30 December 2026 UTC. Working argument, [exact diagnostics](common298.py), [source tests](sources298.md). We use a different observation from [PS297](shuffle297.md). A bit exchanges adjacent pieces of one raw matrix. The common randomness below is across two integrations. The two short circles in the denominator themselves have separate independent variables.

## 1. The normalized test

Take isotropic pure SU(2), probability Haar, Wilson cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Write $Q_t=\operatorname{Tr}T^t$, $Z_t=Q_t/\lambda^t$ on the spatial $s^3$ torus, with integrated temporal links, both spatial half weights and ordinary Perron root $\lambda$. Use either a single $2t$-circle or two separate $t$-circles. Each graph has $N=2ts^3$ sites and $4N$ links. Put $Q^{(1)}=Q_{2t}$, $Q^{(0)}=Q_t^2$. The independent Haar variables used for integration will be shared at corresponding base link positions indexed by tail and direction. Only the two time seams change.

At each raw link draw $2q+1$ independent Haar elements grouped into $q$ ordered positions carrying pairs $(U_i,V_i)$ and a final element $Z$. Multiply all the factors in order, allowing a separate reversal of each pair. Let $\widehat Q^{(a)}$ be the average **Boltzmann weight** over the $2^{4Nq}$ bit assignments with this fixed array on graph $a$, with $2^{-4Nq}$ in front. No Wilson samples or Perron data are needed for this definition. This is an exponential sum. One cannot replace its terms by independent samples at no cost.

Let $s,t\to\infty,\ \beta\to\infty,\ \beta=O(\log N)$ and $\rho=(5/8)^q$. Write $R_a=\widehat Q^{(a)}/Q^{(a)}$. If $N\rho^4\to b\in[0,\infty)$, then
$$
 E R_a=1,\qquad E R_a^2\to e^{24b},\qquad
 R_a\ \Longrightarrow\ \exp(G-12b),\quad G\sim N(0,24b),              \tag{1}
$$
$$
 E|R_0-R_1|^2\to0,\qquad
 \frac{\widehat Q^{(1)}/\widehat Q^{(0)}}{Z_{2t}/Z_t^2}
       \longrightarrow1\quad\text{in probability}.                 \tag{2}
$$
Thus (2) works even at positive limiting variance of the individual readings. Independent arrays across graph choices fail (2) at $b>0$. For $N\rho^4\to\infty$ the individual relative second moments diverge. We make no converse for the ratio in that regime. Bounded $N\rho^4$ suffices for (2) by subsequences, including rounding the bit count upward at $\log N/(4\log(8/5))$.

## 2. Exact multiplier on a link

Let $A$ send a function of one Haar product to its average over the pair orders. This is conditional expectation given unordered pairs and the last element. Given the product $x$ in the original order, sample $q$ independent Haar pairs as before and set $Z=(W_1\cdots W_q)^{-1}x$ where $W_i=U_iV_i$. If $P_i=W_1\cdots W_{i-1}$, a reversal inserts
$$
 C_i=P_i U_i^{-1}W_i U_i W_i^{-1}P_i^{-1}.
$$
For any subset of reversals the result is the ordered product of its $C_i$ times $x$. The $C_i$ are independent central-law commutators because $U_i,W_i$ are independent Haar and conjugation by the fixed past preserves that law. This is a statement about the increments. The subset products share them.

In an irreducible representation of dimension $d$, Schur averaging of the conjugate of $W_i$ gives $\chi_d(W_i)I/d$. Integration against the inverse matrix gives $I/d^2$ by matrix coefficient orthogonality. Consequently $A^*A$ acts on those matrix coefficients by
$$
             w_d=\left(\frac{1+d^{-2}}{2}\right)^q .                 \tag{3}
$$
In SU(2) only constants have $d=1$. Put $\sigma=w_3$. In an abelian group this observation retains the complete product regardless of $q$.

## 3. Which supports survive

Let $p$ be the Wilson density divided by its partition, with product Haar reference. Then $R=A^{\otimes4N}p$. At a link conditioned on all others the density is proportional to $e^{h\cdot x}$ on the unit three-sphere, with $|h|\le6\beta$. A cap of radius $(1+|h|)^{-1/2}$ at the maximum gives the density bound $K=C(1+\beta)^{3/2}$. Any $j$-edge marginal has density at most $K^j$ by successive conditioning.

Decompose the product space orthogonally on each edge into trivial, fundamental ($d=2$) and higher ($d\ge3$) coefficients. These projections commute with vertex gauges. The support of a nonzero term, consisting of its nontrivial edges, has no leaf. Otherwise averaging the gauge at a leaf kills the term. By (3) the images of different terms remain orthogonal. For $\ell$ fundamental and $j$ higher edges the input squared norm is at most $4^\ell K^j$. Indeed integrate all inactive links, then at fixed higher variables apply the fundamental projections. Their evaluation kernels have second norm two per edge. Minkowski bounds the resulting second norm over the fundamental variables by $2^\ell$ times the marginal density on the higher ones. Its squared integral is at most $K^j$. Finally the higher projections contract. Thus the total squared cost for one support of size $k$ is at most
$$
                  z^k,\qquad z=4\rho+K\sigma=(4+o(1))\rho .         \tag{4}
$$
Here $K\sigma/\rho=K(8/9)^q=o(1)$ under the stated bound on $N\rho^4$.

There are at most $N C^k$ connected edge sets of size $k$, by walking on doubled edges. For side lengths at least five, nonempty leafless connected supports start at four, with equality only for elementary plaquettes. The sum over disjoint components is bounded by the exponential of the connected sum, since unordered selections occur with the factorial divisor. Those containing a component of size at least five cost at most $e^{O(Nz^4)}O(Nz^5)=o(1)$ in squared norm. Those with a four-cycle carrying a higher edge cost at most $e^{O(Nz^4)}O(NK\sigma z^3)=o(1)$. The squared tail for more than $k$ components is bounded by $\sum_{j>k} C_b^j/j!$ for a fixed upper bound on $N\rho^4$. This estimate uses no factorization of Wilson plaquette probabilities.

On a vertex-disjoint family $J$ of fundamental plaquettes the gauge-invariant subspace in this block is one dimensional, spanned by the unit product $\prod_{p\in J}\chi_2(U_p)$. Gauge away a tree in each cycle, then take its class functions in the one representation. The coefficient is the Wilson expectation of the same product. Uniformly at fixed $|J|=k$ it tends to $2^k$. Indeed the expected total action is at most $-\log Q$ by relative entropy against Haar, and $-\log Q\le CN\log(2+\beta)$ by restricting links to $\beta^{-1/2}$ caps. Translation and positivity bound $E(2-\chi_2(U_p))$ by $C\log(2+\beta)/\beta$ for every orientation, also on either identical short component. Telescope the bounded product. For $k=1$ this alone proves divergence of the second moment if $N\rho^4\to\infty$, from $6N$ orthogonal terms of squared cost $(4+o(1))\rho^4$.

## 4. Distribution and the common period

Write $b_p=2A^{\otimes4}\chi_2(U_p)$ using the four links of the face. The preceding estimates show that up to an error tending to zero in second norm as first $N$, then $k$ tend to infinity,
$$
 R=\sum_{j=0}^k\sum_{\substack{|J|=j\\\text{vertex-disjoint}}}
                       \prod_{p\in J} b_p.                           \tag{5}
$$
In the replacement at fixed degree the coefficient errors are uniform and the number of terms is at most $(6N)^j/j!$, with squared multiplier $\rho^{4j}$. Distinct families are orthogonal. The family count at fixed $j$ is asymptotic to $(6N)^j/j!$ by bounded degree. This proves the second moment in (1). In the same arrays, the two polynomials (5) agree except for families meeting a seam neighborhood of $O(s^3)$ plaquettes. Their squared contribution at each fixed positive degree is $O_j(s^3N^{j-1}\rho^{4j})=o(1)$. This gives the first part of (2).

For the denominator, under the array law $E b_p=0$, $E b_p^2=4\rho^4$ and distinct faces have zero covariance. Face families on disjoint vertex sets are independent. For every fixed $r>2$,
$$
                  E|b_p|^r=o(\rho^4).                               \tag{6}
$$
Indeed the averaged fundamental matrix at one link is the quaternion product of $(U_iV_i+V_iU_i)/2$ and the residue, using conjugate transpose on reversed links. Each averaged pair has length $a\in[0,1]$ with $E a^2=5/8$ by (3) at $q=1$ on the fundamental entries, and $E a^r<5/8$ since pairs of intermediate length have positive measure. Thus $E|b_p|^r\le4^r(Ea^r)^{4q}$.

In a fixed moment of $\sum b_p$ group the occurrences by connected components under vertex contact, including repetitions. Each component of size $h$ has $O_h(N)$ placements. Singletons vanish, distinct pairs vanish, equal pairs contribute $4\rho^4$, and any $h\ge3$ costs $o(\rho^4)$ per placement by Hölder and (6). Thus only Gaussian pairings remain and the sum tends in law to $G$ by moment determinacy. Also $\sum b_p^2\to24b$ in second mean by bounded dependence and (6), and $\sum |b_p|^r\to0$ in mean for integers $r\ge3$. The unrestricted elementary symmetric polynomials have the same fixed-degree limits as (5). In the square of their difference a forbidden pair of distinct touching faces either forms a component of size two with zero expectation or lies in a larger negligible component. Newton's identities, or formal expansion of $\prod_p(1+u b_p)$, now give joint limits equal to the coefficients of $\exp(uG-12bu^2)$. Sum to fixed degree then send the degree to infinity using the second-norm tail of (5) and convergence of the limiting series at one. This proves (1). The limit is strictly positive, so division gives (2) in probability. We do **not** infer convergence of inverse moments.

## 5. A lower obstruction at the seam

Test the laws of the same displays under the two normalized Wilson measures, with likelihoods $R_0,R_1$ against product arrays. Pick $n\asymp s^3$ vertex-separated temporal plaquettes crossing one joined seam, using a fixed spatial direction and spacing at least three. Observe only their four link displays. In the split geometry each such support is a forest, since the far spatial edge belongs to the other circle. The joint law there is exactly product reference by the free vertex gauges. In the joined geometry the same argument as (4)–(6), with only $n$ disjoint cycles, gives limiting likelihood $\exp(2\sqrt{b'}\,G_0-2b')$ for a standard normal $G_0$ if $n\rho^4\to b'<\infty$ and $\beta=O(\log n)$. Its total variation from reference tends to $2\Phi(\sqrt{b'})-1$ by bounded second moments, with $\Phi$ the standard normal distribution function.

If $n\rho^4\to\infty$, these restricted observations separate the two laws with error tending to zero. Use $\sum b_p$ with threshold $2n\rho^4$. Given all joined true links, (3) gives mean $2\rho^4\sum\chi_2(U_p)=(4+o_P(1))n\rho^4$ by the one-plaquette deficit. Conditional variance is at most $16n\rho^4$ by the independent bridges and the quaternion length bound, valid also given any true products. Under reference the mean is zero and variance $4n\rho^4$. Apply Chebyshev. This obstruction to matching is on the actual Wilson displays. It does not prove divergence of the unnormalized ratio.

## 6. Physical test and decision

For the actual positive transfer,
$$
   \log Z_t\ \le\ -\log(Q_{2t}/Q_t^2)\ \le\ 2\log Z_t              \tag{7}
$$
since $1\le Z_{2t}\le Z_t$. At $a=1/m$, $\beta_m\asymp\log m$, $L=s/m\to\infty$, $t/m\sim C_*\log L$, (2) estimates the middle quantity to $o_P(1)$, even though either raw estimate can fluctuate by order one relatively. [GA30.5](activation30.md#limits-and-discrimination) still needs an upper $L^{\delta+o(1)}$, $\delta<1$, on the actual log heat. The nonzero free massless Bose modes in a cube of momenta of order $1/\log L$ contribute at least $c(L/\log L)^3$ to (7), failing it. One extra static bit raises the middle by only $\log 2$. For the stronger [OR263 (1)](orbit263.md) use $s=2t$ at fixed positive $t/m$ with even $t$. A lower strictly above $41/50$ for the estimated ratio with probability bounded away from zero would suffice asymptotically for the true threshold. A near-static two-level factor forces the true ratio at most $1/2+o(1)$ however rare that level. A finite list of gapped modes passes for sufficiently large fixed physical time.

**Decision.** Keep the common integration. Independent estimates at this cost leave a nonvanishing relative error. The leading random plaquettes cancel, including with the Wilson normalization, but that calculation concerns noise about the respective true partitions. It leaves the value of their ratio unconstrained. Attack the signed change in the Boolean sums on joining the seams, with the common variables retained. The model still needs a nontrivial total interacting match, simple vacuum and a physical lower edge. The result is restricted to SU(2), with no general-group conclusion. Same-family readings and finite checks only.

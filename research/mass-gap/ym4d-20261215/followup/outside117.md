# OR117. Separating the scalar responses in the replica term

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, outside117. Working argument conditional on the local Wilson estimates in [SC116 §§1–4,7](signed116.md) and the expansion in [DC115 §6](cubes115.md). Same-family only. Independent and formal verification open. No empirical or framework inputs. Use exactly the single elementary square and its translates, the ordinary three-dimensional periodic Wilson row, actual crossing ratio and parameters of SC116. The temporal crossing restriction is still in force.

## 1. The estimate

Set $\varepsilon=\beta^{-2/3}\log^{16}(2\beta)$, so SC116 (11) has replica error $V\varepsilon^2$. Let $A=\beta(1-\operatorname{ReTr} U_p/2)$ on the **specified orientation**, and keep $U,D,Z$ of SC116 (5). For large $\beta$ and large even $B$,
$$
 \begin{aligned}
 \chi(J)&\le C\{1+\varepsilon\min(\chi(A),\chi(U))+V\varepsilon^4\},\\
 \chi(J)&\le C\{1+\varepsilon\chi(U)+\varepsilon^2\chi(Z)+V\varepsilon^6\}.                    \tag{1}
 \end{aligned}
$$
More generally for each fixed $n\ge2$ there are bounded radial marks $g_1=U,g_2=Z,g_3,\ldots,g_n$ with
$$
 \chi(J)\le C_n\left(1+\sum_{j=1}^n \varepsilon^j\chi(g_j)+V \varepsilon^{2n+2}\right).
                                                                    \tag{2}
$$
The constants need not be uniform in $n$. In particular the remainder of DC115 (18) for identical elementary squares is bounded by $C_n\exp(-cB)$ times the parenthesis in (2). These estimates replace the operator norm of SC116 (9) by scalar susceptibilities at a cost of a smaller volume term. No bound on these susceptibilities is assumed in (1)–(2).

## 2. Arbitrary fixed radial orders

Write $x=|Y|^2/v$ and let $P_j(x)$ be monic orthogonal polynomials for the three-degree chi-square law, $P_1=x-3$, $P_2=x^2-10x+15$. For any radial bounded Hilbert-valued mark $g$ let $L_j(g)=\int P_j(x)g\,d\gamma$ with the Gaussian and exponentiated argument convention of SC116 (2). At each fixed $r\ge1$, annihilating $L_j$ for $1\le j<r$ gives
$$
 \left\|E[g\mid\mathcal E]-Eg\right\|_2
 \le C_r R^{-2r}u^{6r},\quad
 R\le\min(R_*,s/10),\quad R_*=\lfloor\beta^{1/6}/\log(2\beta)\rfloor,
 \quad u=K_r\log(2R).                                            \tag{3}
$$
Here and below constants allow a fixed uniform bound on the marks. We detail the higher derivatives to specify the input beyond SC116. With $\lambda=\sqrt\beta$, on the good regressed ball there, a derivative of order $k\ge1$ of a scaled chord itself costs $C_k (H'_a)^k \lambda^{1-k}$ by the product rule on the four exponentials of affine links. The undifferentiated chord costs at most $2\lambda$. Consequently for $k\ge5$ the whole differentiated Wilson action costs $C_k R\log(2R)\lambda^{2-k}$ by SC116 (3), using $\sum_a H'_a\le CR\log(2R)$ and $\sup H'_a\le C$. Haar logarithms cost $C_k R\log(2R)\lambda^{-k}$ since the link angles stay strictly inside the chart. The reference Gaussian contributes zero. As $\lambda\ge R^3u^2$ on this range for large $R$, these are at most $C_k R^{-k}$. The first four derivatives still use the axial cancellation of SC116 §7. Thus after division by the value at zero each density derivative through order $2r$ costs $C_r R^{-k}u^{3k}$, by the chain rule and SC116 §1's uniform ratio bound. Integrate through degree $2r-1$ against $g-\int g\,d\gamma$. Spherical averaging changes any even homogeneous polynomial to a multiple of the corresponding power of $x$, and kills odd terms. This proves (3) by the same normalized remainder estimate, increasing $K_r$ for the omitted probabilities.

For $r=1$ the same estimate holds for $A$. The Gaussian extension is bounded by $|Y|^2/2$ by $1-\cos t\le t^2/2$. The genuine fourth moment is bounded by the OA64 chord tail used in SC116. On omitted sets pay $\|E[|A|1_{\rm bad}\mid W]\|_2\le\|A\|_4\Pr({\rm bad})^{1/4}$, including exceptional values of the conditioning data $W$ from SC116 §1. Polynomial factors in the Gaussian integral cost fixed moments. This justification also applies to a bounded vector mark plus a bounded vector coefficient times $A$, at any fixed order with the stated cancellations.

The first diagonal $L_1(U)$ is bounded away from zero by SC116 §2. Also $L_1(A)\to 3v_\infty$, $v_\infty=2/3$, by the Gaussian extension and dominated convergence. For the second diagonal use $L_1(Z)=0$. In the limiting notation there, $G\,d\gamma$ gives $x$ the law of $a$ times a three-degree chi-square variable. Under $H\,d\gamma$ the first two moments are $7a,75a^2$ by weighting by $(x/a-3)^2/6$. Hence
$$
 L_2(G)=15(a-1)^2,\qquad L_2(H-G)=20a(3a-2),\qquad
 L_2(Z)\ \longrightarrow\ 20a(2a-1)>0,                           \tag{4}
$$
where the last calculation uses $\alpha\to4a/[3(1-a)]$ and $a=(1+2/3)^{-1/2}$. This limit uses compact convergence and boundedness of the real marks on Gaussian arguments. The subtraction itself uses their **actual** Gaussian moments at each cutoff.

For each subsequent order $j$ one can use bounded functions $\exp(-l x)$ for $1\le l\le j$, using the scaled principal angle to evaluate $x$ on the Wilson square. Their limiting moment vectors of orders $1,\ldots,j$ span $\mathbb R^j$. Indeed integrating $P_k$ after changing the Gaussian variance by $t=(1+2l)^{-1}$ gives the factor $(1+2l)^{-3/2}$ times a polynomial of degree $k$ in $t$ with a zero of order $k$ at $1$. The degree follows from the leading moment. The zero follows by differentiating the Gaussian density in $t$ up to $k-1$ times at one, producing polynomials of degree below $k$. This leaves a Vandermonde matrix in the nonzero distinct $t-1$. The wrapped tails vanish by dominated convergence. Choose one of these marks outside the span of the preceding limiting columns and remove the first $j-1$ moments with the actual triangular system. The resulting $g_j$ is uniformly bounded and $|L_j(g_j)|\ge c_j>0$ for large parameters. Subtract the first $n$ columns from the true feature $F_P$, in order, to get a bounded remainder $R_n$ killing $L_1,\ldots,L_n$. The Hilbert–Schmidt coefficients are uniformly bounded at each fixed $n$. For the first inequality of (1) do this separately with just $U$ or just $A$.

## 3. Summation

For any centered feature $X$ write $\mathcal R(X)=\sum_y\|E[X(0)\otimes X(y)]\|_{\rm HS}^2$. By independence of the second row this is $\chi(J)$ for the centered $F_P$. It is also $V^{-1}\sum_k\operatorname{tr} S_X(k)^2$ by Parseval. If $X=\sum_{i=1}^p X_i$ on the same row then $S_X(k)\preceq p\sum_i S_{X_i}(k)$ by scalar Cauchy on every test direction. Positivity and the Hilbert–Schmidt triangle inequality give $\mathcal R(X)\le p^3\sum_i\mathcal R(X_i)$. Center all marks below.

For any scalar $g_j$ the near sum $d<6R_*$ costs $C_j$ by (3) on disjoint patches of radius $\lfloor d/10\rfloor$, capped at $R_*$, using conditional independence as in SC116 (7). Indeed the squared covariance is at most $C_j d^{-8j}\log^{24j}(2d)$ at large near distances. At larger distances replace one copy by its centered exterior conditional mean $Y$ at radius $R_*$. Extend the squared sum to all displacements. SC116 §4 and Parseval bound it by $\chi(g_j)E|Y|^2\le C_j \varepsilon^j\chi(g_j)$ by (3). In the coordinate normal to a square the insertion is a slice mark. In either in-plane direction it is a symmetric one-step kernel, so all noncontact autocorrelations at fixed transverse Fourier momentum are nonnegative. This is sufficient for the comparison to zero frequency, with no diagonal reflection. If the torus is too small for these far distances use only the near argument. For $R_n$ use (3) at both ends at order $n+1$. Its squared covariance norm beyond $6R_*$ costs at most $C_n \varepsilon^{2n+2}$ per displacement. Summing proves (1)–(2).

## 4. The orientation cost as a difference of unmarked Wilson partition sums

Only in this section write $f_{ij}$ for any common real bounded function of the half-trace of a square in orientation $ij$, centered at its ordinary Wilson expectation. Let $M=\|f\|_\infty$ after centering. Here the suffix denotes a plane, not a derivative. Use the three-dimensional periodic cube of even side $s\ge64$. Set $b=2\lfloor s/16\rfloor$. In a chosen pair of axes $i,j$ put $v_\pm=e_i\pm e_j$, $\tau=(s/2)v_+$. Write $Z_\ell^+,Z_\ell^\tau$ for the **unnormalized** Wilson partition functions with periods $s v_+$, $s e_k$ on the remaining axis, and respectively $(\ell/2)v_-$ or $(\ell/2)v_-+\tau$, for even $\ell$. Thus $Z_s^\tau$ is the ordinary cube partition. The scalar
$$
 \mathcal B_s=\frac{Z_{s-2b}^+(Z_{2b}^+-Z_{2b}^\tau)}{Z_s^\tau}
$$
is nonnegative and independent of the pair. Then
$$
 \chi(f_{13}-f_{23})\le C\operatorname{Var}(f)+C V M^2\mathcal B_s .
                                                                    \tag{5}
$$
This estimate retains the seam. Reflection exchanging axes fixes the wall $t=x_i-x_j=0$, but translates the other wall $t=s/2$ by $\tau$ on the ordinary torus. Omitting it would give an unsupported uniform comparison.

**Two cuts.** For a mark $F$ wholly on the half $0\le t\le s/2-b$, the ordinary reflected form across zero satisfies
$$
 E[\overline{F\circ\theta}\,F]\ge-\|F\|_\infty^2\mathcal B_s .        \tag{6}
$$
We only need marks supported strictly before the inner cut $s/2-b$. To see this, use [physical16](physical16.md) in three dimensions. At each wall keep its tangential links and a separate feature index for every split square. Its two paths $u,v$ between the plane vertices have weight $\exp(-\beta)\exp(\beta u\cdot v)$, the inner product of the exponential tensor features of $u,v$ with squared norms one. Use half weights on the squares contained in the wall. Haar measure and the bounded features give Hilbert–Schmidt slab kernels, concatenated by integrating all common indices. The cut at $s/2-b$ leaves the half kernel $A_F D_b$ where $D_b$ is an empty slab of thickness $b$. The ordinary reflected numerator is $\operatorname{Tr}(A_F D_b T D_b^* A_F^*)$ with $T$ the unitary involution of the far indices by $\tau$. Write $\Pi_-=(1-T)/2$. Dropping the untwisted squared norm and using Hilbert–Schmidt Cauchy costs at most
$$
 2\|A_F\|_{\rm HS}^2\|D_b\Pi_-\|_{\rm HS}^2
 \le\|F\|_\infty^2 Z_{s-2b}^+(Z_{2b}^+-Z_{2b}^\tau).
$$
Indeed the first doubled slab has the two reflected insertions, with absolute value bounded under its positive density. The second doubled slab has either a plain or a shifted gluing. The slabs have integral pure normal displacement since $b$ and $s-2b$ have the indicated parities for the doubled periods. A translation of a whole slab to start at the origin identifies its two doubled walls with the stated lattice. This proves (6).

**Odd separations.** Use actual square centers $c$ for the coordinate $t=c_1-c_2$. Let $H(t)$ be $s^{-1}$ times the sum of $f_{13}$ on that plane minus $s^{-1}$ times the sum of $f_{23}$ there. Both use the half-integer levels, and reflection in zero takes $H(t)$ to $-H(-t)$. Write $S_H(\omega)=s^{-1}E|\sum_t e^{i\omega t}H(t)|^2$. For each odd separation choose the representative of magnitude at most $s/2$ and place the marks at opposite half-separations. Their links fit in the halves in (6), with $|H(t)|\le2sM$. Hence the autocovariance at each odd separation is at most $4s^2M^2\mathcal B_s$. Stationarity gives
$$
 \chi(f_{13}-f_{23})=S_H(0)
 \le S_H(\pi)+C V M^2\mathcal B_s
 \le 2\sum_{p=13,23}S_p(\pi,\pi,0)+C V M^2\mathcal B_s ,
$$
where $S_p(k)=V^{-1}E|\sum_c e^{ik\cdot c} f_p(c)|^2$. The center phases at $-\pi$ and $\pi$ may differ by a constant for a given orientation. Their absolute squares agree.

**Even separations.** For $p=13$ take $a=2\pi\lfloor s/4\rfloor/s$. Coordinate monotonicity as in [coarse18](coarse18.md) gives $S_p(\pi,\pi,0)\le S_p(2a,\pi,0)$. For clarity the spectral factor for separation $l=1,\ldots,s-1$ for an in-plane axis is $r_i^{s-l-1}r_j^{l-1}|A_{ij}|^2$ divided by the trace, with nonnegative eigenvalues and adjoint opposite-momentum insertions. For the normal axis the powers are $s-l,l$, adding the nonnegative factor $r_i r_j$. The paired cosine sum for $r=\min(r_i,r_j)/\max(r_i,r_j)<1$ after removing the common power has derivative $(1-r^2)(1-r^s)/(1-2r\cos\omega+r^2)^2$ with respect to $\cos\omega$. Equal positive eigenvalues give the zero-frequency spike plus a constant. The contact term does not vary.

Use now $t=c_1-c_3$, with integer levels, and the plane sums of $f_{13}$ normalized by $s^{-1}$ and weighted by $\exp(i(a,\pi,a)\cdot c)$. This phase is invariant under $1\leftrightarrow3$. Their autocorrelation at even separation has real part at least $-s^2M^2\mathcal B_s$ by (6) at opposite integer half-separations. At zero it is nonnegative directly. Translation of the two levels together cancels any common phase. Their normal spectrum is $Q(\omega)=S_p(a+\omega,\pi,a-\omega)$. Pairing $\omega$ with $\omega+\pi$ keeps just the even separations, so
$$
 S_p(2a,\pi,0)=Q(a)\le Q(a)+Q(a+\pi)
 \le Q(0)+Q(\pi)+C V M^2\mathcal B_s .
$$
The autocorrelations are real by the swap symmetry and conjugation. Each component of the last two momenta is bounded away from zero modulo $2\pi$. Coordinate monotonicity and the average $V^{-1}\sum_k S_p(k)=\operatorname{Var}(f)$ therefore bound both by $C\operatorname{Var}(f)$. Exchanging 1 and 2 gives the second orientation and proves (5).

For the actual $A$ in (1), permutation symmetry, (5) and the one-face tail give
$$
 \chi(A)\le C\left[1+\chi\left(\sum_{i<j} A_{ij}\right)+V\beta^2\mathcal B_s\right]. \tag{7}
$$
Here $A_{ij}$ denotes the scaled action of that orientation. The isotropic term has bounded average in $d\log\beta$ on every interval $[w,2w]$ in $\beta$ at $s$ fixed satisfying the size conditions throughout. Indeed $a_0=V^{-1}E\sum_p A_p$ is uniformly bounded, and its derivative in $\log\beta$ equals $a_0-\chi(\sum_{i<j} A_{ij})$ by differentiating the original normalized integral. This averaging never bounds a prescribed coupling. Estimating $\mathcal B_s$ at fixed large coupling is open. In particular the ratio of the two shorter partition sums to the full one was not treated as bounded.

## 5. Tests, sources and the next obligation

**Adverse controls.** Fix any finite list of scalar marks. On an auxiliary row of radial Gaussian variables, select a nonzero bounded function $h$ orthogonal to that list, constants and any specified finite list of radial polynomials. This is possible by taking more disjoint radial indicators of positive mass than constraints. Normalize $\|h\|_\infty\le1$. Conditional on a sign $\sigma$ at a site give its variable density $1+\delta\sigma h$ relative to the Gaussian, $0<\delta<1$, independently given the sign process. Every listed scalar has zero off-site covariance. The mark $h$ itself has off-site covariance $\delta^2(\int h^2)^2 E[\sigma_x\sigma_y]$. With a single fair sign over the row its squared covariance sum grows like $V\delta^4$. For a test of collapsing positive energies, use independent periodic sign chains on lines parallel to one axis, with transition eigenvalues $1,\exp(-m)$ and trace normalization. The sign covariance on that line at separation $l$ equals $(e^{-ml}+e^{-m(s-l)})/(1+e^{-ms})$. Its squared sum is bounded at fixed $m>0$ and diverges like $\min(s,1/m)$ as $s\to\infty,m\downarrow0$. Thus no fixed finite projection alone removes the residual as space grows. These auxiliary examples do not have the Wilson local law.

Run [outside117.py](outside117.py) with Python 3. Exact arithmetic checks (4), the parity and support of both plane families, and a negative shifted contraction of a positive empty kernel with an entrywise dominated signed mark. Output was “OR117 radial, plane parity and shifted-kernel controls pass”. These are finite self-checks.

**Source comparison.** The pinned reads include SC116, DC115, [coarse18](coarse18.md), [physical16](physical16.md) and [OB52 §4](oblique52.md). A main search for “diagonal reflection Wilson” returned no code match. An open PR search for Wilson included #10133 and #10114, with different inputs. Marek Biskup, [Reflection Positivity and Phase Transitions, Lemma 5.10 and §§5.4–5.5, pp. 56–58](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=56), changes wrapping for a limiting partition function per site and warns about the second plane on a regular torus. That switch alone does not transfer a finite susceptibility. The scalar QED project contributed by Mark Goldstein and Alfredo Guevara, [Higgs-phase preprint v2, Theorem 14.3 and §14.7](https://hexagonmath.org/pdf/2611.00321v2#page=133), uses a comparison state, Proposition 14.23 and a translation step through Theorem 13.1 in the proof of Proposition 14.33. This is an infinite-volume argument for a Villain–Higgs law. We did not verify its whole chain or use its conclusion. Formula (6) pays the missing negative sector explicitly on the compact Wilson torus.

**Next.** Estimate the difference of shifted and unshifted sums in $\mathcal B_s$ relative to the full denominator, initially targeting $V\beta^2\mathcal B_s=O(1)$, or bound the corresponding projected slab product directly before separating its Hilbert–Schmidt factors. A poor upper for the separated product need not give a large marked contraction. For the replica in (1) one alternative is to control just $\varepsilon\chi(U)$ at $V\varepsilon^4=O(1)$. At fixed coupling the volume error survives for every fixed order. The signed residual in SC116 (8), the unrestricted four-dimensional heat, physical edge and matching remain open.

## 6. Truncation on the ordinary row

In (7) one may replace $\beta^2\mathcal B_s$ by
$$
 \mathcal B_s\min\{\beta^2,\log^2(2+1/\mathcal B_s)\}              \tag{8}
$$
with value zero at zero, up to a change of the absolute constant. Indeed [OA64 (2)](outside64.md) on a single spatial row gives $\Pr(A>u)\le C\exp(-u/2)$. Hence for $K\ge1$,
$$
 \chi(A-\min(A,K))\le V E[(A-K)_+^2]
 =V\int_0^\infty 2t\,\Pr(A>K+t)\,dt\le C V\exp(-K/2).
$$
Replace each mark in the orientation difference by its truncation, use (5) with $M\le K$, and restore the two tails by the triangle inequality for standard deviations. The single-site variance of a truncation stays bounded by the original second moment. Take $K=2\log(2+1/\mathcal B_s)$ when $\mathcal B_s>0$, and use (7) itself at zero or when it is better. No tail estimate on a shifted torus enters.

## 7. A comparison at full length

The two plane families in §4 allow a stronger alternative to the split product. Put
$$
 \delta_s=\frac{Z_s^+-Z_s^\tau}{2Z_s^+}\in[0,1/2),\qquad
 p_0=2^{\lfloor\log_2(s/2)\rfloor}.
$$
In (5), (7) and the clipping argument (8) we can use
$$
 \boxed{\quad \mathcal B_s^{\rm full}
  = 2\frac{Z_s^+}{Z_s^\tau}\,\delta_s^{\,1-2/p_0}.\quad}             \tag{9}
$$
In particular the exponent is at least $1-8/s$. Both partition sums now have the full normal length and the same volume. Only the indicated plane marks are needed. The improvement need not hold for an arbitrary half-slab mark. There is no assumption of monotonicity of a quotient of twisted traces.

**Wall operators.** Use the wall indices of §4, with half-paths always ordered along $v_+$. Identify the even walls with one space and the odd walls with a second space by translation by $v_-$ per two levels. Write $C_t$ for the empty one-layer map from wall $t+1$ to wall $t$. Reflection in $t+1$ maps wall $t$ to $t+2$ by the chosen translation. It preserves the ordering of the two endpoints of each split path. Thus $C_{t+1}=C_t^*$ under these identifications. Put $D_t=(C_t C_t^*)^{1/2}$. Consecutive empty steps of even length $2k$ multiply to $D_t^{2k}$. Wall translations $T_t$ by $\tau$ intertwine the steps, and commute with $D_t$. Hence, at either parity,
$$
 \operatorname{Tr}D_t^s=Z_s^+,\qquad
 \operatorname{Tr}D_t^s\Pi_{-,t}=\delta_s Z_s^+,\qquad
 \Pi_{-,t}=(I-T_t)/2 .
$$
For an empty stretch of length $j\ge1$ the product times its adjoint is $D_t^{2j}$, and its adjoint times itself is $D_{t+j}^{2j}$ by reflection and composition. This includes odd lengths. In particular an empty stretch ending at wall $t$ has a polar factorization with right factor $D_t^j$, of operator-norm cost at most one for the partial isometry. The partial isometry intertwines wall translations on the supports.

**Fractional padding.** Let $B$ be a slab map of integral width $w$ with a mark $F$ depending on its links, of supremum norm $m_F$. With $D$ at the ending wall, for dyadic $p\ge2$, $pw\le s$, put $a=s/p-w$. Then
$$
 \|B D^a\|_p\le m_F (Z_s^+)^{1/p}.                                \tag{10}
$$
This is the padding argument of [GA30.3](activation30.md) with a different justification of the base case. The feature indices are not pointwise positive coordinates. For $p=2$ the squared norm is $\operatorname{Tr}(B^*B D^{s-2w})$. The last exponent is even. Closing this actual doubled slab gives an integral on the untwisted torus with two reflected marks. Its modulus is at most $m_F^2 Z_s^+$ by the positive field density. This also works for zero remaining length. For $p>2$ the squared norm is $\|D^a B^*B D^a\|_{p/2}$. Three lines applied against finite-rank dual tests to $D^{2az}B^*B D^{2a(1-z)}$ bounds it by $\|B^*B D^{2a}\|_{p/2}$, since the two boundary norms agree by adjunction and imaginary powers are contractions on the support. One may first use spectral cutoffs away from zero and pass by trace-ideal convergence, or take $a=0$ directly. The map $B^*B$ is a genuine slab of width $2w$ with the two reflected marks, so induction proves (10).

**Keep the odd projection on both sides.** The mark $H(t)$ of §4 uses width $w=1$ with boundaries at $t\pm1/2$. The weighted $13$ mark at integral $t$ uses $w=2$ with boundaries at $t\pm1$. The first is invariant under translation by $\tau$ in axes 1 and 2. The second is invariant under the corresponding translation in axes 1 and 3, since the phase multiplier is $\exp(ias)=1$ with $a$ the grid frequency in §4. Thus $\Pi_- B=B\Pi_-$ with the appropriate two wall spaces. For the positive half at $0<t\le s/4$ write the marked half map as $L B R$ with empty lengths $l,r$ on its two sides. We have $l+w+r=s/2$ and $r\ge s/4-1$. Use (10) with $p=p_0$ and right padding $a_*=s/p-w$, which lies in $[0,4)$ and fits in $r$. Pass the ending negative projection through both the right stretch and the mark, retaining it on both empty factors. Using the polar form of $R$ with its positive power at the starting wall, Schatten Hölder with reciprocal exponents $l/s,1/p,(r-a_*)/s$ yields
$$
 \|L B R\Pi_-\|_2
 \le(\delta_s Z_s^+)^{l/s}\,
     m_F(Z_s^+)^{1/p}\,
     (\delta_s Z_s^+)^{(r-a_*)/s}
 =m_F (Z_s^+)^{1/2}\delta_s^{1/2-1/p}.
$$
At $l=0$ the first bound is one. The ordinary reflected form is at least $-2\|L B R\Pi_-\|_2^2/Z_s^\tau$. This gives (9) by exactly the odd and even sums in §4. In particular, by distinguishing $\delta_s\ge\exp(-s)$ and smaller values, (9) is at most $C(\delta_s+\exp(-s))/(1-2\delta_s)$. The odd weight of the full untwisted torus remains an actual Wilson input to estimate.

**Full-length controls.** On an auxiliary oscillator product, use indices $(j,k)$ with $-s/2<j,k\le s/2$, omitting $(0,0)$, energy $\sqrt{m^2+4\pi^2(j^2+k^2)/s^2}$ and shift parity $(-1)^j$ per quantum. With $x_{jk}$ the exponential of minus $s$ times this energy, summing the geometric occupations gives
$$
 1-2\delta_s=\prod_{j\ {\rm odd},k}\frac{1-x_{jk}}{1+x_{jk}} .
$$
For fixed $m>0$, $\delta_s\le s^2\exp(-ms)$ by the product bound. At $m=0$ the single mode $(1,0)$ gives $\delta_s\ge e^{-2\pi}/(1+e^{-2\pi})$ uniformly. Conversely a collapsing direction entirely even under the shift is invisible. These are controls on the proposed scalar input, outside Wilson. The second part of [outside117.py](outside117.py) checks padding, parity and one geometric occupation. Its additional output was “OR117 full-length padding and odd occupation controls pass”.

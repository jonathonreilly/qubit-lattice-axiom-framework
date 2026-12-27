# OL222. Testing every spatial position in the ordered one-link test

27 December 2026 UTC. Working bounds. The first comparison sharpens [CT222 (5)–(7)](cycle222.md). The strongest lower here is (6).

Use the ordinary isotropic Wilson four-torus at $\beta\ge1$, even spatial side $s$, $V=s^3$ and even temporal length $2j$. Assume the local moment and contact arguments of [PS222](physical222.md) and the uniform increment bound [RG219 (1)](gradient219.md). The following estimates need no assumption about vacuum multiplicity or infinite rows.

Let $h_v=E\log K^v(X_0,X_v)$ with the final pin identified at $2j$, $d_v=h_v-h_{v+1}$ and $Q_{r,u}=I(X_r;X_{r+u}\mid X_0)$. For $v\ge1$, $v+2\le2j$, direct bridge densities give
$$
 d_v-d_{v+1}=I(X_1;X_{v+1}\mid X_0,X_{v+2}).
$$
Indeed the conditional joint density divided by the product has the four factors of lengths $v,v+2, v+1,v+1$ with the first two upstairs. This remains true for identical outer pins. Thus [IP191 §1](offset191.md) gives $Q_{r,u}=\sum_{a=0}^{r-1}(d_{u+a}-d_{2j-1-a})\le r Q_{1,u}$ for $r+u<2j$. The entropy of the complete row can be evaluated by a uniform random one of its $3V$ ordered links. With $f,g$ the densities with and without the late pin given the first row and the same prefix of row one, put $J=1-\int\sqrt{fg}$. Then
$$
             6EJ\le Q_{1,u}/V\le 6(2+24\beta)EJ .                \tag{1}
$$
Use the KL chain rule, Jensen $D(f\Vert g)\ge-2\log\int\sqrt{fg}$ and the six touching faces giving $e^{-12\beta}\le f,g\le e^{12\beta}$ by mixing the full conditional. For $x>0$,
$x\log x-x+1\le(2+\log_+ x)(\sqrt x-1)^2$.
Indeed put $z=\sqrt x$. Below one the derivative in $z$ of the right minus left is $4(z-1-z\log z)\le0$. Above one its derivative vanishes at one and its second derivative is $6-2/z^2-4/z\ge0$. Integrate against $g$ with $x=f/g$. Conditioning on an entire row with the link itself present would invalidate these bounds.

## Testing all spatial positions without a pitch loss

Put $l=\lfloor\beta^{1/6}\rfloor$, $b=\lfloor c_0 l\rfloor$ for sufficiently small fixed $c_0>0$. There are positive absolute constants such that, for sufficiently large $\beta$, $s\ge C l$ and $1\le u<j$ with $j-u\ge C\beta^4 l^{18}\log(2+\beta)$,
$$
 \boxed{\qquad
 Q_{1,u}/V\ge \frac{c\beta^{-8}l^{-35}}{\log(2+\beta)}
                         \exp(-C u/l) .\qquad}                    \tag{2}
$$
Thus (1) costs only one more power of $\beta$ in this lower. The proof uses weak signs at every spatial position and one choice of their time layer. It is a bound on the genuine periodic law.

For the magnetic row scalar let $F=(h_B(X_0)-h_B(X_b))/(C_0\beta)$ with $C_0$ fixed so $|F|\le1$. The local PS222 comparison through $5b$ works on this torus. All finitely many enlargements of the fixed multiples of $l$ embed for large $C$. The single-face bound is [PL220x §5](critic220x-length.md), integration by parts is internal, and the site-reflected common-root square is positive by the ordinary positive transverse transfer with the other cut gauge projection. The diagonal and Green calculations are local. No long-time moment conclusion for a Gibbs limit is used here.

The residual estimate IP191 (3) holds with any $g=u$ and $r+u<j$, since the two opposite cuts still contain each entire arm and the two conditioning rows still screen its interior. Use the periodic spectral representation [IP191 (4)](offset191.md). There is a positive measure $\sigma$ on ratios $z=\lambda_c/\lambda_a$ of transfer eigenvalues giving the returns of this mark at gap $t$ as $\int z^t d\sigma$ up to $t=3b$. The mark can be placed at the **end** of an arbitrarily longer slab of length $r$ with $2r+2u<2j$. Empty steps before it multiply the left row index and exactly cancel the change in the outside exponent. The measure is therefore unchanged. Equivalently its moment is
$$
 \big[C_B(t)-2C_B(t+b)+C_B(t+2b)\big]/(C_0\beta)^2 .
$$
At $t=b,2b,3b$ these quantities are comparable to $\beta^{-2}l^{-8}$ by strict convexity of the free leading power and the PS222 error, decreasing $c_0$ first. Ratios greater than one cannot be dropped. The part of the $2b$ moment outside $[e^{-K/b},e^{K/b}]$ is bounded by $e^{-K}$ times the sum of the $b$ and $3b$ moments. For large fixed $K$ the **mass** of that interval is at least $a=c\beta^{-2}l^{-8}$.

For $m$ time layers use all $V$ spatial translates $F_{i,k}$ with their difference supported from $kb$ to $(k+1)b$, $1\le k\le m$. Assume $(m+1)b+u<j$. Given the field sample independent signs $S_{i,k}$ with means $\alpha F_{i,k}$, $0<\alpha\le1$. Put $p_{i,k}=E(S_{i,k}\mid X_0,S_{<i,k})$ with the prefix only in layer $k$. Then
$$
 \frac1{mV}\sum_{i,k}E p_{i,k}^2
     \le C\left(\log(2+\beta)/m+b\alpha^4\right).                 \tag{3}
$$
To see this take the expected conditional KL of all signs given $X_0$ against independent fair signs. It dominates half the sum on the left before division by the chain rule within layers, conditional subadditivity between layers and Pinsker. It equals the unconditional KL plus $I(S;X_0)$. All sign readings avoid row zero. The latter term is at most $CV\log(2+\beta)$ by conditioning instead on all other links. Indeed any one-link full conditional has log density bounded above by $C\log(2+\beta)$, by integrating within chord $1/\beta$ of a maximizer and using the $6\beta$ Lipschitz bound and volume of a cap. This bound persists for mixtures. Use the conditional density chain rule on $3V$ links with product Haar as the trial law.

For the unconditional KL, Jensen bounds it by the log second moment of the sign density relative to fair. With two independent original fields this moment is exactly
$$
 E\prod_{i,k}(1+\alpha^2 F_{i,k}F'_{i,k})
 \le E\exp\left(\alpha^2\sum_{i,k} F_{i,k}F'_{i,k}\right)
 \le\exp(C b\alpha^4 mV).
$$
Hold the primed field fixed and telescope each difference on its $b$ bonds. These blocks have disjoint step interiors. The squared coefficient norm is at most $b\alpha^4mV$, so RG219 (1) applies. This proves (3) with all spatial overlaps included.

Take $\alpha^2=c'a/b$ with sufficiently small $c'$ and $m=\lceil C'b\log(2+\beta)/a^2\rceil$ with sufficiently large $C'$. The assumed horizon leaves room. At some one layer $k$, $V^{-1}\sum_i E p_{i,k}^2\le \alpha^2 a/4$. Fix that layer only. Use the residuals of IP191 with the same prefix and arm length $r=(k+1)b$. In the direct sum of the matrix-entry spaces at gap zero, projected on the indicated ratio interval, their mass in normalized counting is at least $\alpha^2 a/4$ by the triangle inequality and the raw second norm bound on the averaged predictors. Propagating to gap $2u$ costs at most $e^{2Ku/b}$ in the inverse bound. Hence
$$
  2 r Q_{1,u}/V\ \ge\ 2 Q_{r,u}/V\ \ge\
    \tfrac14\alpha^2 a\,e^{-2Ku/b}.
$$
Since $r\le C b^2\log(2+\beta)/a^2$, this gives (2). No infinite-row identity enters.

This power prefactor does not exclude the required upper at logarithmic running. At fixed sufficiently large cutoffs and unbounded lags with $j-u$ satisfying the horizon it precludes a common physical exponential upper if the inverse spacing is $o(l)$. A spatially global bit costs at most $\log 2$ total conditional information, and a static bit has zero conditional information. The test is for a selectable component, not for unrestricted vacuum multiplicity.

### Improving the prefactor by retaining the quadratic term

The same proof in fact gives
$$
 Q_{1,u}/V\ \ge\ c\beta^{-6}l^{-37}\exp(-Cu/l)/\log(2+\beta),
 \qquad j-u\ge C\beta^3 l^{19}\log(2+\beta).                        \tag{4}
$$
To see this retain $C b\alpha^4\sum_{i,k}(F'_{i,k})^2$ in the last exponential estimate proving (3). The pointwise square of the unscaled difference is at most $C/\beta$ times the sum of its incident magnetic face actions, using $0\le1-q\le 2$. Every marked face appears a bounded number of times. Thus the remaining log moment is bounded by that of $\tau$ times the full slab action on $w=mb+2$ steps, $\tau=C b\alpha^4/\beta$, since the marked rows lie strictly between the two end rows of the slab from $b-1$ to $(m+1)b+1$. The slab includes both half spatial endpoint weights. Take $0\le\tau\le1/2$.

For clarity assume $w=mb+2<j$. With $T_\beta$ the unnormalized transfer, $Z_d(\beta)=\mathrm{Tr} T_\beta^d$ and $\lambda=\|T_\beta\|$, Hilbert–Schmidt Cauchy gives
$$
 E e^{\tau S_{\rm slab}}=
 \frac{\mathrm{Tr} T_{(1-\tau)\beta}^w T_\beta^{2j-w}}{Z_{2j}(\beta)}
 \le \frac{\sqrt{Z_{2w}((1-\tau)\beta) Z_{4j-2w}(\beta)}}{\lambda^{2j}} .
$$
Here $S_{\rm slab}$ includes $\beta$. The ratio $Z_{2w}((1-\tau)\beta)/Z_{2w}(\beta)$ costs $O(\tau w V)$ in log by interpolation from [PL220x (12)–(13)](critic220x-length.md). For either remaining normalized heat, the log is at most $CV\log(2+\beta)$ by monotonicity, $Z_2\le1$, and $\lambda\ge\exp[-CV\log(2+\beta)]$ by testing the constant and integrating links in chord balls of radius $1/\sqrt\beta$ near the identity. Thus the right of (3) can use
$$
 C\left(\log(2+\beta)/m+b^2\alpha^4/\beta\right).
$$
Choose $\alpha^2=c'\beta a/b^2$, $m=\lceil C'b^2\log(2+\beta)/(\beta a^2)\rceil$, which make the new constraint on $\tau$ automatic. This gives (4) as before.


## A stronger prefactor from simultaneous face moments

On periods divisible by eight in every direction, and on **all** translation-invariant infinite Wilson Gibbs laws, for any finite set of distinct plaquettes and $W_p=\beta(1-q_p)$ one has
$$
  E\exp(c\sum_{p\in A}W_p)\le e^{C|A|},\qquad
  \log E\exp(\tau\sum_{p\in A}W_p^2)\le C\tau |A|,\quad
  0\le\tau\le c'/\beta.                                            \tag{5}
$$
For the first inequality on the torus split by orientation and base modulo eight. In one class place the base at offset $(1,1,1,1)$ of a side-four cell, using a translated grid. All its cells have even indices in all coordinates. Fill a subset of these cells with the mark $\exp(W_p/2)$ and initially leave the others empty. Define the possible mark in each cell by reflecting the original one in every direction with odd cell index. This is consistent at wraps and all the faces are strictly interior.

For a set of occupied cells subtract from the log mean of the product its occupied fraction times the log mean at full occupation. A maximizer with fewest disagreeing adjacent pairs is constant. Otherwise bisect on a cell boundary with a disagreement and the parallel opposite boundary. Cauchy across the site reflections gives at most the average score of the two doubled halves. Indeed the two open halves are independent mirror laws given their common boundary links, with no marked face straddling a boundary. Both doubles must maximize and the mean disagreement count strictly decreases, since the two boundary cuts now agree and interior counts average exactly. Both constant patterns score zero. The full mean is at most $Z(\beta/2)/Z(\beta)\le e^{C|\Lambda|}$ by [PL220x (12)–(13)](critic220x-length.md), since no face repeats. The cell count is $|\Lambda|/4^4$. This proves the single-class estimate, and Hölder over the fixed number of classes gives the first inequality.

For the infinite laws apply [DI222 §1](decrease222.md) to $F=c\sum_{p\in A}W_p$ on boxes with sides divisible by eight. In detail the product of $1+t e^{F_j}$ over $k\asymp_A N^4$ disjoint interior translates has log mean bounded by $C\beta N^3+k\log(1+t e^{C|A|})$ by the DLR boundary comparison and the torus estimate for every subset. Jensen below, division by $k$, $N\to\infty$ then the right derivative at $t=0$ give the result. For the square use $W_p\le2\beta$ and $e^{\tau W_p^2}-1\le C\tau e^{cW_p}$ by taking $2c'\le c/2$. Expand the product in subsets and invoke the first bound. This last step needs the simultaneous estimate.

The sparse marked faces in the squared sum above have bounded multiplicity and
$\sum(F'_{i,k})^2\le C\beta^{-2}\sum_{p\in A}W_p^2$, $|A|\le C mV$. Hence (3) now holds with right side
$$
           C\left(\log(2+\beta)/m+b\alpha^4/\beta^2\right)
                  \quad\text{if } b\alpha^4\le c\beta .
$$
Take $\alpha^2=c'\beta^2 a/b$, $m=\lceil C'b\log(2+\beta)/(\beta^2a^2)\rceil$. Then the constraint holds, $r\le C b^2\log(2+\beta)/(\beta^2 a^2)$ and the band argument yields
$$
 \boxed{\quad Q_{1,u}/V\ge c\beta^{-4}l^{-35}e^{-Cu/l}/\log(2+\beta)
        \quad\text{for }j-u\ge C\beta^2 l^{18}\log(2+\beta).\quad}    \tag{6}
$$
Here the $b^{-3}$ from $\beta^4 a^4/b^3$ uses $b\asymp l$. The new horizon replaces that of (2).

**Infinite versions.** Under the infinite PS222 and [PS222b §2](physical222b.md) ordinary-cut inputs for each translation-invariant law, (6) holds with $D(u)$ of DI222 on the left and no horizon. For detail apply the same signs to the interior translates of a spatial $R$-cube, $n/V\to1$, taking $X_0$ to be the **restricted** row. DI222 §1 supplies the RG219 exponential input. The chain and moment bounds are unchanged up to constants. The direct sum now uses the positive contraction at the whole row, so ratios are in $[0,1]$. For a chosen layer with final time $r$ the return of the residuals at $2u$ equals the sum of squared projections on the full row at $r+u$ by reflection and the whole-row Markov property. Enlarging the conditioning by the restricted start and earlier signs as in IP191 (3) bounds it by twice the layer's conditional information with that full row.

Replacing the final row by the restricted final row costs at most $C_\beta(r+u)R^2$ in that information. Given both restricted endpoint rows, the remaining final links belong to the exterior of the open slab of restricted intermediate spatial rows and temporal links. Conditional on this exterior, the law inside differs from the spatially periodic bridge with those endpoints by at most $C_\beta(r+u)R^2$ in absolute log density, since only side terms change and normalization doubles the cost. Compare to that trial law in conditional KL and project to the signs. For the restricted final pin the bound on conditional information is
$$
       i_{R,u}-i_{R,u+r}+O_\beta((u+r)R^2).
$$
Indeed project the slab up to $r$ onto its last restricted row with the DI222 §3 path KL error, and apply the three-row chain identity with the same error. Divide by $V$ and let $R\to\infty$ first. The main term is at most $r\delta_u$ in the limit by (2a) there. The layer may vary among finitely many choices, so all boundary errors vanish uniformly at each fixed coupling and lag. Minimize last. This tests all such laws on the stated inputs.

**Decision.** The new bound removes spatial thinning, a long horizon penalty and powers of coupling from a lower on the decisive one-step quantity. It still permits exponential decay at logarithmic running and cannot supply a physical-scale return. Retain the one-link upper as the principal target. The massless shell in [CT222 §5](cycle222.md) violates the needed upper, while gapped bits satisfy it. [Finite checks](link222.py) enumerate the bridge, prefix, sign and rare-density calculations in Python 3, with no verification of the analytic Wilson inputs.

## A separate simultaneous test at half the maximum cyclic tilt

Reset notation as in [CT222 §1](cycle222.md), writing $P=\mu$ for the periodic field law here, $dM_r=H_r\,dP$, $A=A_K$. For even period $N=2j=bR$, $b=u+1$, use the **true** periodic law $P$ and the normalized residue laws $M_r$. The cyclic integral $A$ at $\theta=1/(2b)$ satisfies
$$
 A=E_P\prod_r (dM_r/dP)^{1/(2b)}
       \le E_P\sqrt{dM_0/dP}
$$
by Hölder and cyclic symmetry. Write $W=dM_0/dP$. With $h_t=E_P\log K^t(X_0,X_t)$, telescoping the Perron logs in expectation gives
$$
 0\le (h_u-h_{u+1})/V
      =\frac{b}{NV}D(P\Vert M_0)\le C(1+\beta)(1-A).
$$
Indeed $\|\log W\|_\infty\le C\beta NV/b$ by the positive kernel ratio bounds, and the KL to affinity comparison in the one-link calculation applies. Thus $Q_{r,u}/V\le C(1+\beta)r(1-A)$ by finite bridge convexity. If at fixed cutoff $R\to\infty$ and $u\to\infty$ simultaneously, $1-A\le e^{-2gu+o(u)}$ suffices via [IP191 (3)–(4)](offset191.md) at every fixed width $r$, followed by [ET54](tail54.md) on the periodic local cluster. In detail the mean residual return at $2u$ is bounded by $C_{\beta,r,d}(1-A)$ at fixed pitch $d$. Interpolation at a fixed lag $l$ bounds its square root by $e^{-gl/2+o(1)}$, while prediction errors of time differences vanish by increasing $r,d$ after local convergence. This gives the open exclusion and hence the gapped selected components by the time-difference and selection argument of [DI222 §3](decrease222.md). At $R=e^{o(u)}$ one may instead test $-\log A/(\theta NV)\le e^{-2gu+o(u)}$. The trace-root cost dominates this cost. A trace-root correction small per site need not be small on the exponential scale. This argument does not extract an upper on the derivative from a fixed-tilt thermodynamic cost.


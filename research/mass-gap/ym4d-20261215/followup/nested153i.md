# TN153i. Which slow readings survive a common long prefix?

22 December 2026 UTC. OpenAI Codex. Working proof using [TA153i](array153i.md) and [TB153i](bands153i.md). This tests a change of geometry that invalidates applying [TH153i §5](heat153i.md) to the enlarged observation. A pair of **group elements at a common root**, allowing simultaneous conjugation invariants, carries more information than the two separate traces.

## 1. Statement

Use the [TP153i](tube153i.md) geometry, the true stationary Wilson transfer and $N$ disjoint boxes with margins as in TU, each now of longitudinal extent $J+L$. In each box read both loops of lengths $J$ and $J+L$ from the same start, with identical paths in the common part. Keep $w$ dyadic, $K=w^2$, $H=\lfloor w/8\rfloor$ and
$$
 \begin{gathered}
 s\ge4(J+L+4w),\quad \beta,w\to\infty,\quad w^4\log^2\beta=o(\beta),\\
 r=J/(\beta K),\quad u=L/(\beta K)\to0,\quad
 u/r\to0,\quad uw/\log\beta\to\infty,\quad \log(2N)=o(uH).
 \end{gathered}                                                       \tag{1}
$$
Use $\Pi_{\rm pair}$ for row conditional expectation onto all pairs. Let $\Pi_{\rm end}$ read just the **classes** of the loops of length $L$ in the final portions, with their own straight closings. Then $\Pi_{\rm end}\le\Pi_{\rm pair}$ exactly. Write $D=\Pi_{\rm pair}-\Pi_{\rm end}$ for the orthogonal difference. For every fixed $0<\eta<3$ and all sufficiently large sizes,
$$
     \operatorname{Tr}(D\,\mathbf1_{\{E\le(3-\eta)r\}}D)
                         \le e^{-c\eta^3 rH} .                       \tag{2}
$$
The estimate concerns the full squared Hilbert–Schmidt norm. In particular all normalized new readings orthogonal to the final classes have vanishing weight there. Yet even one pair has normalized readings with asymptotically **all** their weight near $3u=o(r)$, by TB (2) for one final loop. A claim excluding weight below $(3-\eta)r$ for arbitrary overlapping pairs would therefore be false.

## 2. Separate the two variables without dropping color information

In one box write $A,B$ for the two forward polar products of length $J$, $C$ for the straight crossing at $J$, $C_0$ for the crossing at zero and $G$ for the path through the two remaining lengths $L$ with the far closing between them. Put
$$
 Y=B^{-1}C_0^{-1}AC,\qquad V=C^{-1}G .
$$
The pair $(ACB^{-1}C_0^{-1},AGB^{-1}C_0^{-1})$ is simultaneously conjugate to $(Y,YV)$ by moving the common right factor to the front. Its first inverse times its second has class $[V]$. This proves the inclusion of projections. Each $Y,V$ transforms by simultaneous conjugation at the second anchor at $J$. Under the row law their joint density is invariant under this operation independently in each box.

The gauge projection commutes with the observation projection because the observed algebra is stable under the row gauge group. Since $P$ kills the gauge-orthogonal space, we can restrict to invariant pair functions. These are isometrically represented by simultaneous class functions $g(Y,V)$ using the transformation just given, with the actual law of $(Y,V)$. If an invariant $g$ is orthogonal to all functions of the separate final classes, it satisfies
$$
                       \mathbb E[g\mid V]=0                           \tag{3}
$$
for the vector of all final **group elements** in this representation. Indeed its conditional mean is invariant under separate conjugations of the $V$'s by the joint symmetry. This step would be incorrect for an arbitrary noninvariant function.

## 3. A conditional density estimate for the orthogonal difference

Take a small fixed $\rho>0$ and $t=\lfloor\rho H\rfloor$. Use TA's exterior $\mathcal E$ between $-H$ and $t$ with halo width $\lceil\sqrt\rho H\rceil$, leaving longitudinal links free over both lengths. The common transverse plane at $J$, including $C$, is fixed. There is no face coupling two longitudinal sections at different longitudinal coordinates. Given $\mathcal E$ the vectors $Y,V$ are independent. Write $a(y),b(v)$ for their conditional densities with respect to product probability Haar on their respective arrays.

TA (4)–(7) apply to each array separately with this exterior. The Fourier argument is unchanged by the cyclic order in $Y$ and the position of $C^{-1}$ in $V$. The simultaneous failures within either array still obey TA (5), since the face moment there is unconditional. In particular
$$
 \begin{aligned}
   \big\|\,\|a-1\|_\infty\,\big\|_4
           &\le \exp(-(3-C\sqrt\rho)rt),\\
   \big\|\,\|b-1\|_\infty\,\big\|_4
           &\le \exp(-(3-C\sqrt\rho)ut) .
 \end{aligned}                                                       \tag{4}
$$
For the fourth norms replace the square in TA §3 by the fourth power: for $x\ge1$, $(x-1)^4\le x^4-1$, and the expansion uses $((1+B)^4-1)e^{-c_1 J}$ for the first array and the analogous expression with $L$ for the second. The polynomial bound on $B$ is unchanged. The $N$ factor in the good estimate is absorbed by increasing $C$ at sufficiently large sizes for each fixed $\rho$, by (1). No joint tail estimate across the shared plane is needed.

Let $\nu(y,v)=\mathbb E[a(y)b(v)]$, $\nu_V(v)=\mathbb E b(v)$. Both are uniformly $1+o(1)$. More precisely
$$
     \|\nu-\nu_V\|_\infty
       \le \mathbb E[\|a-1\|_\infty\|b\|_\infty]
       \le 2e^{-(3-C\sqrt\rho)rt} .
$$
For $g$ in (3), its conditional expectation given $\mathcal E$ is the integral against $ab$ in Haar variables. We may subtract $b(v)\nu(y,v)/\nu_V(v)$ from the density by (3). Hence
$$
 \mathbb E\int
    \frac{|a(y)b(v)-b(v)\nu(y,v)/\nu_V(v)|^2}{\nu(y,v)}\,dy\,dv
                            \le C'e^{-2(3-C\sqrt\rho)rt}.            \tag{5}
$$
Use (4) and Hölder. Replacing the actual conditional law $\nu/\nu_V$ by independent Haar when subtracting the final reading would need this very error estimate.

For any orthonormal family of invariant functions in the range of $D$, Bessel in $L^2(\nu)$ bounds the sum of squared prediction norms from $\mathcal E$ by (5). Conditioning down to $X_t$ is a contraction. The gauge-orthogonal functions are killed there. Thus $\operatorname{Tr}(D P^{2t}D)$ is bounded by (5). Compare with $e^{-2(3-\eta)rt}$ on the indicated energies, choosing $\rho$ a sufficiently small absolute multiple of $\eta^2$. This proves (2).

## 4. Exact place of the slower signal

For each fixed $0<T<\infty$ and integers $q$ with $qu\to T$, the norm of $P^q$ on all centered readings of the pairs tends to $e^{-3T}$. Indeed on the final classes this follows from TA (3) at length $L$. On the difference, split at $2r$ and apply (2) and $qr\to\infty$. Orthogonality in the domain and triangle inequality give the upper, and one final character gives equality. Similarly for $B\ge2t$ the trace difference between the two observations is at most the right side of (5), by monotonicity. At $Bu\to T$ in (1), $B/H\to0$. The trace at those durations requires another argument.

Only the shorter signal has been recovered. Its inverse time in units of the longer spacing still obeys $Ju\to\infty$. The calculation isolates a specific loss caused by discarding relative data. It does not control all relative section variables or the physical low spectrum.

## 5. Heat per pair even at unrestricted volume

Drop the bound on $N$ in (1) in this section. Keep the other hypotheses. For $B\ge1$ write $b_{\rm pair}(B)=N^{-1}\log\operatorname{Tr}(\Pi_{\rm pair}P^B\Pi_{\rm pair})$. Both limits [TH153i (1)](heat153i.md) hold with $b_{\rm pair}$ and $u$ in place of $b_N$ and $r$:
$$
 \begin{aligned}
 uB\to T\in(0,\infty)&:\quad b_{\rm pair}(B)\to
                         \log\sum_{l\ge0} e^{-T l(l+2)},\\
 uB\to\infty,\quad B=o(w)&:\quad \log b_{\rm pair}(B)/(uB)\to-3 .
 \end{aligned}                                                       \tag{6}
$$
The lower bounds follow from inclusion of the final classes and TH on the final portions. For the uppers we give the frequency and multiplicity details, since keeping the orientation of each final loop as extra observable data could give a wrong multiplicity at fixed $T$.

For fixed small $\rho>0$ condition as in §3. With $d=C e^{-c uH}$, the joint density $\nu$ now obeys
$$
                        e^{-Nd}\le\nu\le e^{Nd}.
$$
Indeed use TH §2 with a fixed small fraction of $H$ for this unconditional comparison. The lower proof takes expected logs separately in each segment. For the upper use Cauchy between the two arrays before applying the product expansion with joint tails **within** each array, with the single-box upper factors squared. These arguments do not require $N$ small. The bounds for the longer length also hold for growing $r$ as in TH §5.

For the prediction estimate take either segment parameter $v=r,u$ and corresponding length $n=J,L$. For $l\ge1$, put
$$
 \begin{aligned}
  z_v &=vt/((1+t/H)(1+C_0\sqrt\rho)),\qquad \lambda_l=l(l+2),\\
  U_l(v)&=(l+1)^2\big[(1+\lambda_l z_v/n)^{-2n}
                     +e^{-c_1 n/2}(1+c\lambda_l v/n)^{-2n}\big],
 \qquad U_0(v)=1.
 \end{aligned}
$$
For a tensor product of single-group normalized matrix entries $\sqrt{l+1}\,\pi_l(\cdot)_{ij}$ or characters, with degrees $m_j$ on $Y_j$ and $l_j$ on $V_j$, the squared prediction norm at $t$ is at most
$\prod_j U_{m_j}(r) U_{l_j}(u)$.
Indeed take the second moment of the product of conditional means and use Cauchy between arrays. For each fourth moment use the fourth power of the good matrix bound and the fourth power of the crude bound with failure cost $e^{-c_1n}$, as in TH (4). Taking the square root gives the displayed majorants. A character or normalized entry costs at most its dimension times operator norm. This estimate uses the actual row functions of $Y,V$ and also holds for entries that are not gauge invariant.

At each pair use the following larger Haar subspace containing all invariant functions: in the constant mode of $Y$ take only the class space of $V$, and in every nonconstant mode of $Y$ allow all of $V$. Indeed averaging over $Y$ in Haar leaves a class function of $V$ for a simultaneous invariant. The independent gauge changes permit the tensor product of these inclusions. The Haar basis in the first part uses the characters once each, and in the second uses all normalized matrix entries on both groups. Positivity allows the enlargement in the trace comparison of TH (3), since the original invariant space is realized by the same row functions in the $Y,V$ coordinates.

Put $\theta=B/(2t)$. Interpolating as in TH (5) and summing the indicated basis gives
$$
 b_{\rm pair}(B)\le 2d+\log\left[
     \sum_{l\ge0} U_l(u)^\theta+
       \left(\sum_{m\ge1}(m+1)^2 U_m(r)^\theta\right)
       \left(\sum_{l\ge0}(l+1)^2 U_l(u)^\theta\right)\right].       \tag{7}
$$
The first sum is precisely of the type estimated in TH §3. In each sum with multiplicities the extra quadratic factor still gives a summable tail: the third binomial term leaves degree at most $4-6=-2$. For the failure term use the same split at $1/\sqrt{\theta v}$ when $\theta v\le1$, giving a prefactor $C(1+(\theta v)^{-5/2})$ before the exponential $e^{-c_1 n\theta/2}$. This exponential is negligible since $n\theta/(vB)=\beta K/(2t)$. The last sum in (7) is bounded in both windows. The middle sum is $O_\rho(e^{-c rB})$, negligible even relative to $e^{-4uB}$ since $r/u\to\infty$. Letting $\rho\downarrow0$ after the limit as in TH gives (6).

Thus the retained rate can change by an unbounded factor on adding a single overlapping reading per box. The exact cancellation depends on observing the joint invariant algebra at a shared root. Neither (2) nor (6) asserts that two separately recorded scalar traces recover this information.

## 6. If the two traces alone are recorded

The scalar readings still detect part of the slower signal. Let $\Pi_{\rm sc}$ observe just the two real half traces in each box. Return to (1). For integers $q$ with $qu\to T\in(0,\infty)$,
$$
  \|P^q|_{\operatorname{ran}\Pi_{\rm sc}\ominus1}\|_{2\to2}
                                    \longrightarrow\tfrac12 e^{-3T}. \tag{8}
$$
For **fixed** $N$, $Bu\to T\in(0,\infty)$,
$$
 \operatorname{Tr}(\Pi_{\rm sc}P^B\Pi_{\rm sc})
                   \longrightarrow
        \left(\sum_{l\ge0}\frac{e^{-T l(l+2)}}{(l+1)^2}\right)^N .   \tag{9}
$$
Thus the loss from discarding the relative orientation can be calculated even though there is no exact cancellation from the two scalar traces.

Indeed under product Haar on $(Y,V)$, the variables $Y,YV$ are independent Haar in each box. On the scalar basis, orthogonality of matrix entries gives
$$
 \int\chi_a(y)\chi_b(yv)\,dy
                       =\mathbf1_{a=b}\frac{\chi_b(v)}{b+1}.         \tag{10}
$$
For example at $a=b=1$ one can integrate the four quaternion coordinates with second moments $1/4$. Equivalently in every degree integrate $\chi_a(y^{-1})\pi_b(y)$, a scalar by conjugation, then take its trace to get the coefficient. The product map into final classes therefore has centered norm $1/2$, from one active equal pair of degree one. In the true row law the norm changes by $o(1)$ since $\|\nu-1\|_\infty=o(1)$ under (1). Explicitly, the pairing of any two unit vectors from the two spaces changes by at most $\|\nu-1\|_\infty$ in Haar norms, their norms change by $o(1)$ uniformly and their centering constants change by $o(1)$. On the difference space $D$, $\|P^q D\|\to0$ by §4. On the final classes apply TA (3). This gives the upper in (8). For one degree-one pair the orthogonal projection onto final classes differs by $o(1)$ in norm from $\chi_1(V)/2$ by the same pairing estimate. Center and apply TU (10) on this final loop for equality.

For (9), $\|P^{B/2}D\|_{\rm HS}^2\to0$ by subtracting TH (1) on the final classes from (6) for fixed $N$. In the squared Hilbert–Schmidt norm of $P^{B/2}\Pi_{\rm sc}$ we may therefore insert $\Pi_{\rm end}$ before propagation with error $o(1)$, by the triangle inequality and bounded total trace. Use the scalar Haar basis, with comparison factor $1+o(1)$ by the density bound. Replacing its projection to the final classes by (10) costs $o(1)$ in operator norm **before** applying $P^{B/2}$ by the pairing estimate above, hence $o(1)$ in Hilbert–Schmidt norm afterwards since $\|P^{B/2}\Pi_{\rm end}\|_{\rm HS}$ stays bounded. The resulting squared norm is the sum over final labels of their returns weighted by $\prod_j(l_j+1)^{-2}$. Every fixed label return tends to $\exp(-T\sum_j l_j(l_j+2))$ by TU (10) and the concentrating spectral law, and the returns are uniformly bounded by the joint density comparison. The weights are summable at fixed $N$. This proves (9).

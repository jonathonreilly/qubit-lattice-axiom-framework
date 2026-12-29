# DT257. Retain the direction in the Wilson bridge test

29 December 2026 UTC. Working proof on [OF55 §§1–2](outside55.md), with [finite checks](direction257.py). The averaged scalar test there can fail solely by taking **two independent copies**. The following test survives every finite product with the same constants and still sees a single arbitrarily rare slow direction. The missing estimate is (1) at interacting running.

## 1. Five arcs

Use ordinary isotropic pure SU(2) Wilson theory in four dimensions, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per face, $0<\beta<\infty$, periodic spatial side $s\ge4$. Keep both spatial half actions, vertex projection and all temporal link integrals in $T$. Use stride $j\ge1$. Pin $X_0=b,X_5=e$ and give the four free rows density proportional to the product of the five kernels $T^j$. The same law results from the stationary conjugate of $R^j$, $R=T/\|T\|$, since the Perron factors telescope. Do not change this law between operations.

Write $E_i$ for conditional averaging over row $i$ with all others fixed, $h_i=I-E_i$, and
$$
 P=E_1 E_3,\quad Q=E_2,\quad h=I-Q,\quad U=PQP,\qquad
 \sigma=5/4,\quad 0<q<1/2,\quad t=q+\sigma .
$$
Thus $P$ keeps $(X_2,X_4)$, including the moving right pin of the four-arc calculation. Test for every $b,e$ and every real $f=Pf\in L^2$,
$$
 \boxed{\quad \sigma\|E_4 h U f\|^2
          \le q\langle f,U(I-U)(tI-U)f\rangle .\quad}                 \tag{1}
$$
Bounded functions suffice by density. The test allows the input to change with $X_4$ but the same input must be used before the final averaging on the left. Equivalently
$$
 \|h_4 h U f\|^2\ge (t/\sigma)\langle f,U(I-U)(U-qI) f\rangle .         \tag{2}
$$
This uses $\|hU f\|^2=\langle f,U^2(I-U) f\rangle$. On a spectral interval above $q$, (2) asks for an explicit loss on redrawing the pin. It is necessary to handle mixtures across $q$.

If (1) holds then on the **entire** centered transfer,
$$
       \|R^a|_{\Omega^\perp}\|\le
       \exp[-(a/j)\operatorname{arcosh}(1/(1/2+q))]\quad (a\ge0).     \tag{3}
$$
Integer $a$ suffices. Thus the same bound holds for the norm ratio after any earlier wait with nonzero denominator. With spacing $1/m$ and $j/m\to A\in(0,\infty)$ require one $q<1/2$ eventually over the actual spatial and cutoff sequence. For space first require this on arbitrarily large sides realizing that limit at each cutoff. Taking fixed positive-time Grams on a total matched completion with constants and a strongly continuous transfer gives a simple vacuum and physical lower edge $\operatorname{arcosh}(1/(1/2+q))/A$. No existence, totality or interacting identification is inferred.

## 2. From the polynomial to the transfer

On the five-arc law put $L$ equal to orthogonal projection onto the closure of $h\operatorname{ran} P$. Set
$$
                         B=L-hPh .
$$
On each fiber of $X_4$, $U$ on the middle row has a complete orthonormal eigenbasis $p$ with eigenvalues $0\le u\le1$ by the compact continuous conditional kernels. Include null directions. Only constants have $u=1$ by strict positivity. The nonzero $h p$ are orthogonal, of squared norm $1-u$, with $B h p=u h p$. Off this span $B=0$. Equivalently use bounded functional calculus and the polar isometry $V$ of $hP$, so $hP=V(I-U)^{1/2}$ on $\operatorname{ran}P$ and $B=VUV^*$, avoiding any measurable eigenbasis choice.

The exact form of (1) is
$$
 \langle z,Bz\rangle\le q\|z\|^2+\sigma\|h_4 z\|^2
                  \qquad (z=h z).                                  \tag{4}
$$
Indeed $E_4$ commutes with $h$. On $\operatorname{ran}h$, (4) means $\sigma E_4\le tI-B$, equivalently $\sigma E_4(tI-B)^{-1} E_4\le E_4$ by the norm of a product and its adjoint. Use
$$
 t(tI-B)^{-1}=I+V U(tI-U)^{-1} V^* .
$$
Thus $\sigma\|E_4 V[U/(tI-U)]^{1/2}\|^2\le q$. Test on $[U(I-U)(tI-U)]^{1/2} f$ to obtain (1). These vectors are dense off the kernels at zero and one, on which the tested operator vanishes. This proves both implications.

Use a periodic ring of at least seven arcs, $H=\sum h_i$. Let $A_0=\sum\|h_i F\|^2$, $B_0=\sum\|h_i h_{i+2}F\|^2$. In [OF55 (3)](outside55.md) replace the scalar charge by $C_0=\sum\langle h_i F,B_i h_i F\rangle$ with $B_i$ centered at $i$. Indeed for $z=h_i F$ one has $\|(I-P)Lz\|^2=\langle z,B_i z\rangle$ in that four-arc fiber, and $z-Lz$ is orthogonal to both retained spaces. The rest of that Cauchy estimate is unchanged. Explicitly, with $D=I-P$, $V'=h_{i-1}h_{i+1}$, the term from $z-Lz$ paired with $(D+V')F$ is at least $-\|V'F\|^2/4$ by completing the square. The squared norms of $(D+V')F$ sum to $2(A_0+B_0)$. Hence
$$
 \|H F\|^2\ge A_0+7B_0/4-\sqrt{2C_0(A_0+B_0)}
           \ge (1/2-q)A_0 .
$$
For the last step condition on the exterior of each five-arc interior and use (4), so $C_0\le qA_0+\sigma B_0$. The distance-two charge is used once per ordered forward shift. Only constants are in the kernel. Apply the variance bound to a sum of $N$ translates of a centered unit eigenfunction of the stationary stride, eigenvalue $x>0$. First let the ring grow at fixed cutoff and $N$, then let $N$ grow. The variance per term tends to $(1+x)/(1-x)$ and the update cost per term is at most $(1-x^2)/(1+x^2)$ by predicting from the two neighbors with coefficient $x/(1+x^2)$ each. This gives (3) as in OF55. The eigenfunction is bounded at fixed cutoff by smoothing. No time-circle identity is assumed for finite matched Grams.

## 3. Exact tensor estimate

The scalar hypothesis [OF55 (2)](outside55.md) implies (4) by $B\le c(b,X_4)^2 h$ and weighted Cauchy on row 4, with neighbors $X_3,e$. The converse fails. For any finite number of independent five-arc laws satisfying (4) at the same $q$, the joint row law satisfies (4), **including mixed directions**.

Indeed $P,Q,E_4$ are products. Index factors by $a$ and decompose $h=\sum_a J_a$ into mutually orthogonal projections
$$
 J_a=\Big(\prod_{b<a} Q_b\Big) h^{(a)} ,
$$
where single factors act with identity on all others, $h^{(a)}=I-Q_a$. Then
$$
                         B\le \sum_a J_a B^{(a)} J_a .                \tag{5}
$$
Work at fixed fourth rows. For a product of normalized middle eigenvectors $p=\otimes p_a$ the joint eigenvalue on $h p$ is $\prod u_a$. The vector $J_a h p$ has earlier entries $Q_b p_b$, current entry $h^{(a)}p_a$ and later entries $p_b$. It is zero or an eigenvector of the right hand side of (5) with eigenvalue $u_a$. For distinct product indices these vectors are orthogonal at each $a$ since the $Q_b p_b$ have diagonal Gram matrix with entries $u_b$, and the residuals have diagonal entries $1-u_a$. The blocks spanned by these pieces for each product index therefore reduce the right hand side. On each block the left side is at most $\prod u_a$ times identity, and on the orthogonal remainder it vanishes. This proves (5).

Apply (4) to each piece with the other copies frozen. The projections $J_a$ commute with the full $h_4$ since rows 2 and 4 are conditionally independent given the rest. Also $h_4^{(a)}\le h_4$. Thus
$$
 \sum_a\|h_4^{(a)}J_a z\|^2\le\|h_4 z\|^2 .
$$
This proves the joint bound. Testing a single coordinate shows the best common parameter cannot improve just by copying. In particular these arguments apply to independent Wilson fields and to subproblems that really factor after disintegration. Adjacent spatial cells with shared Wilson faces cannot be treated as independent.

## 4. Discrimination

Take the reversible transition $r I+(1-r)\Pi_\pi$ on two letters with $r=1/10,\ \pi(1)=3/1000$. The [fraction calculation](direction257.py) gives $c(1,1)^2>0.54$ but the scalar reciprocal upper is below $4/5$ at $q=.49$. For two copies choose both left pins and both neighbors of the right pins equal to 1. The probability that a particular right pin equals 1 is $1054729/1297000$. With probability at least $1-(1-1054729/1297000)^2$ the joint squared angle exceeds $.54$, since one may test just the corresponding factor at fixed pins. Even using zero on the remaining event, the reciprocal mean at $q=1/2$ exceeds $.817>4/5$. The scalar test fails for every $q<1/2$, whereas (1) continues to hold for arbitrarily many copies. The two-state transfer is symmetrizable by the stationary square roots. This example is a control on the comparison, not Wilson dynamics.

For symmetric signs the squared angle is $2x^2/(1+x^2)^2$ by OF55. A fixed $x<1$ passes (1) for some $q<1/2$, regardless of multiplicity. An independent sign with $x=\exp(-2\pi j/s)$ fails every fixed $q<1/2$ by (3) as $s/j\to\infty$. The same failure holds for a disappearing stationary mass if its eigenvalue tends to one, and for the collapsing Wilson sequence on the inputs of [CF238 §3](uc238.md) at $j=m$. At fixed $0<\beta<1/9$ [OF55 (4)](outside55.md) proves (1) with $q=1/(2\cosh^2(j\alpha))$ directly. This control alone gives no interacting scaling. It forces every buffered centered state to disappear when $m\to\infty$ at fixed coupling.

**Decision.** Keep the conditional high directions in (2) and test variance under resampling one end with the same interior prediction. Retire taking the worst singular direction separately at each pin as a necessary step. The remaining upper on the true Wilson law has to hold for all mixtures with no support probability floor. The heat route [DP256](drift256.md) remains distinct. Same-family working proof pending independent review. [Sources and sampling](sources257d.md).

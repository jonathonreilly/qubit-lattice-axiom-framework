# LC163i. Localizing the cubic change on a four-dimensional record

22 December 2026 UTC. OpenAI Codex. Working proof using [DG163i](divergence163i.md), [CV159i §§2,4–5](change159i.md), [SC160i §2](transport160i.md) and the inputs there. Independent verification open. The gain over [SP161i](sparse161i.md) is that the first nonlinear term is kept on each record. A shift on all observed links should be costed in a gradient norm. Its unweighted square norm could cost the full four-volume divided by $\beta$.

## 1. Experiment and assertion

Use DG's Wilson law, norms and notation. For fixed $0<\eta<1/40$ set
$$
 \beta^{1/5}\le n\le C\beta^{1/2-\eta},\quad K=2^{\lceil\log_2 J\rceil},
 \quad k=K^4,\quad \ell=\lceil J^5 n\rceil,\quad M=K\ell,\quad d=\eta/2.
$$
Center a patch of width $O(n)$ in each of any subset of the $k$ cells of side $\ell$ on this torus. In a patch take a bounded number of records, arbitrary sets of links separated by at least $c n$ from one another. The constants in this paper can depend on fixed geometric bounds including $c>0$. For each record choose a face cutoff $\chi$ in $[0,1]$, equal to one in a neighborhood of width $c' n$ and supported in a neighborhood of width $2c'n$, $0<c'<c/10$, with differences $\le C/n$. Allow fixed enlargements of the patch to hold these. For a single record use any such fixed padding.

In each patch sample an independent copy of the vector field $G$ of twelve independent infinite scalar lattice Green fields, covariance $P=(-\Delta)^{-1}$ on $\mathbb Z^4$ per component. Within one patch use the **same field** for all records. On the links of a record take
$$
       e^{(G-Y_\chi(G))/\lambda},\qquad
       Y_\chi(z)=\tfrac13 P\nabla_z C_{0,\chi}(z).                  \tag{1}
$$
Here $C_{0,\chi}$ is DG's cubic at identity with each face weighted by $\chi$, including the factor $1/\lambda$. Differentiate in the ordinary link components, without projection. Only finitely many components enter, including in the convolution. Use the corresponding reflected cutoffs on reflected copies. Indeed at identity the cubic is the cubic coefficient of the weighted Wilson action after scaling. Signed permutation of the link logs under reflection or reversal of axes respects that action, and commutes with $P$ (the component-dependent shifts cause no problem). Thus (1) has the required covariance under those operations.

Write $Q$ for this law. Every invariant event $E$ on the records, with **no bound on the number of links**, satisfies for each fixed $0<\alpha<1$
$$
 \tau(E)\le C_\alpha Q(E)^\alpha+ e^{-\beta^{1-\eta}},\qquad
 Q(E)\le C_\alpha \tau(E)^\alpha+ e^{-\beta^{1-\eta}} .              \tag{2}
$$
Both laws can also be independently vertex-gauged. The result concerns probabilities of arbitrary changing sets, with a floor for the comparison. Dropping $Y_\chi$ from (1) would contradict [OB158i](odd158i.md) on part of this range.

We can restrict to $T\le T_*=\lambda\beta^{-d/5}$ in the upper bound of DG (1). The angular tail after weighting costs at most $C e^{-T_*^2/4}$ by DG §4. This leaves $T_*\ll R=\lambda\beta^{-d/6}$ with a power margin. Below, $\lesssim$ permits fixed log powers. Explicit constants $C$ do not.

## 2. Rotating the linear law

In each cell put $Q_a(x)=\prod_i q_i^{x_i}$ in fixed order in coordinates based at the patch center and $O_x=\operatorname{Ad}_{Q_a(x)}$. For links use the initial vertex. Write $Z=OB$ there, with $B$ of DG. Compare its law on all the enlarged patches with that of the independent $G$'s. After whitening by the latter covariance the error has operator norm $o(1)$ and Hilbert–Schmidt norm $o(1)(1+T)$. We prove both, since passing through commuting angles on the full patch would give only the squared error $O(M^2 T/\lambda)$.

The covariance $\Gamma$ has kernel bounded by $C r^{-2-j}$ after $j=0,1,2$ differences, $r=1+\operatorname{dist}$ on the torus. In fact on shells $|u|\asymp t$ above $C/M$ the derivatives through order seven of the symbol of $H$ cost $C t^{2-l}$ at order $l$, by the first-order factors. DG ellipticity gives $C t^{-2-l}$ for its inverse. Summation by parts as in [SQ160i §2](pressure160i.md) gives $C t^{2+j}(1+tr)^{-7}$ per shell. The boundedly many low modes cost $C M^{-2-j}$. These estimates hold without log losses on a cube. One angle derivative costs a further factor $1/(Mt)$ on the shells and a constant at low modes, also along the radial segment. In particular by [GF158i §3](gaussian158i.md) for zero angles and $|O_x O_y^*-I|\le C r/M$ in a patch,
$$
 |\nabla_y^j(O_x\Gamma_{xy}O_y^*-P_{xy})|
                     \le C/(M r^{1+j})\quad (j=0,1).                \tag{3}
$$
This last rough comparison will only be used with a quadratic field.

Here is a more precise comparison for the linear law. On a cell away from its boundary put $\widetilde H=O H O^*$ using the full stencil including constants, and $L=-\Delta$. Their difference in bilinear form consists of terms with one ordinary difference and coefficient $\le C T/(\lambda M)$, and terms with no differences and coefficient $\le C T/(\lambda M^2)$, allowing bounded shifts. Indeed, on a face multiply its first derivative on the right by $(q_i q_j)^{-1}$. It becomes $D_i B_j-D_j B_i$ up to a stencil of size $C\|F(q)\|_\infty\le CT/(\lambda M^2)$ by the two paths. In the square plus divergence the mixed terms cancel up to $[D_i,D_j^*]$ of this same size. Each remaining $D_i$ rotates to an ordinary difference plus a shifted slot with coefficient bounded by $C\ell T/(\lambda M^2)$, by commuting at most $C\ell$ factors. Squaring gives the asserted form. No derivative of the coefficient is required.

For a single patch let $\xi$ be one up to radius $\ell/6$, supported inside radius $\ell/3$ with differences $\le C/\ell$, in maximum norm. Use a column with source $y$ in the enlarged patch. For $W=O\Gamma O^*$ the following identity is read on the patch, extending cut-off arrays by zero. $\Pi$ denotes the constant projection.
$$
       W-P=P[L,\xi]W+P\xi(L-\widetilde H)W-P\xi O\Pi O^*.           \tag{4}
$$
Indeed apply $L$ to $\xi W$ and use $H\Gamma=I-\Pi$. The first and last terms have bounds $C\ell^{-2-i-j}$ after $i,j=0,1$ differences on their two ends. For the commutator put the form on the annular support of $\nabla\xi$ with one other difference on either kernel. Both distances there are of order $\ell$. For the last term use $M^{-4}$, $\sum_{r\le C\ell} r^{-2-i}\le C\ell^{2-i}$ summing over sites and the $C/M$ rotation difference. Off-diagonal cells have the same bounds directly. Cut off each argument on a further collar of width $n$. By the minimum extension energy for $P$ as in CV (10), whitening costs at most the mixed first differences in second norm. Hence all these pieces together have Hilbert–Schmidt norm $\le C k(n/\ell)^2=o(1)$.

For the middle term of (4) put a square root of each covariance on its corresponding outer leg. The maps from whitened patch inputs to those legs are bounded. On the $P$ side this is the restriction isometry. On the $W$ side use
$\langle v,\Gamma v\rangle\le C\langle v,L_{\rm tor}^{+} v\rangle$
by the nonzero symbol bound, where $+$ omits constants. Alternatively test a patch source against $O\Gamma^{1/2}g$ cut off to the interior of the cell. Its gradient costs $\le C|g|$ since $\|\Gamma^{1/2}g\|_2\le CM|g|$, and the cutoff at radius $\ell$ costs at most $C|g|$ by the local bound below. This proves the required bound by gradient duality. For either square root the local second norm on a ball of width $s\le C\ell$ costs $Cs$ in operator norm by the kernel row sums, and $Cs^2$ in Hilbert–Schmidt norm by the diagonal. A difference costs a bounded operator by the energy form (also after rotation or multiplication by $\xi$). Move $\xi$ onto the test slot before differencing. The stencil bounds above now give operator cost $\le C T/\lambda$ and Hilbert–Schmidt cost $\le CM T/\lambda$ per diagonal block, using an undifferentiated leg for the latter. Their sum over cells suffices. This proves the stated relative estimates. Also, at bounded separation within the patch,
$$
                   |W_{xy}-P_{xy}|\lesssim \ell^{-2}+T/(\lambda M). \tag{5}
$$
For this use (4) without whitening, putting both kernel columns in second norm at log cost by the pointwise estimates, including shifted or differenced columns.

By [CV §2](change159i.md) the two linear probabilities thus compare in either direction to every fixed power below one, with cost $C_\alpha\exp(o(1)(1+T^2))$. This applies in particular to the preimage of (1).

## 3. Where to take the extra difference

Let $Ag=Z|_{\rm obs}$ on all observed links, $A^+=A^*(AA^*)^{-1}$. As in SP §3 this inverse is bounded, since removing constants loses a vanishing fraction on arrays with this support. Given extensions $f$ cut off in the patches and equal to the required data on the observations,
$$
 |A^+ f_{\rm obs}|\le C(\|\nabla f\|_2+\ell^{-1}\|f\|_2).            \tag{6}
$$
Undo the rotations, subtract the mean using CV §4's smooth bump off all patches, then use the upper bound on $H$. This also proves a per-record bound for an array $v$ defined only on a collar of the observations, with $\|\nabla v\|_2+n^{-1}\|v\|_2$ over that collar. Multiply by a cutoff there, equal to one on the record with differences $O(1/n)$, inside the region where $\chi=1$ with room of order $n$.

Regard $r=A^+(OY-Y_\chi(Z))_{\rm obs}$ and $l=A^+Y_\chi(Z)_{\rm obs}$ as functions on the Gaussian inputs, using the indicated cutoff for each record. Then
$$
 |E r|\lesssim M/\lambda+M^2 T/\beta,\qquad
 E|r-E r|^2+\mathbb E\|\partial r\|_{\rm HS}^2\lesssim M^2/\beta .   \tag{7}
$$
For the mean, $EY=0$ by translation invariance and projection. At infinite scalar covariance the mean of the local cubic gradient vanishes by common color invariance. Each component of its actual mean is therefore bounded by (5) times $C/\lambda$ by contraction of two neighboring fields. Its support contains $O(n^4)$ links per record. For a source $v$ there,
$\|\nabla Pv\|_2\le Cn\|v\|_2$ and the second norm of $Pv$ restricted to a collar costs at most $Cn^2\|v\|_2$ by row sums. Use (6), absorbing the number of patches in logs.

For the centered part first consider one output $i$ in the smaller collar. The global quadratic is the cubic differentiated with test field $\Gamma_{\cdot i} O_i^* e$ for a unit component $e$. The local one uses $P_{\cdot i} e$, with the slots rotated. In the face sum rotate all slots of the global cubic in the local region. Its coefficients there differ from the identity coefficients by $O(1/M)$, since the cubic coefficients are smooth, $q-1=O(1/M)$, and adjacent rotations differ by $O(1/M)$ while a common rotation cancels at identity. This compares the **expanded local monomials**, with no differencing of the random slots required. For the part multiplied by $\chi$, use (3) for the difference of rotated test fields. For the remaining part use the global estimate at $r_{\rm dist}\ge c'' n$. Here $r_{\rm dist}$ is one plus the distance from the output. More explicitly the second norms of the resulting coefficient lists **before** $1/\lambda$ are bounded as follows.

* Without a difference on the output both lists cost at most a log power by summing the squares of $C r_{\rm dist}^{-2}$.
* With one output difference the distant part costs $C/n$ by summing squares of $C r_{\rm dist}^{-3}$. The near part costs $\lesssim1/M$ by summing squares of $C/(M r_{\rm dist}^2)$, including the coefficient error times the differenced test. The cutoff depends on the face and is fixed as the output varies. Use a collar allowing both ends of this difference.

For any such list $v$ the centered quadratic sum has standard deviation $\lesssim\|v\|_2$ before the same factor $1/\lambda$. Indeed each of the two cross pairings of random slots is bounded by $C(1+\operatorname{dist})^{-4}$ by §2, with sum at most logarithmic, even allowing bounded shifts and rotations. Sum the output variances in (6) with its collar cutoff. Per record this costs $\lesssim n^4/(n^2\beta)$ in square. Finally for a Gaussian quadratic the expected squared derivative norm is twice its centered variance, component by component. This proves (7). Taking the difference in the output, **after** the convolution, is what saves the factor $n^2$.

Here are deterministic derivative bounds for the implicit change below. For $z=OB(g)$ on the patches,
$$
 \|\partial l(g)\|_{\rm op}\lesssim \|B(g)\|_4/\lambda,\qquad
 \|\partial l(v)\|_{\rm HS}\lesssim (M/\lambda)|v| .                \tag{8}
$$
The input $v$ in the second inequality is any Gaussian coordinate vector, possibly deterministic. To prove these, view $P$ as the inverse in gradient energy. The output of $P^{1/2}$ on an arbitrary second-norm input followed by restriction and $A^+$ is bounded up to logs by (6) and §2's local bound. Thus estimate the Hessian of $C_{0,\chi}$ between an infinite gradient-energy variation and a rotated torus variation, the remaining slot being $z$. Each variation costs at most a log power in fourth norm and gradient norm, and $O(n)$ in local second norm. For fourth norm one can use the lattice Sobolev inequality in dimension four, or the multiplication argument SC §2 on the torus (dualize the square against a unit second-norm weight and use its square root as multiplier). On the infinite side for a local restriction the fourth Schatten argument there uses $\sum_{r\le Cn} C r^{-4}$ over sites and gives the same log allowance.

Put the ordinary difference of the cubic on one of the variations, summing by parts when necessary. A difference landing on $\chi$ instead has coefficient $O(1/n)$ and can be paired with the local second norm on either variation. Hölder with exponents $2,4,4$ gives the operator assertion. For Hilbert–Schmidt take the differentiated variation as a bounded operator to second norm and use the bounded row second norms of the other variation multiplied by $z$, at cost $C\|z\|_2$. This applies also with $n^{-1}$ in place of the difference. Now $\|B(v)\|_2\le CM|v|$. This proves (8). The operator bound holds for $r$ too by DG §4 for $h$ and $A^+A$ an orthogonal projection. All factors from the number of patches are allowed here.

## 4. Matching the exact logs

Gauge by the ordered powers on the observations. Put
$$
 b_i(x)=\lambda\log(Q_a(x)q_i Q_a(x+i)^{-1}),\qquad
 t=Z-OY .
$$
On the patch $|b_i|\le C T n/M^2$ with differences $\le CT/M^2$ by commuting factors as in CV (6). Thus $|A^+b|\le C\sqrt k(n/M)^2T=o(1)T$ by (6) with disjoint cutoff extensions summed in square, with an explicit power of $J$ saved. The resulting scaled link log on the record is $t+b+e$, where
$$
          e=\lambda\log(e^{t/\lambda}e^{b/\lambda})-t-b .
$$
On $\|B\|_4<R,\ |h|<J^c R^2/\lambda$ as in DG, both slots divided by $\lambda$ tend uniformly to zero. Differentiating the two-slot remainder in $t$ costs $\le C T/(M\lambda)$. Since $\|B-Y\|_2\lesssim MR$, each row of the variation in $t$ costs $\lesssim1$ by DG, and the whole map to $t$ costs $\lesssim M$, we obtain
$$
 |A^+e|\lesssim TR/\lambda,\quad
 \|\partial(A^+e)\|_{\rm op}\lesssim T/\lambda,\quad
 \|\partial(A^+e)\|_{\rm HS}\lesssim MT/\lambda .                  \tag{9}
$$
The operator estimate is also a pairwise Lipschitz bound there by taking the segment in $t$ and using the bound for $h$ on the convex fourth-norm ball.

Solve for $\delta$ by
$$
       \delta=A^+(b+e)-r(g)+l(g+\delta)-l(g).                      \tag{10}
$$
This gives the exact observed equality
$A(g+\delta)-Y_\chi(OB(g+\delta))_{\rm obs}=(t+b+e)_{\rm obs}$.
To specify a common domain, choose a sufficiently large fixed exponent $a_0$ and add $|r(g)|<R/J^{a_0}$ to the preceding two open cutoffs. Its complement within the fourth-norm ball costs at most $\exp(-R^2/\operatorname{poly}(J))$ also with thresholds halved. Indeed (7) gives a median $o(1)(1+T)$ up to a fixed constant, and the norm on that ball is Lipschitz with constant $\lesssim R/\lambda=o(1)$ by (8). Extend by cones and apply the Gaussian Lipschitz tail as in SP §4. This median estimate applies to the extension since the ball has probability tending to one.

For clarity on the choice of powers, the two original half cutoffs contain about each of their points a ball of radius $R/J^{a_1}$ inside the full original cutoffs, for a fixed $a_1$ by DG's derivative bounds. Choose $a_1$ also large enough that such variation raises $\|B\|_4$ by at most $R/2$. Use $a_0>a_1+2$. On the enlarged fourth ball (8) costs less than every fixed inverse log power. Thus the $r$ half cutoff also leaves that radius. On the full domain the first two terms of (10) cost at most $2R/J^{a_0}$ by $T\le T_*$ and (9). Iterate (10) in the ball of radius $4R/J^{a_0}$, using (8). The result is smooth with
$$
 |\delta|\le 2(|A^+(b+e)|+|r|),\qquad
 \|\partial\delta\|_{\rm HS}\lesssim MT/\lambda+
                  C\|\partial r\|_{\rm HS}+\operatorname{poly}(J)(M/\lambda)|\delta|.
$$
In the last bound the coefficient on $\|\partial r\|_{\rm HS}$ may be taken to be exactly two by inverting $I-\partial l(g+\delta)$, since $\partial l$ is linear and (8) controls its change. The pairwise Lipschitz constant of $\delta$ is $o(1)$ by (8)–(10). In particular every fixed $I+s\delta$ is injective and the image for $s=1$ contains all three half cutoffs by contraction.

For each fixed $b_0>0$ the exponential integral of $b_0(|\delta|^2+\|\partial\delta\|_{\rm HS}^2)$ on this domain is at most $C_{b_0}e^{o(1)(1+T^2)}$. For $|r|$ use its preceding extension and median. For $\partial r$ use linearity and (7), so both its root mean square and its Lipschitz constant to Hilbert–Schmidt space are $o(1)$. Use (9) and the explicit bound on $A^+b$ for the rest. This argument does not multiply the slowly vanishing $A^+b$ cost by arbitrary log powers.

Now the signed determinant argument of CV (2)–(3) gives probability comparisons both ways for the two observations in (10), with the preceding exponential cost and additive error $\le C\exp(-R^2/\operatorname{poly}(J))$. As in SP §4 that proof uses injectivity for each fixed multiplier and coverage of the smaller set, both checked here. Compose with §2 and DG (1), using powers sufficiently close to one. The upper angular factor stays integrable by DG §4 and on $\mathcal L$ it is bounded. The latter has mass bounded below, so in the reverse direction use concavity on that set. The discarded terms after these fixed powers are smaller than $e^{-\beta^{1-\eta}}$ since $d=\eta/2$. This proves (2).

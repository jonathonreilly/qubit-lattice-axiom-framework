# DG163i. Restoring the longitudinal directions before transporting the field

22 December 2026 UTC. OpenAI Codex. Working argument for [the full record test](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round163i.md), on the estimates quoted below. No independent check. Use the ordinary periodic four-dimensional Wilson SU(2) law, probability Haar, $\beta\|F\|_2^2/2$ with $F$ the two-path difference of [CT158i §1](torus158i.md). Work on a cube of side $M$, $V=M^4$, $J=\log\beta$, $\lambda=\sqrt\beta$, for fixed $0<d<1/30$ and
$$
                 \beta^{1/5}\le M\le\beta^{1/2-d}.
$$
Write $\lesssim$ for allowance of fixed powers of $1+J$. All little-oh bounds below are uniform on this range. The Gaussian used for the transport now has **all twelve** components at every nonzero frequency. Adding independent gradients after transporting the co-closed field can have a growing squared error on a large surface.

## 1. The comparison

Put $q_i=e^{a_i/M}$, $|a_i|<b=\pi/2+1/8$, $T=\lambda\|F(q)\|_2$. Work at $T<U=\lambda\beta^{-d/8}$. Use
$$
 D_i\phi(x)=\operatorname{Ad}_{q_i}\phi(x+i)-\phi(x),\qquad
 H=L_q^* L_q+D D^*,\qquad \Gamma=H^{-1}
$$
on all mean-zero links, with $L_q=F_1$ the first derivative of $F(e^Y q)$ at zero and $F_j$ the degree $j$ Taylor polynomial term. Inverses and square roots below omit constant modes. For a standard Gaussian $g$ in that link space put
$$
 B=H^{-1/2}g,\quad C_q(B)=\lambda^{-1}\langle L_q B,F_2(B)\rangle,\quad
 h=\tfrac13\nabla_g C_q(B),\qquad Y=H^{-1/2}h=\tfrac13\Gamma\nabla_B C_q(B).
$$
The last gradient is projected off constants. Write $\nu_a$ for the observation of links $e^{(B-Y)/\lambda}q$, with optional independent Haar gauges. For every gauge-invariant event $E$ supported in boxes on which wrap signs are removable, writing $\tau$ for the Wilson probability, any fixed $0<\alpha<1$ gives
$$
 \begin{split}
 \tau(E)&\le C_\alpha \int \nu_a(E)^\alpha e^{o(1)T^2}\,d\rho(a)
                         +e^{-\beta^{1-d}},\\
 \int_{\mathcal L}\nu_a(E)\,d\rho(a)
             &\le C_\alpha\tau(E)^\alpha+ e^{-\beta^{1-d}} .         \tag{1}
 \end{split}
$$
Here $\rho$ is normalized $e^{-T^2/2}da$ on the angle range above, $\mathcal L=\{T\le1,\ |a_i|\le1\}$. Its mass on $\mathcal L$ is bounded below and the extra exponential has bounded integral. Disjoint contractible boxes with no links joining them suffice. The claim is uniform over measurable events. In particular it can be used when events vary with the cutoff. There is no claim of closeness to the **linear** experiment on these same links.

## 2. An augmented coordinate map

Adjoin an independent standard Gaussian on the space of mean-zero vertex triples. Use a pinned vertex frame $k_0=1$ and coordinates
$$
 U_i(x)=k_x e^{Z_i(x)}q_i k_{x+i}^{-1},\qquad
                  \zeta=\lambda D^* Z,\qquad \sum_x Z_i(x)=0.        \tag{2}
$$
Here $U_i(x)$ denotes a link, distinct from the scalar cutoff $U$. Take $\lambda\|Z\|_4<U$ with counting norms, and allow CT's 16 wrap signs on the link output. We give the details of why one can use this random divergence even though the angles vary.

Give the second output divided by $\lambda$ the norm $\|d_0(d_0^*d_0)^{-1}\cdot\|_4$ with $d_0$ the ordinary gradient. At $Z=0$ the differential in left increments on links, ignoring the fixed isometries $k$, is
$$
          (-D\phi+A+Z',\ D^*Z') ,                                  \tag{3}
$$
with pinned $\phi$, constant left increments $A_i$ of $q_i$, mean-zero $Z'$. In the first slot one can take $\phi$ mean-zero and change $A$ by a constant. Indeed replacing $\phi$ by $\phi-\phi_0$ adds $D\phi_0$ there. This triangular shear has determinant one. With mean-zero $\phi$ take the constant output for $A$, solve the remaining system by $D^*D$, then recover $Z'$. In Fourier notation $u_i=e^{ip_i}-1$ the nonzero singular values of $D$ are comparable to $|u|$ by CT §2. Also $H\asymp |u|^2 I$ by CT (4) and the commuting comparison, where wedge and divergence give the scalar twisted Laplacian in each color. All the inversions in (3) have bounds $\lesssim1$ for the output norms just specified and input norms $\|d_0\phi\|_4,\|A\|_4,\|Z'\|_4$. To see this, write the second datum as $d_0^*v$ with $v=d_0(d_0^*d_0)^{-1}$ applied to that datum, and use the order-zero multiplier estimate of [BG158i §2](gauge158i.md) on the gradient of the solution. The pin costs at most a log power by the oscillation estimate there and $|q_i-1|\le C/M$.

On a ball of radius $\epsilon$ in these input norms about the constant configuration the derivative error in local log coordinates is $\lesssim\epsilon$. The first output is the four-slot estimate of BG §4 using the pinned log $\phi$, with $\|\phi\|_\infty\lesssim\|d_0\phi\|_4$. For the second, an angle increment changes $D^*$ by a multiplier bounded by $C\|A\|_4/M$, and the output norm costs $\lesssim M$ by the order minus one kernel. This proves the bound also for variation in $Z'$. In particular perturbations smaller than every inverse log power admit the inverse by contraction on a sufficiently large log multiple of the perturbation. This argument uses exponential coordinates on the input angles near their base values, with $\|A\|_4=M|A|$ on constant arrays.

For a given sign, two representations satisfying the cutoffs have connecting pinned frame and angle difference in this inverse ball. Indeed the lifted product argument of BG §5 uses only $\|Z\|_4$ and $\|F(q)\|_2$ and bounds the frame sup distance to one, its fourth gradient norm and the angle difference by $\lesssim U/\lambda$. It also gives disjointness for different signs in the smaller angle region. Thus (2) is injective per sign. Conversely use [SQ160i (6)](pressure160i.md) with $L_*=\lambda\beta^{-d/4}$. Except at probability $\le e^{-c\beta^{1-3d/4}}$ the original signed representation has scaled fourth norm and $T$ at most $L_*$. The starting angles lie in $|a_i|<\pi/2+1/10$ by [PG159i (2)](patch159i.md), leaving fixed room in our larger box. The cited symbol and lifted inverse estimates hold there too since the log and twisted nonzero frequencies retain a fixed margin for this choice of $b<\pi$. The norm of $\zeta$ just specified before scaling is $\le L_*$ except at probability $\le e^{-c\beta^{1-3d/4}}$ by Gaussian concentration, since the order minus one kernel has bounded row second norm and operator norm $\lesssim1$ to fourth norm. Apply (3) at the original constants with both data. The new fourth norm times $\lambda$ and $T$ are $\lesssim L_*$ by the inverse and the bounded derivative of the constant commutator in angles in counting second norm. Thus (2) covers this product event. Only here is coverage of the original chart imported.

## 3. The differential including the pin

Take Euclidean determinants, in orthonormal coordinates for each constant subspace, as in CT §3. Remove the factor $\lambda$ on the second output. At zero the angular factor after integrating the Gaussian is, up to angle-independent factors,
$$
            H_0(a)\frac{\det(D^*D)}{\sqrt{\det H}} .                 \tag{4}
$$
Indeed (3) with mean-zero frame gives this numerator by eliminating $Z'$ using the first output. Projection of pinned columns and the change from $da$ give CT (6)'s constant and sinc factor $H_0$. All volume factors here are independent of the fields except $H_0$ and the differential itself.

Here are details for the nonconstant part of the determinant. First use mean-zero vertex columns and omit the change of $D^*$ in the constant columns. These two simplifications change the log by $o(1)$ uniformly. The second change has rank at most twelve and relative operator size $\lesssim\|Z\|_4$ in the fourth norms of §2. For the first, after projecting the pinned variation subtract the simultaneous conjugation of $Z,q$ that implements its constant vertex part in the first output. That input column operation is triangular with determinant one. In the second output the discrepancy is a commutator of $D^*Z$ with the constant vertex part, by equivariance. It has rank at most three and relative norm $\lesssim\|Z\|_4$, by the oscillation bound and the order-zero estimate for $d_0(d_0^*d_0)^{-1}D^*$. All inverses have the bounds of §2 by perturbation. For a rank $r$ error of norm $\epsilon<1/2$ in any of these norms the absolute log determinant error is at most $2r\epsilon$ by its eigenvalues. Discarding the constant rotation without this correction could change the divergence.

Compose the simplified differential with its zero inverse on the right. The lower output is unchanged, so take the determinant on the first output at zero variation in the second. Its perturbation is precisely of the row form of [BP159i §2](bulk159i.md), with $D(D^*D)^{-1}D^*$ now the projection used to recover a vertex gradient. A degree $l$ row is a bounded sum of degree $l$ products at that link times translation-invariant kernels of order at worst minus one. This follows by differentiating the vertex, exponential and constant columns of (2), using $(D^*D)^{-1}D^*$ on the nonconstant part and the mean on the constant part. The linear trace vanishes by translation invariance and zero mean. Consequently [SC160i (3)–(4)](transport160i.md) hold with these second and third trace polynomials $J_2,J_3$ and unrestricted mean-zero links. In particular the remainder costs $\lesssim\|Z\|_4^4$. The proof uses row second norms of the kernels and the fourth Schatten estimate there. No independent edge Jacobian is to be multiplied into the differential in left increments.

## 4. Fluctuation and angle dependence

At fixed angles use the Gaussian of §1 for $\lambda Z$ before the change. The quadratic divergence factor of (2) is exact. After removing (4), angle-independent factors and $e^{-T^2/2}$, the integral on $\lambda\|Z\|_4<U$ has the following comparison. Put
$$
 b_M=\beta^{-1}E_0(J_2-A_4)(B)+\tfrac12 E_0 C_0(B)^2,
 \qquad A_4=\langle F_1,F_3\rangle+\|F_2\|_2^2/2 ,
$$
where zero subscripts on the expectation and cubic mean identity background with **this** gauge and size, and the coefficients in $E_0$ are evaluated there. Set $R=\lambda\beta^{-d/6}$. Under $\lambda Z=B-Y$ restrict to $\|B\|_4<R$, $|h|<J^c R^2/\lambda$ for a sufficiently large fixed $c$. The remaining weight $w$ against $g$, including the substitution determinant and with $e^{b_M}$ removed, satisfies for every fixed real $s$
$$
 E[1_{\rm restricted}w^s]\le C_s e^{o(1)(1+T^2)} .                 \tag{5}
$$
The omitted Gaussian mass and the omitted integral in this normalization cost at most $e^{-c_1\beta^{1-3d/4}+o(1)T^2}$.

For specificity we detail the reuse of [SP161i §2](sparse161i.md) and SC §§2–5 in (5).

* The only Gaussian maps there are the map to link fields, of order minus one, and its local differences. Both have the same bounds by §2. $L_q$ consists of differences plus $O(1/M)$ terms by CT §2. Summation by parts on its differentiated cubic slot, and the two multiplication estimates SC (2), apply unchanged. Thus $Dh$ has operator norm $\lesssim\|B\|_4/\lambda$ and Schatten norms $\lesssim\|B\|_j/\lambda$ for $j=2,4$. The contractions to one slot vanish on the mean-zero space by translations, so $E h=0$, $\operatorname{tr}Dh=0$. The Wick and derivative estimates SC (5)–(6) apply, in particular $E|h|^2\lesssim M^4/\beta$. With $R$ in place of the smaller typical radius, SP §2 gives injectivity and coverage of the half cutoffs. Its discarded integral estimate uses $M^4/\beta\ll R^2$ and the original second moment argument SC §4.
* The change of the Gaussian and cubic together gives $5|h|^2/2-3 h\cdot Dh\,h/2+C_q(Y)$. The first two determinant terms are $-\operatorname{tr}(Dh)^2/2-\operatorname{tr}(Dh)^3/3$, with trace of the powers intended. The remaining terms are exactly SC (8) with §3's trace polynomials, up to its sixth-degree brackets with a log enlargement as in SP and the uniform $o(1)$ from the pin. In fact the factor $D^* Z$ has no terms of degree higher than one at fixed $a$. The constant-background cross beyond degree two is bounded by $T^2/J+C J\sum|B-Y|^6/\lambda^4$. Thus the polynomial brackets have SC (10)'s gradient second norm $\lesssim M^2/\beta+TM/\lambda$, and gradient norm Lipschitz constant $\lesssim R^2/\beta+T/\lambda=o(1)$ on the enlarged sets of SP. The Gaussian angular argument SC (12) gives (5) centered at the bracket means for either sign. The mean by SC (9) is the expression defining $b_M$ at $a$, minus $E\langle F(q),F_2(B)\rangle$, up to $o(1)(1+T)$. The subtracted term is $\lesssim TM/\lambda$ as in BP (4), since the local covariance differs from that at zero by $\lesssim1/M$ and the mean at zero vanishes by color and interchange of axes.
* To replace the mean by $b_M$, the covariance and row symbols have respective orders $-2,-1$. Differentiation along $\tau a$ costs an additional $1/(M|u|)$ per derivative through order two by the inverse formula. The kernel estimates SQ (4) follow by its shell proof, also for the new row kernels. In the cubic square only three cross contractions survive, since a single contraction leaves a translation-invariant linear form. Thus the second derivative per site of the coefficient before division by $\beta$ is $\lesssim M^{-2}$ by the product sums in SQ §2, including the two row kernels times a covariance in the double trace. The first derivative at zero vanishes by common color rotation. The total error is $\lesssim M^2/\beta=o(1)$. There is no need to identify $b_M$ with a coefficient in a different gauge.

Finally (4) divided by its value at zero is bounded above by $C e^{o(1)T}$ and below on $\mathcal L$ by a fixed positive number. At commuting angles the ratio without $H_0$ is CT (8) by the scalar blocks, with bounds CT (10). For the other angles use BP (5)'s derivative proof. Every third derivative of the log of (4) without $H_0$ is $\lesssim M$ by the mode sum of $(M|u|)^{-3}$. The Hessian at zero is bounded by polarization of the commuting restriction since the color blocks are scalar. At the commuting projection the first derivative in discarded directions is zero by the half-turn. The squared distance to it is $O(T/\lambda)$, giving the asserted bounds. The angular mass and exponential bounds in §1 follow from CT §5's quartic integral (a fixed positive fraction remains with $T\le1$). Equivalently sort by a longest vector of length $r$. The transverse widths of the other three are of order $\min(r,1/(\lambda r))$ in each of six directions by CT (4) and its reverse from the sines. Together with the three parallel widths and the radial element this gives an integral comparable to $\lambda^{-6}(1+\log\lambda)$, unchanged in order at $T\le1$.

The disjoint lower charts on $\mathcal L$ have total integral at least a constant times the common normalization, by (5) with $s=-1$ and Cauchy. The upper charts, with the negligible relative exception of §2, give at most a constant times the same normalization. Hölder on an event and then on its reciprocal comparison, restricting to $\mathcal L$ for the latter, proves (1). This argument only uses the earlier periodic coverage as an input. It gives no bound for freely prescribed exceptional pins.

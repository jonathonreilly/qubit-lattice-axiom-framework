# Row 2321. Can two twisted excitations supply the ordinary neutral trace?

## Expected outcomes and falsifiers

**GUESSED before the controls.** An odd insertion of unit modulus on a two-point space should give
zero squared norm after squaring and removing the vacuum. Zero would refute any strictly positive
universal lower bound on that projected norm. For independent transverse sheets I expect one
normalized neutral vector per *unordered* pair of distinct sheets. A singular Gram matrix on those
unordered pairs, or a transfer eigenvalue different from the product for independent copies, would
refute that count or energy rule. I expect neither control on its own to bound the Wilson trace.

**ARGUED (scope).** Take one homogeneous Wilson coupling $\beta\ge0$, $D\in4\mathbb N$ with $D\ge4$,
and $\Sigma_j=(2D)^j D^{3-j}$ as spatial side lengths. Let
$Z_{\chi,m}(t;B)=\operatorname{Tr}(P_\chi T_{B,m}^{\,t})$, $H_j=\lambda_j^D$ for the ordinary top on
$\Sigma_j$, and $\Lambda=H_3$. The four hypotheses are
$\theta_j^0=Z_{0,0}(D;\Sigma_j)/H_j-1\le\epsilon=1/7688$ for $0\le j\le3$. The test quantity is
$a_1=Z_{e_i,e_i}(D;\Sigma_3)/\Lambda$. The science source revision is
`b44922bd98da453025c391b694b097d3caddd7f3`. This note is the checkpoint for the controls, the Wilson
construction and the outstanding estimate.

**PROVED (outcome).** At $0\le\beta\le2^{-20}$ a contracted pair on the shared Wilson links and a
positive plaquette expansion give $a_1\le\theta_2^0/256$ for every allowed $D$, conditional on the
inputs. Equation (3) gives a nonzero neutral trial weight even outside this interval at every finite
$\beta>0$. The comparison at the October couplings remains open.

## Cheap controls

**PROVED (one sign).** Give $x=\pm1$ uniform measure, use the constant vacuum, and let the Markov
transfer have eigenvalue $u\in(0,1)$ on $x$. The sign is odd and has norm one. For a product $h$,
vacuum removal costs $|\langle 1,h\rangle|^2$. Here $h=x^2=1$, so the post-projection Gram entry is
$1-1=0$, even though the proposed eigenweight product is $u^{2D}>0$. This ends the same-sign square
in this control.

**PROVED (distinct signs).** Give $N$ independent signs the tensor product transfer. Multiplication
sends $x_a,x_b$ to $x_ax_b$. For $a<b$ the result is even under the simultaneous flip and has zero
mean. The Haar inner product of two such products is one precisely when their unordered index pairs
agree, and zero otherwise, by averaging a sign that occurs only once. Their time-$D$ eigenweight is
the product of the two time-$D$ weights. Thus the projected Gram matrix is the identity of size
$\binom N2$. Ordered pairs double-count, diagonal pairs have zero projected norm. In particular at
$N=64$ the count is 2016 and the ratio of 64 singles to these pairs is $2/63$. A purported lower
count exceeding 2016 at that weight, or a positive charge for the diagonal, fails this control. The
single-flip normalization and the cost of identifying a pair can both be read off before using any
crossed table.

**PROVED (the whole sheet trace).** Use the fine sheet model with integer $h\ge1$, $0<z<1$, and $h$
independent copies per fine transverse site, $N=4hD^2$, $v=z^{D^2}$, $x=v^2$. Its raw integral is
the product, over the six unoriented planes $\mu\nu$, of
$(1+(-1)^{n_{\mu\nu}}z^{L_\mu L_\nu})^{hL_\rho L_\sigma}$ with $\rho,\sigma$ complementary. Indeed
each independent sheet's link sums retain an empty or a full sheet. In any frame the temporal sheets
have sign and constant as one-step modes with eigenvalues $z^{L_i}$ and 1. Static sheets give the
common scalar $\prod_i(1+(-1)^{m_i}z^{L_jL_k})^{h L_i}$ per step. This establishes every integer
time power, every twist projection by sign parity, and the symmetry under axis exchange. There are
$N$ short windings at charge $v$ on $\Sigma_2$, giving $\theta_2^0\ge \binom N2x$. On $\Sigma_3$
there are $N$ windings per direction at charge $x$. The twisted static scalar divided by the
ordinary one is at most one. Mark one occupied winding in the indicated odd direction, then sum all
occupations of the other $3N-1$ windings. This overcounts every state contributing to $a_1$, giving
$a_1\le Nx(1+x)^{3N-1}$. The leading ratio as $v\downarrow0$ is $2/(N-1)$ because each single
winding and each distinct short pair occurs once, and every omitted configuration has higher order.
Under $\theta_2^0\le\epsilon$, $3Nx\le6\epsilon/(N-1)<1$. Using $e^y\le(1-y)^{-1}$ for $0\le y<1$
gives

$$
 a_1\le \frac{2}{N-1-6\epsilon}\,\theta_2^0
       \le \frac1{31}\theta_2^0 .
$$

This includes the entire odd trace in this model. The integer fine model is specified in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-integer-aspects.md:88–145`.

**CHECKED (Codex, scope of the controls).** A coarse model with one sheet per coarse transverse site
would give $N=4$, hence leading ratio $2/3$. In the off-grid frame $(hD;D+1,D,D)$ let
$\gamma=(D+1)/D$. Reading time along $D+1$ fixes the trace by the positive $D$-th root of the
on-grid transfer spectrum. After factoring the top power the result is
$(1+z^{h\gamma})(1+z^h)^{2\gamma}=1+(2+2/D)z^h+o(z^h)$. A positive compact transfer's next
coefficient is its integer multiplicity, obtained by dividing the top-subtracted power sum by the
power of its next eigenvalue and taking $h\to\infty$. For $D\ge4$ this coefficient is strictly
between two and three. The coarse control therefore stops at that grid. Each control uses dynamics
different from the shared-link Wilson measure. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md:333–358` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-integer-aspects.md:170–214`.

## Independent check of the crossing and the strict margin

**PROVED (seam operators on a direct sum).** Take $i=1$ by a permutation. In signed-plaquette
coordinates $k=(n_{01},n_{02},n_{03})$, $m=(n_{23},n_{31},n_{12})$. After exchanging axes 0 and 1,
put the old time first among the spatial axes and call it $s$. The new temporal bits are
$(k_1,m_3,m_2)$ and the new static bits are $(m_1,k_3,k_2)$. Orientation reversal has no effect on a
central sign. Write the old electric projector as the product of its three two-term projectors. For
fixed old $k_2,k_3$, the sum over $k_1$ inserts exactly $Q_{\chi_1}=(1+(-1)^{\chi_1}C_s)/2$ on the
crossed slice. The other two old averages still contribute $1/4$. Take the direct sum over the four
new static backgrounds $u=(k_3,k_2)$ with fixed $m_s=m_1$. On the $u$ block the insertion is the
involution

$$
 S_u=(-1)^{\chi_2u_3+\chi_3u_2}C_2^{m_3}C_3^{m_2}.
$$

Here $u_2=k_3,u_3=k_2$. The old trace is one quarter of the trace of
$S_uQ_{\chi_1}T_{(m_1,u)}^{\,2D}$ summed over $u$. All factors commute. Removing $S_u$ bounds this
trace above because each of its eigenvalues is at most one and the remaining operator is positive.
For old $\chi=m$ with $m_1=1$, the unsigned trace is exactly that for old $(e_1,e_1)$. Positivity of
the old projected transfer supplies the lower bound zero. This proves the proposed domination.
Resolving the two crossed transverse electric characters gives the sign
$(-1)^{\chi_2u_3+\chi_3u_2+m_3\chi'_2+m_2\chi'_3}$, including its transverse interchange. For old
$(e_1,e_1)$ every sign is positive. Thus, with multiplicities and $w=\mu^D/H_2$,

$$
 a_1=\frac{1}{4\Lambda}\sum_{m_s=\chi_s=1}\operatorname{Tr}_{\chi}T_m^{\,2D}
     =\frac{H_2^2}{4\Lambda}\sum_{m_s=\chi_s=1,n}w_n^2.                 \tag{1}
$$

There are four backgrounds and four electric characters per background. Their vacua have electric
character zero by uniqueness and positivity of the magnetic ground state. The denominator on the
left is the ordinary cube vacuum.

**PROVED (checking both input crossings).** The same operator argument for old $(0,0)$ averages
$Q_0T^{t}$ over the four crossed backgrounds with $m_s=0$. With $X_s=\{(\chi,m):\chi_s=m_s=0\}$,
each of the three increases $j\to j+1$ gives

$$
 \sum_{X_s} Z_{\chi,m}(D;\Sigma_j)=4H_j(1+\theta_j^0),\qquad
 \sum_{X_s} Z_{\chi,m}(2D;\Sigma_j)=4H_{j+1}(1+\theta_{j+1}^0).
$$

The first exchange swaps equal sides, the second exchanges time $D$ with the newly long side $2D$.
In ordinary units the neutral term at $2D$ is $H_j^2(1+\sum_{n>0}w_n^2)$, with
$0\le\sum_{n>0}w_n^2\le(\theta_j^0)^2$. In particular $H_2^2/\Lambda\le4(1+\theta_3^0)$. Exactly one
ordinary vacuum is removed in $\theta_2^0=\sum_{n>0}(\mu_n(0,0)/\lambda_2)^D$. Within a slice
$\chi_s=m_s=b$, summing the four old aligned rows kills every crossed term with unequal transverse
labels by transverse sign orthogonality. Thus the sum of all eight aligned traces is invariant.
Subtracting the old $(0,0)$ trace, one quarter of the even slice, also recovers the signed aligned
identity (1) of row 2301. None of these equalities asserts a lower bound on an ordinary excited
trace from doubled odd traces.

**PROVED (budget).** Cube permutations identify the three one-bit values. With
$A=\sum_{m\ne0}Z_{m,m}(D;\Sigma_3)/\Lambda$, positivity and the domination above give
$3a_1\le A\le7a_1$. For a uniform $a_1\le K\theta_2^0$, the deficit from one in the worst input
bound is

$$
 1-5041\epsilon(1+7K)=\frac{2647-35287K}{7688}.
$$

This is strictly positive precisely for $K<2647/35287$. Equality at the endpoint buys no uniform
strict margin from this estimate. A violation of the sufficient comparison would still require
evaluating the actual $5041(\theta_3^0+A)$ to decide the budget.

**CHECKED (Codex).** I derived the signs and normalization by retaining one center projector and one
transverse involution on the crossed direct sum. The separate kernel test below starts from a single
six-plaquette-bit raw indicator and checks all projector coefficients, independent of table entries
or measured sheet traces. Row 2315 states the one-bit result as its author's proof. The relevant
source passages are
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md:96–139,161–180`
and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtel-integer-aspects.md:233–273`.

**CHECKED (Codex, Wilson seam normalization).** On the original cube, give the eight temporal twists
equal prior weight at fixed $m$ and then weight the joint pair $(k,U)$ by the signed-plaquette
Wilson density. At fixed $U$, the odds of flipping $k_j$ are $V_j=e^{-2\beta Y_j}$, with $Y_j$ the
sum of $\operatorname{tr}U_p/2$ on the $0j$ stack. Since the three orientations are distinct, the
three bits are conditionally independent. Their individual sign means are
$(1-V_j)/(1+V_j)=\tanh(\beta Y_j)$. The link marginal $\nu_m$ thus gives
$b_m:=Z_{m,m}/Z_{0,m}=\mathbb E_{\nu_m}\prod_{j:m_j=1}\tanh(\beta Y_j)$. Changing the static stacks
reweights the zero-background joint law by $M^{\rm mag}=\prod_{j:m_j=1}V_j^{\rm mag}$, where each
$V_j^{\rm mag}$ is the same plaquette ratio on its spatial stack. Therefore
$\alpha_m=Z_{0,m}/Z_{0,0}=\mathbb E_{\nu_0}M^{\rm mag}$ and $\alpha_m\,d\nu_m=M^{\rm mag}d\nu_0$.
Summing over $m\ne0$ gives

$$
 \frac{A}{1+\theta_3^0}
   =\mathbb E_{\nu_0}\!\left[\prod_j(1+V_j^{\rm mag}\tanh(\beta Y_j))-1\right],
 \qquad a_1=(1+\theta_3^0)\alpha_{e_i}b_{e_i}.
$$

The budget requires this expectation to be strictly below $(1/5041-\theta_3^0)/(1+\theta_3^0)$. This
checks the vacuum factor in (7)–(9) by conditioning the seam bits. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md:379–454`.

## A Wilson pair with a nonzero neutral component

**PROVED (slice convention and static seams).** Work on $\Sigma_2$ with probability Haar measure on
one $SU(2)$ matrix per positively oriented spatial link. The signed-plaquette realization uses this
same gauge-invariant Hilbert space for every static $m$. Write $x_p=\operatorname{tr}(U_p)/2$,
$M_m=\exp[-\frac\beta2\sum_{p\ {\rm spatial}}(1-s^m_px_p)]$, and $C$ for the tensor product of the
one-link temporal convolutions with $c_\beta(U)=\exp[-\beta(1-\operatorname{tr}U/2)]$. Integrating
temporal link gauges inserts the orthogonal vertex-gauge projection. On invariants $T_m=M_m C M_m$.
The factors commute with center cuts. In unit-quaternion coordinates each one-link kernel
$e^{-\beta}e^{\beta u\cdot v}$ is a positive sum of tensor-power Gram kernels, so $C$ is positive.
The full kernel is continuous and strictly positive, including with either spatial sign. Its top is
simple and has a positive normalized eigenfunction, by the strict increase of the Rayleigh quotient
for a sign-changing top vector upon taking absolute values. Gauge and center symmetries fix the top
by uniqueness. These properties also apply with spatial plaquette factors deleted. The underlying
Wilson transfer construction is given in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md:167–205`
and [Lüscher's transfer-matrix paper](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf).

For the standard stacks on one $\Sigma_2$ slice there are $n_m=Dm_s+2D(m_2+m_3)$ negatively signed
spatial plaquettes. Put $\Delta_m=M_m/M_0=\exp(-\beta\sum_{s_p^m=-1}x_p)$. Thus
$T_m=\Delta_m T_0\Delta_m$ on invariants and both
$\|\Delta_m\|_\infty,\|\Delta_m^{-1}\|_\infty\le e^{\beta n_m}$. In the following map we identify
each twisted input by multiplying by $\Delta_m$. An input dressed by $\Delta_m^{-1}$ then loses
precisely its signed seam factor. The output uses the ordinary spatial potential. This is an
explicit change of slice weight. Squaring a magnetic Boltzmann factor would give a different weight.
All four choices of $m$ with $m_s=1$ use the same output Hilbert space.

**PROVED (the disjoint-corridor test on Wilson links).** Take two distinct straight short-axis
windings, with disjoint sets $L_1,L_2$ of $D$ links. Delete the ordinary spatial plaquette factors
meeting $L=L_1\cup L_2$ in the half-potential, and denote their product by $B$. At most $8D$
plaquettes are touched since a spatial link is in four spatial plaquettes. Let $\omega$ be the
normalized positive top of the transfer on the remaining links with the remaining spatial factors.
For the two loops, let $P_j$ integrate over all links outside $L_j$ with Haar measure. A bilinear
map on real twisted slice functions in a common character is

$$
 (f,g)\longmapsto B^{-1}\omega\,P_1(\Delta_m f)P_2(\Delta_m g).
$$

Use complex conjugation on the second factor for complex functions. Haar integration commutes with
gauge and center transformations. The output is gauge invariant and center even, and its norm is at
most $e^{8\beta D+2\beta n_m}\|f\|_2\|g\|_2$, by the independent Haar variables after the two
projections and $\|\omega\|_2=1$. Take the two inputs to be $\Delta_m^{-1}$ times the fundamental
trace of their respective windings. The output is $B^{-1}\omega$ times the product of those traces.
Under Haar this product has mean zero, norm one and equally weighted positive and negative squared
parts. The two-dimensional Gram and energy calculation below applies with $2D$ occupied links and at
most $8D$ touched plaquettes, giving a unit ordinary vector orthogonal to the vacuum with absolute
one-step Rayleigh quotient at least $\lambda_{\rm del} e^{-16\beta D}r_f^{\,2D}$. Here
$\lambda_{\rm del}$ is the top of this deleted transfer and $r_f$ is defined below. Changing the
pair changes $\omega$ and $B$, so this calculation alone gives no binomial multiplicity for Wilson
eigenstates.

**PROVED (contracting a shared path).** A different pair gives a lower energy cost. Fix an
elementary spatial plaquette $p$ in a plane containing $s$. Let $X$ be one $s$-link and $Y$ the
three-link detour around $p$ with the same endpoints. Let $R$ be the straight return along the
remaining $D-1$ short-axis links. The four links $L=X\cup Y$ and the links of $R$ are distinct for
the stated sizes. Both paths $XR,YR$ wind once and have character $e_s$. Now $B$ is the product of
the ordinary spatial half-weights meeting $L$, and $\omega$ is the top on the remaining links as
above. There are at most $1+4(4-1)=13$ touched spatial plaquettes, counting $p$ only once. Hence
$e^{-13\beta}\le B\le1$. With $P_I$ the Haar conditional expectation onto the links $I$, set

$$
 {\cal B}_{m,p}(f,g)
   =2B^{-1}\omega\int P_{X\cup R}(\Delta_m f)(X,R)\,
             \overline{P_{Y\cup R}(\Delta_m g)(Y,R)}\,dR.              \tag{2}
$$

The integral uses independent Haar measure on the common links. Cauchy–Schwarz in $R$, followed by
the independent $X,Y$ integrals, bounds its $L^2(dX\,dY)$ norm by the product of the two input norms
after conditional expectation. The remaining $\omega$ is independent of $X,Y$. Consequently
$\|{\cal B}_{m,p}(f,g)\|_2\le2e^{13\beta+2\beta n_m}\|f\|_2\|g\|_2$. This gives a defined
sesquilinear map on the Hilbert spaces. Gauge covariance of Haar averaging and cancellation of equal
electric characters put the image in the ordinary neutral space.

Use $f_m=\Delta_m^{-1}\operatorname{tr}(U_XU_R)$ and $g_m=\Delta_m^{-1}\operatorname{tr}(U_YU_R)$.
Each has norm between $e^{-\beta n_m}$ and $e^{\beta n_m}$, since a fundamental loop trace has unit
Haar norm. In (2) the signed weights cancel exactly. The product holonomy $U_R$ is Haar. The
fundamental matrix-element integral $\int U_{ij}\overline{U_{kl}}\,dU=\delta_{ik}\delta_{jl}/2$
follows by left and right invariance and $\operatorname{tr}(UU^\dagger)=2$. Thus the contraction
gives $\operatorname{tr}(U_XU_Y^\dagger)/2$, before the factor two in (2). The output is
$g_1=B^{-1}\omega W$, where $W=\operatorname{tr}U_p$. Both static inputs were in the same twisted
background. Repeating them in another magnetic background would produce the very same neutral trial
vector.

**PROVED (vacuum projection, Gram matrix and absolute transfer energy).** Put $g_0=B^{-1}\omega$,
$c=\int c_\beta\,dU$, and

$$
 r_f=\frac{\int x e^{\beta x}\,dU}{\int e^{\beta x}\,dU},\qquad x=\operatorname{tr}U/2 .
$$

The constant row integral gives the one-link norm by the Schur bound. Central convolution gives
eigenvalue $c$ on constants and $c r_f$ on fundamental matrix entries, by conjugation invariance and
the trace. Inverse entries have the same eigenvalue. For $\beta>0$, $0<r_f\le1$. The transfer with
the touching factors deleted splits as $C_L\otimes T_{\rm rest}$ before restricting to gauge
invariants. Its positive product top is already gauge and center invariant. Its top
$\lambda_{\rm del}=c^4\|T_{\rm rest}\|$ therefore applies in the physical space. The absolute
eigenvalues on $\omega,W\omega$ are $\lambda_{\rm del},\lambda_{\rm del}r_f^4$, since each of the
four distinct links occurs in the fundamental representation. The ordinary operator is
$B(C_L\otimes T_{\rm rest})B$ on invariants and $\lambda_2\le\lambda_{\rm del}$.

For $g_0,g_1$ the Gram matrix $G$ obeys $I\preceq G\preceq e^{26\beta}I$ because $\omega,W\omega$
are orthonormal in Haar measure before multiplication by $B^{-1}$. With the real normalized ordinary
vacuum $\Omega$ and $\ell_j=\langle\Omega,g_j\rangle$, the vacuum-projected Gram matrix is exactly
$G-\ell\ell^{\mathsf T}$. In particular $\|(I-|\Omega\rangle\langle\Omega|)g_1\|^2\ge1/2$. For any
real $t$, on the sign of $W$ opposite to $t$ one has $|g_1-t\Omega|\ge |g_1|\ge\omega |W|$. Each
sign carries half the Haar squared norm of $W$. The best complex $t$ is real here. A projected
squared norm below $1/2$ for this specified, unnormalized output would refute this estimate.
Dividing $g_1$ by its norm gives the lower bound $e^{-26\beta}/2$ for the squared norm that survives
projection. Feeding (2) two unit-normalized twisted inputs gives the absolute lower bound
$e^{-4\beta n_m}/2$ for the projected squared output norm of this particular pair.

To keep the energy after removing the vacuum use $\ell_0>0$ and $h=g_1-dg_0$ with $d=\ell_1/\ell_0$.
This gives

$$
 h\perp\Omega,\quad
 1+d^2\le\|h\|^2\le e^{26\beta}(1+d^2),\qquad
 \langle h,T_0h\rangle=\lambda_{\rm del}(r_f^4+d^2).
$$

Hence for $\psi=h/\|h\|$ the one-step quotient is at least $\lambda_{\rm del}e^{-26\beta}r_f^4$, in
absolute transfer units. The spectral measure of $T_0$ at $\psi$ is a probability on nonnegative
eigenvalues. Jensen for $x^D$ gives $\langle\psi,T_0^D\psi\rangle\ge\langle\psi,T_0\psi\rangle^D$.
The trace on the excited neutral space dominates this unit vector's diagonal element, giving

$$
 \theta_2^0\ \ge\
 \left(\frac{\lambda_{\rm del}}{\lambda_2}e^{-26\beta}r_f^4\right)^D
 \ \ge\ L_\beta(D):=(e^{-26\beta}r_f^4)^D .                         \tag{3}
$$

The same calculation for the two disjoint loops uses $W$ equal to their product,
$c^{2D}\|T_{\rm rest}\|$ as the deleted top and $r_f^{2D}$ as their relative eigenvalue. Formula (3)
uses the shorter contractible product and costs only thirteen spatial plaquettes per step. The two
chosen twisted insertions are trial functions. Their overlap with the leading odd eigenstates has
not been assumed.

**PROVED (simultaneous multiplicity on shared Wilson links).** Select $2\le n\le 4D^2$ straight
short-axis windings on different transverse lines. Delete all $b_L\le4nD$ spatial plaquettes meeting
their links in a *single* deleted transfer. Use its one common environment top $\omega$ in every
disjoint-corridor map. Write $W_j$ for the trace of winding $j$. Under Haar, $1$ and the $\binom n2$
functions $W_iW_j$, $i<j$, are orthonormal by independence of the disjoint link sets, zero mean and
unit second moment. With the common $\omega$, their deleted eigenvalues are $\lambda_{\rm del}$ and
$\lambda_{\rm del}r_f^{2D}$. Multiplication of these modes by $B^{-1}$ gives Gram matrix between $I$
and $e^{2\beta b_L}I$. Intersect this entire span with $\Omega^\perp$. Its dimension is exactly
$\binom n2$ since the constant dressed mode has positive vacuum overlap. Equivalently subtract a
multiple of that mode from each pair as in (3). Every normalized vector in the intersection has
absolute Rayleigh quotient at least $\lambda_{\rm del}e^{-2\beta b_L}r_f^{2D}$. Choosing any
orthonormal basis of the intersection and applying spectral Jensen to each vector yields

$$
 \theta_2^0\ \ge\ \binom n2
 \left(\frac{\lambda_{\rm del}}{\lambda_2}\,e^{-2\beta b_L}r_f^{2D}\right)^D .
$$

The sheet multiplicity thus has a Wilson variational counterpart at an explicit energy cost. Taking
$n=4D^2$ gives the full unordered count but an extensive deletion cost. A count without its energy
cannot be charged against (1).

**CHECKED (Codex, second derivation of the contraction).** Write $A,B$ as real unit quaternions with
coordinates $a,b$. Then $\operatorname{tr}(Aq)=2(a_0q_0-\sum_{i>0}a_iq_i)$. Reflection and
permutation symmetry of Haar on the unit sphere give $\int q_iq_j=\delta_{ij}/4$. The integrated
product of traces is $a\cdot b=\operatorname{tr}(AB^{-1})/2$, reproducing (2) in quaternion
coordinates. The eight signed coordinate vectors have those same quadratic moments, as checked
separately in Lean.

## Pricing the odd spectrum with positive Wilson plaquette weights

**PROVED (a necessary winding event).** Fix any static $m$ and normalized extended law on $(k,U)$
with density proportional to the Wilson weight, summed over all eight temporal twists. Then
$Z_{\chi,m}/Z_{0,m}=\mathbb E[(-1)^{k\cdot\chi}]$. On a plaquette with signed trace $y=s_p x_p$,
write its Wilson weight as

$$
 e^{-\beta(1-y)}=e^{-2\beta}(1+\eta(y)),\qquad
 \eta(y)=e^{\beta(1+y)}-1\ge0 .
$$

In the product expansion mark the subset $S$ on which the second term is used. This defines a
positive joint law on $(k,U,S)$. Given $k,U$, plaquettes are independently included with
probabilities $\eta(y)/(1+\eta(y))\le p_\beta:=1-e^{-2\beta}$. Thus any specified $b$ faces are all
active with probability at most $p_\beta^b$, also after integrating out $k,U$.

Let $\sigma$ be the cochain of the standard temporal stack $0s$. If its restriction to the active
faces is the coboundary of link signs, change those links by their central signs and flip $k_s$.
This preserves every active plaquette weight and Haar measure, pairs the two seam sectors with equal
mass at this fixed $S$, and reverses the character whenever $\chi_s=1$. The complement of the
cancellation event is precisely that $S$ supports a mod-two plaquette cycle with
$\langle\sigma,z\rangle=1$. Indeed the annihilator of the kernel of the active-face boundary matrix
is its transpose image, over $\mathbb F_2$. It follows that **every** sector with odd short
character obeys

$$
 0\le Z_{\chi,m}(t;\Sigma_2)\le Z_{0,m}(t;\Sigma_2)\,
       {\mathbb P}_m(S\text{ supports such a cycle}).                  \tag{4}
$$

The static weights remain in the positive law. This equality on the canceled event uses neither
independence of Wilson plaquette traces nor a sign assumption on a spin-foam expansion.

**PROVED (geometry and probability).** Break a witnessing cycle into components using shared-link
adjacency. Each component is itself a cycle because distinct components share no link. At least one
has odd pairing. Project that component onto the torus of the $0,s$ coordinates, sending faces of
every other orientation to zero. The projected parallel edges of a collapsed face cancel, so the
projection commutes with boundary. A two-cycle on the coordinate two-torus has identical mod-two
coefficient on all faces by its edge equations. The fixed stack reads that coefficient at one face.
Hence the component uses at least $tD$ distinct faces. At $t=2D$ put $b=2D^2$. The full torus has
$48D^4$ plaquettes. The coordinate-area argument and the positive one-plaquette split have
precedents in
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-kanazawa-astra.md:321–333` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve18-astra62.md:206–210`.

A connected set with at least $b$ faces contains a connected subset of exactly $b$. To count those,
choose a root and an ordered spanning tree. Its depth-first contour is encoded by $2(b-1)$ binary
steps, and each forward step has at most 20 choices of neighbour (four edges, at most five other
plaquettes per edge). These encodings cover all the sets, so their number is at most
$48D^4\,80^{b-1}$. The union bound in (4) gives

$$
 {\cal P}_\beta(D)=\min\{1,\;48D^4\,80^{\,2D^2-1}(1-e^{-2\beta})^{2D^2}\}
                                                                        \tag{5}
$$

as an upper bound in each background. The argument uses the full integer lattice in every frame.

**PROVED (ordinary units and all odd modes).** At either time, $Z_{0,m}\le Z_{0,0}$. To check, apply
the direct-sum seam calculation with old $\chi=0$ along any axis. Removing the transverse
involutions increases the sum and erases the two old transverse magnetic bits. Repeat on another
axis to erase the remaining bit. Using (4)–(5) on all sixteen sectors in (1), write
$R_*=H_2^2/\Lambda$, $v_2=\sum_{n>0}w_n(0,0)^2$. Then

$$
 a_1\le 4R_*(1+v_2){\cal P}_\beta(D)
      \le16(1+\epsilon)(1+\epsilon^2){\cal P}_\beta(D).                \tag{6}
$$

This includes the full ratio of the two ordinary vacuum weights. Applying (4) directly to the
original cube gives $a_1\le(1+\theta_3^0){\cal P}_\beta(D)$, since its projected coordinate area and
total face count agree with those in (5).

**PROVED (a uniform Wilson interval).** Assume the stated neutral inputs and $0<\beta\le 2^{-20}$.
The SU(2) Haar law of $x$ is symmetric with $\int x^2=1/4$, since it is one coordinate of a uniform
unit quaternion. Consequently $\int x e^{\beta x}=\int x\sinh(\beta x)\ge\beta/4$ and
$r_f\ge\beta e^{-\beta}/4$. As $e^{-30\beta}\ge1-30\beta\ge1/2$, (3) yields
$\theta_2^0\ge(\beta^4/2^9)^D$. For the upper side of the comparison use the more expensive crossed
bound (6), $p_\beta\le2\beta$, $16(1+\epsilon)(1+\epsilon^2)\le64$, $64\cdot48\le2^{12}$, and
$160\le2^8$. This gives

$$
 \frac{a_1}{\theta_2^0}
 \le 2^{12}D^4(2^8\beta)^{2D^2}(2^9/\beta^4)^D
 \le 2^{12-24D^2+91D}\le 2^{-8}.                                    \tag{7}
$$

The second inequality uses $D^4\le2^{2D}$ for integers $D\ge4$. Indeed $D^2\le2^D$ starts at
equality and the next ratio $(1+1/D)^2\le25/16<2$. The remaining power $2D^2-4D$ of $\beta$ is
positive. For the last inequality $24D-91\ge5$ and $5D\ge20$. At $\beta=0$ the transfer averages
against Haar, $a_1=\theta_2^0=0$, so the undivided estimate holds there too. Thus
$K=1/256<2647/35287$ works throughout this absolute small-coupling interval for **100 percent** of
the squared crossed odd spectrum. The uncovered weight there is zero. The resulting uniform budget
bound is $5041(1+7/256)/7688<1$. No upper bound on the four ordinary traces has been derived here.
Row 2301's direct budget estimate treats $\beta D^2\le1/200000$. Equation (7) compares to the actual
$\theta_2^0$ and permits the same fixed positive $\beta$ at all $D$. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md:456–478`.

**PROVED (larger fixed small couplings as $D$ grows).** Let $B_0>0$ satisfy $q=80(1-e^{-2B_0})<1$.
Uniformly for $0<\beta\le B_0$ subject to the inputs, $a_1/\theta_2^0\to0$ as $D\to\infty$. On
$0<\beta\le 2^{-20}$ use the middle bound in (7). On $2^{-20}\le\beta\le B_0$, (3) gives
$\theta_2^0\ge d^D$ for $d=e^{-30B_0}(2^{-20}/4)^4>0$. Equations (5)–(6) give
$a_1\le64\cdot48D^4 q^{2D^2}/80$. Dividing by $d^D$ proves uniform convergence on the second
interval. This extends $K=1/256$ to all sufficiently large allowed $D$ in each such compact
interval.

**PROVED (a cutoff and the explicit remainder at arbitrary $\beta>0$).** Write ${\cal W}$ for the
multiset of all $w_n$ in (1). Crossing on $\Sigma_2$ at time $D$ interchanges two equal short
lengths. The unsigned odd slice gives

$$
 \sum_{\cal W}w=4Z_{e_s,e_s}(D;\Sigma_2)/H_2\le4(1+\epsilon).
$$

Here $Z_{\chi,m}\le Z_{0,m}$ follows by the triangle inequality on the positive raw weights, then
erase magnetic bits as above. Define $\tau=L_\beta(D)/[1024(1+\epsilon)^2]$. The share of squared
weight covered by the cutoff is exactly $\rho=\sum_{w\le\tau}w^2/\sum_{\cal W}w^2$ when the sum is
positive. Its absolute price satisfies

$$
 \frac{R_*}{4}\sum_{w\le\tau} w^2
 \le 4(1+\epsilon)^2\tau=L_\beta(D)/256\le\theta_2^0/256.
$$

The remaining $w>\tau$ have count strictly below $4(1+\epsilon)/\tau$ when nonempty. Their price is
at most the smaller of (6) and $(1+\theta_3^0){\cal P}_\beta(D)$, less the actual price of the tail.
This is a finite residual at fixed $\beta,D$. At the October couplings the argument yields no
uniform positive lower bound on $\rho$, and no $K\theta_2^0$ bound for this whole residual at the
required $K$.

## Physical scope and the first unpaid estimate

**CHECKED (Codex, October quantifiers).** To establish a seed by this sufficient comparison at one
fixed bounded physical side $r>0$, one needs a common $K<2647/35287$ and the four inputs at the
target's own $\beta_{N,P}$ on *every* comparison box, with $D=r/a_N\in4\mathbb N$. For each of
cofinally many refined periods $P\ge2r$ one needs arbitrarily fine jointly good meshes with $P/a_N$
integral. The mesh limit at a fixed physical period precedes the large-period limit. The running
condition has a positive asymptotic slope for $\beta_{N,P}/\log(1/a_N)$, uniformly in the period.
Thus at the specified fine meshes $p_\beta\to1$, (5) becomes the upper bound one, and
$L_\beta(D)\le e^{-26\beta D}\to0$. The fixed small-coupling theorem supplies no such seed, even
though its $D$ is unbounded. See
`.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md:57–94,456–470`,
[the running condition, lines 10–14](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L10-L14)
and
[the ordered limits, lines 74–82](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L74-L82).

**ARGUED (what failed).** The map gives genuine ordinary trial states with explicit norm,
multiplicity and energy. Its first missing estimate at the target couplings is a price for the modes
above the displayed cutoff after the available neutral credit for the tail has been spent.
Equivalently, the unproved inequality is

$$
 \frac{R_*}{4}\sum_{w>\tau}w^2
 \ \le\ K\theta_2^0-\frac{R_*}{4}\sum_{w\le\tau}w^2
 \quad\text{with a common } K<2647/35287 .
$$

The pair map collapses distinct background labels on the test insertions. Its norm bound is
one-sided, and the four input traces give no overlap estimate for those heavy eigenspaces in this
construction. A full all-integer structural counterexample was not obtained. A ratio
$a_1/\theta_2^0\ge2647/35287$ at positive $\theta_2^0$, or $a_1>0$ at $\theta_2^0=0$, would rule out
the sufficient constant there. A supremum at the threshold can also defeat a uniform strict margin.
Actual budget failure requires $5041(\theta_3^0+A)\ge1$ itself. No Wilson coupling and box family
violating either condition was found.

## Kernel receipt

**CHECKED (Codex, Lean 4.36.0).** Nine finite statements cover the raw-delta projector calculation,
normal-slice counts, strict margins, the two sheet controls, the quaternion second moments and the
arithmetic in (7). The transfer, Gram, cochain and uniform estimates are written proofs. The named
SSH destination failed to resolve. The active shell was on the assigned Mac mini with the replay
volume mounted, so the final kernel run used its assigned `r2321` directory directly. Free memory
was 68 percent immediately before launch. The command `lean -j1 -M 4000 R2321.lean` exited 0. Source
SHA-256 is `0ec57f346e5cee834643714b43bbab8e98ecd28080c661ec8e123a420e0a69f5`. The final source and
verbatim output are in
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-twisted-pair/R2321.lean` and
`.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtem-twisted-pair/R2321-replay.log:1–13`.
The independent calculations are by this row's author. No separate reviewer checked the full Wilson
argument.

```text
'R2321.raw_projector_exchange' does not depend on any axioms
'R2321.normal_slice_counts' does not depend on any axioms
'R2321.budget_margin' does not depend on any axioms
'R2321.projected_sign_norms' does not depend on any axioms
'R2321.unordered_sheet_pairs' does not depend on any axioms
'R2321.quaternion_second_moments' does not depend on any axioms
'R2321.local_link_counts' does not depend on any axioms
'R2321.winding_bound_constants' does not depend on any axioms
'R2321.uniform_window_margin' does not depend on any axioms
```

RESULT: PROVED the one-bit crossing, domination and strict budget implication, a Wilson pair with surviving neutral norm and an absolute transfer-energy bound, and $a_1\le\theta_2^0/256$ for the full odd spectrum at $0\le\beta\le2^{-20}$ under the inputs. The two-state square loses its entire norm. The construction failed to close the October comparison. The first unproved step is controlling the remaining heavy odd weights against the ordinary neutral trace at the actual running couplings.

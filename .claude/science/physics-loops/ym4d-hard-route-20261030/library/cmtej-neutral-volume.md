# One spatial doubling of the neutral Wilson trace

Committee Phase J, FINISH row 2291. Source revision `da2522053514295c5987a85d89396d3b3b0ebbc9`.

**PROVED (one interacting Wilson step).** For integer $D\ge4$, $t=D$, and $0<\beta\le1/(96D^4)$, the neutral excited trace on $(2D,D,D)$ is at most $33/13$ times that on $(D,D,D)$. The trace sums $(\lambda_{j,0}/\lambda_{0,0})^t$ over all excited eigenvectors even under **all three** center flips, with multiplicity. Equation (7) gives the proof. It also covers shorter integer increases of the chosen side.

**GUESSED at the target couplings.** The factor-four comparison for $x=\theta_{D^3}(D)\le1/64$ remains open here at $\beta=1$ and $\beta_{N,P}$. Equation (5) identifies two measurable terms in a single spatial join. The target cube seed is a separate hypothesis.

## What the transverse projection sews

**PROVED (two states).** The sum and difference of the two basis vectors diagonalize the matrix with diagonal $(1+q)/2$ and off-diagonal $(1-q)/2$. Their transfer eigenvalues are $1,q$, and their flip eigenvalues are $+1,-1$. One child has $\theta(t)=0$. For two independent copies the simultaneous flip retains the sum–sum and difference–difference tensors. The parent top is $1$, its neutral partition function is $1+q^{2t}$, and the odd–odd tensor contributes exactly $q^{2t}$ to its excited trace. This works for every $0<q<1$ and every positive integer $t$. The one-copy transfer also appears in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-thermalport-astra62.md:54–56`.

**PROVED (finite abelian center).** Write $Z_\chi^A(t)=\operatorname{Tr} P_\chi T_A^t$ and likewise for $B$. Averaging the simultaneous action over $G$ retains precisely the tensors with $\chi\psi=1$ since the sum of a nontrivial character vanishes by translation. The neutral trace is
$$
  Z_{\mathrm{diag}}^0(t)=\sum_{\chi\in\widehat G}Z_\chi^A(t)Z_{\bar\chi}^B(t).
$$
For identical blocks with normal flux already even, put $G=(\mathbb Z_2)^2$, $x=\theta_\Sigma(t)$, $c_\eta=Z_{(0,\eta)}(t)/Z_{(0,0)}(t)$ and $H=\sum_{\eta\ne0}c_\eta^2$. If the tops are neutral, division by their product to power $t$ gives
$$
  \theta_{\mathrm{diag}}(t)=2x+x^2+(1+x)^2 H .
$$
Thus an independent interface meets the factor four precisely when $(1+x)^2 H\le 2x-x^2$. The charge traces include every eigenvector with its multiplicity.

**PROVED (which flips act).** Call the gluing axis $1$, the transverse axes $2,3$, and the original time $\tau$. A cut flipping the $2$-links crosses both blocks, as does a cut flipping the $3$-links. Each parent transverse generator acts simultaneously on the two blocks. At positive Wilson coupling, flipping just one half generally changes an interface plaquette. A normal cut flipping $1$-links can instead be placed in either half. The product of the two normal cuts is the vertex gauge transformation equal to $-I$ in the slab between them and $I$ outside. They implement the same involution on physical states. Its even projector retains normal-even flux. Multiplying the two normal flips would give the identity there. This explains the leading zero in $(0,\eta)$ and the two transverse character coordinates.

## One spatial join in the Wilson measure

**PROVED (the eight twists).** Use probability Haar and $w_\beta(U)=\exp[-\beta(1-\operatorname{ReTr}(U)/2)]$, $\beta\ge0$. Let the lengths in $(1,2,3,\tau)$ be $(s,b,c,h)$, all at least three. Denote the original neutral partition function by $Z_s(h)$, with $b,c$ fixed. Inserting a flip $C_i$ at the temporal seam multiplies the plaquettes in the $(\tau,i)$ stack at fixed $\tau,i$ by $-I$. This follows by changing the boundary links at the seam in the transfer integral. Their product is $P_0=\tfrac18\sum_{\epsilon,m_2,m_3=0}^1 C_1^\epsilon C_2^{m_2}C_3^{m_3}$. Each actual twist $z=(\epsilon,m_2,m_3)$ has coefficient $1/8$. Use axis $1$ as time. Each row of the table gives the two seam laws indexed by $\epsilon$.

| $(m_2,m_3)$ | Negative spatial plaquette stacks on the new slice $(\tau,2,3)$ | Temporal insertion for $\epsilon=0,1$ |
|---|---|---|
| $(0,0)$ | none | $I,C_\tau$ |
| $(1,0)$ | $(\tau,2)$ | $I,C_\tau$ |
| $(0,1)$ | $(\tau,3)$ | $I,C_\tau$ |
| $(1,1)$ | $(\tau,2)$ and $(\tau,3)$ | $I,C_\tau$ |

The pair $m=(m_2,m_3)$ labels twist planes. In the new spatial basis $(\tau,2,3)$ the magnetic flux vector dual to those planes is $(0,m_3,m_2)$ modulo two. The old normal twist $(\tau,1)$ is the new electric twist along $\tau$, so the electric twist vector is $(\epsilon,0,0)$. The $(1,2)$ and $(1,3)$ temporal twists are absent, so the corresponding two new electric fluxes are summed. The signs in the spatial stacks are the same in every $1$-layer.

**PROVED (positivity).** In magnetic background $m$, absorb the spatial plaquette factors on each layer into a strictly positive multiplication $W_m$ with half the spatial action. The rotated transfer is $T_{m,h}=W_m K W_m$ on the gauge-invariant slice. The temporal kinetic kernel is positive semidefinite. Before gauge averaging its one-link factor is $e^{-\beta}e^{\beta u\cdot v}$ for unit quaternions, a nonnegative sum of tensor-power Gram kernels. Products preserve positivity, and integrating the temporal vertex gauges restricts to gauge invariants. The full one-step kernel is continuous, symmetric and pointwise strictly positive. The commuting involution $C=C_\tau$ preserves each spatial plaquette including its assigned sign. Write $Q=(I+C)/2$. Powers at the lengths used here are trace class by Hilbert–Schmidt factorization. For the original untwisted transfer, taking the absolute value of a real top vector of mixed sign would strictly increase its Rayleigh quotient. A nonnegative top vector is strictly positive by the kernel equation. An orthogonal real top vector would have mixed sign. This proves simplicity, and uniqueness makes the normalized positive top invariant under all three cuts.

Each of the eight terms $Z_{m,\epsilon}(s;h)=\operatorname{Tr}(C^\epsilon T_{m,h}^{\,s})$ is strictly positive by its Wilson seam integral. The operator $C T_{m,h}^s$ can have negative spectrum. Averaging the two seams gives the positive semidefinite operator $Q T_{m,h}^s$ with pointwise positive kernel and the trace identities
$$
 U_m(s;h)=\operatorname{Tr}(Q T_{m,h}^{\,s})
     =\tfrac12[Z_{m,0}(s;h)+Z_{m,1}(s;h)],\qquad
 Z_s(h)=\tfrac14\sum_m U_m(s;h).                                      \tag{1}
$$
The complementary electric-odd trace is $(Z_{m,0}-Z_{m,1})/2\ge0$ by its spectral projection, and can vanish. The child product in $d$ has weight $1/64$ per ordered pair of twists, or $1/16$ per ordered pair of $U For the Wilson kernel convention see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:111–146`. For the temporal-twist Fourier convention see [de Forcrand and von Smekal, Eq. (9)](https://arxiv.org/abs/hep-lat/0107018).s. The parent has one common background on both halves, with weight $1/4$ in (1), or $1/8$ per actual twist. For the Wilson kernel convention see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:111–146`. For the temporal-twist Fourier convention see [de Forcrand and von Smekal, Eq. (9)](https://arxiv.org/abs/hep-lat/0107018).

**PROVED (the conditioned faces).** Fix $h$ and $m$. Suppress $h$ in the notation. With $K_L$ the unprojected magnetic slab kernel and $f,g$ its two spatial faces, set
$$
 B_m(f,g)=\tfrac12[K_L(f,g)+K_L(f,Cg)],\quad
 d\nu_m(f)= B_m(f,f)\,df/U_m(L),\quad
 k_m=\frac{U_m(2L)}{U_m(L)^2}.
$$
Here $df$ is slice Haar. Squaring the self-adjoint operator $Q T_{m,h}^{\,L}$ gives $Q T_{m,h}^{\,2L}$. Taking its trace gives the exact overlap
$$
 k_m=\iint \frac{B_m(f,g)^2}{B_m(f,f)B_m(g,g)}\,d\nu_m(f)d\nu_m(g),
 \qquad 0<k_m\le1.                                                     \tag{2}
$$
To see the pointwise upper bound in (2), test the positive kernel on linear combinations of normalized indicators of Haar balls about $f,g$. Shrinking the balls and using continuity makes the two-by-two Gram matrix positive semidefinite. With a single projected seam, the actual joint density of the two raw faces at fixed $m$ is $K_L(f,g)B_m(g,f)/U_m(2L)$. Averaging over $g\mapsto Cg$ gives $B_m(f,g)^2/U_m(2L)$ on the face orbits. Conditional on both raw faces and the seam twist, the interiors are Wilson bridges with those endpoints, by factorization of the local weights and the shared half actions. Formula (2) retains the density that correlates the two faces.

**PROVED (weights before and after doubling).** Define $w_m=U_m(L)/\sum_j U_j(L)$, where $j$ here runs over backgrounds. At $2L$ the probability is $w'_m=w_m^2 k_m/\sum_j w_j^2 k_j$. Within each background the conditional probability of $\epsilon$ is $Z_{m,\epsilon}(s;h)/(2U_m(s;h))$. Equivalently let $p_{m,i}=\mu_{m,i}^{\,L}/\sum_{j,k}\mu_{j,k}^{\,L}$ for the eigenvalues on $Q\mathcal H$, listed with multiplicities. Each weight at $2L$ is $p_{m,i}^2/\sum_{j,k}p_{j,k}^2$. Thus
$$
 R(h):=\frac{Z_{2L}(h)}{Z_L(h)^2}
      =4\sum_m w_m^2 k_m=4\sum_{m,i}p_{m,i}^2 .                       \tag{3}
$$
The factor four allows $R(h)>1$. A bound for an ordinary unweighted transfer trace that uses $R\le1$ cannot be applied to (3).

**PROVED (matching the transverse characters in the interacting law).** In the original time direction, averaging only $\epsilon$ selects normal-even flux. Resolving the two transverse characters gives
$$
 U_m(L;h)=\sum_\eta(-1)^{m\cdot\eta} Z_{(0,\eta)}(h),\qquad
 4w_m=\sum_\eta(-1)^{m\cdot\eta}c_\eta(h),\quad c_0=1.
$$
Squaring and summing over $m$ cancels the unequal characters by orthogonality. Hence, with $H(h)=\sum_{\eta\ne0}c_\eta(h)^2$ and $\bar k(h)=\sum_m w_m^2 k_m/\sum_m w_m^2$,
$$
             4\sum_m w_m^2=1+H(h),\qquad R(h)=(1+H(h))\,\bar k(h).      \tag{4}
$$
Writing $F_m(h)=-\log[U_m(L;h)/U_{00}(L;h)]$ gives $R(h)=4\sum_m e^{-2F_m(h)} k_m(h)/(\sum_m e^{-F_m(h)})^2$. If $\mu_{m,0}(h)$ is the top on $Q\mathcal H$, its factor $(\mu_{m,0}/\mu_{00,0})^L$ remains in $U_m/U_{00}$ even when all within-background excitations vanish. Equation (5) below evaluates these relative free energies on two different slices.

## The signed face estimate and its budget

**PROVED.** Put $x=\theta_\Sigma(t)$ and $y=\theta_\Sigma(2t)$. Removing one top vector and listing multiplicities gives $y=\sum_{j>0}a_j^2\le x^2$ for $a_j=(\lambda_{j,0}/\lambda_{0,0})^t$, $x=\sum a_j$. Write $A_L(t)=2\log Z_L(t)-\log Z_L(2t)$. Cancellation of the vacuum eigenvalue gives
$$
 A_L=2\log(1+x)-\log(1+y),\qquad
 f(x)\le A_L\le 2\log(1+x)\le2x,\qquad
 f(v)=2\log(1+v)-\log(1+v^2).
$$
Also $A_L\ge\log(1+x)$, since $y\le x$. Equivalently $e^{-A_L}$ is the sum of squares of the normalized individual weights and is at most their maximum $1/(1+x)$. These arguments count all degeneracies. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-boxgap-fable.md:81–101`.

**PROVED (one-sided criterion).** With $d(h)=-\log R(h)$,
$$
 \delta:=A_{2L}(t)-2A_L(t)=d(2t)-2d(t)
   =\log\frac{(1+H(t))^2}{1+H(2t)}
     +\log\frac{\bar k(t)^2}{\bar k(2t)} .                             \tag{5}
$$
For $0\le x\le1/64$ a sufficient face estimate for the factor four is
$$
 R(2t)\ \ge\ e^{-7x/2}R(t)^2 .                                         \tag{6}
$$
Indeed, (6) gives $A_{2L}\le(15/2)x\le15/128<\log2$, using $\log2\ge1/2$. Therefore the parent excess is below one. On $[0,1)$, $f$ increases strictly since $f'(v)=2(1-v)/[(1+v)(1+v^2)]$. The bounds $\log(1+v)\ge v-v^2/2$ and $\log(1+v^2)\le v^2$ give $f(4x)\ge8x-32x^2\ge(15/2)x$. Hence $f(\theta_{\Sigma'}(t))\le f(4x)$, as required. This includes $x=0$. A test using partition functions alone is $\delta\le7A_L/4$, since $A_L\le2x$. The sharper sufficient threshold is $\delta\le f(4x)-2A_L$, since $f(4x)<f(1)=\log2$. A necessary threshold is $\delta\le2\log(1+4x)-2A_L$. The difference between those thresholds is $\log(1+16x^2)$.

**PROVED (what the interface has to pay).** Separate bounds $H(t)\le x$ and $\bar k(2t)\ge e^{-3x/2}\bar k(t)^2$ would suffice, by $\log(1+H)\le H$. Equation (5) also allows compensation between the two terms. Relative magnetic free energies need not cancel when the old time becomes $2t$. Even within a fixed $m$, the new spatial slice changes from $(t,b,c)$ to $(2t,b,c)$.

**PROVED (direct Wilson estimate at any $\beta\ge0$).** Removing the two endpoint half spatial weights from $B_m$ leaves a kernel for which changing the last pin affects only $M_h=3hbc$ final kinetic plaquettes. Each Boltzmann factor changes by a ratio at least $e^{-2\beta}$. The same bound applies inside the $C$ average since $W_m(Cg)=W_m(g)$. Thus the stripped kernel at $(f,g)$ is at least $e^{-2\beta M_h}$ times its value at $(f,f)$, and by symmetry likewise with $(g,g)$. The stripped weights cancel in (2), giving $k_m(h)\ge e^{-4\beta M_h}$. It follows that
$$
 \delta\le 2\log(1+H(t)) +24\beta tbc .
$$
At $\beta=1$ even the area term for $t=b=c=D$ exceeds the whole budget $7x/2\le7/128$. This bound loses the cancellation in (5). It supplies no sign or lower bound on the actual correction.

## A positive-coupling Wilson bound

**PROVED.** Let the three spatial sides and the integer $t$ be at least four. Put $V=|\Sigma|$, $M=3V$, and double any one spatial side with all Wilson plaquettes at the same coupling. Then
$$
 0<\beta\le\frac1{32 Mt}
 \quad\Longrightarrow\quad
 \theta_{\Sigma'}(t)\ \le\ \frac{33}{13}\,\theta_\Sigma(t).             \tag{7}
$$
In particular the first cube has the explicit range $0<\beta\le1/(96D^4)$. This proof compares the full ordered neutral spectra through the spatial Wilson potential. It also bounds the signed face correction in (5).

**PROVED (kinetic spectrum).** Drop per-layer scalar factors and normalize each temporal link convolution to preserve the constant. Write its product as $K$ on the gauge-invariant, neutral subspace. The original Wilson transfer is then $T=WKW$ with $e^{-2\beta M}\le W^2\le1$ from its $M$ spatial plaquettes. On each link the degree-$j$ irreducible of $\mathrm{SU}(2)$ has dimension $j+1$. The central convolution is scalar on its matrix entries by Schur's lemma. The scalar coefficients obey
$$
 r_j=I_{j+1}(\beta)/I_1(\beta),\qquad
 r_0=1,\quad 0<r_j\le(\beta/4)^j,\qquad r_1\ge\beta/8\quad(0<\beta\le1).
$$
The character of the symmetric power of the defining representation on eigenvalues $e^{\pm i\phi}$ is $\sin((j+1)\phi)/\sin\phi$, by summing its weights. One-link Haar on unit quaternions gives the conjugacy-angle density $(2/\pi)\sin^2\phi$. Integrating the character against $e^{\beta\cos\phi}$, dividing by $j+1$ and integrating by parts gives $(2/\beta)I_{j+1}$ before normalizing, with $I_k=\pi^{-1}\int_0^\pi e^{\beta\cos\phi}\cos(k\phi)\,d\phi$. Expanding the two factors $e^{(\beta/2)e^{\pm i\phi}}$ yields $I_k=\sum_{l\ge0}(\beta/2)^{2l+k}/[l!(l+k)!]$. Relative to the $l$-term of $I_1$, the $I_{j+1}$ term has $j$ extra denominator factors of size at least two. Also $I_2\ge\beta^2/8$ and $I_1\le(\beta/2)e^{\beta^2/4}\le\beta$ for $\beta\le1$. This proves the bounds.

**PROVED (first neutral states and the tail).** Link matrix entries of inequivalent irreducibles are orthogonal by Haar integration. Their span is dense by Stone–Weierstrass, since polynomials in the defining entries and their conjugates separate group elements. The defining representation is self-dual. Its tensor powers decompose into the symmetric powers of $\mathbb C^2$ by multiplying symmetric tensors and contracting with the invariant alternating form. This gives $\mathbb C^2\otimes\mathrm{Sym}^j=\mathrm{Sym}^{j+1}\oplus\mathrm{Sym}^{j-1}$ for $j\ge1$. The vertex Haar averages retain exactly the invariant tensors at each vertex. Thus an edge labeling $(j_e)$ contributes eigenvalue $\prod_e r_{j_e}$ to $K$ with multiplicity at most $\prod_e(j_e+1)^2$. The lattice decomposition and the count on larger cubes appear in [Baez, Lemmas 1–3](https://arxiv.org/pdf/gr-qc/9411007) and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-neutral-seed-astra62.md:74–80`.

Every occupied vertex must meet at least two occupied edges since a single nontrivial irrep has no invariant. The spatial graph is simple and triangle-free. A nonempty support contains a cycle, so at total degree $\sum j_e\le4$ it must be a simple four-cycle with all $j_e=1$. A lift to the cover either winds straight around a side of length four, or closes with two opposite step pairs on two axes and bounds a plaquette. The winding case is odd under its cut. At a plaquette the two-valent intertwiner is unique by Schur's lemma, the loop is neutral, and distinct plaquettes have distinct edge labels. The constant and exactly $M$ loops exhaust neutral degrees zero through four. In particular the count still holds at $D=4$.

For $J=\sum j_e\ge5$, the number of edge labelings is at most $M^J$ by distributing an ordered list of $J$ edge choices. Their multiplicities are at most $4^J$ since $j+1\le 2^j$. For $B_M=4M(\beta/4)^t<1$, the excited trace of the normalized kinetic transfer therefore satisfies
$$
 M r_1^{4t}\ \le\ \theta_K(t)\ \le\ M r_1^{4t}+\frac{B_M^5}{1-B_M}.   \tag{8}
$$
The constant is the unique kinetic top in this range. This tail estimate overcounts all higher charged and gauge-variant states and is consequently an upper bound in the neutral space.

**PROVED (restoring the interaction).** The positive eigenvalues of $WKW$ are those of $K^{1/2}W^2K^{1/2}$ by the $A^*A,AA^*$ identity. This operator lies between $e^{-2\beta M}K$ and $K$. Min–max for each ordered eigenvalue, also applied to the top used for normalization, puts $\theta_\Sigma(t)$ between $e^{-2\beta Mt}\theta_K(t)$ and $e^{2\beta Mt}\theta_K(t)$. The same statement at $2M$ applies to the parent. Set $B=8M(\beta/4)^t$. Under (7), $B\le2M\beta\le1/(16t)<1/2$, and
$$
 \frac{B^5}{(1-B)M r_1^{4t}}
 \le \frac{2(8M)^5}{M}(4\beta)^t
 \le \frac{2(8M)^5}{M(32M)^4}=\frac1{16}.
$$
Here $t\ge4$ and $4\beta\le1/(32M)$. The ratio of the two interacting traces is at most $e^{6\beta Mt}(2+1/16)\le(16/13)(2+1/16)=33/13$, since $6\beta Mt\le3/16$ and $e^u\le(1-u)^{-1}$ for $0\le u<1$. This proves (7). The same sandwich and (8) give the limit $2$ for that ratio as $\beta\downarrow0$ at fixed sides and $t$, since the tail is $O(\beta^{5t})$ and $r_1\ge\beta/8$.

For $x\le1/64$, (7) even gives $\delta\le(66/13)x-2(2x-2x^2)\le(14/13+1/16)x<3x/2$, within (6). The admissible range in (7) shrinks with the box. At $\beta=1$ the exact identity (5) still holds, and the corresponding estimate (6) remains unproved here.

## Tests of the face estimate

**PROVED (Haar).** At $\beta=0$ with probability Haar, every slab kernel is the constant one in all four backgrounds. All eight twists have partition function one, $w_m=w'_m=1/4$, $k_m=1$ and $H=0$. Thus $R(t)=R(2t)=1$ and (6) holds with equality. The original transfer has rank one and both excited traces vanish.

**PROVED (an arbitrarily small positive seed in a transverse-flux model).** For a local gauge control on exactly the requested boxes, take a $\mathbb Z_2$ gauge theory with weight $1+uU_p$ on $(\tau,2)$ plaquettes and weight one in the other planes, $0<u<1$ fixed. This gives independent periodic two-dimensional sheets, one for each $(1,3)$ position. In the Haar expansion a link must occur an even number of times. Neighboring plaquettes on a sheet must therefore both occur or both be absent. A full sheet gives $(-1)^{m_2}u^{bh}$. There are $n=sc$ sheets when the side along axis $1$ is $s$. Averaging the eight twists gives
$$
 Z_s(h)=\tfrac12[(1+u^{bh})^n+(1-u^{bh})^n]
       =\sum_{j\ {\rm even}}\binom nj (u^{bj})^h .
$$
The vacuum has eigenvalue one and multiplicity one, by the constant term and the limit $h\to\infty$. After $n\mapsto2n$, each old term of even degree $2\le j\le n$ has coefficient ratio $\prod_{i=0}^{j-1}(2n-i)/(n-i)>2^j\ge4$. Further even terms are nonnegative. Thus the factor-four inequality fails strictly for $n\ge2$. On cubes $n=D^2$, $b=h=D$, the child excess is positive and at most $\exp(D^2u^{D^2})-1\to0$. In the rotated transfer there is no kinetic action in axis $1$, so each magnetic kernel has rank one and $k_m=1$. The first term in (5) survives by itself. This example is anisotropic and has a finite gauge group. It tests the inference from positivity and transverse sewing.

**PROVED (many nearly degenerate magnetic states).** In the active sector of this transfer model a face variable is a magnetic flux in $\mathbb Z/J$. It propagates around a ring by $S=\Pi+r(I-\Pi)$, $0<r<1$, with $\Pi$ uniform averaging. The matrix entries are strictly positive. Its ring trace is $l_s=1+(J-1)r^s$. Use independent rings at each old time, and allow a second, frozen global sector with weight $g>0$ per cell in the $(1,\tau)$ plane. Take the center action trivial on these variables (one may tensor with the Haar gauge model). Then
$$
 Z_s(h)=l_s^h+g^{sh}.
$$
The independent-ring kernel is the outer product of the square roots of the ring weights. The original-time transfer therefore has one positive eigenvalue in each sector, $l_s$ and $g^s$ respectively. The rotated transfer is $S^{\otimes h}\oplus[g^h]$. This is a model with two disjoint sectors and four identical magnetic backgrounds. All its transverse charges vanish. The active sector has $J-1$ modes with eigenvalue $r$ on one ring, arbitrarily close to its top one. Its purity at length $L$ is $k_* = l_{2L}/l_L^2$. At fixed $r,L$ it tends to zero as $J\to\infty$, even with $r^L$ arbitrarily close to one. This directly tests the multiplicity in (2).

Fix $L=t=D$, choose $v=2^{-1/t}$, and fix $g$ once by $g^{2L}=v l_{2L}$. Use that same $g$ on all four rectangles. Both original-time tops are simple since $k_*\le1$ and $v<1$. The child has $x=(v k_*)^{t/2}\to0$ and the parent has $\theta_{\Sigma'}(t)=v^t=1/2$. In (5), $H=0$ and $\log[\bar k(t)^2/\bar k(2t)]=\log(9/5)-2f(x)\to\log(9/5)$. The signed face cost can therefore stay positive while the proposed budget tends to zero, even with the background weights uniform. The model tests the magnetic spectrum within a background. Its global frozen sector is an additional interaction constraint. For the related single-transfer multiplicity test see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md:169–171`.

## From one cube to a target period

**PROVED, conditional on all three comparisons.** At $n=D$ or a later dyadic side, let $u=\theta_{n^3}(n)\le1/7688$. Track the child of each comparison at the same $\beta$ and old time $n$.

| Spatial box | Upper bound at time $n$ | Largest value allowed by the seed |
|---|---:|---:|
| $(n,n,n)$ | $u$ | $1/7688$ |
| $(2n,n,n)$ | $4u$ | $4/7688$ |
| $(2n,2n,n)$ | $16u$ | $16/7688$ |
| $(2n,2n,2n)$ | $64u$ | $64/7688$ |

Even the last entry is below $1/64$ since $64^2=4096<7688$. All intermediate sides are integers at least four in the application. The second and third applications require the comparison at the displayed rectangular child. Symmetry of the cube gives only a choice of the first axis. At fixed final spatial torus, squaring the sum bounds the sum of squares. Therefore
$$
 u_{\rm next}=\theta_{(2n)^3}(2n)\le(64u)^2=4096u^2\le(512/961)u .
$$
For (7) the three one-step hypotheses at this scale hold together at the same coupling if $0<\beta\le1/(384n^4)$, since the largest child has $M=12n^3$. Outside that window this iteration needs its own Wilson estimates. The time-join result obtains the seed on a specified shape from two pin tests. Its spatial hypothesis $(H_C)$ compares a single-link supremum across volumes and is an additional input there. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexitc-astra62.md:302–329` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-checkblocktest-opus.md:130–156`.

**PROVED (terminal criterion).** Suppose those doublings hold through $n=2^kD\le X<2n$ and let $q_*=4096/7688=512/961$. Induction in the invariant seed range gives $u_k=\theta_{n^3}(n)\le q_*^{\,2^k}/4096$. A sufficient additional estimate at the terminal scale is the factor four for replacing one side $n$ by the *integer* $X$, at time $n$, successively on $(n,n,n)$, $(X,n,n)$, and $(X,X,n)$. Each new spatial side fits inside $X$. The proof of (7) covers every integer $s$ between $n$ and $2n$ because its upper bound uses at most $2M$ parent links and as many plaquettes. The degree-four classification holds on every such torus.

More explicitly, for those three terminal comparisons take $L=t=n$ and $\gamma=X/n\in[1,2]$. At each $h=n,2n$ use the probabilities $p_{m,i}(h)$ of (3) for its current child. Formula (1) gives, without comparing Hilbert spaces at different $h$,
$$
 R_\gamma(h)=\frac{Z_X(h)}{Z_n(h)^\gamma}
     =4^{\gamma-1}\sum_{m,i}p_{m,i}(h)^\gamma,\qquad
 A_X(n)=\gamma A_n(n)+\log\frac{R_\gamma(n)^2}{R_\gamma(2n)} .
$$
Thus a precise sufficient Wilson estimate between dyadic sides is
$$
 R_\gamma(2n)\ \ge\ e^{-7x/2}\,R_\gamma(n)^2,
 \qquad x=\theta_{(n,b,c)}(n)\le1/64 .                      \tag{9}
$$
Since $\gamma A_n\le4x$, the proof of (6) applies. At $\gamma=1$ the ratio is one. The doubling bound (6) tests only the second powers of $p$ at two different heights. The intermediate moments in (9) still require control. Log convexity of each single-height trace provides upper interpolation for its log at each height and does not give the required signed difference. Equivalently one may directly prove a uniform terminal trace comparison.

**PROVED (both target estimates under these hypotheses).** At each physical period $P\ge4$ in a cofinal set of the October refinement, require an unbounded set $\mathcal G(P)$ of meshes satisfying the seed, the needed rectangular comparisons and the terminal estimates *together*. Put $a=a_N=1/d_N$, $D=4d_N$, $X=P d_N$. Use $\beta_{N,P}$ on every auxiliary box in this argument, including the boxes of height $2n$ in the face test. Then $k=\lfloor\log_2(P/4)\rfloor$ and all completed dyadic spatial doublings fit inside $X$. The first complete doubling fits exactly when $P\ge8$. For $4\le P<8$ there is only the terminal comparison. The terminal steps give $s=\theta_{X^3}(n)\le64u_k\le q_*^{\,n/D}/64$. Let $\rho$ be the operator norm of $T/\lambda_{0,0}$ off its vacuum in $P_0\mathcal H$ on $X^3$. The maximum excited weight satisfies $\rho^n\le s$. Also $\sum_j a_j^\gamma\le(\sum_j a_j)^\gamma$ for $\gamma\ge1$ and nonnegative summands (normalize them by their sum, treating zero separately). Consequently
$$
 m=\tfrac14\log(961/512)>0,\qquad
 \rho\le e^{-ma},\qquad
 \theta_{X^3}(X)\le s^{X/n}\le \tfrac1{64}e^{-mP}.                    \tag{10}
$$
In particular the physical neutral norm gap $-a^{-1}\log\rho$ is at least $m$ (infinite for $\rho=0$). The excited-trace limsup along $\mathcal G(P)$ vanishes as $P$ grows through the cofinal order. A bound on the full mesh limsup would require control on the full fine tail. The published order takes the mesh limit at each period first. See [PublicWilson.lean, Wilson family and ordered limit](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L20-L90) and [ChallengeSpec.lean, joint refinement](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L171-L190). The neutral finite data and their use are specified in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-oneneutralphase-opus.md:55–61,87–99,141–192,378–396`.

**CITED (assignment).** `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2374` identifies this probe. The October seed and the face estimates (6) and (9) at its couplings remain open in this probe.

**PROVED given the CITED October running condition.** Its positive slope gives $\beta_{N,P}/\log d_N\to b_*>0$ uniformly in the period index. Thus on arbitrarily fine meshes the couplings are positive and leave the explicit range (7), whose cube endpoint $1/(96D^4)$ tends to zero. [ChallengeSpec.lean, lines 11–14](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L11-L14)

## Verification

**CHECKED (Codex, author).** Evaluating (3) by integrating the joint Wilson face law gives the Hilbert–Schmidt trace. Expanding that trace on the projected magnetic spectra gives the same weights. In (7) the kinetic bound and the interacting bound use separate top normalizations on the two volumes. All results marked PROVED are written proofs. Independent review remains pending.

**CHECKED (Codex, execution status).** The source `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutral-volume/R2291.lean:1–63` contains twelve finite statements with plain `decide` and a `#print axioms` immediately after each theorem. They cover the transverse character sum, the eight twist labels and the numerical margins. The source SHA-256 is `1e77154f636e0e7c7599b6bf2c2420e6f8a11e83e6ce505af48977278a9d8c73`. The assigned Mini replay in folder `r2291` uses `-j1 -M 4000 R2291.lean` after `memory_pressure` reports at least 40 percent free. The preflight failed before it returned a memory reading. The Lean 4.36.0 replay was skipped. There is no kernel or axiom output to quote. The recorded preflight output, with the machine identifier omitted, is
```text
SSH memory preflight failed (Operation not permitted)
SSH exit 255
```
See `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutral-volume/R2291-preflight.log:1–2`.

RESULT: PROVED by hand, one isotropic Wilson spatial increase costs at most $33/13$ for $0<\beta\le1/(96D^4)$ on the cube. The three factor-four increases and time doubling conditionally give $4096\,\theta^2$ with every intermediate trace admissible. The model tests expose both the transverse odd–odd contribution and a magnetic multiplicity cost. At $\beta=1$ and $\beta_{N,P}$ the direct face bound failed to meet the budget. Given the separate cube seed, the first unproved Wilson step of this route is (6) for a single cube doubling at the required coupling. The iteration also needs the rectangular steps and terminal estimate (9). The Mini kernel replay is pending.

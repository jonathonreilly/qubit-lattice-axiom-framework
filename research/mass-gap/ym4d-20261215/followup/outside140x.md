# HC140x. Magnetic transport on the Wilson rows and the curvature cancellation it leaves

21 December 2026 UTC. Exploratory argument. The connection Laplacian below acts on site fields in a sampled gauge field. The Wilson transfer acts on functions of a whole spatial row. The difference between their spectra is essential.

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, action $S=\beta\sum_p(1-\operatorname{Re} U_p)$ in unit quaternions, $b=1+\beta$. Use the true transfer $R$ with temporal integrations, both spatial halves, gauge projection and its own Perron divisor. In the neutral case $K=P_0 R$ include the eight flat signs independently at every step, equivalently on each arc. The following estimates also hold with $K=R$. They require no heat upper, continuum assumption or empirical tuning. The application to the finite crossing uses [CQ111 (1)](calibrate111.md) and [MP112 (2)](match112.md) on their own inputs.

## 1. A simultaneous gap on the actual row

Let $\rho_j$ be the $j$th symmetric power of the defining complex doublet, of dimension $j+1$ and spin $j/2$. For spatial links $U$ on a periodic box of $V$ sites and shortest side $n$, put
$$
 A_i v(x)=\rho_j(U_i(x))v(x+e_i),\quad D_i=A_i-I,\quad
 H_j=\sum_{i=1}^3 D_i^*D_i,\quad L=\min(n,\lfloor\sqrt b\rfloor).
$$
For sufficiently large $L$, there are absolute constants $c,C>0$ such that the event
$$
 B=\{\text{some }1\le j\le e^{c L^3}\text{ has }\lambda_{\min}(H_j)<c/b\}
$$
obeys
$$
 \boxed{\quad K 1_B K\ \le\ \varepsilon K^2\quad\text{pointwise in kernels},\qquad
 \varepsilon=C V b^2\exp[-cL^3\min(1,L^6/b)] .\quad}               \tag{1}
$$
Here and below a constant may be decreased between uses. In fact the conditional estimate on the middle row holds even with the two adjacent rows, the time links and both flat twists prescribed. It holds for an individual spatial subbox with free spatial edges and given exterior, using only internal edges in $H_j$. The row version on the full torus uses no prescribed spatial links in the row. For odd $j$ a flat sign can change the global boundary condition. The estimates apply simultaneously to all eight boundary choices because the proof uses only open subboxes.

Thus the probability is at most $\varepsilon$ on any corresponding periodic transfer path of length at least two, by integrating the two steps against the remaining nonnegative kernel (use the diagonal at length two). For every unit state $f$ in the spectral band $K\ge r>0$,
$$
              \int 1_B|f(U)|^2\,dU\le\varepsilon/r^2 .            \tag{2}
$$
Indeed write $f=K g$ inside that band and bound the form in (1) against $|g|$ using $\|K\|=1$. More generally for an arbitrary unit vector and $w\ge0$ with $K^w f\ne0$, apply (2) to the normalized survivor's band component and add the norm of its low component before squaring. In particular (2) holds as stated on every normalized survivor of a band state after any wait. It does not compare two differently normalized histories. Stationary Markov coordinates use the Perron isometry.

On [AP138](application138.md)'s [G4](four138.md) boxes with $n,M\asymp m$ the lower $\beta\gtrsim\log m$ and upper $\beta\le C m^6\log^2 m$ of MP112 make (1) smaller than every inverse power of $m$, even summed over the $M$ rows. The spin range includes all polynomial orders, in particular the individual link polynomial degrees in [FA139 §2](finite139.md). This statement is on the original continuous variables. It does not transfer an indicator by cubature or bound the tensor obtained by contracting many such representations.

For example the lazy parallel transport $P_j=I-H_j/12$ is a positive semidefinite contraction by unitarity. Under (2),
$$
 E_{|f|^2}\sup_{1\le j\le e^{cL^3}}\|P_j^a\|^2
          \le e^{-c a/b}+\varepsilon/r^2,\qquad a\in\mathbb N .
$$
The site vector can be chosen after seeing the entire row. At logarithmic running this also kills polynomially amplified raw lazy transports of length comparable with $m$. Normalizing a small output by its own length, or adding a spin-zero channel, can remove the conclusion.

## 2. Independent plaquettes with arbitrary preferred directions

In a spatial rectangular box with side lengths between $l$ and $2l$, choose $N\asymp l^3$ disjoint elementary squares in the 12 plane, separated by at least four links and away from the boundary. In each keep one private edge as a variable. No face contains two private edges. All other links may be prescribed. The private variables are independent with densities proportional to $e^{h\operatorname{Re}(q_0^{-1}q)}$ for arbitrary centers $q_0$, $0\le h\le6\beta$, by the incident plaquettes. Inversion and fixed left and right multiplication preserve this class. This includes the holonomies $q_a$ around the squares transported to one common base by prescribed paths avoiding all private edges. Separation and positive density are achieved with a fixed spacing, for all sufficiently large $l$.

For any such list and $s=\min(1,j/\sqrt b)$,
$$
  \sum_{a=1}^N (I-\rho_j(q_a))^*(I-\rho_j(q_a))
               \ \ge\ cNs^2 I                                            \tag{3}
$$
except with probability at most either of
$$
       C e^{-cN+C(j+1)},\qquad (j+1)e^{-cNs^2}.
$$
The first estimate is useful even when $Ns^2\ll1$.

**Angular estimate.** Write $q=q_0 v$ with $v$ central. Select the event that its class angle $\theta$ is in $[a_0,2a_0]/\sqrt{1+h}$ for a small fixed $a_0>0$. This has probability at least an absolute $p>0$. In the radial Haar integral use $\sin^2\theta$ and $c\theta^2\le1-\cos\theta\le C\theta^2$ on $[0,\pi]$ to bound the entire normalizer above and the selected integral below by constants times $e^h(1+h)^{-3/2}$. On this event
$$
 E\rho_j(v)=zI,\qquad 1-z^2\ge c s_h^2,\qquad
 \|\rho_j(v)-z I\|\le C s_h,\qquad s_h=\min(1,j/\sqrt{1+h}).
$$
Indeed the conjugacy average is scalar, with normalized character $\sin((j+1)\theta)/((j+1)\sin\theta)$. The weights are $j,j-2,\ldots,-j$ by the monomial basis, with mean square $j(j+2)/3$. For $j\theta\le1$ use the cosine deficit on these weights. For $j\theta\ge1$, $|\sin u/u|$ for $u\ge1$ is bounded strictly below one in supremum, and $\theta/\sin\theta$ is uniformly close to one for small $a_0$. The operator bound follows from the same weights. The scalar assertion follows also by commuting with diagonal rotations and the raising and lowering operators on the monomial basis.

**First tail.** Independently retain the indices in the selected shells. Except with probability $e^{-cN}$ there are $N'\ge pN/2$ of them, by the exponential Markov bound for Bernoulli sums. Condition on the retained list. Multiply each retained row matrix $I-\rho_j(q_a)$ by $w_a=\min(1,s/s_{h_a})$, so $w_as_{h_a}\asymp s$ since $h_a\le6\beta$. Stack these matrices as $M+X$, with $M$ their conditional means. The random blocks $X_a$ are independent, centered, $\|X_a\|\le Cs$ and $E X_a^*X_a\ge c s^2 I$.

Let $Q$ project onto the range of $M$. For a fixed unit $u$, the sum $\|Xu\|^2$ is at least $c_1 N's^2$ except with probability $e^{-cN'}$ by the bounded independent variable inequality. Since $\|X\|\le C\sqrt{N'}s$, a fixed sufficiently fine net on the unit sphere makes the lower bound simultaneous with constant $c_1/2$ and loss $e^{C(j+1)}$ by ball packing in real dimension $2(j+1)$. For fixed unit $y$ in the range of $Q$, the scalar $\langle y,Xu\rangle$ is a sum of centered independent terms bounded by $Cs|y_a|$, $\sum_a|y_a|^2=1$. Its absolute value exceeds $\delta\sqrt{N'}s$ with probability at most $4e^{-c_\delta N'}$ by the same inequality on real and imaginary parts. The range has complex dimension at most $j+1$. Two fixed quarter nets bound $\|QX\|$ by $2\delta\sqrt{N'}s$ with loss $e^{C(j+1)}$. Choose $4\delta^2<c_1/4$. Then
$$
             \|(M+X)u\|^2\ge\|(I-Q)Xu\|^2\ge c N's^2
$$
simultaneously. Undoing the weights can only increase the sum. A net applied directly to $M+X$ can lose $\log(1/s)$ in its size exponent.

**Second tail.** For an individual summand $Y$ of (3), $0\le Y\le4I$ and $EY\ge c s^2 I$ by the conditional variance on the shell. Thus $E e^{-Y/4}\le (1-c' s^2)I$ by the scalar chord inequality on $[0,1]$. Successive conditioning and the Golden–Thompson trace inequality give $E\operatorname{Tr} e^{-\sum Y_a/4}\le(j+1)e^{-c'Ns^2}$. Apply Markov at the smallest eigenvalue. This short version of matrix Chernoff uses the individual lower bounds even for dissimilar centers.

## 3. From loops to the whole row

For each base vertex $x$ and each selected square $a$, go by ordered coordinate steps to a corner of $a$, traverse the square, and retrace the path. Replace every private edge encountered in the approach by the other three sides of its square. This costs a constant in length and congestion by separation. For fixed $x$, (3) holds as before. A union bound over $x$ costs at most $8l^3$, with no independence between different bases. On success for all bases, apply (3) to $v(x)$ and telescope around these loops. Each loop costs $Cl$ times the sum of edge energies $|D_i v|^2$ traversed with multiplicity. Every edge is used at most $Cl^4$ times over the pairs $(x,a)$. Indeed on the segment in direction $i$ the earlier coordinates of the target and the later coordinates of the source are fixed, leaving four free coordinates, and each target occurs only a bounded number of times. Each edge of a square costs at most $Cl^3$ additional traversals. Hence
$$
     \sum_{x\text{ in box}}|v(x)|^2
           \le C l^2 s^{-2}\sum_{\text{internal edges}} |D_i v|^2 .     \tag{4}
$$
The assertion is for every site field, including those depending on the private links.

Partition the row into rectangular blocks of sides in $[L,2L]$ by distributing remainders. At each fixed $j$ with $l=\lceil K_0(j+1)^{1/3}\rceil\le L$, partition each block further into boxes of sides in $[l,2l]$. Here $K_0$ is a sufficiently large absolute constant. Use the first tail, so the chance of failure of (4) in each small box is at most $e^{-c l^3}$. The failures of the loop test use only links internal to their boxes and are independent conditional on all but the total list of private links, taken with the indicated margins. Thus except with probability $e^{-c L^3}$ at least half the sites in each given block belong to passing boxes. Indeed failure requires at least a fixed fraction of the boxes to fail. Sum over subsets, increasing $K_0$ to absorb the count. Here $l^2 s^{-2}\le C b$ using $l\le L$ in the saturated case and $l\le C j$ otherwise.

For a block with at least half good sites $G$, apply scalar Poincaré to $u(x)=|v(x)|$. The variance sum about its average is at most $C L^2$ times the internal energy by $|u(x+e_i)-u(x)|\le|D_i v(x)|$ and the one-dimensional telescoping estimate tensorized on the box. The constant part is bounded by a constant times the sum on $G$ plus that same variance, by averaging $|\bar u|^2\le 2u(x)^2+2|u(x)-\bar u|^2$ on $G$. This proves the required block estimate $\sum |v|^2\le C b\sum |D_i v|^2$.

For the remaining $j$, use (4) directly at $l=L$. Now $j\ge c L^3$ and $L^2/s^2\le C b$. For $j<\sqrt b$ the second tail has exponent at least $c L^3\min(1,L^6/b)$ and the sum of dimension factors is $O(b)$. For $j\ge\sqrt b$ the exponent is at least $cL^3$, paying for the full sum of dimensions through $e^{c' L^3}$ with $c'$ sufficiently small. The smaller boxes used the first tail with at most $O(L^3)$ spins. The base counts over blocks are $O(V)$. This proves the probability bound in (1) by summing over the blocks and spins. Multiplying the nonnegative densities of the two projected steps before integrating the middle row proves the kernel claim.

## 4. The gradients of low modes must also pay

On an ordinary four-torus let $\mathcal L=-\Delta+\nabla S\cdot\nabla$ be the positive stochastic generator on the product of round unit three-spheres. Its nonnegative form is $E|\nabla f|^2$. The density is smooth and strictly positive on the compact connected product. Thus constants are its only nullspace and it has discrete spectrum with smooth eigenfunctions, also on the invariant and flat-neutral subspaces. Tangent vectors have coordinates $v_i(x)U_i(x)$ with $v_i(x)$ imaginary. In this section $D_i$ uses the adjoint action, $j=2$, and all four directions. Put
$$
       G(v)=\sum_{i,j=1}^4\|D_i v_j\|^2,\qquad
       L_4=\min(\lfloor\sqrt b\rfloor,\text{shortest side}).
$$
Use counting sums in $G$. There are absolute constants such that when $L_4^4\ge C b$ and $b$ is sufficiently large, every $f$ in the spectral subspace $0<\mathcal L\le b$ satisfies
$$
           \boxed{\quad \beta E G(\nabla f)\ge c E|\nabla f|^2 .\quad}  \tag{5}
$$
This estimate applies at any volume, however large compared with $b$. A union bound with the unweighted bad probability in (1) would be invalid here.

First, every one-link tilt in §2 has a Poincaré constant bounded by an absolute constant in the round metric. In polar coordinates about the preferred direction, the angle density is proportional to $w(\theta)=\sin^2\theta\,e^{h\cos\theta}$. It increases to a single maximum and decreases afterwards since $2\cos\theta-h\sin^2\theta$ crosses zero once in $[0,\pi/2]$ and is negative beyond. For a radial function compare to its value at the maximum. On each side integrate Cauchy's estimate along the interval back to the maximum. Interchanging integrals costs at most $\pi^2$, since the density at any intermediate point dominates the density at the endpoint. Apply this to the angular mean, and the usual sphere variance bound on the unit two-sphere to the angular fluctuation, using $1/\sin^2\theta\ge1$. Products obey the same bound by iterated conditional variance.

Tile the four-torus by blocks of sides in $[L_4,2L_4]$. In each time layer of a block take the fixed small boxes of §3 for $j=2$. Use a sufficiently large fixed width to ensure failure probability at most $p$ in each, uniformly conditional on everything except its private links. There are $N_B\asymp L_4^4$ boxes per block $B$ with comparable numbers of sites. If at least half the sites lie in passing boxes, (4) and the scalar argument of §3 in four dimensions give $|v_B|^2\le C b G_B(v)$ for any vector field, using the internal energy. Call other blocks bad. Each bad block has at least $c_0 N_B$ failing boxes for an absolute $c_0>0$.

For one small box $a$ with private links $J_a$, put $u=|v_B|$, the norm over all sites and orientations in the large block. Condition off $J_a$, compare $u$ to its conditional mean and use the product variance bound. This gives
$$
 E[1_{a\,\mathrm{fails}}u^2]\le 2p E u^2+C E\sum_{e\in J_a}|\nabla_e u|^2 .
$$
The derivative of the norm is bounded by the norm of the covariant derivative of $v_B$ in the product sphere metric. This avoids differentiating a moving coordinate frame as though it were parallel. Use smooth approximations $\sqrt{u^2+\epsilon^2}$ at zeros. Sum in $a$, divide by $c_0 N_B$, then sum the blocks. Their private links are disjoint. With $p<c_0/8$ we obtain
$$
     E|v|^2\le C b E G(v)+ C L_4^{-4} E|\nabla v|^2 .              \tag{6}
$$
Here $\nabla v$ is the full derivative on the product of groups, even when $v_B$ depends on distant links.

For $v=\nabla f$ the integrated Bochner identity reads
$$
    E|\mathcal L f|^2
     =E\big[|\nabla v|^2+2|v|^2+\operatorname{Hess} S(v,v)\big].      \tag{7}
$$
Use the half Laplacian of $|\nabla f|^2$, commute the two gradient derivatives to produce Ricci $2I$ on the round factors and differentiate the drift once. Integrating the drifted Laplacian gives zero and $E\langle\nabla f,\nabla\mathcal L f\rangle=E|\mathcal L f|^2$. Each plaquette contributes at most $\beta(\sum_{e\in p}|v_e|)^2$ in absolute value to the Hessian by differentiating the product along geodesics. Hence $|\operatorname{Hess}S(v,v)|\le24\beta |v|^2$. On the given subspace the left side of (7) is at most $b E|v|^2$. Absorb $25Cb/L_4^4$ in (6) for the stated size hypothesis. This proves (5).

## 5. The signed term which survives on the true dynamics

For a gauge-invariant real $f$, $v=\nabla f$ is horizontal, $\sum_i D_i^* v_i=0$, by differentiating vertex rotations. On a plaquette $p=(x,i,j)$ with $i<j$, set $U_p=u+z$ with $z$ imaginary, $O=\operatorname{Ad}U_p$, and set
$$
 X=(v_i,A_i v_j,-O A_j v_i,-O v_j)(x),\qquad C_p=(D_i v_j-D_j v_i)(x).
$$
Define the local error
$$
 W_p(v)=u\Big|\sum_a X_a\Big|^2+2 z\cdot\sum_{a<d} X_a\times X_d-|C_p|^2.
$$
In fact the varied face product is $\prod_{a=1}^4 e^{tX_a}U_p$. Inserting the four velocities in order, the last two come from reversed links and must be transported past the plaquette. The negative second derivative of its real part gives $W_p+|C_p|^2$. Also
$$
  \sum_p |C_p|^2
       = G(v)-\Big\|\sum_i D_i^*v_i\Big\|^2
                 -\sum_{i,j}\langle v_j,[D_i^*,D_j]v_i\rangle,
$$
by expanding the mixed terms and commuting $D_i^*$ across $D_j$. With counting inner products define
$$
  W(v)=\sum_p W_p(v)-\sum_{i,j}\langle v_j,[D_i^*,D_j]v_i\rangle .
$$
The commutator is a difference of parallel transports along the two sides of a translated elementary face. Their norm difference is at most $2|1-U_p|$ on that face. The same estimate controls $O-I$. Hence $|W(v)|\le C\sum_p |1-U_p|\sum_{e\in p}|v_e|^2$. No independence between the factors is available. The exact signed identity from (7) is
$$
  E|\mathcal L f|^2=\mathcal A(f)+\beta E W(v),\qquad
  \mathcal A(f)=E\big[|\nabla v|^2+2|v|^2+\beta G(v)\big].          \tag{8}
$$

**An obstruction already on the moving finite Wilson laws.** On the $s^4$, $s=m^{12}$ sequence of CQ111 (1), the first positive stochastic eigenvalue restricted to gauge-invariant functions satisfies $\lambda\le C_\delta b/m^2$. Indeed center both members of the separated covariance in CQ111 (1). The difference of the forward means is zero by translation invariance. Smooth the reflected member through $d=m$ touching-face layers by [GW122 (1)](gradient122.md), on this periodic law. Its new form cost is at most $C b/m^2$, and the pairing with the other member is unchanged by [MB122 (5b)](match122.md) on disjoint enlargements. Its raw norm is therefore at least $\delta/4$. Use the Rayleigh quotient. The same reasoning uses a flat-neutral trial whenever the original reading is supported on a contractible box, since any spatial flat sign there is a vertex gauge and the redraw commutes with the flat action. The periodic smoothing argument is given in §6.

MP112's upper bound gives $L_4^4\gg b$ on this cube. Therefore for a first invariant eigenfunction, or a first neutral one with this trial,
$$
 \beta E G(v)\ge c E|v|^2,\qquad
         1-C_\delta b/m^2\le \frac{-\beta E W(v)}{\mathcal A(f)}
                    =1-\frac{\lambda E|v|^2}{\mathcal A(f)}\le 1 .      \tag{9}
$$
Thus on any such subsequence with $b=o(m^2)$, including logarithmic running if realized, every uniform relative absorption $-\beta E W\le(1-\eta)\mathcal A$ with fixed $\eta>0$ fails, even restricted to the low modes. The motion premise alone does not establish this running. The signed loss can cancel to leading order despite the positive magnetic term (5). This conclusion is about the stochastic Hessian argument on the specified Wilson laws. It is compatible with a positive physical gap.

## 6. A necessary stochastic subspace for *every* slow transfer state

Here the spatial box and $\beta$ are fixed first. Take ordinary periodic time $T\to\infty$ with no twists. Use invariant row functions, also flat-neutral when testing $P_0R$, in stationary coordinates $\pi=\psi^2 dU$ with $\psi$ the normalized Perron vector. Write $P$ for $\psi^{-1}R\psi$ on these functions. At finite $T$ define
$$
           J_T h=T^{-1/2}\sum_{t=0}^{T-1}(h(X_t)-E_T h(X_t)).
$$
This is a time-translation invariant stochastic vector. For any fixed bounded centered $h$,
$$
     \lim_{T\to\infty}\|J_T h\|^2
            =\langle h,(I+P)(I-P)^{-1} h\rangle_\pi .              \tag{10}
$$
Indeed the circular two-point function is $\operatorname{Tr}(R^u h R^{T-u} h)/\operatorname{Tr}R^T$ for a real reading, with conjugation for complex ones. For $0\le u\le T/2$ replace the longer power by the Perron projector with trace-norm error at most $r_1^{T/2-2}\operatorname{Tr} R^2$, where $r_1<1$ at the fixed cutoff by compactness and strict positivity. The mean and denominator have the same control. Sum both arcs, counting zero once, and use the geometric series. This convergence is uniform on each fixed finite-dimensional space of bounded readings. The positive transfer eigenfunctions divided by $\psi$ are bounded there by continuity of the kernel and strict positivity of $\psi$. No volume-uniform Perron convergence is inferred.

Let $\Pi_{T,a}=1_{(0,a]}(\mathcal L)$ and use the spatial, gauge and center symmetries of the input where appropriate. The following inequality holds on the actual periodic Wilson law, for integer $1\le d$ and $T>4d+4$:
$$
 \boxed{\quad
 \|(I-\Pi_{T,a})J_T h\|^2\le
        8(4d+3)\operatorname{Var}_T(h(X_0))
        +\frac{2C_0 b}{a d^2}\|J_T h\|^2 ,\qquad a>0 .
 \quad}                                                            \tag{11}
$$
It uses no assumed stochastic mixing. To see this use the auxiliary redraw $Q$ of MB122 §§2–3. For clarity, at all four starting corners of each face take the two paths $uv,u'v'$ to the opposite vertex. With $\kappa=\beta/4$, draw four-real-coordinate unit-variance independent Gaussian innovations to generate first $Z$ of mean $\sqrt\kappa(uv+u'v')$, then one variable of mean $\sqrt\kappa u+Z\bar v$ for each path. Expanding their squares against the face weight cancels first the face interaction and then the two length-two terms. The links given the auxiliaries are independent one-link tilts. Redraw them from this law. Then $Q$ is conditional expectation followed by its adjoint, a self-adjoint positive Markov contraction. A single application expands support only to touching faces. A gauge or flat sign transforms each path with the same endpoints by the same orthogonal maps on the corresponding auxiliary means, preserving the joint law.

Differentiating the auxiliary expectation in any unit tangent direction gives a centered score of variance at most $C_0 b$. Indeed the conditional Gaussian scores are orthogonal by successive centering. The derivative of the first mean is bounded by $\sqrt\kappa$ times the sum of the four speed norms. When differentiating the second-stage means hold $Z$ fixed, paying $2\kappa |\dot u|^2+2|Z|^2|\dot v|^2$ per path with $E(|Z|^2\mid U)\le4+4\kappa$. Each link meets a bounded number of terms. Cauchy against the centered integrand and conditional Jensen give $|\nabla Qg|^2\le C_0 b[Q|g|^2-|Qg|^2]$ pointwise, taking the supremum over unit directions after the scalar estimate.

Put $B_d=Q U_{d-1}(Q)/d$ with $U$ the second-kind Chebyshev polynomial. Since $U_{d-1}(\cos\theta)=\sin(d\theta)/\sin\theta$, $B_d$ is a contraction fixing constants and $E|\nabla B_d g|^2\le C_0 b\operatorname{Var}(g)/d^2$ by integrating the score inequality. The directional-score step is for real functions. Apply it to the real and imaginary parts separately and add their squared bounds for a complex reading. Also $E[(Qh_1)h_2]=E[h_1h_2]$ on disjoint link supports by conditional independence given the auxiliaries. Iterate, using touching-face enlargement at each step. Thus $\langle(I-B_d) h(X_0),(I-B_d)h(X_u)\rangle$ vanishes when the cyclic distance exceeds $2d+1$, since the polynomial $(I-B_d)^2$ has degree $2d$ and vanishes at one. At the remaining separations bound by $4\operatorname{Var}_T(h)$. Summing proves $\|(I-B_d)J_T h\|^2\le4(4d+3)\operatorname{Var}_T(h)$. The high projection of $B_dJ_T h$ costs its energy divided by $a$. Both pieces are centered. This proves (11) and the separated smoothing used in §5.

**Multiplicity and overlap.** For all sufficiently small $E>0$, take the entire centered transfer band $1>P\ge e^{-E}$, of finite rank at fixed cutoff. On this band (10) is at least $(2/E)\|h\|_\pi^2$ in the limit. In (11) choose $d=\lfloor c_1/E\rfloor$ with a sufficiently small constant and $a=C_1 b E^2$ with a sufficiently large constant. Then eventually in $T$,
$$
 \|\Pi_{T,C_1 b E^2}J_T h\|^2\ge\tfrac12\|J_T h\|^2,
 \qquad
 \dim\{1>P\ge e^{-E}\}\le
 \dim\{0<\mathcal L\le C_1 b E^2,\ k_{\rm time}=0\}.               \tag{12}
$$
The right side can use the same gauge, center and spatial momentum restrictions. The inequality is simultaneous on all superpositions. It is valid on a normalized nonzero survivor in the band after any wait. Neither (10) nor (12) contains a lower bound on the stationary probability of its support. For $C_1 E^2\le1$ and the stated size range, apply (5) and (8) to $f=\Pi_{T,C_1 b E^2}J_T h$, smooth by the finite spectral projection. Take real and imaginary parts separately when needed. No derivative is taken of the possibly rough $J_T h$. In particular every slow transfer direction forces a stochastic vector invariant under time translations with $\beta E_T G\ge c E_T|v|^2$ and residual in (8) at most $C_1 b E^2 E_T|v|^2$. This is a multiplicity bound, without an assertion about the spatial volume dependence of a stochastic eigenvalue count.

**Which estimate is still needed.** A sufficient estimate at spacing $1/m$ is
$$
  \limsup_{T\to\infty}
      \|\Pi_{T,b/m^2}J_T h\|^2\le A m\|h\|_\pi^2                    \tag{13}
$$
for every bounded centered invariant neutral row function, with $A$ independent of spatial side and cutoff. It suffices to take the appropriate growing boxes if a separate matching argument handles their limits. Choose $d=\lceil C_2 m\rceil$ with $2 C_0/C_2^2<1/2$ in (11), use (10), and absorb the last term. This gives $\langle h,(I+P)(I-P)^{-1}h\rangle\le C_A m\|h\|_\pi^2$, so $-m\log r\ge c_A>0$ at every centered positive neutral level $r$. The converse bound follows at once from (10). Thus (13) alone is an equivalent demand for this uniform transfer conclusion. The gain of (5), (9), (11) and (12) is the restriction on which simultaneous curvature cancellations can carry a failure. A stochastic gap on *all* modes can be unnecessarily strong. A spatially constant hidden stochastic variable with no overlap in (13) would make that stronger test fail. Neither the bound in (13) nor the multiplicity estimate needed to sum the heat on G4 follows so far.

## 7. Discrimination and decision

A stationary two-state transfer $P=\Pi+r(I-\Pi)$ with $\Pi$ averaging in masses $(1-p,p)$, $0<p<1$, has centered normalized eigenfunction $(1_{\{1\}}-p)/\sqrt{p(1-p)}$. At any waiting time its further norm ratio over $a$ steps is $r^a$, irrespective of $p$. Even $p=e^{-e^m}$ cannot reduce (10), equal to $(1+r)/(1-r)$. With $r=1-1/m$ this is $2m-1$, and the further return at $a=m$ tends to $e^{-1}$. With $r=1-1/m^2$ it is $2m^2-1$ and the return tends to one. The unnormalized indicator can miss the second case at every fixed observation precision. Adding either independent factor to a Wilson system preserves the passive connection estimates (1)–(2), but the collapsing level contributes asymptotically one to the heat in a fixed physical period. These products test the inference only. They are not examples of pure Wilson dynamics.

For a genuinely gapless control take the free scalar in a periodic spatial cube with its constant oscillator deleted, nearest-neighbor time and spatial couplings. Each retained wave has a stationary Gaussian time transition of first eigenvalue $e^{-\omega(k)}$ with $2\cosh\omega=2+4\sum_i\sin^2(k_i/2)$, by inverting the tridiagonal time precision. Its even Hermite polynomial of degree two has eigenvalue $e^{-2\omega(k)}$. For $|k|=2\pi/n$ this gives (10) asymptotic to $n/(2\pi)$, violating every common $A m$ as $n/m\to\infty$. The normalized return after waiting tends to one on that limit. At $M\le n/32$ this one neutral heat term alone eventually exceeds $1/4$. With an added positive squared mass $(\mu/m)^2$, $\omega\ge2\operatorname{arsinh}(\mu/(2m))$ and (10) is $O_\mu(m)$ on every centered direction by the product Hermite basis. A separate exactly static component would contribute order $T$ to the squared temporal sum. The fixed-volume Perron argument in (10) explicitly requires absence of such a component at that cutoff.

**Decision.** Discard a fixed-fraction absorption of the signed curvature on the moving branches in (9). Keep the signed quantity in (8) at the shrinking scale $b/m^2$ and test the time-translation invariant subspace with row overlap in (13). Reverse if slow spurious stochastic vectors prevent an estimate even there. The strongest surviving alternative is a genuine neutral slow variable with cancellation of the full positive cost up to $o(b/m^2)$ times its gradient energy. The Wilson estimate excluding it is open. A physical contraction still would not sum an unbounded number of higher levels for [GA30](activation30.md) or [FD138](lifts138.md). There is no nontrivial total continuum match, physical edge, vacuum conclusion on the intended continuum theory or independent verification here.

[Finite checks](outside140x.py) compare an ordered quaternion geodesic expansion against direct product jets, the covariant curl identity against explicit edge sums, the weight moment, the Chebyshev identity, a deterministic range cancellation and a rare binary periodic trace against direct sums. They reject a missing transport, a reversed cross sign and omitted divergence or commutator terms. These finite instances do not prove the tail bounds.

## 8. Source contacts

* Martijn Kluitenberg, Romain Petrides, Dario Prandi and Marcello Seri, [Spectral aspects of magnetic fields via sub-Riemannian geometry, arXiv:2612.26718v1](https://arxiv.org/abs/2612.26718), [text consulted](https://zga-arxiv.unionpdf.com/pdf/2612.26718), Theorem 3.12, proof and Remark 3.13, §4.3.2 Lemma 4.8 through (4.12) and its two-segment argument, Remark 4.11. Their comparison uses a real-analytic principal $U(1)$ bundle, oriented closed analytic base, analytic bracket-generating connection and a Cheeger estimate on the total space. The zero Fourier mode contributes the ordinary base spectrum. At separated slices on the deformed torus they span two directions and average the resulting translations. Here (3)–(4) use disjoint local holonomies and transport at every base, for each nonzero representation separately. None of the bundle hypotheses is imposed on Wilson fields. The direct PDF endpoint was unavailable. The mirror identifies the arXiv version on p. 1, without a byte comparison here.
* Werner Ballmann, Jochen Brüning and Gilles Carron, [Eigenvalues and holonomy](https://www.math.sciences.univ-nantes.fr/~carron/eigenvalue_holonomy.pdf), (1), Theorems 1–2 and proof of Theorem 5 through (4), use a parallel frame around a short loop and a supremum derivative bound on a closed manifold. Afonso S. Bandeira, Amit Singer and Daniel A. Spielman, [A Cheeger inequality for the graph connection Laplacian](https://web.math.princeton.edu/~amits/publications/Cheeger_published_SIMAX.pdf), Lemma 3.3 and proof, pp. 1621–1622, pass from an orthogonal edge penalty to a scalar degree-weighted variance. We use counting norms and small boxes to avoid a whole-torus scalar Poincaré cost.
* Joel A. Tropp, [User-friendly tail bounds for sums of random matrices](https://arxiv.org/pdf/1004.4389), Corollary 5.2, Remark 5.3 and proof via Lemma 5.8 and (5.2), independent bounded PSD summands. The second bound in (3) has a direct trace proof here. Only the first bound avoids a small $s^2$ in the exponent.
* Hao Shen, Rongchan Zhu and Xiangchan Zhu, [A stochastic analysis approach to lattice Yang–Mills at strong coupling](https://www.sfb1283.uni-bielefeld.de/preprints/sfb22100.pdf), §4.1 (4.1)–(4.4), Lemma 4.1 proof and Theorem 4.2 through (4.8). Their absolute Hessian bound and positive curvature hypothesis use their matrix metric, sign of log density and $N\beta$ trace convention. The calculation here uses the unit quaternion metric and negative log density, keeps the spatial commutators and uses no strong-coupling estimate as a weak-coupling premise.
* Target branch read via GitHub, [contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md) lines 6–16 and 490–496, active part lines 6–36, local signs companion, research README including GA30, [GA30 §1](activation30.md), [round 138i §1](sources138i.md), G4 §1, AP138 §§1–2, [LS139 §1](localsigns139.md), FA139 §§1–5, [RT139 §1](rate139.md), FD138 §§1–4, WG139 §§1–5,7, CQ111 §§1–2, MP112 §§1–2, MB122 §§2–3 and GW122 §§1–3. The source for the polynomial redraw is GW122 (1)–(2). Main and open-PR searches for covariant Laplacian, connection Laplacian, Lifshitz and diamagnetic inequality found no matching results. Additional searches for stochastic gap Wilson, Bochner Wilson, Wilson Langevin and magnetic transport found no matching proof in the returned titles or paths. This is a scoped search. The source records for [tensor](reading-openai.md) and [arithmetic](reading-alpoge.md) approaches are distinct. No arithmetic claim is an input.

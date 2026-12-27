# AX223. Information in the three axis loops can enter the tested links

27 December 2026 UTC. Working proof from the same model family. Use [ST222 §1](staple222.md) and [CT222 §4](cycle222.md) on the ordinary four-dimensional isotropic Wilson SU(2) law with probability Haar, finite spatial side $R\ge8$, $V=R^3$ and $\beta>0$. First work on the stationary time cylinder in true Perron units. Write $P$ for the row Markov operator and $\pi$ for its stationary law. Use $x=X_0$, $Y=X_1$. The $2V-2$ tested links come after the tree and three handles. Let $A$ consist of the three oriented axis loops through the origin, including all their edges. Denote by $\mathcal A$ the closed subspace of gauge-invariant row readings measurable on $A$ in $L^2(\pi)$.

## 1. Scope and main result

For every integer $h\ge1$,
$$
                       P^h\mathcal A\not\subset\mathcal A .                 \tag{1}
$$
In particular, information visible at one time in the excluded part of the order can appear at another time in its tested part. Here is the exact comparison this rules out.

Fix $k,h\ge1$ and $0<\varepsilon\le1/2$. Use the same real continuous invariant mark $|F|\le1$ of the late row $X_{1+j}$ at both $j=k,k+h$. At every index condition on the true $x$ and prefix as in ST222, then take a fair label. For the negative label use the ordinary conditional law. For the positive label tilt that conditional law by $1+\varepsilon F(X_{1+j})$, dividing by its own conditional mean. This is conditioning on a noisy binary observation with success probability $(1+\varepsilon F)/2$. Let $B_j(F),S_j(F)$ be the mean squared posterior labels using respectively the tested link and the sum of its six staples with coefficient $\beta$, averaged over the true starts and prefixes and uniform tested index. For these **soft** observations,
$$
          \sup_{F:\ B_k(F)>0}\frac{B_{k+h}(F)}{B_k(F)}=\infty,
          \qquad S_{k+h}(F)\ge B_{k+h}(F).                               \tag{2}
$$
This holds for arbitrarily late fixed lags, including physical increments chosen at each cutoff. The mark may depend on the lags, side and coupling. It cannot be chosen as a function of the realized prefix or index. Section 4 explains why this does not disprove the desired comparison of hard pins in the space-first limit.

## 2. If the axis readings were preserved

For comparison see Martin Lüscher, [Selected Topics in Lattice Field Theory](https://luscher.web.cern.ch/luscher/lectures/LesHouches88.pdf), (2.7)–(2.13), for the invariant space, temporal-link integration and spatial half weights. We justify the positivity and injectivity used here directly.

Write $W$ for the spatial Boltzmann factor, $M=\sqrt W$, $\Omega$ for the positive unit Perron vector of the symmetric transfer, $D=M\Omega$. Write $K$ locally for the product of the single-edge integral operators with kernels $\exp(\beta v\cdot w)$ on unit quaternions. The temporal rotations are vertex transformations at the other end and integrate out on invariant inputs. Thus for invariant $f$,
$$
     T\propto MKM,\qquad P f=\frac{K(Df)}{KD},\qquad D=cW\,KD             \tag{3}
$$
with $c>0$. All densities here are continuous and strictly positive on a compact space. The Perron vector is continuous and strictly positive by its integral equation. On real $L^2$ the quadratic form of $K$ is a sum of positive multiples of the squares of all joint tensor moments, by the uniformly convergent exponential series. If it vanishes, polynomial density gives zero input. The same proof applies to any edge subset. Hence on invariant $L^2(\pi)$ the operator $P$ is self-adjoint, positive, injective and contractive, by conjugation with $\Omega$. All positive powers have dense range there. Continuous invariant functions are dense by Haar gauge averaging. Uniform polynomial approximation of $t^{1/h}$ on $[0,1]$ shows that if $P^h$ preserves $\mathcal A$, so does $P$.

Assume this preservation. Put $B=A^c$, $D_b(a)=D(a,b)$ and $\bar D(a)=\int D_b(a)\,db$. The last function is invariant on $A$ by changing the $B$ variables. For each continuous invariant $f$ on $A$, (3) depends only on the input on $A$, say $P f=p_f(a)$. This equality holds everywhere by continuity and full support, taking the Haar average over $B$ for the representative. Cancel $K_B$ by injectivity to get
$$
       K_A(D_b f)=p_f K_A D_b .
$$
Integrating over $b$ identifies $p_f$. Consequently, for each fixed $b$, with $H=(K_A D_b)/(K_A\bar D)$ smooth and real,
$$
            K_A(D_b f)= H K_A(\bar D f) .                                \tag{4}
$$

### A high character forces tangential constancy

Choose one of the axis cycles of length $L=R$, with holonomy of angle $\theta\in[0,\pi]$. Put $\chi_n=\sin((n+1)\theta)/\sin\theta$ with continuous endpoint values. Its Haar norm on the full edge list is one. It has spherical degree $n$ separately on each cycle edge because the product map at fixed other edges is an isometry of $S^3$ and the radial Laplacian is $\partial_\theta^2+2\cot\theta\,\partial_\theta$.

The degree $l$ eigenvalue of a single factor of $K$ is
$$
     \lambda_l=\sum_{s\ge0}\frac{(\beta/2)^{l+2s}}{s!(l+1+s)!}
           \asymp_\beta\frac{(\beta/2)^l}{(l+1)!}.
$$
Indeed the average of a degree $l$ harmonic over rotations fixing the pole is its pole value times $\chi_l/(l+1)$ by the radial equation. Integrate against $2e^{\beta\cos\theta}\sin^2\theta\,d\theta/\pi$ and integrate by parts using $\partial_\theta e^{\beta\cos\theta}=-\beta\sin\theta\, e^{\beta\cos\theta}$. This gives $2/\beta$ times Fourier coefficient $l+1$ of $e^{\beta\cos\theta}$, with the displayed expansion by multiplying the two exponential series. The comparison constants come from the first term and an upper factor $e^{\beta^2/4}$. This also follows from [BL27.1](independent27.md).

Take $f=\chi_n/\bar D$ in (4). Then
$$
  H\chi_n=(\lambda_n^L\lambda_0^{|A|-L})^{-1}
                  K_A\big((D_b/\bar D)\chi_n\big).
$$
In the orthogonal product decomposition into spherical harmonics the part of $H\chi_n$ with $\sum_{\rm cycle}l_e>Ln$ has norm $O_{\beta,R,b}(1/n)$. Indeed each $(l+1)!/(n+1)!\ge(n+2)^{l-n}$ by comparison factor by factor, also when $l<n$. On these tuples the relative eigenvalue is at most a fixed constant times $(\beta/(2(n+2)))^{\sum l_e-Ln}$ for large $n$, using $\lambda_l\le\lambda_0$ on other edges. The input norm is bounded uniformly in $n$.

Let $\Delta$ be the positive sum of the negative Laplace operators on cycle edges and $d_n=Ln(n+2)$. Consider the spectral measure of $(\Delta-d_n)/n$ on $H\chi_n$, $n\ge1$. Its mass is bounded. Its fourth moment is bounded since
$$
   (\Delta-d_n)^2(H\chi_n)=[\Delta,[\Delta,H]]\chi_n
$$
has norm $O(n^2)$. The double commutator has order at most two with smooth coefficients, and invariant derivatives on the cycle commute with $\Delta$ and cost at most $\sqrt{d_n}$ each in norm on this eigenspace. The first moment is $n^{-1}\int|\nabla H|^2\chi_n^2=O(1/n)$ by integration by parts, with gradients here on the cycle alone.

The mass above any fixed $\eta>0$ tends to zero. To see this, approximate $H$ uniformly within $\delta$ by a polynomial of per-edge degree at most $d$. Its product with $\chi_n$ has $|l_e-n|\le d$ on each cycle edge. The upper bound follows from polynomial degree, the lower by moving the polynomial to the other side in the inner product. In that window the spectral variable equals
$$
       \frac{2(n+1)}n\sum_{\rm cycle}(l_e-n)
                 +\frac1n\sum_{\rm cycle}(l_e-n)^2 .
$$
Thus for large $n$ its values above $\eta$ lie in the already negligible high-sum region. Outside the window the norm is at most $\delta$. Let $\delta$ tend to zero. The bounded fourth moment now gives vanishing positive first moment, hence vanishing absolute first moment by the signed estimate. Interpolation gives a vanishing second moment.

Expanding one commutator shows $\|\nabla H\cdot\nabla\chi_n\|_2/n\to0$. On each strip $\epsilon<\theta<\pi-\epsilon$ we have $\chi_n'/n=\cos((n+1)\theta)/\sin\theta+O_\epsilon(1/n)$. The pushforward of Haar under the product angle has a density. The oscillating square therefore averages to $1/2$ against the integrable weight on this strip, by Fourier decay of integrable functions. Continuity gives
$$
              \nabla H\cdot\nabla\theta=0\qquad (0<\theta<\pi).            \tag{5}
$$

### Passing through the two central holonomies

Hold other edges fixed. With $g_0=g_L=1$, $g_1,\ldots,g_{L-1}\in{\rm SU}(2)$, $n$ now a unit imaginary quaternion and $\alpha=\pi/L$, write
$$
              y_j(t)=g_{j-1}^{-1} e^{tn}g_j,\qquad 0\le t\le\alpha.
$$
These paths cover the entire cycle space. Choose an $L$th root $e^{tn}$ of the product with $Lt$ its angle, then solve for the $g_j$ successively. In the interior $\theta=Lt$ and $\nabla_{y_j}\theta=y'_j$ since the latter is unit speed and changing just that edge along the path has angle derivative one. By (5), $H$ is constant along every such path including its endpoints.

At $t=\alpha$ the same array is obtained with any unit imaginary $m$ and
$g'_j=e^{-j\alpha m}e^{j\alpha n}g_j$. Both powers at $j=L$ equal $-1$. Thus $H$ on the flat arrays $y(0)$ is invariant under all these simultaneous left multiplications. Differentiate $n$ at $m$ in direction $v\perp m$. The coordinate generators are
$$
       a_jv-b_j(m\times v),\qquad
       a_j=\sin(j\alpha)\cos(j\alpha),\quad b_j=\sin^2(j\alpha).
$$
Varying $m$ through both signs isolates the fields with coefficients $a$ and $b$ times every imaginary vector. Brackets of fields annihilating the function still annihilate it. Quaternion brackets span all imaginary vectors, so this gives every monomial of positive degree in $a,b$ times every such vector. The pairs $(a_j,b_j)$, $1\le j<L$, are distinct and nonzero by the doubled angles. Polynomial interpolation on these pairs and the origin yields each coordinate generator separately. Connectedness gives constancy on the flat arrays and then everywhere on this cycle. Repeat on the other two cycles.

Now $H$ is scalar for each $b$. By injectivity of $K_A$, $D(a,b)=\bar D(a)d(b)$. Equation (3) would factor $W$ across $A,B$. Put all edges at the identity except a single axis edge and a parallel off-axis neighbor sharing exactly one spatial plaquette. Vary these two edges over the central signs. The alternating mixed difference of $\log W$ is $4\beta$, contradicting factorization. This proves (1). The same argument applies to the subgraph of all edges except the last tested one, using every plaquette cycle that avoids that link. Each retained edge belongs to such a cycle, and inversion for a reverse traversal is an isometry.

## 3. Comparing all the tested links

Write $\mathcal F_i$ for $x$ and the first $i$ tested links together with the tree and handles. Put $m_i=E[F(X_{1+j})\mid\mathcal F_i]$ and $d_i=m_i-m_{i-1}$. By the Markov property $m_{2V-2}=P^j F(Y)$. The sum of the squared martingale increments in expectation is
$$
 \sum_{i=1}^{2V-2} E d_i^2 =
       \mathcal E(P^j F),\qquad
 \mathcal E(G)= E\big|G(Y)-E[G(Y)\mid\mathcal F_0]\big|^2 .                \tag{6}
$$
The zero space of $\mathcal E$ on invariant readings is precisely $\mathcal A$. Indeed the joint density of $x,Y$ is strictly positive, so a row function determined by $x$ and the tree and handles is determined by the tree and handles alone, up to null sets. Gauge transformations at $Y$ fixing the origin set every tree edge to one. The three handle values then become the ordered products on the three axis loops. Equivalently the other tree branches can be removed by successive gauge averages at leaves. A final rotation at the origin imposes simultaneous conjugacy. These operations also give the assertion for measurable readings by averaging over the compact vertex group. Full support with density bounded above and below allows the use of Haar null sets throughout.

Given the prefix the positive-label density of the next link relative to the negative one is $(1+\varepsilon m_i)/(1+\varepsilon m_{i-1})$. Integrating the squared posterior against the equal mixture gives
$$
 (2V-2) B_j(F)=\frac{\varepsilon^2}{4}
    \sum_{i=1}^{2V-2} E\,\frac{d_i^2}
       {(1+\varepsilon m_{i-1})(1+\varepsilon(m_i+m_{i-1})/2)}.           \tag{7}
$$
The two factors each lie in $[1-\varepsilon,1+\varepsilon]$. The terminal tilt leaves the tested link's conditional law given its complement unchanged, since $j\ge1$. Thus the posterior on the link is the conditional expectation of the one on the staples, proving $B_j\le S_j$.

By (1) choose a real continuous invariant $g$ on $A$ with $\mathcal E(P^h g)>0$ using density. Choose a continuous invariant $r$ with $\mathcal E(r)>0$, for example the half trace of a plaquette containing a tested link. Take $\delta_n\downarrow0$ and approximate
$$
          \|P^k f_n-g-\delta_n r\|_{L^2(\pi)}\le\delta_n^2
$$
by real continuous invariant $f_n$ using (3). Since $\mathcal E^{1/2}$ is a contraction seminorm, $\mathcal E(P^k f_n)^{1/2}=\delta_n\mathcal E(r)^{1/2}+O(\delta_n^2)>0$ eventually. At lag $k+h$ the energy tends to $\mathcal E(P^h g)>0$. Set $F_n=f_n/(1\vee\|f_n\|_\infty)$. This same scaling cancels in the ratio of the two energies. The uniform bounds in (7) give (2), including for any sequence of strictly positive $\varepsilon_n\downarrow0$. The argument allows the later signal itself to approach zero.

For each strict finite violation, the inequality persists on all sufficiently long ordinary time circles at that same side and those fixed lags, even if a common multiple of the two block lengths is required. The complementary transfer arc divided by the Perron value to its length converges uniformly to $\Omega\otimes\Omega$. For example, keep one bounded kernel factor at each end and use the finite-side spectral theorem on the intervening powers, with simple top eigenvalue and all other eigenvalues strictly smaller by compactness and strict positivity. The resulting finite marginal densities converge uniformly to positive densities, so the finitely many conditional ratios and expectations in (7) converge. No circle-length threshold here is uniform in side.

## 4. A quantitative check on disappearing directions

For the genuine hard pin $Z=X_{1+j}$ of CT222, the entire excluded conditional information obeys, on the circle or stationary cylinder,
$$
  I(\text{tree, handles of }Y;Z\mid x)\le
             \frac{4\eta^2}{1-\eta},\qquad
  \eta=\left(\frac{1+q^{R-2}}{(1-q^{R-2})^3}\right)^3-1,\quad
  q=\frac{4\beta}{4\beta+1},\qquad \eta<1.                               \tag{8}
$$
Use $1+j$ distinct from rows 0 and 1 and a nondegenerate time circle as in CT222. Here is the axis application of [BL27.1–3](independent27.md), which credits Sourav Chatterjee for the conditional straight-line argument. From each loop omit the first and last edges, keeping $R-2$ edges. No face meets two kept edges. The distinct axes can only meet at the origin, and all edges there were omitted. Condition on the entire complement, including temporal links and omitted edges. The kept links are independent, each with class density up to a shift proportional to $e^{a\cos\theta}$ for $0\le a\le6\beta$. The degree $l$ Fourier operator norm is at most $q^l$. To recall the estimate, for $a>0$ the normalized scalar is $I_{l+1}(a)/I_1(a)$ by the Fourier calculation in §2, with $I_j$ the $j$th Fourier coefficient of $e^{a\cos\theta}$. The ratio $I_{j+1}/I_j$ equals the mean of $t$ for density proportional to $e^{at}(1-t^2)^{j-1/2}$ on $[-1,1]$, by expanding the exponential and integrating even powers. Integration by parts gives $(2j+1)E t=a E(1-t^2)\le2a(1-E t)$, giving the claimed bound by multiplication for $j=1,\ldots,l$. The zero tilt is Haar.

Fourier inversion and the dimension $l+1$ bound the one-product density error from Haar by $\sum_{l\ge1}(l+1)^2 q^{(R-2)l}$. The three products are conditionally independent given the complement. Their joint density therefore has error at most $\eta$ relative to product Haar. This bound passes by averaging to conditioning on $x,Z$ or on $x$ alone. One must first integrate out the complement before using tree independence. In either latter conditioning the tree is independent Haar jointly with the three based products, by vertex invariance fixing the origin. Given the tree these products and the handles determine each other. For the two product densities $p,r$, use $\int p\log(p/r)\le\int(p-r)^2/r$ to obtain (8).

The same bound on densities implies for every $g\in\mathcal A$ and $h\ge1$
$$
      \|P^h(g-\pi g)\|_\infty\le
            2\eta(1-\eta)^{-1/2}\|g\|_{L^2(\pi)} .                       \tag{9}
$$
Compare the conditional and unconditional densities of the three products by Cauchy–Schwarz and use Markov contraction after one step. Also (6)–(7) bound each averaged soft link score $B_j(F)$ by $\varepsilon^2/[(2V-2)4(1-\varepsilon)^2]$ for $|F|\le1$. Restoring the excluded links in the weak-signal quadratic energy would give the full sum $\|P^k F\|_2^2-\|P^{k+1}F\|_2^2$, nonincreasing in $k$ by the spectral theorem.

Thus exact operator comparison for arbitrary terminal probes fails when the three handles are omitted, even after all tested links and true prefixes are averaged. The unbounded ratio gives no nonzero density in the limit. The excluded hard-pin information itself vanishes exponentially in $R/(1+\beta)$ for large such ratios. This leaves the hard-pin average in the space-first order, unselected vacuum uniqueness, a nontrivial total continuum match and the physical edge open.

[Finite controls](axis223.py) test the signs, endpoint changes, generator span, character estimate and a two-coordinate transfer where the whole weak comparison is explicit. These are diagnostics only. Related operator background is Flavio du Pin Calmon and coauthors, [Principal Inertia Components and Applications](https://arxiv.org/pdf/1704.00820), (4), Theorem 1 and proof, on conditional expectations and squared scores. Equations (6)–(7) use the explicit conditional laws here and require no finite-alphabet singular-value premise.

# PH49. When the Wilson action separates slow levels

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, phase49. Exploratory argument from [4e8129e4](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d). Same family, no independent check. No measured input.

There are two different conclusions. At the prescribed coupling a difference of scalar cell energies forces a pressure cusp at a specified resolution. If two isolated slow levels respond differently, a small **change of the isotropic coupling** can give a nontrivial unconditioned matched law with simple vacuum, conditional on bounded heat. This does not prove simplicity at the prescribed crossing. No Wilson heat upper or separation is established.

## 1. Exact pressure tests without clustering

Use [SP48](select48.md) with half trace, probability Haar, even spatial cube of side $n$, stationary time first, physical transfer $T_\beta$ on a fixed Haar space, actual Perron root $\lambda_\beta$, unit Perron vector $\Omega$, $R=T_\beta/\lambda_\beta$. Conjugate by $\Omega$ for stationary coordinates. For even $j$ let $F$ be the sum of $1-\operatorname{Re}U_p$ over a $j$-step slab with half spatial faces on both ends, divided by $b=12jn^3$. Thus $0\le F\le1$. Write
$$
 p(\beta)=\frac{\log\lambda_\beta}{12n^3},\quad
 A(z)=\lambda_\beta^{-j} T_{\beta+z/b}^{\,j},\quad K=A(0)=R^j.
$$
In stationary coordinates $A(z)$ inserts $e^{-zF}$ into the true slab kernel. Hence $\|A(z)-K\|\le e^{|z|}-1$ by pointwise domination, also for complex $z$. For real $z$ with positive new coupling the log top is $b[p(\beta+z/b)-p(\beta)]$. One has $-\beta\le p\le0$ by comparison with zero coupling and $-1\le p'=-E F\le0$.

Put $h=E[F\mid X_0]-EF$. Reversibility, simple top and twice differentiating the normalized eigenvector equation give
$$
 p''/b=\operatorname{Var}F+2\langle h,(1-K)^{-1}h\rangle,\qquad
 \int_0^\infty p''\,d\beta\le1.                                      \tag{1}
$$
Indeed $A'(0)1=-EF-h$, the perpendicular vector derivative is $-(1-K)^{-1}h$, and $\langle1,A''(0)1\rangle=E F^2$. The inverse excludes constants and is bounded at each cutoff. No infinite-volume derivative is taken.

For any slice event $C$ write $w=\pi(C)>0$, $u=P(X_0\in C,X_j\notin C)$, $e_C=E[F\mid X_0\in C]$. Cauchy with $1-K$ gives
$$
                w^2|e_C-EF|^2\le u\,p''/(2b).                        \tag{2}
$$
For a second event $D$ use the same notation with subscripts and put $v_C=u_C/w_C$, $v_D=u_D/w_D$. For $0<t<b\beta$ and $v_C,v_D<1$,
$$
 \frac{b}{t}\big[p(\beta+t/b)+p(\beta-t/b)-2p(\beta)\big]
 \ge |e_C-e_D|-v_C-v_D+\frac{\log[(1-v_C)(1-v_D)]}{t}.                 \tag{3}
$$
Test $A(\pm t)$ on the normalized indicators, assigning the negative exponent to the smaller energy. Each Rayleigh quotient is $1-v$ times a conditional exponential mean given both endpoints in that event. Jensen applies and deleting the escaping part shifts the mean by at most $v$. This uses the full ordinary transfer even for events outside the neutral quotient.

For the macroscopic SP48 cells $u\lesssim e^{-16a}$ by (4) there. Thus even an inverse-polynomial energy discrepancy forces exponentially large curvature and (3) detects it at $t=e^{-4a}$. At $p''/b\le e^{2L}$, $L=n/m$, all these mean errors are $O(e^{-7L}/w)$ since $a\ge L$. The exceptional set in **any** interval has absolute length at most $e^{-2L}/b$ by (1). It can contain a specified crossing. The same estimate up to $O(e^{-cL}/w)$ applies to the local scalar $\sum_{\mu<\nu}(1-\operatorname{Re}U_{\mu\nu}(x))/12$ at a fixed base in the slab. Average the translates, moving the conditioning slice with SP48 (4) and using SP48 (6) and its conditional-expectation estimate on each spatial translate. The endpoint half weights cause no error beyond those shifts. This controls even polynomial rescalings of this **mean** at the MC35 margins. It says nothing of general local means or uniform integrability.

## 2. Splitting a doublet at an arbitrary positive crossing

Now use [MC35 §4](matching35.md) with all its packet and comparison inputs, dyadic $m$, $n/m^2\to\infty$, $q_m(\beta_m)=q\in(0,q_*)$. Assume there $H_j=\operatorname{Tr}\Pi_0R^j\le M$, $j/m\sim C_*\log L$. Work on the flat-neutral space, which contains the top and the predictions of contractible local marks. For $|z|\le1$, the neutral heat at $\beta+z/b$ for **real** $z$ is at most $e^{2|z|}H_j$. The eight twisted trace integrals are positive and change by factors between $e^{-|z|}$ and $e^{|z|}$, as does $\lambda^j$. The same argument preserves a separate [PC46 (2)](compact46.md) upper at a box and period of order $m$ since its slab volume is smaller. All comparisons within the new trajectory use its one new coupling and actual Perron root.

Set $\mathcal V_0=L^{4/3}/\log L$. Suppose $e^{-o(\mathcal V_0)}\le g\le e^{-L}$, meaning $\log(1/g)=o(\mathcal V_0)$, and the top cluster $P$ of $K$ has eigenvalues in $[1-d,1]$, $d\le g^{100}$, all others at most $1-g$. Such a window always exists by trying $g_i=\exp[-L\,200^i]$, $0\le i\le\lceil 2M\rceil$, since at most $2M$ levels exceed $1/2$. Rank one already suffices by [LW47](long47.md). Rank at most two is automatic if $\limsup H_j<3$.

**Doublet test.** In rank two let the eigenvalues of the actual action insertion $B=P A'(0)P$ on $P$ differ by $\sigma\ge g$. At **both** $\beta_m\pm g^5/b$ the relative second deficit $1-r^j$ is at least $g^6/2$ eventually. At least one sign gives $q_m\ge q/2-o(1)$.

To see this, write $Q=1-P$ and $z=\pm g^5$. By the min-max principle the first two eigenvalues of $A(z)$ stay within $O(d+|z|)$ of one and the rest stay below $1-g/2$. For either top eigenvector, its $Q$ component has norm $O(|z|/g)$ by its $Q$ equation. The normalized $P$ component solves the eigenvalue equation of $I_P+zB$ with residual $O(d+z^2/g)$, by $A(z)=K+zA'(0)+O(z^2)$. The residual is $o(|z|\sigma)$. The two projected vectors are asymptotically orthogonal so correspond to different slope eigenvectors up to $o(1)$ in norm and choice of sign. Divide the resulting splitting by $1+O(|z|)$ for the actual normalization. The two perturbed Perron vectors approach opposite members of this orthonormal pair.

The [MC35 (9)](matching35.md) reflected insertion on the slab $[-5m,5m]$, normalized by $\lambda^{10m}$, is $J=K_D^*K_D\ge0$ with half-slab normalization inside $K_D$. It has norm at most four by $|D|\le2$ and domination. Its change is $o(1)$ in Haar operator norm. Indeed the action tilt and root factors cost $O(|z|m/j)$, and the change of the $\sqrt\beta$ multiplier costs $O(m^2|z|/(b\sqrt\beta))$ in the bounded sine readings by summing their absolute packet weights. Thus the sum of the two new means equals $\operatorname{Tr}(P J P)+o(1)\ge\langle\Omega,J\Omega\rangle+o(1)=q+o(1)$. This avoids assuming continuity of the moving Perron vector uniformly in the cutoff.

A sufficient trigger is a macroscopic event with $u\le g^{16}$ and $|e_C-EF|\ge e^{-o(L)}$. Project $1_C$ onto the neutral space, then discard its part outside $P$, of norm at most $\sqrt{u/g}$ by the spectral theorem. Since $h$ is neutral, (2)'s left square root is then at most $\sigma+\sqrt{u/g}$, using $(B-\langle\Omega,B\Omega\rangle)\Omega=-Ph$ in stationary coordinates. For a pair use the larger deviation. If using SP48 cells, take the same or a deeper scale for the crossing probability. Its grid proof (2)–(4) works starting at $a=\log(1/g)$ instead of $L$ on the full transfer, with $a$ multiplied by at most a fixed factor, or start at twice that value to absorb constants. The wait still has logarithm $o(\mathcal V_0)$.

On the sign retaining the signal, $-\log(1-r^j)=o(\mathcal V_0)$. LW47 gives, on the indicated matched strongly continuous completion of buffered bounded local words including MC35's $W$, a simple vacuum and
$$
 \|e^{-(w+\tau)H}v\|\le e^{-3\tau/C_*}\|e^{-wH}v\|,\quad v\perp1,\quad w\ge0,\quad\tau>0.
$$
Take subsequences for fixed-time Grams as there. The deterministic translation bound on $W$ remains valid, and its time difference has zero mean and positive limiting reflected norm. These are unconditioned Wilson laws. The previous coupling need not have the same limit. The conclusion concerns every vector of that completion, with no claim of Yang–Mills identification or coverage beyond it.

## 3. Higher response and the residual ambiguity

For this part choose the **last** crossing of $q$ on $[0,B_m]$, where $B_m/(m^4\log^4(2m))\to\infty$, and assume bounded heat there. MC35 gives $q_m(B_m)\to q_*>q$ and every crossing sequence is $O(m^4\log^4(2m))$ by the same high-end contradiction. Hence $B_m-\beta_m>1$ eventually. By continuity
$$
 I=[\beta_m,\beta_m+e^{-L/2}/b]\quad\text{has}\quad q_m(\beta)\ge q\quad(\beta\in I).
$$
No such width follows at a first crossing. All of $I$ retains the heat bound up to $1+o(1)$. In (2) the high-curvature exception has relative length at most $e^{-3L/2}$ here.

Let $s=\lfloor\log L\rfloor$, $D_0=\lceil4M\rceil$, $g_i=\exp[-L(200s)^i]$ for $0\le i\le D_0$. At each $\beta\in I$ at least one $g=g_i$ works in §2 with $d=g^{100s}$, by disjoint deficit intervals and the rank bound. Even $100s\log(1/g)=o(\mathcal V_0)$. All definitions of $A$ are now centered at the point being tested.

Continue this rank $k$ projection to $P(z)$ by the circle $|\zeta-1|=g/2$. For $f(x)=x$ or $\log x$, take the corresponding compressed functional calculus $S_f(z)$ on this contour, zero on the complementary spectral space. Set
$$
 D_f(z)=S_f(z)-k^{-1}\operatorname{Tr}(S_f(z))P(z).
$$
These are centered operators on the fixed Haar space. They do not require labelling individual eigenvalue branches. Two conclusions follow.

* **At the last crossing itself**, in rank two, if either $\|D_f^{(r)}(0)\|>g^{6s}$ for some $1\le r\le s$, some $0\le z\le g^4$ gives $1-r_{\rm neutral}^j>g^{100s}$ at $\beta_m+z/b$. Hence the nontrivial conclusion of §2 holds there, now with $q_m\ge q$.
* **Throughout $I$**, outside relative length $O_M(e^{-L})$, any working scale satisfies
$$
                 \max_{f,\,0\le r\le s}\|D_f^{(r)}(0)\|\le g^{6s}.       \tag{4}
$$
  Even replacing differentiation in $z$ by differentiation in the physical coupling parameter costs only $b^s=g^{-o(s)}$, since $m\le L$ eventually. Thus either rank one suffices, or there is a full near-top subspace which has nearly scalar response through this order. This controls **compressed** responses including on hidden directions. It does not bound derivatives of arbitrarily chosen individual eigenvalues through a much smaller internal splitting.

Here is the interpolation proof. On $|z|\le g/64$ the resolvent on the circle has norm $\le3/g$ by the Neumann series. Thus $P,S_f,D_f$ are analytic with bounded norms, using the fixed finite rank in the trace. For real $|z|\le g^4$ the rank $k$ cluster continues as the top $k$ by the min-max principle. Whenever its relative width is $\le d$, $\|D_f(z)\|\le4d$ by the scalar spectral theorem and the bounded change of top.

On an interval of length $h\in[g^4/2,g^4]$ in scaled coupling containing zero, suppose this width bound holds on a subset of measure at least $\rho h$, $\rho=e^{-L}$. Approximate $D_f$ at zero by its Taylor polynomial of degree $N=8s$. The uniform remainder is $O((64g^3)^{N+1})\le g^{22s}$. In the coordinate $z/h$ choose $N+1$ points in the subset separated by $\rho/(4(N+1))$, greedily deleting intervals of twice this length. Every Lagrange coefficient sum at a given degree is at most $(N+1)(8(N+1)/\rho)^N\le g^{-9s}$, since the points have modulus at most one. Recovering derivatives costs at most $s!h^{-s}\le g^{-5s}$. This proves (4) with slack. The first conclusion follows by contradiction on $[0,g^4]$.

For the second conclusion partition $I$ in the coordinate $b\beta$ separately at each scale into equal bins of lengths in the stated range. For each possible $k$ discard from each bin the subset where that scale and rank work **only if** this subset occupies less than $\rho$ of the bin. The union of discarded subsets has the asserted relative size. Center at any remaining tested point. Its good subset in that bin supplies precisely the interpolation points, since the top $k$ stays within the contour there.

In particular (4) implies scalarity to $O(g^{6s})$ on $P$ of $B$ and of
$$
 P A''(0)P +2P A'(0)Q(I_Q-QKQ)^{-1}Q A'(0)P.                         \tag{5}
$$
Indeed differentiate $D_x=P(z)(A(z)-a(z))$, $a=k^{-1}\operatorname{Tr} S_x$, and compress at zero. The first derivative uses $PP'P=0$. The second gives (5) minus $a''P$ up to $O(d/g^2)$ since $\|P''\|=O(g^{-2})$, $\|(K-a)P\|\le d$, and differentiating $[A,P(z)]=0$ gives $PP'Q=PA'Q(I_Q-QKQ)^{-1}+O(d/g^2)$. Omitting the excursions outside the cluster changes the test. At the last crossing a nonscalar part of (5) larger than $2g^{6s}$ in distance to scalars would therefore trigger the rank-two result.

## 4. Failure tests and next calculation

For a reversible sign with second eigenvalue $1-\delta$, probabilities $(1-p,p)$, and edge energy $(x+y)/2$ on $x,y\in\{0,1\}$, the dimensionless pressure curvature is $p(1-p)(2-\delta)/\delta$. The resolvent part of (2) is saturated. The two signs of a tilt much larger than $\delta$ prepare opposite limits, even at bias. By contrast a scalar factor $e^{-z/2}$ multiplying a slow sign transfer leaves all centered log derivatives of positive order zero. Taking $\delta=e^{-L^2}$ leaves two visible zero directions if the sign is read at fixed nonzero weights. Observing only an independent gapped system hides it. Sending $p\to0$ erases the centered overlap of every bounded sign reading without erasing the level. A three-level control with slopes $-1,-1/2,0$ and signal only on the middle level defeats the two-extrema trace argument. For example sandwich $(1-\delta)I+\delta\mathbf1\mathbf1^*/3$ by the half-tilt diagonal and take the middle projection. At zero the signal is $1/3$, but it vanishes in both limits $\delta/|z|\to0$, $z\to0$.

These controls lie outside Wilson theory. At $j/m=4\log L$ the $L^3$ independent unit-energy bits have log heat below $1/L$ for integer $L$. The massless Bose gas without zero momentum already contributes $\gtrsim(L/\log L)^3$ to log heat on the cube of positive momentum indices with $|2\pi k/L|j/m\le1$. [Pure Python checks](phase49.py) · [output](PHASE49.txt). Exact fractions and uncertified decimal and floating-point comparisons.

Next evaluate (5) on the neutral doublet with two actual slab action insertions and the geometric sum on $Q$. A truncation after $N$ powers costs at most $2e^{-Ng}/g$ in operator norm. This includes the hidden directions. Degenerate response does not imply agreement on other local words. In particular these arguments do not decide whether the unshifted Wilson limit has one vacuum.

Search on main for “Wilson vacuum phase pressure”, “Wilson metastability susceptibility” and “Yang-Mills plaquette pressure” returned no hits. The open PR search included the hard-constraint draft and the ym4d open gate. The working record [coarse18](coarse18.md) concerns action susceptibility windows. Here the exponential scale comes from the actual slow transfer and includes the finite-cluster comparison. Adrian Dietlein and Alexander Elgart, [§3, Lemmas 3.1–3.4](https://arxiv.org/pdf/1712.03925#page=11), especially (3.10)–(3.19) and (3.31)–(3.32), center a cluster before differentiation and use analytic control of its discriminant. Their independent local potentials and a witnessed separated configuration are unavailable. The one-variable interpolation above uses neither. Hao Shen, [Theorem 1.2 and §6, (6.4)](https://arxiv.org/pdf/2611.39042#page=15), obtains uniqueness by a boundary comparison using small unpaired couplings. Isotropic diverging coupling fails that hypothesis. Neither source is a premise.

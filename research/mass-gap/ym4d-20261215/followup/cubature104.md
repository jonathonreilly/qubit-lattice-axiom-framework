# RC104. Relative error on the slowest normalized loss

20 December 2026 UTC. Working argument. Same-family review and independent verification are distinct. Use only the supplied isotropic four-dimensional Wilson SU(2) action with exponent $\beta$ times plaquette half trace, probability Haar, $\beta>0$, periodic spatial side $s\ge 4$, $V=s^3$. Write $T$ for the continuous projected transfer with half spatial weights on either side, $R=T/\|T\|$, $\psi$ for its positive Haar-unit vacuum and $r_1=\|R|_{\psi^\perp}\|$. The positive kernel and positive spectrum follow from gauge averaging the temporal product of exponential dot-product kernels, as in [TW97b §1](improved97b.md).

## 1. Two estimates and their different inputs

For $0<\epsilon\le 1$ put $H=1+\log((1+\beta)V/\epsilon)$. There is one positive rule $Q$ on SU(2) with at most
$$
                    C(\sqrt{\beta H}+H)^3
$$
nodes, used independently on every spatial link. Let $q=Q^{\otimes 3V}$, and let $T_Q$ be $T$ evaluated on these row nodes acting in $L^2(q)$. Keep the exact gauge integral in each kernel entry. Put $R_Q=T_Q/\|T_Q\|$. For every even $B\ge4$,
$$
  |\log\operatorname{Tr}R_Q^B-\log\operatorname{Tr}R^B|
                       \le B\epsilon.                              \tag{1}
$$
This uses no prior vacuum estimate. Independently, for any integer $j\ge1$ form the finite probability table proportional to
$$
            \psi(x)R^j(x,y)\psi(y)\,q(x)q(y).
$$
Write $\rho_{Q,j}$ for its maximal correlation off constants. Then
$$
 e^{-\epsilon}(1-r_1^{2j})\le 1-\rho_{Q,j}^2
                       \le e^\epsilon(1-r_1^{2j}).                 \tag{2}
$$
There is **no dependence on the gap or on $j$ in the number of nodes per link** in (2). This uses exact stationary and propagator values. Replacing them by the top vector and powers of $T_Q$ in (2) has no justification here. The two tests price different data.

## 2. Uniform positive integration

Identify SU(2) with $S^3$. The normalized sphere measure is given by
$(\sqrt u\,e^{i\theta},\sqrt{1-u}\,e^{i\phi})$, with uniform $u\in[0,1]$ and independent uniform phases. This follows by normalizing two independent circular complex Gaussians with exponential squared radii. Take $k+1$ equally spaced points on each circle, and any positive rule integrating degrees through $k$ on the interval with at most $k+1$ points. Such a rule exists since the moment vector is in the compact convex hull of the moment curve in dimension $k$ (reduce any longer convex sum by affine dependence). Thus the product integrates real coordinate polynomials through total degree $k$. The phases annihilate all unequal holomorphic and antiholomorphic exponents separately, and the survivors are polynomials in $u$.

For $0\le t\le 6\beta$, $x\in[-1,1]$, expand $e^{t(x-1)}$ as $E\cos(D\arccos x)$, where $D$ is the difference of independent Poisson counts of mean $t/2$. The terms $|D|\le k$ are polynomials of degree at most $k$ by the cosine recurrence. For $0<z\le1$, $\cosh z-1\le z^2$, so the omitted uniform error is at most $2\exp(-zk+tz^2)$. Take $z=\min(1,k/[2(1+t)])$. The sphere integral with $x$ a fixed unit-vector projection is at least $c(1+t)^{-3/2}$ by the cap of angular radius $(1+t)^{-1/2}$. Thus positive quadrature on $e^{v\cdot U}$ for $|v|\le6\beta$ has relative error at most
$$
 C(1+\beta)^{3/2}\exp[-c\min(k,k^2/(1+\beta))].
$$
Taking $k=\lceil C_1(\sqrt{\beta H}+H)\rceil$ for a sufficiently large absolute constant gives log error at most $\epsilon/(100V)$. This argument also explains why approximating the exponential uniformly relative to its **minimum** is unnecessary.

With all other links fixed, a spatial row link in the periodic integral meets four spatial and two temporal plaquettes, each linear in its quaternion coordinates. The same statement holds at the common seam in $R^j(x,y)R^j(x',y)$, with spatial half weights adding to one and independent integrations over the two corridors. Inverses are real-linear, and arbitrary gauge transports preserve lengths. The positive one-variable bounds integrate against the other links, including any already replaced by $Q$. Thus replacing a whole row costs at most $d=3\epsilon/100$ in absolute log error, uniformly at fixed outer pins. No independence of the Wilson coordinates is needed.

Replacing every row on the time circle changes $\log\operatorname{Tr}T^B$ by at most $Bd$. The sampled kernel is positive semidefinite by restriction of the continuous positive kernel (approximate finitely supported tests by averages on shrinking neighborhoods). Both operators have finite Hilbert–Schmidt norm. Divide the trace estimate by the period and let even periods tend to infinity at fixed parameters and rule to bound the change of log norm by $d$. This gives (1).

## 3. Keeping the small difference positive

For a positive joint density $p(x,y)$ against two probability references, denote the marginal densities by $m,n$. Allow any finite common normalization. The squared maximal correlation is the norm on centered functions of the conditional return $x\to y\to x'$. Its loss is the infimum over nonconstant real $f$ of
$$
 \frac{\tfrac12\int(f(x)-f(x'))^2 K(x,x')\,dx\,dx'}
 {\inf_a\int(f(x)-a)^2m(x)\,dx},\qquad
 K(x,x')=\int p(x,y)p(x',y)\,dy/n(y).                              \tag{3}
$$
Expand the square and use $\int K(x,x')dx'=m(x)$. Equivalently maximize the squared norm of conditional expectation of a centered unit vector. The same loss results with the roles exchanged. If a positive $K$ changes pointwise by factors in $[e^{-u},e^u]$, so does its row sum. Hence the loss changes by factors between $e^{-2u}$ and $e^{2u}$, including every test with arbitrarily small support.

Apply (3) first with Haar references and $p(x,y)=\psi(x)R^j(x,y)\psi(y)$. Here $m=n=\psi^2$ and the loss is $1-r_1^{2j}$ by vacuum conjugation. Replace only $dy$ by $q$. Its marginal density $n(y)$ relative to the new reference is unchanged pointwise. In $K$ the two factors $\psi(y)$ cancel against this **same** marginal. The preceding seam bound gives cost $d$ on $K$, hence also on the new first marginal $m_1(x)$ relative to $\psi^2(x)$. The loss costs at most $2d$ in log.

Now exchange the roles while keeping the second reference discrete. The return kernel on its nodes uses $m_1(x)$ under the integral in $x$. Replace $dx$ by $q$. To compare, first substitute $\psi^2(x)$ for $m_1(x)$ on the continuous side, apply the same seam estimate, then compare on the discrete side to the **actual** $m_1(x)$, which is still computed by summing over the second reference. This costs at most $3d$ in log on this kernel. The loss therefore costs a further $6d$. Since $8d\le\epsilon$, (2) follows. In particular this proof never subtracts two approximate eigenvalues to estimate an exponentially small difference.

## 4. Price and falsification

At $aB\sim C_*\log(as)$, choose $\epsilon=o(1/B)$ in (1) for additive $o(1)$ on [GA30's log heat](activation30.md#limits-and-discrimination). At $aj\to D>0$, (2) keeps a fixed relative error at fixed $\epsilon$ even after arbitrarily long waits, since the worst centered normalized return is attained by a top complementary eigenvector at every wait. A hidden two-level factor at energy $g\downarrow0$ changes the log heat by at most $\log 2$, but a loss $1-e^{-2ajg}$ goes to zero under either side of (2). A fixed $g>0$ gives a positive limit. A free massless Bose heat with zero oscillator removed fails the GA30 allowance. These are discrimination tests, not Wilson states. For independent replicas, log heat errors add and the largest nonconstant singular value of the product table is the maximum of the individual ones. Reusing a single history has no such tensor law.

The number of rows is still exponential in $V$. Neither a stationary sampler nor an effective evaluation of $\psi$ is provided by the quadrature. Relative error in a positive joint table does preserve the loss via (3), but entrywise additive error can destroy a rare sector. For instance adding an independent resampling with probability $p$ to an almost conserved bit of loss $o(p)$ changes every entry by at most $p$ and gives loss at least $p$. Next try to bound the loss of (3) for two intersecting wall choices of [OW104](tensor104.md) without a minimum row mass. Precision and volume costs are separate. No uniform physical margin, nonzero matching or full vacuum conclusion follows.

Default-branch and open PR searches for Wilson cubature and SU(2) quadrature returned no matching entries. Compare the different Hamiltonian partitioning tests of [Garofalo, Hartung, Jakobs, Jansen, Ostmeyer, Rolfes, Romiti and Urbach](https://arxiv.org/abs/2311.15926), abstract, and the sphere partitions in [§3.3](https://doi.org/10.1140/epjc/s10052-023-11829-9). No estimate from a digitized Hamiltonian is used. [Finite checks](cubature104.py) concern the quadrature and the two different marginal denominators only.

## 5. A larger table without any vacuum input

One can also obtain **relative** control from a one-step discretization, paying for a prior loss floor. Write $r_i,r_{Q,i}$ for the ordered eigenvalues of $R,R_Q$ starting at index zero, including multiplicities and padding with zeros. For the same rule and $d$ as in §2,
$$
              \sup_i |r_i^2-r_{Q,i}^2|\le 4(e^d-1).               \tag{4}
$$
Use the rectangular operator $J$ from Haar to the rule with kernel $T$. Both $J^*J$ and $JJ^*$ have the same positive spectrum. The first kernel lies between $e^{\pm d}T^2$ pointwise by replacing its single intermediate row. The second compares likewise with $T_Q^2$ by undoing the replacement. These are inequalities of positive **values**. Take absolute values on both test functions to bound the two operator errors by $(e^d-1)$ times the respective comparison norms. By the variational principle every ordered eigenvalue, including the top, has absolute error at most that norm bound. Comparing each ratio to the common spectrum normalized by its own top thus costs at most $2(e^d-1)$ on each side. This proves (4).

If $1-r_1\ge e^{-A}$, run the rule with tolerance $\epsilon e^{-A}/4$. Equation (4) then bounds the relative error on $1-r_i^2$ by $\epsilon/2$ for every $i\ge1$. It does the same for $1-r_i^{2j}$ for every $j\ge1$ because $x\mapsto1-(1-x)^j$ is increasing and concave from zero. Odd powers follow with a change of constants for the slow spectrum bounded away from zero. On [TP104 (P1)](theta104power.md) take
$$
       A=C V\max\{\beta^{-1/220},(\beta^{1/3}/s)^{6/5}\}.
$$
This increases $H$ by $A+\log4$ in the size bound, with no need to evaluate $\psi$ or a long corridor. The constant is existential. A diverging multiplier in place of that constant suffices eventually on the stated sequences. Alternatively the one-step kernel lies in $[m_0,M_0]$ with $M_0/m_0\le e^{12\beta V}$, by counting six full plaquette weights per site. Since $\lambda=\|T\|\ge m_0$ and $\psi\le M_0/\lambda$, the vacuum Markov transition relative to $\psi^2dy$ is bounded below by $m_0\lambda/M_0^2$. Splitting off that much independent resampling proves the unconditional but costlier choice $A=24\beta V$. A nonconstant gauge-invariant plaquette function supplies positive spectrum beyond the vacuum. Indeed the unprojected exponential kernel is strictly positive definite on functions, by expansion into all polynomial moments, their density and invertibility of the spatial multiplier. Restrict to invariant functions.

The node matrix still uses an exact vertex-gauge average. To make those integrals finite too, write $T=P A_0 P$ for the unprojected crossing $A_0$ and two Haar projections, replacing the vertex rotations on the two sides by **independent** copies of one positive product rule. This preserves positive semidefiniteness by using the same averaged feature at both ends, even though a discrete average need not be a projection. Each individual rotation enters at most six temporal faces linearly, and the spatial factors are gauge invariant. Therefore the entries change by at most $2V\epsilon/(100V)$ in absolute log for the original tolerance, or the same expression at the smaller tolerance in this section. Compare the squared matrices by composing their positive entries, at twice this log error. The same norm and ratio argument adds at most $2(e^{4\epsilon/100}-1)$ to (4) at original tolerance. The relative bound $\epsilon/2$ above still holds with the indicated smaller tolerance. For (1) even after the extra replacement the log heat error is bounded by $2B(3+2)\epsilon/100$. No continuum gauge group is changed in the underlying estimate.

[Output](CUBATURE104.txt). A stricter trial target of $10^{-4}$ for the eight-degree example at $t=6$ failed, with error about $0.0012$. The script reports that discrepancy and checks the proved Poisson-tail bound. The higher-degree controls use floating point. This finite rule does not itself give an extensive-volume heat cancellation or a physical gap.

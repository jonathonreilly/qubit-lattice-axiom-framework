# BP159i. A common bulk correction and the two balanced Wilson pressures

22 December 2026 UTC. OpenAI Codex. Working proof using [PG159i](patch159i.md), [FI159i](integral159i.md), [CT158i](torus158i.md) and [CW158i](cubic158i.md). No independent check. We use probability Haar and the positive-face action of CT throughout.

## 1. Statement

Write $V$ for the four-volume in lattice sites, $N$ for the longest side, $D$ for the primed scalar determinant of CT, $J=\log\beta$ and $c_\beta=(2\pi/\beta)^{3/2}/(2\pi^2)$. There is a real constant $\kappa$ given by (3) below such that for each fixed $\epsilon,b>0$ and $\beta\to\infty$,
$$
 \boxed{\displaystyle
 P(n)=(1+o(1))\exp(\kappa V/\beta)\,
       c_\beta^{3(V-1)} V^{3/2}D^{-3}\frac{J}{8\pi^2\beta^3} }         \tag{1}
$$
uniformly on integer sides $n_i\ge4$ of aspect at most $J^b$ with $\beta\ge N^{3+\epsilon}$. In particular the exponential correction cancels in volume-balanced products at the **same coupling**, even when $V/\beta$ diverges. No nonzero value or sign of $\kappa$ is required. The powers in (1) are insufficient for logarithmic growth of $\beta$ in the side.

Take $0<d<\min(1/12,1/3-1/(3+\epsilon))$. For $N<\beta^{1/4-d/8}$ the result follows from CW (1) and $V/\beta=o(1)$. Use PG and FI for the remaining interval.

## 2. Kernel estimates and the coefficient

Use the notation of FI, in particular the Gaussian $W$ at angles $a$, with covariance $\Gamma$. In the **link output basis** write the differential defining $j(a,Y)$, multiplied on the right by its inverse at $Y=0$, as
$I+D_1(Y)+D_2(Y)+\cdots$.
Thus $J_2=\operatorname{tr}(D_2-D_1^2/2)$. In this paragraph $D_l$ refers only to this differential. One row of $D_l$ at link $e$ is a finite sum of products of degree $l$ in $Y_e$ times a translation-invariant row kernel $R$ (including any one-step shift). Indeed in left increments the changing columns are the adjoint rotation of the shifted vertex potential, the rotation of the constant tangent and the left exponential derivative on the co-closed variation. The three inputs here are recovered by the fixed zero-field inverse from an arbitrary output. Constant vertex rotations are already removed as in CT (6). This description includes the constant link column, whose recovery is the spatially constant Fourier mode. All constant coefficients are bounded and differ from their values at $q_i=1$ by $O(P_0/N)$. We can absorb such matrices into $R$.

For each of these row kernels and the covariance, let the subscript $\infty$ mean the inverse Fourier **integral** at identity links, using the nonzero-frequency symbols and normalized Lebesgue measure on $[-\pi,\pi]^4$. For $K=\Gamma,R$ respectively set $l=2,1$. In least absolute representatives,
$$
 \begin{aligned}
 |K(x)|+|K_\infty(x)|&\le P_0(1+|x|)^{-4+l},\\
 \sup_x |K(x)-K_\infty(x)|&\le P_0/N .                              \tag{2}
 \end{aligned}
$$
The infinite kernels alone obey the first estimate on all of $\mathbb Z^4$ with an absolute constant. We include details because a volume error in replacing the Gaussian means would survive the subtraction.

At nonzero frequency write $u_i=e^{ip_i}-1$. The orthogonal projection onto the ordinary co-closed slice is $I-uu^*/|u|^2$ on each color. The inverse vertex column uses $(d^*D_q)^{-1}d^*$ up to sign, followed for the slice by subtraction of the resulting gauge vector. For $\Gamma$ invert the Gram of $L_q/|u|$ on that projected space and divide by $|u|^2$. This can be done on the full block by adding identity on the orthogonal complement and projecting afterwards. The normalized inverses are bounded by $P_0$ by CT §2 and the commuting approximation on PG. These formulas give symbol size $P_0|u|^{-l}$ and difference from the identity-link symbol at most $P_0/(N|u|^{l+1})$ by the inverse difference formula and $|q_i-1|\le P_0/N$. At zero the covariance vanishes and the constant tangent multiplier is bounded. Summing the differences divided by $V$ costs $P_0/N$ by shell counting, since $l+1<4$.

For the decay use the smooth shell proof of [BG158i §2](gauge158i.md). On shells $|u|\asymp t\ge C/\min n_i$ the normalized symbols are perturbations of the identity-link symbols with bounded inverses, taking $C$ large. Their unnormalized derivatives through order six cost $P_0 t^{-l-j}$ at order $j$, by the displayed projection and inverse formulas. The kernel bound per shell is $P_0 t^{4-l}(1+t|x|)^{-6}$ by finite differences in frequency. The lower frequencies together cost $P_0 N^{l-4}$ by counting. The same bounds apply to the identity-link integrals by ordinary integration by parts. For the uniform grid-to-integral comparison at identity, on each high shell sum the infinite Fourier coefficients over nonzero period images of $x$. This is exact by absolute convergence of the smooth shell Fourier series. The image sum costs at most $C t^{4-l}(t\min n_i)^{-6}$ since the representatives are least absolute. The low integral costs $P_0 N^{l-4}$ too. This proves (2). Bounded shifts cause no change, either by including them in the symbols or using a slightly enlarged representative range for the tail estimate.

Define, with $E_0$ denoting the Gaussian at identity on a periodic cube of side $l$ and with $\lambda C=\langle F_1,F_2\rangle$ independent of $\lambda$,
$$
 \kappa=\lim_{l\to\infty}\frac1{l^4} E_0
       \left[J_2(W)-A_4(W)+\tfrac12\langle F_1,F_2\rangle^2\right].    \tag{3}
$$
For the fields on **every** torus and background of PG, this same expectation divided by its own $V$ differs from $\kappa$ by $O(P_0/N)$. To verify both existence and this estimate, use the Gaussian pairing rule obtained by differentiating the centered Gaussian moment generating function.

* The local fourth degree term per site uses only a fixed number of neighboring covariances. The single trace of $D_2$ uses just local second moments and fixed row kernel entries. The error in each is $O(P_0/N)$ by (2).
* The double trace expression $\operatorname{tr}(D_1^2)$ per site sums products of two $R$ kernels and one $\Gamma$ over relative displacements, with finitely many matrix labels. Their infinite products decay at least as $(1+|x|)^{-8}$. Replacing any one factor by its uniform error costs $O(P_0/N)$ in the sum since the two remaining factors have combined decay exponent at least five. The infinite tail outside the representatives is $O(P_0/N^4)$.
* The cubic square per site sums products of three covariances. All terms with an internal pairing in each cubic vanish **after summing**. Contracting any two slots in the total trilinear form leaves a translation-invariant linear form on mean-zero fields, hence zero. Only the six cross pairings are needed in an ordered expansion. Their infinite products decay at least as $(1+|x|)^{-6}$. Two remaining factors cost at most $P_0(1+\log N)$ in the finite sum when the third is replaced by its uniform error. The omitted tail costs $O(P_0/N^2)$. The local stencil coefficients in $F_j$ differ by $O(P_0/N)$ from those at identity.

Thus the common limit equals the sum of these absolutely convergent infinite expressions. By (1) of FI the error induced in the log is $O(P_0 N^3/\beta)=o(1)$. Also each component of $E F_2$ is $O(P_0/N)$. At identity the expected two quadratic path terms agree by interchange of the axes on the infinite grid. Apply the local covariance estimate once more. Consequently
$$
                      |E B|\le P_0 T N/\lambda=o(1)T.                \tag{4}
$$
This last term cannot be replaced by an absolute estimate on individual configurations.

## 3. The remaining determinant

Let $\mathcal K(a)$ denote $K(a)$ in CT §3. Its log Hessian bound $P_0N^2$ there would cost $P_0N^2 T/\lambda$ and is too large. Instead,
$$
       |\log\mathcal K(a)-\log\mathcal K(a^c)|
                         \le P_0 N T/\lambda=o(1)T ,                 \tag{5}
$$
where $a^c$ is projection on the longest axis as in CT. Indeed the third derivative of the log determinant along the two segments from zero to $a^c$ and from $a^c$ to $a$ has full trilinear norm at most $P_0 N$. Differentiate the normalized blocks of CT §3 once further. The derivative of order $j=1,2,3$ of each normalized column costs at most $P_0/(N|u|)^j$ because each angle derivative of a link exponential costs $O(P_0/N)$ and there is at most one inverse $|u|$ per column. Use the Gram determinant derivative, the bounded normalized inverses along both segments and $\sum_{p\ne0}|u|^{-3}\le P_0N^4$. At zero the Hessian is bounded by $P_0$. Indeed by common color invariance each color block between any pair of axes is scalar. Testing variations along one common color therefore bounds the full Hessian, by CT (10) and polarization. Integrating the third derivative now gives a bound $P_0 N$ everywhere needed. The derivative at $a^c$ in the discarded direction vanishes by a half-turn. Taylor and $|a-a^c|^2\le P_0 T/\lambda$ prove (5), including zero angles.

Insert FI (1), (3)–(5) above into CT (6) with the upper and lower domains of PG. Factor out $\exp(\kappa V/\beta)$ before estimating the remaining integral. Up to multiplicative $1+o(1)$ and an $o(1)$ relative change in the coefficient of $T^2$, both bounds now use the commuting determinant and $e^{-T^2/2}$. The common angular integral is the one in CT §5 with $Q=T^2/2$. Uniformity at aspect $J^b$ follows directly by taking the inner radius $\beta^{1/4}e^{-\sqrt J}$ as in CT and using [WS158i (1)](spectrum158i.md) for the upper bound outside it. More explicitly, WS bounds the commuting factor uniformly even when the aspect grows. On the inner region CT (10) makes the factor $1+o(1)$ and the cosines there are also $1+o(1)$. The logarithmic width of the remaining annulus is $O(\sqrt J+\log J)=o(J)$. The $T\ge U_0$ deletion on the inner region is negligible by extracting $e^{-cU_0^2}$ against a rescaled CT (12). Rescaling the quartic by $1+o(1)$ preserves its leading coefficient by dilation. Including the signs and pinning gives exactly (1).

## 4. What survives the subtraction

Keep [145 (1)](sources145.md), in particular $4\mid s$, $8\mid B$, $8\le B\le s/3$, $A=P(B,s)P((2r-1)B,s)/P(rB,s)^2$, $r=\lfloor s/B\rfloor$ and $G=P(s/2,s)P(s/2,3s)/P(s,s)^2$. Then

* As $s\to\infty$ with $\beta\ge s^{3+\epsilon}$ the shape logarithm tends to [BR158i (3)](ratios158i.md), with no condition on $B$ beyond the definition.
* As $B,s/B\to\infty$ with $\beta\ge B^{3+\epsilon}$,
$$
                      \log A\sim (\pi^2/15)(s/B)^3 .                \tag{6}
$$
There is no upper restriction on $s$ in this assertion.
* With $b_\beta$ of [AX158i §4](extend158i.md), the ordinary infinite-volume pressure per site obeys, for each $\delta>0$,
$$
 p_\infty=b_\beta+\kappa/\beta+O_\delta(\beta^{-4/3+\delta}).        \tag{7}
$$

For the first assertion use (1) on the three shapes with a smaller power margin, then BR §2. For the second, the finite corners of AX §4 now have the additional term $\kappa/\beta$ in the log per site. The proof of AX (4) propagates this **same** shift to the longer spectators and to the Perron pressure. Choose $M=\lceil B J^3\rceil$ in AX (6), which satisfies (1) at the required corners with a smaller margin. For $s\ge M$ the common term cancels. The short normalized log heat is $6s^3 I(B)+O(s^3J/M^3)$ and at both longer lengths the heat is $O(s^3 J/M^3)$ by monotonicity since $rB\ge M$. Here $I$ is AX's three-dimensional integral with $B^3 I(B)\to\pi^2/90$ by radial integration as in BR §1. For $s<M$ apply (1) directly to the three lengths and use BR (1)–(2), since their aspect is at most a fixed log power. This proves (6). For (7) take the sixteen four-dimensional corners of AX §4 at $M=\lfloor\beta^{1/3-d'}\rfloor$, $0<d'<\min(1/12,\delta/4)$. Their common shift leaves an error $O(J/M^4)$ per site, which survives extrapolation with a bounded multiplier.

On the mesh-first tests with $s=mL$ and $B/m$ tending to $C\log L$ for each fixed large $L$, the time upper of 145 (2) thus fails when $\beta\ge m^{3+\epsilon}$ eventually at each fixed $L$. To take these limits apply BR §1's fixed-aspect formula with (1) first, then let $L$ grow, using either limiting floor value. The leading growth is $(\pi^2/15)(L/(C\log L))^3$. This is an exclusion for a sufficient test. It does not imply gaplessness of a specified interacting theory, or estimate the same ratio when the running leaves this range.

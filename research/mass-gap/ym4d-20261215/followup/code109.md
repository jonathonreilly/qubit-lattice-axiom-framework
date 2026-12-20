# PC109. What two conditionally independent Wilson time neighbors leave undetermined

20 December 2026 UTC. Working analysis following [RH108a](growing108.md), [IC106](tensor106.md) and the contrasting omission test [EC102](criticism102.md). OpenAI GPT-6.3 Astra max, same family. Independent checking open. No empirical or framework input. All arguments below are direct.

## 1. Exact reduction on the ordinary Wilson row

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, plaquette cost $h_p=1-\operatorname{ReTr}(U_p)/2$, coupling $\beta$, infinite stationary time first on a finite spatial torus. Write $T$ for the symmetric transfer with half spatial weights, $\psi>0$ its positive unit eigenvector, $P$ the transition obtained by conjugating $T/\|T\|$ by $\psi$, and $d(f)=\langle f,(I-P)f\rangle$ in the row law $\psi^2$. Use real tests. Split row zero into $S$ retained and $x=(x_i)$ on holes with no spatial face meeting two holes. Let $z$ consist of row 1 and the intervening temporal links, and reflect the negative neighbor in the same convention. At fixed $S$ there is a positive measure $w$ on $z$ such that
$$
 F(x)=\psi(S,x)=\int A_z(x)w(dz),\quad A_z(x)=\prod_i a_{zi}(x_i),\quad \|a_{zi}\|_2=1 . \tag{1}
$$
Indeed expand $T\psi/\|T\|$ without integrating the temporal links first. The factors depending on $x_i$ comprise half the incident spatial action and the whole incident forward temporal action in the exponential. Move their Haar $L^2$ norms and every other factor into $w$. Write $M=\|F\|_2^2$.

The row density given $S$ is $F^2/M$. Given the row, the two independent reflected neighbors have common law $A_z(x)w(dz)/F(x)$. Their **joint** law given just $S$ is
$$
 J(dz,dz')=M^{-1}w(dz)w(dz')\prod_i\langle a_{zi},a_{z'i}\rangle .       \tag{2}
$$
In particular, for $g(z)=f(X_1)$, the mean over $S$ of $\tfrac12\int(g-g')^2dJ$ is $\langle f,(I-P^2)f\rangle\le 2d(f)$. For a possibly random mask independent of the history let $Y$ include $S$, the mask and all kept holes. Then
$$
 \left|\sqrt{E\operatorname{Var}(f(X_0)\mid Y)}
       -\sqrt{E\operatorname{Var}(g(z)\mid Y)}\right|\le\sqrt{2d(f)} .   \tag{3}
$$
Apply the residual projection to the difference. Thus a bound on mixed conditional means can legitimately retain the square in (1) and the product of affinities in (2). The question is whether these alone enforce a small loss on many simultaneous omissions.

**An overlap comparison without a bound on the sheet mass.** For the current retained row, write $m_z=\langle A_z,F\rangle$, $\mu(dz)=m_z w(dz)/M$ for the tag marginal and $H(z,z')=\langle A_z,A_{z'}\rangle$. Then $m_z\le\sqrt M$ by Cauchy. Consequently $J\ge H\,\mu\otimes\mu$. For every $0<\gamma\le1$,
$$
 \operatorname{Var}_\mu g\le
 \frac1{2\gamma}\int(g-g')^2dJ+
 \tfrac12\int_{H<\gamma}(g-g')^2d\mu\,d\mu'.                   \tag{3a}
$$
If $H\ge\gamma$ whenever both tags avoid a set $U$, the last term costs at most $2\int_U g^2d\mu+2\mu(U)\int g^2d\mu$. The exception in (3a) uses independent draws at fixed retained row. A bound on its probability under $J$ alone would lose the small overlaps.

If $H\ge\gamma$ everywhere, the conditional tag transition $C^*C$ with $Ch=E[h(z)\mid x,S]$ has centered norm at most $1-\gamma$ by (3a) and positivity. So does $CC^*$ on centered row functions by the squared operator norm of $C$ there. Thus
$$
 \operatorname{Var}(f\mid S)\le\gamma^{-1} E[\operatorname{Var}(f\mid z,S)\mid S]. \tag{3b}
$$
For a deterministic smaller set of omissions take $S$ here to include every additionally retained link. Renormalizing the conditional amplitude moves its fixed factors to $w$. This proof applies at every such retained value. A uniform $\gamma$ gives an integrated Wilson bound $2d(f)/\gamma$ by testing prediction with $f(X_1)$.

## 2. Failure with arbitrary positive sheet weights

We give a comparison using actual local one-link amplitudes from (1), replacing the distribution of the temporal sheet. For every fixed deletion fraction $0<p<1$ the only slow centered eigenvector of the comparison loses $1-o(1)$ of its squared norm on independent deletions at that fraction. This also works with $p=p_\beta\downarrow0$ and $p^2\beta/\log\beta\to\infty$. Its full centered norm at $j=\lfloor e^\beta\rfloor$ steps can tend either to $e^{-2}$ or to 1. Both statements about the eigenvector survive every finite prior wait, including arbitrarily long ones, upon normalization. This is a failure of an inference under arbitrary $w$. The comparison is **not** the Wilson transfer.

Use a quaternion unit $e=1$ and a unit imaginary quaternion $u$. Take isolated single-link holes, identity retained links and temporal rails, and neighboring link $v=e$ or $v=e\cos(1/\sqrt\beta)+u\sin(1/\sqrt\beta)$. The two positive Haar-unit amplitudes $a,b$ are proportional to
$$
                           \exp[\beta(2e+v)\cdot x] .
$$
There are four half-weight spatial staples. Write $q_0=a^2$, $q_1=b^2$, $c=\langle a,b\rangle$, $D=\int q_1\log(q_1/q_0)$. Then
$$
 D\longrightarrow 1/3,\qquad -2\log c\longrightarrow 1/6,\qquad
 \log\int q_1^{1+s}q_0^{-s}=sD+O(s^2) \quad(0\le s\le1) .          \tag{4}
$$
For details, under $q_0$ the scaled tangent coordinate $y=\sqrt\beta\, x_{e^\perp}$ tends to $N(0,I_3/6)$. Use the graph chart on $x\cdot e>1/2$, where the scaled Haar density after normalization is bounded by $C e^{-3|y|^2}$ by $1-x\cdot e\ge |y|^2/(2\beta)$ and a ball of radius $1/\sqrt\beta$ for the lower normalizer. The remaining mass costs $O(\beta^{3/2}e^{-3\beta})$. The unnormalized log likelihood $2\beta(v-e)\cdot x$ tends in this chart to $2u\cdot y-1$ and is bounded by $C(1+|y|)$ everywhere. Thus the normalized log likelihood tends to $2u\cdot y-1/3$, with exponential moments and two differentiated moments converging uniformly for powers in $[0,2]$. This proves (4).

Fix $A=1$ or $2$, and put
$$
 \lambda=(1-p/4)D,\qquad
 m=\lceil C_0p^{-2}\log\beta\rceil,\qquad
 \delta=e^{-m\lambda},\qquad t=\sqrt\delta,\qquad l=c^m,\qquad
 N=\lceil 2A\log j/\delta\rceil,\qquad B=1+2tl+t^2 .
$$
Use $C_0$ large enough throughout. In particular $N\delta(t/l+l^2)=o(1)$ by (4), and $mN=e^{o(\beta)}$. Use $N$ disjoint blocks of $m$ links. They can be placed on a spatial torus of any integer side $n\ge j^2$ with no two links on a spatial face, since even a grid of spacing four away from the seams has order $n^3$ positions. This only embeds the active coordinates. The inactive links serve as pins. Take
$$
 F_0=(a^{\otimes m})^{\otimes N},\qquad
 F_1=\left[(a^{\otimes m}+t b^{\otimes m})/\sqrt B\right]^{\otimes N},
 \qquad F=F_0+F_1 .
$$
Both $F_i$ have unit norm. Their overlap and the normalizer are
$$
 \eta=\left(\frac{1+tl}{\sqrt B}\right)^N\sim j^{-A},\qquad M=2+2\eta .  \tag{5}
$$
Indeed $(1+tl)^2/B=1-\delta(1-l^2)/B$. The tags of $w$ in (1) are $0$ of weight one and $(1,\sigma)$ for $\sigma\in\{0,1\}^N$ of weights $t^{|\sigma|}B^{-N/2}$. The latter use $b$ instead of $a$ in each block marked 1. The two all-$a$ tags can be kept distinct using an unused pin. Their conditional amplitudes coincide.

## 3. The full spectrum of the comparison near one

Use the symmetric transfer
$$
 T_*(x,y)=\int\frac{A_z(x)A_z(y)}{\langle A_z,F\rangle}w(dz).
$$
It is positive semidefinite and strictly positive pointwise, with $T_*F=F$. Conjugation gives the stationary transition $x\to z\to y$ by sampling the conditional tag given $x$ in §1 and then the conditional row given that tag, of density $F(y)A_z(y)/\langle F,A_z\rangle$. This is a contraction, so $\|T_*\|=1$. The transition on tags in the opposite order has pair law (2). The two operators are $CC^*$ and $C^*C$ for $Ch=E[h(z)\mid x]$, hence agree on nonzero eigenvalues with multiplicity by mapping each positive eigenspace through $C$ or its adjoint.

Let $h$ be $+1$ on tag 0 and $-1$ on family 1. The pair weights of families are
$$
                 M^{-1}\begin{pmatrix}1&\eta\\\eta&1\end{pmatrix}.
$$
Thus $h$ is centered and unit, with quotient $r_0=(1-\eta)/(1+\eta)$. Within pair 11 the block pairs are independent with common table
$$
                 B^{-1}\begin{pmatrix}1&tl\\tl&t^2\end{pmatrix}.
$$
Write $\nu$ for its $N$-block marginal. Within pair 01 the law $\nu'$ of the second tag is product Bernoulli of parameter $tl/(1+tl)$. The corresponding parameter in $\nu$ is $(tl+t^2)/B$. Their difference is at most $t^2$, and the latter parameter is comparable to $tl$. Multiplying the one-block second moments gives
$$
 \int (d\nu'/d\nu)^2 d\nu \le \exp(CN\delta t/l)=1+o(1).
$$
The nonconstant eigenvalue of the one-block transition in pair 11 is
$\rho=t(1-l^2)/[(l+t)(1+tl)]=o(1)$, which also bounds the centered product transition by tensoring the two eigenbases.

For a unit $u_*$ orthogonal to $1,h$ on tags, its value at 0 is zero and $E_\nu u_*=-\eta E_{\nu'}u_*$. Its quotient is at most
$$
 M^{-1}\left[\rho E_\nu u_*^2+(E_\nu u_*)^2\right]\le\rho+\eta ,
$$
since $E_\nu u_*^2+\eta E_{\nu'}u_*^2=M$. The mixed element with $h$ equals $2\eta E_{\nu'}u_*/M=O(\eta)$ by the second moment above. Compress to the centered space. By the variational principle only one eigenvalue can exceed $\rho+\eta$. Its unit eigenvector differs from $h$, up to sign, by $O(\eta)$ by projecting its eigenvalue equation onto the orthogonal complement of $h$ there and using $r_0\to1$. The remaining component equation gives
$$
 r=r_0+O(\eta^2),\qquad
 r^j\longrightarrow\begin{cases}e^{-2}& A=1,\\1&A=2.\end{cases}  \tag{6}
$$
The corresponding unit row eigenvector differs by $O(\eta)$ in stationary norm from $Ch=(F_0-F_1)/F$, by transfer through $C/\sqrt r$. This tests the full centered norm of the comparison. The choices in (6) concern a scaled family of finite transfers. No continuum construction is asserted.

## 4. Many erasures destroy this direction

Independently delete each of the $mN$ links with probability $p$. Include the mask in $Y$. In one block given its mask let $k$ be the deleted count and $L$ the likelihood ratio of $q_1$ versus $q_0$ on the $m-k$ kept links, multiplying the ratios. Under the squared laws $F_1^2,F_0^2$ the ratio for the retained block is
$$
                    R=\frac{1+2t c^k\sqrt L+t^2 L}{B}.
$$
For $0<s\le1$, with $E_0$ under the retained null block, the squared Hellinger distance in the convention of the squared norm of the two square roots obeys
$$
 E_0(\sqrt R-1)^2\le C\left[(B-1)^2+\delta c^{2k}
       +\delta^{1+s}\left(\int q_1^{1+s}q_0^{-s}\right)^{m-k}\right]. \tag{7}
$$
Indeed removing the middle numerator term changes its square root by at most $t c^k\sqrt L$, and $(\sqrt{1+v}-1)^2\le v^{1+s}$ for $v\ge0$. Average the second term using $(1-p+pc^2)^m$. After factoring out $\delta$ the last term averages to
$$
 \left[e^{-s\lambda}\left(p+(1-p)\int q_1^{1+s}q_0^{-s}\right)\right]^m .
$$
Its log per site is $-3pDs/4+O(s^2)$ uniformly by (4). Choose $s=c_0p$ for a small fixed $c_0>0$. Also $(B-1)^2\le C\delta(l^2+\delta)$. Thus the joint mask and data cost per block is at most $C\delta e^{-c_1p^2m}$. For a prescribed mask deleting at least $pm$ links per block the same bound follows without averaging, by (4).

Multiplication of affinities bounds the total squared Hellinger distance by $CN\delta e^{-c_1p^2m}=o(1)$ for sufficiently large $C_0$. In particular the two retained probability laws have vanishing $L^1$ difference by Cauchy. Under the actual comparison the signed marginal with weight $h$ is exactly the retained image of $(F_0^2-F_1^2)/M$ including the mask. As $|h|=1$,
$$
 \|E[h\mid Y]\|_2^2\le\|E[h\mid Y]\|_1=o(1).
$$
Since the mask is independent, $E[Ch\mid Y]=E[h\mid Y]$. For the centered unit row eigenvector $f_*$ from (6),
$$
              E\operatorname{Var}(f_*\mid Y)=1-o(1).               \tag{8}
$$
Nevertheless $E\operatorname{Var}(f_*\mid z)=1-r=O(j^{-A})$ in the row-tag law. Adding a second conditionally independent tag can only decrease this last integrated variance. The mixed conditional means can therefore account for nearly the entire variance. A normalized wait on $f_*$ leaves the direction exactly unchanged.

In contrast, on **every** choice of $k$ omitted links and every retained value in this comparison, the conditional amplitudes have overlap at least $c^k$. Thus (3b) gives
$$
 E\operatorname{Var}(f\mid Y)\le c^{-k}\langle f,(I-P_*)f\rangle               \tag{9}
$$
for every test, where $P_*$ is the normalized comparison on rows. Indeed conditioning additionally on the retained links can only decrease the integrated variance given the tag. In particular every $k=o(\beta)$ passes this small-deletion test on both slow bands. The simultaneous losses in (8) occur even though (9) has a bounded cost per omitted link in the exponent.

**Smooth positive artificial sheet weights.** At each fixed cutoff the chosen tags can be realized as points of the compact space of adjacent rows and rails with the retained slice fixed at identity. The normalized local amplitudes extend to strictly positive smooth functions of all these pins by (1). Replace each atom by a smooth bump of the same mass in an $\varepsilon$-neighborhood and add $\varepsilon$ times product Haar. Then $F$ and $T_*$ converge uniformly to those above as $\varepsilon\downarrow0$ by compactness, since $\langle A_z,F\rangle$ is bounded away from zero at this cutoff. The row and consecutive-row densities $F(x)^2/M$ and $F(x)T_*(x,y)F(y)/M$ therefore converge uniformly and even in ratio. This transfers (9) up to a factor $1+o(1)$ simultaneously for every test and mask, by minimizing the row squared error over predictors and comparing the pair squared difference. Uniform convergence of the symmetric kernels implies operator norm convergence. At fixed cutoff the simple isolated centered eigenvalue and its unit eigenvector converge up to sign, by the variational principle and projection of the perturbed eigenvalue equation off the original eigenspace. Passing to readings divides by the positive vacuum, also convergent uniformly and bounded below at that cutoff. Thus one may choose $\varepsilon$ separately at each cutoff for eigenvalue error $o(j^{-2})$, reading error $o(1)$ in stationary norm and vanishing density ratio error. Equations (6) and (8) persist, the latter by contractivity of residual projections and the same infimum comparison. No cutoff-uniform bound on derivatives or lower densities of the new sheet weights follows.

## 5. Scope and next test

Even a vanishing fraction of deletions can have cost near one under (1)–(2) with unrestricted sheet weights, despite an exponentially small one-step cost and an isolated slow eigenvalue. Both the finite mixture and its smooth replacement are artificial. Neither has an asserted local Wilson spatial law, gauge symmetry or Perron consistency with a further Wilson step. The tag transfer uses an intermediate state, so its two tags represent the algebra of the two reflected sheets only. The example says nothing against a bound exploiting the actual $w$ or the averaging over $S$. In particular the pins here were chosen, and a change of the true infinite-time stationary law cannot be inferred from their existence. Unlike the pressure test of EC102 the test here is on a single normalized surviving direction.

For the next Wilson estimate keep $T\psi/\|T\|$ also on the far side of each pin. Bound changes in the paired law (2) when the conditional weights of rare coherent alternatives on an entire block are varied. A product rule after the pins are fixed, or the one-link overlap by itself, misses (7). The physical margin, full zero sector and nontrivial matching remain open.

[Exact checks](code109.py) and [output](CODE109.txt) use finite binary amplitudes to check the transfer normalization, tag tables and all masks in (7). They supply no Wilson premise.

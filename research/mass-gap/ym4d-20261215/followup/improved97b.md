# TW97b. A finite Wilson bound on the slowest eigenstate

20 December 2026 UTC. Candidate argument awaiting independent review. Input d055f73fe14b7c01db420f705ab38d7bf120ee89. Only the supplied ordinary four-dimensional isotropic SU(2) Wilson model enters.

**Main result.** For the full transfer at every finite $\beta>0$ and spatial side $s\ge8$ the argument gives $1-r_1\ge \exp[-C(s^3+\beta)]$ in lattice units. See (15) in §8 and the path lemma in §9. The preliminary argument in §§1–6 uses (A) as an input. The final proof uses only the weaker statements proved in §9 in its place. The estimate controls normalized survivors after all waits, but degenerates exponentially with volume. It does not imply a positive physical lower edge.

Use [PE97a](period97a.md) notation, probability Haar, $h(U)=|1-U|^2/2$, $V=s^3$, $J=\log(2\beta)$. Assume the deterministic torus gauge estimate used in [CR59 §2](critic59.md), from [CHM58 (1)](chm58.md), namely for each row $X$, $Y(X)=\sum_{p\text{ spatial}} h(X_p)$ and $1\le L\le c s$ there is a gauge with
$$
 \sum_e|1-X_e|^4\le C(Y(X)+V/L^4).                              \tag{A}
$$
For sufficiently large $\beta$ and $s\ge C(\beta/J)^{1/3}$ I obtain
$$
 \boxed{1-r_1\ge \exp[-C V J].}                                \tag{1}
$$
Here $r_1$ is the largest eigenvalue on the full orthogonal complement after normalization by the top. [CR59 (1)–(3)](critic59.md) with arbitrarily large $d$ gives a cost of order $V\beta^{1/4}$ in its exponent. Its estimate is on all pairs of pinned rows. This proof uses rows typical under **each** slow eigenstate. The result remains exponential in spatial volume. It supplies neither a positive uniform physical rate nor a matched continuum theory.

The strategy is to start a reversible path from the modulus of an arbitrary slow eigenvector. Its entropy forces a low-cost deterministic path from a typical row to a smoother row. A Gaussian comparison uses the derivative of the true plaquette map at the initial background. The remaining determinant error is paid by re-gauging the smoothed rows. The final step inserts Gaussian fluctuations back into a path joining any two good rows.

## 1. A stationary law for each eigenstate

Write $A(x,y)=\exp[-\beta(Y(x)/2+\sum_e|x_e-y_e|^2/2+Y(y)/2)]$ for the temporal-gauge transfer before gauge projection. It commutes with vertex gauges, has strictly positive kernel, and is positive semidefinite by the exponential Gram series. Its simple positive unit top $\psi$ is invariant. Thus $T=PA=AP$ with $P$ the gauge projection, $\lambda=\|T\|=\|A\|$, $R=T/\lambda$. The crude bounds $\lambda\ge e^{-CVJ}$, $\|\psi\|_\infty\le e^{CVJ}$ follow by testing on all links in caps of radius $\beta^{-1/2}$ about identity, then the eigenfunction equation.

Take a real Haar-unit eigenvector $v$ of $T$ at $r\lambda$ with $r\ge1/2$, including $\psi$. Then $Av=r\lambda v$. Put $h_0=|v|$, $c_0=\langle h_0,A h_0\rangle$, so $r\lambda\le c_0\le\lambda$. The reversible stationary Markov chain with consecutive law
$$
 q(dx,dy)=h_0(x)A(x,y)h_0(y)\,dx\,dy/c_0
$$
has marginal $\mu=h_0 Ah_0/c_0\ge r|v|^2$ by pointwise positivity. Its one-step conditional entropy relative to Haar (negative conditional divergence) minus its mean single-step action including $\beta$ is
$$
 E_\mu\log[(Ah_0)/h_0]=\log c_0+D(\mu\Vert h_0^2 dx)
 \ge\log\lambda-\log 2.                                        \tag{2}
$$
The equality follows by substituting the transition density $A(x,y)h_0(y)/(Ah_0)(x)$. Zero sets have zero marginal mass. Finiteness follows at each fixed geometry from bounded $h_0$, strictly positive $Ah_0$ and bounded $u|\log u|$ near zero.

The individual spatial and temporal chords under $q$ obey
$$
 E_\mu|1-X_p|^4+E_q|X_e-X'_e|^4\le C J^2/\beta^2.               \tag{3}
$$
Here is a proof to specify the scope of the period-power input [AB24](audit24.md). Weaken a single temporal face coupling to $\beta/2$ in $A$ or a single spatial face to $\beta/2$ in both halves. The modified positive operator $A'$ still commutes with gauges and has its top on invariants. For a period $u\ge4$, $\operatorname{Tr}(PA')^u/\operatorname{Tr}T^u$ is the Wilson partition ratio with $u$ weakened faces, one on each step. By [S19.2–3](sharpen19.md) this is at most $\exp(CuJ)$. Indeed, in an axis of length $b$ write each step as $M_j^{1/2}K_jM_{j+1}^{1/2}$ for tangential weights and positive gauge-projected crossing. Trace Hölder, then Schatten Hölder through $K_j^{1/2}$, bound the partition by the geometric mean of the $2b$ partitions repeating one crossing layer with either adjacent tangential layer. The expected mark count is preserved. After the four axes every marked orientation fills the torus, so a nonempty final mark occurs with weight at most $u/(uV)$. The empty ratio is one and every ratio costs at most $\exp(CuVJ)$ by the full-torus cap lower bound. Take $u$th roots and $u\to\infty$ at fixed geometry. Thus $\langle h_0,A'h_0\rangle/c_0\le 2e^{CJ}$, giving a moment of $\exp(\beta\,\mathrm{chord}^2/8)$ in either case. Integrating the resulting tail above a sufficiently large multiple of $J$ in scaled squared chord proves (3).

The time displacement satisfies
$$
 \|X_{j,e}-X_{0,e}\|_{L^4(q\ {\rm chain})}\le C\sqrt{jJ/\beta}. \tag{4}
$$
For a real component $f$ of a link and chain transition $M$, subtract the reverse martingale sum of $f_i-Mf_{i+1}$ from the forward sum of $f_{i+1}-Mf_i$, where $Mf_i$ denotes $(Mf)(X_i)$. The result is the increment of $(I+M)f$. Add the increment of $(I-M)f$ and divide by two. Each difference and each boundary residual has fourth norm at most $2\|f_1-f_0\|_4$ by conditional Jensen. A martingale sum of $j$ such differences has fourth norm at most $C\sqrt j$ times that bound. To see this, expand the fourth power after adding a difference of fourth norm at most one. The linear term averages to zero and the increase is at most $6a^2+4a+1$ for the previous fourth norm $a$, giving $a\le C\sqrt j$ by induction.

## 2. Gaussian normalization on a background

Put $K=\lfloor(\beta/J)^{1/3}\rfloor$, $N=3V$ and $b_\beta=(2\pi^2)^{-1}\beta^{-3/2}$. Consider any deterministic list $B_0,\ldots,B_K$ of rows in temporal gauge. Let $H(B)$ be the action including $\beta$ over that list with spatial half weights at the ends. Write
$$
 W(B)=\sum_{j,e}|1-B_{j,e}|^2 .
$$
Take the list of quaternion chords $U_p-1$ of all spatial and temporal faces, the former multiplied by the square roots of their weights. Temporal faces compare $U_{j,e}U_{j+1,e}^{-1}$, with fixed temporal links equal to one. At $U_{j,e}=\exp(u_{j,e})B_{j,e}$ denote this map by $\mathcal C_B(u)$. Use imaginary quaternion coordinates, $u_0=0$ and either $u_K$ free or $u_K=0$ (Dirichlet). Put
$$
 L_B=\mathcal C_B'(0),\qquad a_B=\sqrt\beta\,\mathcal C_B(0),\qquad
 Q_B(z)=\tfrac12\|a_B+L_B z\|^2 .
$$
The centered Gaussian with precision $L_B^* L_B$ on free coordinates is denoted by $\gamma_B$. Its log normalization in the free-terminal convention is
$$
 F(B)=NK\log b_\beta+\log\int e^{-\|L_B z\|^2/2}\,dz.
$$
For $F_D(B)$ omit the last row of coordinates from the integral and replace $K$ by $K-1$ in the first term. Write $F,F_D$ without argument for the identity background.

The temporal derivative at one link is the difference of successive imaginary vectors up to orthogonal changes. In fact the linearized product at $P=B_{j,e}B_{j+1,e}^{-1}$ is $z_{j,e}P-Pz_{j+1,e}$. For each link transport the coordinates by successive rotations along time. This gives ordinary differences and preserves the zero endpoints. The precision therefore dominates the time difference precision in those frames. In particular it is invertible, and each one-time covariance block has operator norm at most $K$ by comparison with independent Gaussian increments. The precision is bounded above by an absolute constant by bounded incidence. Thus
$$
 |F-F_D|\le CVJ
$$
by evaluating the free Gaussian marginal density of $z_K$ at zero, with eigenvalues of its covariance in $[c,K]$.

For either boundary convention,
$$
 |F(B)-F|\le C K W(B),\qquad |F_D(B)-F_D|\le C K W(B).           \tag{5}
$$
Join the identity to $B$ by exponentiating $t$ times chosen principal logarithms on each link. Put $L=L_{B(t)}$, $S=(L^*L)^{-1}$. The first derivative of $\log\det L^*L$ at identity is zero, since simultaneous conjugation preserves the determinant and no nonzero invariant linear functional on imaginary quaternions exists on any link. For a real row $i$ of $L$ associated to a face $p$, the norms of rows $L'_i,L''_i$ are bounded by $C b_p,C b_p^2$, respectively, for $b_p=\sum_{e\in p}|1-B_e|$. This follows by differentiating finitely many unit quaternions. Each row has bounded support, so
$$
 \|L' S^{1/2}\|_{\rm HS}^2\le CK W(B),\qquad
 \big|\operatorname{Tr}((L S^{1/2})^* L'' S^{1/2})\big|
 \le C\sqrt K W(B).
$$
For the second inequality sum rowwise, using $\|L_i S^{1/2}\|\le1$ since $L S^{1/2}$ is an isometry. Twice differentiating the log determinant contributes twice these two terms and the negative of
$\|S^{1/2}(L'^* L+L^*L')S^{1/2}\|_{\rm HS}^2$, bounded by $4\|L'S^{1/2}\|_{\rm HS}^2$. Integration proves (5).

We will use one further bound for the **constant** background $B_j=X$, with free terminal. For $g\sim\gamma_B$, every component of $L_Bg$ has covariance bounded by an absolute constant with every component of $g$:
$$
                   |\operatorname{Cov}((L_B g)_i,g_l)|\le C.   \tag{6}
$$
To see this take a singular value decomposition of the fixed spatial derivative. In one time mode list for singular value $\sigma\ge0$ the precision form is
$$
 \sum_{j=1}^K|u_j-u_{j-1}|^2+\sigma^2\sum_{j=1}^K w_j |u_j|^2,
 \qquad u_0=0,\quad w_K=1/2,\quad w_j=1\ (j<K).
$$
For $\sigma>0$, telescoping $u_j^2$ and Cauchy bound $\sigma |u_j|^2$ by $C$ times this form. Hence $\sigma$ times any covariance entry is bounded, proving the spatial estimate, also trivial at zero singular value. For temporal differences take a column $G_j$ of the inverse precision with source at $l$. The entries are nonnegative by testing the minimum or replacing a variational maximizer by its absolute value. With $D_j=G_j-G_{j-1}$ and $D_{K+1}=0$,
$$
 D_j-D_{j+1}+\sigma^2 w_jG_j=1_{j=l}.
$$
Summing all equations gives $\sigma^2\sum w_jG_j\le1$ since $D_1\ge0$, and summing any terminal interval gives $|D_j|\le1$. Return by orthogonal matrices at each time, using the uniform scalar bounds as operator norm bounds. This proves (6).

## 3. A lower bound by insertion of Gaussian fluctuations

For every deterministic list as above,
$$
 \log A^K(B_0,B_K)\ge F_D-C\{H(B)+K W(B)+V\}.                  \tag{7}
$$
Use the Dirichlet Gaussian $\gamma_B$ and integrate the intermediate rows via $U_{j,e}=\sigma_0(z_{j,e}/\sqrt\beta) B_{j,e}$ where
$$
 \sigma_0(u)=\frac{1-|u|^2/4+u}{1+|u|^2/4}.
$$
The scaled Haar density in this chart is $b_\beta(1+|z|^2/(4\beta))^{-3}$ by differentiation. The chart omits a null point, and its derivative at zero is identity. Thus Jensen costs at most $CVK^2/\beta$ for the nonconstant density and gives the lower $F_D(B)-CVK^2/\beta-E[H(U)-\|L_B z\|^2/2]$.

For both this chart and the exponential chart, the scaled weighted face chord expands as
$$
        a_B+L_B z+\beta^{-1/2}P_B(z,z)+\mathcal R_B(z),          \tag{8}
$$
where $P_B$ is bilinear with bounded coefficients local to each face and $|\mathcal R_{B,p}|\le C\beta^{-1} S_p^3$, $S_p=\sum_{e\in p}|z_e|$. The whole remainder after the linear term is bounded by $C\beta^{-1/2} S_p^2$. This follows by Taylor for $\sum|z_e|\le\sqrt\beta$ and unitarity plus the polynomial bounds above that range. In the squared norm the constant cross linear and the linear cross quadratic terms have zero Gaussian mean. The total squared remainder after the linear term and the absolute linear cross cubic remainder cost at most $C\beta^{-1}\sum_p E S_p^4\le C V K^3/\beta$, using $|L_B z|_p\le C S_p$. The cross term of $a_B$ with the nonlinear remainder costs at most this plus $C H(B)$. Apply (5) to obtain (7).

Taking the endpoint rows in caps of radius $\beta^{-1/2}$ about identity with all intermediate $B_j=1$ gives $H(B)+KW(B)\le CV$. Testing $A^K$ on the normalized indicator of the product cap, whose log volume is at least $-CVJ$, gives
$$
                         K\log\lambda\ge F-CVJ.                 \tag{9}
$$

## 4. A path from conditional means

Use the chain (2) starting from $X=X_0$. Denote the infimum of $\sum_e|1-X_e^g|^2$ over vertex gauges by $w(X)$. Choose a gauge with this sum at most $w(X)+V/K^2$, measurably by the first acceptable element of a countable dense set. Apply this gauge to all rows. Given the original $X$ this preserves all later row Haar measures, and (4) is unaffected. Below write $X$ for the resulting initial row when evaluating products. Use $B_j=X$ for the constant background and
$$
 X_{j,e}=\exp(z_{j,e}/\sqrt\beta)X_e,\qquad
 m=E[z\mid X],\qquad y=z-m .
$$
Logs are principal off a null set, with conditioning always on the original initial row. Thus $E|z_{j,e}|^4\le C K^2 J^2$ by (4) and the chord-to-angle bound, also valid for $m,y$. Write $D$ for the average conditional divergence of $y$ from $\gamma_B$. Conditional path entropy is at most conditional coordinate entropy plus $NK\log b_\beta$, because the exponential chart density relative to $b_\beta$ is $(\sin t/t)^2\le1$. Centering the linearized action gives the exact identity $E Q_B(z)=E Q_B(m)+E\|L_B y\|^2/2$. The Gibbs identity and (2) imply
$$
 K(\log\lambda-\log2)
 \le E F(B)-D-E Q_B(m)+E[Q_B(z)-H(X_{0:K})].                   \tag{10}
$$
The finite-dimensional densities at fixed geometry are bounded, using strict positivity of $Ah_0$ and boundedness of $h_0$. The log Jacobian is Haar-integrable. Thus the entropy changes are finite.

We claim
$$
 E[Q_B(z)-H(X_{0:K})]\le \tfrac12 E Q_B(m)+\tfrac12 D+CVJ.     \tag{11}
$$
Use (8). The cross term with $a_B+L_B m$ costs at most $\tfrac12 E Q_B(m)+C\beta^{-1}\sum E S_p^4$ by the whole remainder bound. The cross term of $L_B y$ with $\mathcal R_B$ costs $CVK^3J^2/\beta$ by Hölder and the fourth moments. The squared nonlinear remainder can be discarded in this direction. Both fourth-moment bills are $O(VJ)$ since $K^3\le\beta/J$. It remains to bound
$$
 \beta^{-1/2} E\Phi(y,z,z),\qquad
 \Phi(u,v,w)=\langle L_B u,P_B(v,w)\rangle .
$$

Use the orthogonal rotation of [CB66 §2](cubic66.md) conditional on $X$. Adjoin two independent samples $g_2,g_3$ of $\gamma_B$, independent of $y$ given $X$. Rotate the three columns $(y,g_2,g_3)$ by an orthogonal matrix with first column $(1,1,1)^t/\sqrt3$, yielding $w_1,w_2,w_3$. Relative to three independent Gaussians the averaged conditional divergence is still $D$. Given $X,w_2,w_3$, the expected squared norm of the conditional mean of $L_B w_1$, averaged over these data, is at most $2D$ by the chain rule and testing linear exponentials of a Gaussian with covariance an orthogonal projection. Since $E\|P_B(w_2,w_3)\|^2\le CV K^3 J^2$, Cauchy gives
$$
 |E\Phi(w_1,w_2,w_3)|\le C\sqrt{DV K^3 J^2}.
$$
Expanding the rotation, terms with one or three centered Gaussian noises vanish. Terms with two noises vanish by centering of $y$ given $X$. Therefore this expectation equals $3^{-3/2} E\Phi(y,y,y)$.

The mixed term $E\Phi(y,y,m)$ uses the two-copy rotation $w_\pm=(y\pm g_2)/\sqrt2$. It is
$$
 2 E\Phi(w_+,w_-,m)+E\Phi(g_2,g_2,m).
$$
The first expectation has the same divergence bound. For the second, (6) gives at most $C E\sum_{j,e}|m_{j,e}|\le CVK^{3/2}\sqrt J$ in absolute value, since each face uses boundedly many incident entries. Interchanging the last two arguments gives the same estimates, and $E\Phi(y,m,m)=0$. Multiplication by $\beta^{-1/2}$ and Young's inequality absorb the divergence terms into $D/2+CVK^3J^2/\beta$. This proves (11).

## 5. Paying for the determinant with the same path

Let $M_j=\exp(m_j/\sqrt\beta) X$ linkwise, $H_*=E H(M)$. By the squared whole remainder bound in (8),
$$
 H_*\le 2 E Q_B(m)+CVK^3J^2/\beta .
$$
Combining (5), (9)–(11), and $K\log2\le CV$ yields
$$
                H_*\le CVJ+C K^2 E w(X).                        \tag{12}
$$
For each initial row, averaging over times in the middle half of $M$ gives one row $U$ with $Y(U)\le C H(M)/(\beta K)$. By (A) at $L=K$ and Cauchy, this row has a gauge with squared link distance to identity at most
$$
              C\sqrt{V H(M)/(\beta K)}+CV/K^2 .
$$
Apply that same gauge back to the initial row. Its squared distance from the chosen row is at most $2K H(M)/\beta$ by telescoping the temporal chords. Thus
$$
 K^2 E w(X)\le CV+C\sqrt{(K^3/\beta)V H_*}+C(K^3/\beta)H_* .
$$
Since $K^3/\beta\le 1/J$, (12) absorbs both terms for sufficiently large $\beta$. Returning to (10) also gives the required upper on the true normalization:
$$
                 H_*\le CVJ,\qquad K\log\lambda\le F+CVJ.        \tag{13}
$$
The dependence on $X$ of the initially chosen gauge precedes every conditional entropy. The later choice is used only to bound an infimum.

## 6. Good rows and arbitrary waits

By (13), Markov and $\mu\ge r|v|^2$, with probability at least $0.99$ under $|v|^2 dx$ there exists a path of length at most $K$, action at most $CVJ$, ending at $U$ with $Y(U)\le CVJ/(\beta K)\le CV/K^4$. This follows by using the middle time selected in §5. Existence for a sufficiently large common constant gives one closed good set by compactness and a finite union over lengths. This covers every eigenvector with $r\ge1/2$, including $\psi$, without an observable overlap assumption.

For a good row choose such a path and re-gauge it by a single vertex gauge chosen for $U$ by (A). Then $\sum_e|1-U_e|^4\le CV/K^4$ and $\sum_e|1-U_e|^2\le CV/K^2$. The squared bound holds throughout the prefix with a larger constant by its temporal action. Append $K$ steps tapering the principal logarithms of $U$ linearly to zero. At fraction $t$ of the original logarithms the plaquette chord differs from $t(U_p-1)$ by at most $C\sum_{e\in p}|1-U_e|^2$ by a second derivative bound on the exponentials and the chord-to-angle inequality. A fixed choice is allowed at $-1$. Spatial and temporal actions on the taper therefore cost together at most
$$
 C\beta K\{Y(U)+V/K^4\}+(C\beta/K)\sum_e|1-U_e|^2
 \le C V\beta/K^3\le CVJ.
$$
Pad with identity rows to length $2K$ and follow with the reversed construction for the second good row. Over the common length $4K$ this costs at most $CVJ$ in action and $CV/K$ in $W$.

In $T^{4K}(x,y)=\int A^{4K}(x^g,y^\omega)\,d\omega$ keep $g$ fixed at the first chosen gauge and restrict $\omega$ to product caps of radius $\beta^{-1/2}$ about the second chosen gauge. Integrate the three rows joining $K$-step blocks over independent product caps of this radius about their chosen values. Combined log volume loss is $O(VJ)$. The changed action is at most twice the original plus $CV$ by bounded incidence and the chord triangle inequality. The $W$ bound persists. Apply (7) on each block and subtract $4K\log\lambda$ using (13), obtaining uniformly on the good set
$$
 R^{4K}(x,y)\ge e^{-CVJ}\ge e^{-C'VJ}\psi(x)\psi(y).             \tag{14}
$$
For a real unit eigenvector at $r_1\ge1/2$ orthogonal to $\psi$, put $f=v/\psi$. Then
$$
 1-r_1^{4K}=\tfrac12\iint (f(x)-f(y))^2\psi(x)R^{4K}(x,y)\psi(y)\,dx\,dy.
$$
Restricting to good rows and applying (14) leaves a factor at least $0.99^2-0.01^2$, since the integral of $\psi v$ on the good set is minus its complement integral. Divide by $4K$ using $1-r_1^{4K}\le 4K(1-r_1)$ and increase the absolute constant to obtain (1). The case $r_1<1/2$ is immediate.


## 7. Consequences, comparisons and tests

Put $b_0=CVJ$ sufficiently large. Every centered state after every surviving wait contracts in correlation by at most $\exp(-u e^{-b_0})$ at integer increment $u$. Since $G_2\le CVJ$ by the cap bound and the unit kernel upper, for $t\ge2$
$$
             Z_t-1\le \exp(CVJ-(t-2)e^{-b_0}).
$$
Thus the terminal threshold $1/16$ in [PE97a §6](period97a.md) is reached once $t\ge2+e^{b_0}(CVJ+\log16)$. For the relative rule PE97a (3) take $t=2^k B$ with $(2^k-1)B\ge e^{b_0}(CVJ+\log16)$. Indeed $Z_B-1\le e^{G_B}G_B$. This gives a sufficient dyadic list of length $O(1+VJ)$ on the stated sides. No estimate on the earlier costs of that list follows.

A massive level of energy $g>0$ satisfies this contraction for large boxes, as does an independent level of energy $e^{-b_0/2}$ collapsing much faster than any inverse power in the side at fixed coupling. With squared weight $\varepsilon$ beside unit weight at energy one it is hidden at fixed waits as $\varepsilon\downarrow0$, yet dominates for correlation wait exceeding $2\log(1/\varepsilon)$ when its energy is sufficiently small. A second exact zero level fails the finite inequality. These spectral controls do not determine vacuum uniqueness in a limit where $b_0$ diverges. The stationary entropy concerns a reversible chain built from each absolute eigenfunction. Its finite-dimensional law need not be that of a thermal circle.

**Uniform variant of (3).** For the individual face estimates the factors $J$ in (3)–(4) can be removed. In the fold every terminal numerator is bounded by $I_{\beta/2}^{3V(u-1)}$ with $I_x=\int e^{-x h(U)}dU\le Cx^{-3/2}$, by retaining just the first $u-1$ temporal layers and integrating successive rows. In the original denominator fix these temporal links to identity along a forest and restrict the $3Vu+V$ remaining links to caps of radius $\beta^{-1/2}$, giving $(c\beta^{-3/2})^{3Vu+V}\exp(-CVu)$. The log ratio is at most $CVu+CVJ$. The probability weight of a nonempty marking is at most $1/V$ and the $u$th root limit is at fixed $s,\beta$. Hence $\|A'\|/\lambda\le e^C$ and the same tail integration gives (3) with $J$ replaced by one. This simplification comes from the companion critical reading. Other log costs in §§2–6 are separate.

**Source and overlap record.** [TE97b](terminal97b.md) uses the same stationary and Dirichlet arguments with the derivative at the identity. Estimating deterministic gauge and fluctuation cross terms there limits the block length. Here the determinant error is reabsorbed in (12), and the three-copy argument in [CB66 §2](cubic66.md) is applied to a centered path law with a new mixed covariance estimate (6). Searched open PRs for Wilson, terminal and minorization and searched the literature for finite-volume Wilson transfer, weak coupling, lattice gauges and martingale bounds. Inspected Assaf Naor, Yuval Peres, Oded Schramm and Scott Sheffield, [Markov chains in smooth Banach spaces and Gromov hyperbolic metric spaces](https://arxiv.org/pdf/math/0410422#page=9), Lemma 4.3 proof (9)–(10), pp. 9–10. They use forward and reverse innovations and an alternating time sum. Section 1 uses a boundary correction and proves the fourth moment directly. No external estimate on Wilson spectra is used.

[Exact controls](improved97b.py) and [output](IMPROVED97B.txt) test the scalar covariance with its half endpoint, both rotation identities and the scale arithmetic. The entropy and martingale identities are checked with [TE97b](terminal97b.md). These are author calculations. They do not certify the geometric estimates or the full proof.


## 8. Removing the logarithmic loss and covering every side

With the finite geometric estimate in §9 below in place of (A), for $s\ge8$, $\beta>0$ the stronger full-spectrum bound is
$$
               \boxed{\displaystyle 1-r_1\ \ge\ e^{-C(V+\beta)}.}       \tag{15}
$$
In particular the exponent costs only $CV$ when $\beta\le V$. We give the details since three losses that look like $V\log\beta$ must cancel in the same normalization. For bounded $\beta$ or bounded $s$ use [PE97a (3)](period97a.md). Otherwise put
$$
 K=\lfloor c_0\min(s,\beta^{1/3})\rfloor,\qquad
 b=b_\beta,\qquad H_0=V+\log(2\beta),\qquad N=3V .
$$
Use a sufficiently small absolute $c_0>0$ here, unrelated to the normalization in §1. We use §§2–5 twice with block length $k=K,4K$. The cutoff for $s,\beta$ can be raised to ensure $K\ge4$. Use the uniform version of (3)–(4) in §7. All constants below are independent of $s,\beta$. Write $F(k),F_D(k)$ for the free and fixed terminal Gaussian log normalizations **at identity**.

### 8.1. Count the free terminal variances

The identity spatial derivative is three copies of the ordinary discrete curl. At spatial frequency $p\in (2\pi/s)\mathbb Z^3\bmod 2\pi$, its complex symbol on one color is exterior multiplication by $(e^{ip_j}-1)_j$. For $p\ne0$ this has two equal nonzero singular values $\omega(p)=(\sum_j4\sin^2(p_j/2))^{1/2}$ and a one-dimensional kernel, by a unitary change of basis. At zero it vanishes. The real kernel dimension is therefore $d_0=3(V+2)$, counting complex Fourier modes with their conjugate partners. The free terminal covariance has eigenvalue $k$ on each of these $d_0$ modes, since it is the covariance of the sum of $k$ free increments. On the other modes it lies between $c$ and $2/\omega(p)^2$ by the uniform upper precision bound and the last spatial half weight. The sum of $\log_+(1/\omega(p))$ over $p\ne0$ is $O(V)$. Indeed dyadic shells at radius $r\gtrsim 1/s$ contain at most $C V r^3$ points, and $\omega(p)$ is comparable to distance from zero. The terminal density at zero now gives
$$
               F_D(k)= F(k)-N\log b-\tfrac12 d_0\log k+O(V).           \tag{16}
$$
In fact the terminal density is the ratio of the Dirichlet to free integrals before the powers of $b$. Dropping the longitudinal zero modes in this comparison would change the needed power of $k$.

### 8.2. Retain a gauge volume at the end of an arc

Take any deterministic temporal-gauge path $B$ of length $k$, from a representative of $x$ to one of $y$. In the final Haar integration in $T^k$ allow a further independent vertex rotation within radius $\rho=\sqrt{k/\beta}$ of identity at each terminal site. Extend each such rotation to the intermediate times by exponentiating the fraction $j/k$ of its principal logarithm. Spatial action is unchanged. A temporal chord increases by at most $C\rho/k$ by the triangle inequality at its two endpoints. Thus the total scaled action is at most $2H(B)+CV$, and the new $kW$ is at most $2kW(B)+CVk^3/\beta$. Apply (7) with the modified path, integrate just these rotations and use (16). The Haar factor is at least $(c b k^{3/2})^V$. Consequently
$$
 \log T^k(x,y)\ \ge\
 F(k)-(N-V)\log b-3\log k-C\{V+H(B)+kW(B)\}.                     \tag{17}
$$
This is an actual kernel lower bound, with the temporal gauge projected only at the outer end of the whole arc. The $3\log k$ is left by the constant modes in (16).

The gauge saturation of the product caps of radius $\beta^{-1/2}$ about identity has Haar volume at least $(c b)^{N-V+1}$. Indeed fix a spatial spanning tree to identity by successive vertex rotations with root fixed. Given its links, every other transformed link remains independent Haar. For a pair in the saturation take those small representatives at the ends and all inner rows identity. Then $H(B)+kW(B)\le CV$. Test $T^k$ on the normalized indicator of this set in (17). The remaining $\log b-3\log k$ costs $O(H_0)$, giving
$$
                            k\log\lambda\ge F(k)-CH_0.             \tag{18}
$$

### 8.3. Return to the slow-state path

Use $k$ in place of $K$ in §§4–5. By §7 the fourth moments of the scaled logs and their centered versions are $O(k^2)$, and the total fourth-moment cost in (11) is $CVk^3/\beta\le CV$. The mixed Gaussian contraction costs $CV\sqrt{k^3/\beta}\le CV$ after scaling. Thus the error in (11) after the two halves is $CV$. Use (18) in place of (9), obtaining
$$
 H_*\le CH_0+C k^2 E w(X).
$$
The only smoothing estimate needed in (12) is an upper on the squared link distance of the chosen row after a gauge. This follows from §9 with length $k$, as $C\sqrt{V(Y(U)+V/k^4)}$. Exactly as in §5 this gives
$$
 k^2 E w(X)\le CV+C\sqrt{(k^3/\beta)VH_*}+C(k^3/\beta)H_* .
$$
The constants here are uniform for $k^3/\beta\le1$. Fix $c_0$ small enough for absorption also at $4K$, applying Young's inequality to the square root. Returning to (10) proves
$$
                   H_*\le CH_0,\qquad k\log\lambda\le F(k)+CH_0.   \tag{19}
$$

At $k=K$ select the good set as in §6, with path action at most $CH_0$ and a row $U$ satisfying $Y(U)\le CH_0/(\beta K)\le CV/K^4$. Here $H_0 K^3/\beta\le CV$ follows by $K^3\le\min(V,\beta)$ and $\log(2\beta)\le C\beta$. Use §9 at $U$ with length $K$, applying its initial choice of gauge also to the previous path. The previous squared link distances from identity are bounded by $C(V/K^2+K H_0/\beta)\le CV/K^2$ per time. The path to identity in §9 has that same bound and scaled action at most $C\beta V/K^3\le C(V+\beta)$. Pad to $2K$, concatenate with the reversed second path, and apply (17) just once at $4K$. Subtract (19) at $4K$. For all pairs of good rows,
$$
              R^{4K}(x,y)\ \ge\ b^{-(N-V)} e^{-C(V+\beta)}.       \tag{20}
$$
No conditioning on an unobservably large overlap was used.

### 8.4. Match the Perron vector and close the comparison

The one-step cap test gives $\lambda\ge (c b)^N e^{-CV}$. Also $\int T(x,y)dy\le (C b)^N$ by dropping magnetic terms. Pointwise $T(x,y)\le (C b)^{V-1}$ by keeping only the temporal plaquettes on a spatial spanning tree and integrating the terminal gauges successively from the leaves. Each Haar integral is $\int e^{-\beta h}\le Cb$. Thus
$$
 \psi(x)^2\le\frac{\int T(x,y)^2dy}{\lambda^2}
           \le e^{CV} b^{-(N-V+1)}.
$$
Together with (20) this gives $R^{4K}(x,y)\ge e^{-C(V+\beta)}\psi(x)\psi(y)$ on the good set. The root loss $|\log b|$ is absorbed by $C(V+\beta)$. Apply the last Dirichlet comparison in §6. Its factor $4K$ can also be absorbed. This proves (15).

In §7 replace $b_0$ by $C(V+\beta)$ in the contraction and terminal cutoff, using $CV\log(2+\beta)$ inside the parentheses from the crude bound on $G_2$ (use PE97a for small $\beta$). The list has length $O(1+V+\beta)$, hence $O(V)$ for $\beta\le V$. This is still an exponential terminal period. For instance a single level with lattice energy $e^{-c V}$ for small enough fixed $c>0$ can pass (15) and be arbitrarily slow in physical units when $a$ decreases only polynomially in $V$. Therefore the comparison on good rows must be improved to a volume-uniform rate or replaced before it can supply a physical lower edge.

## 9. Short gauge paths by random projection and variable duration

20 December 2026 UTC. Candidate argument, pending independent review. The local radii and transported coefficient idea are adapted from [CHM58](chm58.md) and [MA58](match58.md). This argument proves the two estimates needed by the terminal comparison directly. It does not require a simultaneous pointwise lower bound on projected amplitudes.

On the spatial three-torus of side $s$ let $V=s^3$, $Y=\sum_p |1-U_p|^2/2$ over spatial faces in the row $U$. For $1\le K\le c s$ integer, $c>0$ sufficiently small absolute, put $Z=Y+V/K^4$. There are a vertex gauge $g$ and a path of rows $B(0)=U^g,\ldots,B(K)=1$ such that
$$
 \sup_{0\le t\le K}\sum_e |1-B_e(t)|^2\le C\sqrt{VZ},\qquad
 \sum_{t=0}^K Y(B(t))+
 \sum_{t=0}^{K-1}\sum_e |B_e(t+1)-B_e(t)|^2\le CK Z.             \tag{9.1}
$$
All sums are over positive links with inverses assigned on reversal. The second bound is for the bare action in temporal gauge. In particular the only uniform volume error there is $C V/K^3$. Multiplication by $\beta$ gives the Wilson action bound.

### 9.1. Transported coefficient rows

Use periodic maximum distance $d$ and let $Y_x(b)$ count faces with bases within $b$ of $x$, weighted by their actions. For dyadic integers $a\le K$ call $(z,a)$ bad when $Y_z(C_0a)>1/a$. Put
$$
 R_x=\left\lfloor\min\{K,\inf_{\rm bad}(a+\epsilon d(x,z))\}\right\rfloor .
$$
Take $C_0$ sufficiently large and $\epsilon$ sufficiently small for the absolute path constants below. In particular neighboring radii differ by at most one. We have
$$
 \sum_x R_x^{-4}\le C Z,\qquad Y_x(C_1R_x)\le C/R_x\quad(R_x\ge2),   \tag{9.2}
$$
where $C_1$ is a fixed path constant and $C_0\ge4 C_1$. For the first estimate retain bad balls in increasing order of radius, skipping any whose counted faces overlap a previous one. A minimizing bad ball for $R_x<K$ meets a retained ball $(z',a')$ of no larger size, possibly itself, so $d(x,z')+a'\le C R_x$. For each retained ball the sum over all $x$ of $(d(x,z')+a')^{-4}$ is at most $C/a'$ by cubic volume growth. The retained face sets are disjoint and each pays more than $1/a'$ in action. For the second estimate a dyadic $a$ in $[R_x/4,R_x)$ cannot be bad at $x$.

For any $z$ in the support of $b_x(z)=(1-2d(x,z)/R_x)_+$ use a shortest coordinate lift of $z-x$ and visit the rounded positions
$$
                    x+\operatorname{round}(i(z-x)/R_x),
                   \qquad i=0,\ldots,R_x .
$$
Join consecutive positions by coordinate steps in fixed order. Write $P_{xz}$ for the link product along this path and set $f_x(z)=b_x(z)P_{xz}/\|b_x\|_2$, zero off the support. These quaternionic coefficient rows have unit norm. For neighboring $x,y$ put $D_{xy}=\|f_x-U_{xy} f_y\|_2$. We claim
$$
                          \sum_e D_e^4\le C Z .                   \tag{9.3}
$$

Here are the path details. Write $R=R_x$. Bounded radii use $D_{xy}\le2$. Otherwise the scalar cutoffs have normalized second-norm difference at most $C/R$: the unnormalized pointwise difference is $O(1/R)$ on $O(R^3)$ sites and their norms are comparable to $R^{3/2}$. Use the smaller normalized weight to compare the two transports on the common support. Lifts there agree in one local box because $K\le c s$. With a terminal stationary step added to the shorter path as needed, corresponding rounded positions stay within bounded distance. Indeed the unrounded positions differ by $O(1)$ from the adjacent starts and the change of denominator by at most one. Join each pair in coordinate order, starting with the edge $xy$ and ending with an empty path. Between successive joins the comparison loop has bounded length and fills with a bounded number of plaquettes in a bounded neighborhood of the first rounded position, by commuting coordinate steps past one another and canceling backtracks. By bi-invariance and telescoping the transport difference is at most the sum of the corresponding face chords, counting repetitions.

Group step indices $i$ by $a\le i<2a$ for dyadic $a\le R$, adding $i=0$ at $a=1$. For fixed $i$ any participating face has at most $C(R/a)^3$ possible targets $z$, since the unrounded position is within a constant of its base and the affine map has slope $i/R$. At $i=0$ use all $O(R^3)$ targets. All bases are within $C_1 a$ of $x$. Cauchy over $O(a)$ chords per target, followed by this preimage count for each of $O(a)$ steps and the squared weight $O(R^{-3})$, bounds the squared contribution of this group by $C Y_x(C_1a)/a$. Thus
$$
 D_{xy}\le C/R+C\sum_{a\le R}\sqrt{Y_x(C_1a)/a}.
$$
Hölder with summable dyadic weights $(a/R)^{1/6}$ gives
$$
 D_{xy}^4\le C/R^4+C\sum_{a\le R}(R/a)^{1/2}Y_x(C_1a)^2/a^2
 \le C/R^4+C\sum_{a\le R}\frac{Y_x(C_1a)}{\sqrt R\, a^{5/2}}
$$
by (9.2). For a counted face based at $p$, $R_p$ is comparable to $R_x$ since the radius before flooring is $\epsilon$-Lipschitz and $\epsilon C_1<1/4$. At each scale at most $C a^3$ centers count this face. Its total coefficient is at most $C\sum_{a\le C R_p}\sqrt{a/R_p}\le C$ over dyadic scales. This proves (9.3).

### 9.2. Projection with a variable time of travel

Take independent standard real four-dimensional Gaussian quaternions $\xi_z$. Put
$$
 \phi_x=\sum_z f_x(z)\xi_z,\quad g_x=\phi_x/|\phi_x|,
 \quad r_x=\min(1,|\phi_x|),\quad \delta_e=|\phi_x-U_{xy}\phi_y| .
$$
Each $\phi_x$ is standard, and $\delta_e$ has the law of $D_e$ times a standard Gaussian length because quaternion multiplication acts by scaled orthogonal maps. All $\phi_x$ are nonzero almost surely. For any site $i$ and $q=2,4$,
$$
 E[\delta_e^q/r_i^3]\le C D_e^q .                                \tag{9.4}
$$
Use Hölder with inverse-moment exponent $6/5$, since $18/5<4$. No independence between numerator and denominator is needed.

Let $A_e$ be a principal logarithm of $g_x^{-1}U_{xy}g_y$, choosing a fixed axis at $-1$. Then $|A_e|\le C\delta_e/r_x$ by normalizing the two vectors and comparing angle to chord. For a positively oriented link with base $x$ use
$$
                 B_e(t)=\exp\!\left((1-t/(K r_x))_+ A_e\right).
$$
This always gives the stated endpoints. The supremum squared link sum is bounded by $C\sum_e\delta_e^2/r_x^2$, with expectation at most $C\sqrt{VZ}$ by (9.3)–(9.4). For temporal changes the sum of the absolute scalar increments on each link is one and their maximum is at most $1/(K r_x)$, even for $K r_x<1$. Hence their total chord-square cost in expectation is at most $C\sqrt{VZ}/K\le CK Z$.

For each face $p$ put $R=\max_{x\in p}r_x$, $\delta=\sum_{e\in p}\delta_e$. At positive integer times fewer than or equal to $KR$ terms can be active on this face. If $\delta\ge R/2$ use $h(B_p(t))\le 2\le C\delta^4/R^4$. Otherwise all radii are at least $R/2$ since $|r_x-r_y|\le\delta_e$. At active times the four weights differ from the common weight $(1-t/(KR))_+$ by at most $C\delta/R$, and $|A_e|\le C\delta/R$. Replacing them by that common weight changes the product by at most $C\delta^2/R^2$. At common weight $u$ the product of the four signed exponentials differs from $1+u(B_p(0)-1)$ by at most $C\delta^2/R^2$ by the second derivative bound along $0\le u\le1$. Thus in both cases the positive-time sum costs at most
$$
                    CK h(U_p)+CK\delta^4/R^3 .
$$
The initial cost is $h(U_p)$. Summing expectations uses (9.4) for any chosen vertex of each face and bounded incidence, giving $CK Z$. Choose a realization with both estimates by Markov's inequality. This proves (9.1).

For the terminal argument the first estimate replaces (A) in the re-gauging of the mean-path endpoint, giving $C\sqrt{VY}+CV/K^2$. The second replaces the entire taper. If $Y\le CV/K^4$ it costs $CV\beta/K^3$ and every intermediate squared link sum is at most $CV/K^2$. The choice is existential after the entropy comparison, so no projected random coordinates enter the conditional entropy.


## 10. Scope and the remaining estimate

The [finite checks](improved97b.py) also compare the curl nullity, cofactor ratio, powers lost by omitting the gauge caps and the positive-time count when the duration is shorter than one step. They are algebra tests, without Wilson quadrature. Neither those tests nor repeated readings in the same model family confer independent standing.

**Decision.** Keep the admissible spectral window and the single common good set. A conditional path from a typical slow row now costs $O(V+\log(2+\beta))$ through §8.3. The bridge in §8.2 still spends order $V$ even for a path with zero bare action. No further optimization of that terminal exponent alone will prove the matched heat estimate. Try a comparison of the *ratio* of two bridges on typical pairs before Jensen in (7), charging only the part of the spatial action that changes upon interchanging their endpoints. In particular test Gaussian gradient modes with both endpoints free in that ratio. Reject a proof that only bounds the probability of the good set under the vacuum, discards the relative determinant, or takes space first before the terminal crossing. The absolute costs in [PE97a (5)](period97a.md) on the earlier physical periods remain open.

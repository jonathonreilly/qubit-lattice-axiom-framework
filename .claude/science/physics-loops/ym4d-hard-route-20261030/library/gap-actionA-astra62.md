# Repo search

Row 2054. Codex research text at `1fa4b6c9d`. Author only. This note grants no status.

The lead's November 8 search covered main and PRs 10114, 10133, 10134
and 10141. It records conditional covariance estimates and copies of older
hard-route notes. It predates (A). The target-specific prior file is absent.
The FINISH entries identify rows 2032 and 2034 for the weak step, row 2035
for the susceptibility test, row 2049 for (A), and GUIDE 2051 for its
small-box diagnostic. The open registry has no entry under the action-bound
name. The calibrated sign remains open. A finite test of unmarked
pressures suffices. Equations (12)–(16) locate the necessary positive response
outside the known electric strip of the magnetic interpolation.

On main at `8b11ae2bb9` the finite-clock Villain note, lines 79–94,
uses a finite abelian group. The massive Wilson-loop curvature note,
lines 120–145, uses a noncompact Dirichlet field. The twist port,
lines 73–75 and 103–109, leaves the winding activities as inputs.
In PRs 10114 and 10133, `PROBABILITY_SENSITIVE_RETURN_ASTRA.md`
515–518 still asks for all-order trace estimates. `LOCOP.md` 51–61
uses a nonwrapping container. In PR 10134, `parts/upper-chain.md`
343–348 allows a physical-volume error. In PR 10141, `library/in1.md`
205–216 imports a loaded-label sum. A phrase search of the soft-route
and research directories on those refs, main and PR 10144 found no
action-sublevel supplier. Rows 863, 1145 and check 1146 supply the
anisotropic starting interval used here.
Row 2049, (7) and (8), gives a single-box density bound and exact
removal of embedded Haar cumulants. We use its two-copy mark.
[Lead's digest](prior/repo-search-2026-11-08.md) ·
[Row 2049](gap-suscept-astra62.md#one-remaining-input)

## Which couplings are needed

**PROVED at the stated calibration.** Fix the odd integer $L>11$,
$s=2L^m$, $m\ge1$, and $q=L^i\ge256$. The two physical sides are
$t=s,qs$. In row 2049 the bare coefficient $\beta_K$ tends to
infinity and $u=4/x_t>0$ is fixed at each physical side. For any
finite $B_0$ there is $K_0$ such that $\beta_K>B_0$ at every
subsequent index of that sequence. All shifts used by (S) then obey
$\beta_K+y>B_0$ for $y\ge0$. The two thresholds for the physical
sides can be replaced by their maximum. This argument also applies on
a specified subsequence, with no conclusion at omitted cutoffs. The
Lean first-passage result gives a positive limit for
$\beta_K/(K\log L)$ under its flow, passage and fixed-offset
hypotheses. Divergence alone suffices here.
[Row 2035](gap-cub6-astra62.md#a-source-estimate-sufficient-for-6) ·
[Calibration](../lean/gapchain/GapChain/PurIo.lean#L348-L356)

**CITED, GUIDE only.** Row 2051 used $L=2$, $u=\beta$ and sides
$(4,2,6,3)$. At $\beta=2.2$ its middle-band mark was
$+49.61\pm15.24$ (five standard errors), against allowance
$0.000358$ with the pole included. Taking $B_0>2.2$ rules out this
bare regime on the required tail. The trial also changes the geometry
and the pole. The chain requires no repair on that account. The
measurements at 4 and 8 leave the comparison open.
[GUIDE 2051](gap-actionA-guide-astra62.md#verdict)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex
as authors of their text, define the torus and the Haar action in
CA-I 405–421 and 452–480. Their outline, lines 327–350 and 384–392,
gives the finite-source calculus and exact coupling shift. Its lines
31941–31953 describe the one-loop input. CA-I 3898–3917 credits
Tadeusz Bałaban's CMP 109 and 116 papers. CA-I 56343–56378 and
56424–56437 retain hypotheses on the flow. We use no independent
bound from those papers for the middle energies.
[Outline at the pinned revision](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L384-L392) ·
[Complete account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56343-L56378)

## A finite test of ordinary pressures

**PROVED from one extra input.** The input below uses unmarked log
partition functions on the four cubes. All source shifts are real and
nonnegative. The test removes the law of the eight-copy total energy
from the data to be bounded. Positivity puts that law back into the
proof. The test needs no complex zero-free region.

Set $\beta=\beta_K$, $n=tL^K$ and $M=2L^{6K+r_K}$.
Here $r_K$ is the least nonnegative integer with $L^{r_K}\ge1+\beta_K$.
Use row 2049's sides $b=(Ln,n,LM,M)$ and coefficients
$c=(1,-1,-w,w)$, $w=(n/M)^4$. The Wilson action is
$A_b=\sum_p(1-\operatorname{Re}\operatorname{tr}U_p)$ with
$\operatorname{tr}1=1$. Write $P(y)=\sum_b c_b F_b(\beta+y)$
with $F_b(B)=\log\int e^{-BA_b}dU$ and product Haar measure $dU$.
Keep $u=4/x_t$,
$d=11\log L/(3\pi^2)$ and $a=3d/(2u)$. Let
$\mu$ be the law of $S=\sum_b(A_b+A_b')$ at $\beta$ and put
$Q=\tfrac12\sum_b c_b(A_b-A_b')^2$.
The signed measure $\nu$ and the positive measure $\omega$ are
$$
 \nu(D)=\mathbb E[Q\,1_{S\in D}]+(\mu*h)(D),\qquad \omega=\mu*g.
$$
Here $h(r)=(3d/2)r^2e^{-ur}$ on $r>0$, and
$g(r)=r/[2(1+\log(1/(ur)))^{3/2}]$ on $0<r<1/u$, zero elsewhere.
Write $G(v)=\int_0^v g(r)\,dr$. Row 2049 asks for
$|\nu([0,E])|\le a\,\omega([0,E])/16$ on $[E_-,T]$.
Both endpoints are fixed before this test. $E_-$ is its small-energy
cut from (4) there. Its upper cut is $T=16W(C+6\log\beta/n)/\beta$
with $W=2\sum_b b^4$ and the absolute $C$ in that row.
A hat denotes the Laplace transform. The change of bare coupling in
the eight independent integrals gives
$$
 \widehat\nu(y)=\widehat\mu(y)\,R(y),\qquad
 R(y)=P''(y)+3d/(u+y)^3.                                      \tag{1}
$$

Fix $\tau=(1+T)^{-1}$. For an integer $N\ge1$ define
$$
 B_{N,k}(x)=\sum_{j=k}^N {N\choose j}x^j(1-x)^{N-j},
 \qquad 0\le k\le N.
$$
For a polynomial $p(x)=\sum_j p_jx^j$ and a function $f$ on the
source grid set $[p]f=\sum_j p_j f(j\tau)$. In particular
$[p]\widehat g=\int p(e^{-\tau r})g(r)\,dr$. All $B_{N,k}$ take
values in $[0,1]$ there. They increase with $x$, since adding a
success in a binomial trial can only increase its count.

**Named input (P).** Use the $N,\eta,\epsilon$ fixed below, separately
at each side and cutoff. Put $D_\epsilon^2P(y)=
[P(y+2\epsilon)-2P(y+\epsilon)+P(y)]/\epsilon^2$ and
$R_\epsilon(y)=D_\epsilon^2P(y)+3d/(u+y)^3$. Require
the $N+1$ inequalities below at every sufficiently late cutoff.
$$
 \big|[B_{N,k}]R_\epsilon\big|
    \le {a\over32}\,[B_{N,k}]\widehat g+\eta,\qquad 0\le k\le N .
                                                                    \tag{P}
$$
Thus even the curvature need not be supplied. The unknown numbers
are unmarked pressures at three grids of ordinary Wilson couplings.
The large alternating coefficients matter. A small bound on each
grid value separately need not pass the test.

**Order of choice.** Let $U$ bound the density of $\mu$ and let
$j_*>0$ be row 2049's lower bound on $\omega([0,E_-])$.
Its (7) and its small-angle event supply both at each fixed cutoff.
Let $V=18W^2+\int h$ and $D=V+(a/32)\int g$.
Then $\|\nu\|_{\rm TV}\le V$, and the densities of $|\nu|$ and
$\omega$ are bounded by $UV$ and $U\int g$. Indeed $|Q|\le18W^2$,
and convolving a density with a positive finite measure multiplies
its supremum bound by at most the mass. Set $\eta=a j_*/256$.
Choose a width $0<\delta\le 1$ with $\delta U D\le\eta$.
Set $m_*=\tau\delta e^{-\tau(T+1)}$. Choose $N$ such that
$D/(2m_*\sqrt N)\le\eta$. Finally let
$C_3=\sum_b |c_b|(12b^4)^3$ and take $0<\epsilon$ with
$3^N C_3\epsilon\le\eta$. These choices can use any tighter
certified bounds available before the test. They make no assumption
about the signs of the unknown pressures.

**Proof.** The third derivative of a box log mass is the negative
third centered moment of $A_b$. This follows by differentiating the
finite Haar integral three times. Since $0\le A_b\le12b^4$,
$|P'''(y)|\le C_3$. The forward second difference averages $P''$ at
$y+v+w$ for independent uniform $v,w\in[0,\epsilon]$. The mean of
$v+w$ is $\epsilon$. Hence $|R_\epsilon-R|\le C_3\epsilon$.
The sum of absolute power coefficients of each $B_{N,k}$ is at
most $\sum_{j=0}^N {N\choose j}2^{N-j}=3^N$.
We may use $R$ in (P) with additive error $2\eta$.

Fix a cut $E\in[E_-,T]$. On the unit interval let $f$ be zero
through $e^{-\tau(E+\delta)}$, one from $e^{-\tau E}$ onward,
and linear in between. Its Lipschitz constant is at most $1/m_*$,
by integrating $\tau e^{-\tau v}$ from $E$ to $E+\delta$.
Let $p(x)=\mathbb E f(J/N)$ for $J$ binomial with parameters $N,x$.
Then $\|p-f\|_\infty\le1/(2m_*\sqrt N)$ by the binomial variance.
The coefficients $f(i/N)$ in the Bernstein basis lie in $[0,1]$
and increase. Thus $p$ is a positive combination of the tails
$B_{N,k}$ with total weight at most one. The weights are the
successive differences, starting at zero.

The step that removes the eight-copy mass is the following.
For $0\le z\le1$, $p(zx)$ has Bernstein coefficients
$\mathbb E f(J_i/N)$, with $J_i$ binomial with parameters $i,z$.
First count the successes among $N$ trials of probability $x$.
Keep each success with probability $z$. This proves the formula.
The new coefficients still increase from a nonnegative value to
at most one. Average in $z=e^{-\tau S}$ under $\mu$. The resulting
polynomial $p_\mu$ is another positive combination of the same
tails with total weight at most one. Its power coefficients are
$p_j\widehat\mu(j\tau)$. Equation (1) and (P) now give
$$
 \left|\int p(e^{-\tau v})\,d\nu(v)\right|
 =|[p_\mu]R|\le {a\over32}\int p(e^{-\tau v})\,d\omega(v)+2\eta .
$$
Replacing $p$ by the sharp cut costs at most
$D/(2m_*\sqrt N)+\delta U D\le2\eta$ across both sides.
Thus $|\nu([0,E])|\le (a/32)\omega([0,E])+4\eta$.
Since $\omega([0,E])\ge j_*$, this is within (A), with room left.
The proof is finite at each cutoff. It gives no useful upper bound
on the computational cost as $K$ increases.

**A fixed source window can furnish the same data.** At fixed cutoff
one can even use only bare shifts in $[0,1]$, with an explicit loss
of precision. Let $Y=N\tau+2\epsilon$,
$D_0=12\max_b b^4$, and $m_b(y)=Z_b(\beta+y)/Z_b(\beta)$.
For $0\le y\le Y$, $m_b(y)\ge e^{-YD_0}$. Choose $\rho>0$ with
$$
 \rho\le e^{-YD_0}/4,\qquad
  8\,3^N(1+\textstyle\sum |c_b|)\rho e^{YD_0}\le\eta\epsilon^2/2 .
$$
First take an integer $l\ge1$ with $(YD_0)^{l+1}/(l+1)!\le\rho/2$.
It exists since successive term ratios eventually fall below $1/2$.
Then take $h_0>0$ with $lh_0\le1$ and $Yh_0D_0^2\le\rho$.
For $0\le v\le D_0$, put $v_h=(1-e^{-h_0v})/h_0$.
Integration gives $0\le v-v_h\le h_0v^2/2$. Hence
$\sum_{k=0}^l(-y v_h)^k/k!$ approximates $e^{-yv}$ within
$\rho$, by the real Taylor remainder and the derivative bound for
the exponential on the nonnegative energy axis. Its box expectation
is a linear combination of $m_b(ih_0)$, $0\le i\le l$.
The resulting positive approximation to each $m_b(y)$ has log
error at most $2\rho e^{YD_0}$. The constants $F_b(\beta)$ drop
out of the second differences. After differencing and filtering,
the error is at most $\eta/2$ by the choice of $\rho$. Thus the
ordinary test with the reconstructed values and additive allowance
$\eta/2$ proves (P) as printed. The statement concerns exact
input values or enclosures propagated through these coefficients.
No uniform conditioning or completed computation is claimed.

## What drops out on the populated middle interval

**PROVED on the Wilson measure.** Let $F(E)=\Pr_\beta(S\le E)$.
Write $X$ for the four actions on $Ln,n$, and $R_0$ for the four
on $LM,M$, each summed within its group. Thus $S=X+R_0$.
Split $Q=Q_s+Q_M$ along the same groups, including the factor $w$
and its signs in $Q_M$. Let $V_b=\operatorname{Var}_{b,\beta} A_b$.
For each fixed $p>0$, uniformly over cuts with $F(E)\ge p$,
$$
 \begin{split}
 {\nu([0,E])\over F(E)}
 &=\sum_b c_bV_b+{3d\over u^3}
    +{\mathbb E_X C_M(E-X)\over F(E)}+o(1),\\
 {\omega([0,E])\over F(E)}&=G(\infty)+o(1),\\
 C_M(z)&=\operatorname{Cov}\big(Q_M,1_{R_0\le z}\big).
 \end{split}                                                     \tag{2}
$$
Here and below the cutoffs tend to infinity at fixed physical side.
Thus one may replace the two physical-box marks by their ordinary
variances with vanishing absolute error on this range. Their total
energy $X$ still enters $F(E)$ and translates the auxiliary
covariance $C_M$ before averaging.

To prove this, take $U=C_L(1+\beta)/M^2$ from row 2049, (7).
The law of $R_0$ and the law of $S$ each contain an independent
box of side at least $M$. Their distribution functions are
$U$-Lipschitz. Since $0\le X\le C_L n^4$ and $|Q_s|\le C_L n^8$,
subtract the constant $\Pr(R_0\le E)$ in the covariance with
$Q_s-\mathbb E Q_s$. The error is at most $C_L n^{12}U$.
By independence the other covariance is exactly the numerator
in the last term of (2). For $k=h,g$,
$$
 \left|(\mu*k)([0,E])-F(E)\int k\right|\le U\int_0^\infty r k(r)\,dr .
$$
Both first moments are finite, and $\int h=3d/u^3$.
Since $M\ge2(1+\beta)L^{6K}$ and $n=tL^K$,
$n^{12}U\le C_{L,t}/(1+\beta)$. Division by $F(E)\ge p$ proves (2).
This uses the actual scale of the auxiliary cube. Fixing $M/n$ would
lose the estimate. The proof also bounds each error before division
at every cut. Relative control for $F(E)\downarrow0$ still uses (P)
or another lower-tail estimate.

There is a one-box way to attack the remaining term in (2).
Let $\sigma_b^2=V_b$. For $b=M,LM$ couple one action to a Gaussian
with the same mean and variance. Write $e_b=(\mathbb E|A_b-Y_b|^2)^{1/2}$
for the error under any such coupling. Then for every $z$,
$$
 |C_M(z)|\le 2w\sum_{b=M,LM} e_b(\sigma_b+U\sigma_b^2).          \tag{3}
$$
Use independent copies of this coupling at the marked side.
The distribution function of the other pair has Lipschitz constant
at most $U$. Replacing the half-squared difference in the mark by
its Gaussian counterpart costs at most $2\sigma_b e_b$.
Indeed the difference of the two pair differences has second
moment $2e_b^2$, and their sum has second moment at most
$8\sigma_b^2$. Next replace the pair sum in the distribution
function. The centered Gaussian half-square has second moment
$2\sigma_b^4$, and the change of the pair sum has second moment
$2e_b^2$. Cauchy–Schwarz gives cost $2U\sigma_b^2e_b$.
The Gaussian sum and difference have zero covariance. Their joint
Gaussian characteristic function factors, so they are independent.
The centered Gaussian term therefore integrates to zero.
The zero-variance case gives zero directly. Multiplication by
the two coefficient magnitudes proves (3).

For example, $\sigma_b\le C_L b^2/(1+\beta)$ and
$e_b\le C_L/(1+\beta)$ would give
$|C_M|\le C_L n^4/[M^2(1+\beta)^2]$. These two estimates are
additional hypotheses for this example. Row 2049's upper density
bound proves the smoothing used in (2) and (3). It alone gives
neither the variance upper bound nor this Gaussian coupling rate.
Even if (3) is small, the **signed** bare term $\sum c_bV_b+3d/u^3$
in (2) still has to fit the allowance.

## Surviving plaquette supports at the true bare coupling

**PROVED.** A set of plaquettes split across a forest contributes zero
to the pressure test, at every source and every size. This includes
sets whose diameter exceeds the shortest period. On a growing source
interval we also bound every nonsingleton support whose plaquettes
share one coordinate direction.

For a set $D$ of distinct plaquettes, let $F_D(B)$ be the log Haar
integral with the Wilson action only on $D$. Put
$$
 L_D(B)=\sum_{D'\subseteq D}(-1)^{|D|-|D'|}F_{D'}(B).
$$
Summing $L_D$ over the subsets of the full torus gives $F_b$ exactly.
The coefficient of $F_{D'}$ in the sum is $(1-1)^{|D_{\rm full}\setminus D'|}$.
This finite identity resums all repetitions of each plaquette at the
actual $B$. It requires no convergence of a strong-coupling expansion.

Split $D=D_1\sqcup D_2$ into nonempty plaquette sets. Suppose their
common links form a forest. Integrate the private links of either
set while fixing its common links. The result is invariant under
vertex gauges on the forest, by Haar invariance on the private links.
Starting at each root, fix the endpoint gauges in order. This sets
every forest link to one. Thus each partial integral
is constant in the common links, including when other vertices of
the two sets coincide. The full integral factors. This works for all
subsets of the two sets because every subgraph of a forest is a
forest. In $L_D$ each additive log term now sums to zero over the
subsets on the other side. In particular a plaquette with one free
link kills every nonsingleton coefficient containing it in which that
link is free. The other three links form a forest.

Embedded sets also cancel in the four-box contrast whenever their
rooted translates lift with the same incidence data on all four
boxes. One can mark a plaquette, sum over roots and divide by the
number of plaquettes in the set. The per-site rooted list then
agrees, and $\sum c_bb^4=0$. This is the local cancellation of
row 2049, (8), applied directly to subset log masses. The forest
test removes more sets, including open strips that wind once.

Fix $0<\delta_0<1$. We work on the growing real source interval
$$
                    0\le B\le n^{1-\delta_0}.                   \tag{4}
$$
It contains the bare coupling and every fixed positive shift on
the first-passage calibration. For a more general sequence one
uses the displayed range directly. Let
$z_B=\int e^{-B(1-\operatorname{tr}U)}dU$ and
$p_B=e^{-B(1-\operatorname{tr}U)}/z_B$ on SU(2).

For the convolution estimate we use the normalized multipliers from
row 1145, (1)–(2), checked in row 1146. For
$\chi_j(\theta)=\sin(j\theta)/\sin\theta$ put
$r_j=\int(\chi_j/j)p_B\,dU$. The coefficient of $\chi_j$ in
$p_B^{*m}$ is $jr_j^m$, $r_1=1$, and
$0\le r_j\le\exp[-(j-1)/(1+6B)]$. At $B=0$ the kernel is Haar.
These are the Wilson multipliers of Ethan Sussman and Levent Alpoge
with Claude and Codex, outline GL3, 2197–2231, normalized by $z_B$.
Also $\|p_B\|_\infty\le C(1+B)^{3/2}$. Integrate the Haar angle
density $(2/\pi)\sin^2\theta$ up to $1/\sqrt{1+B}$ and use
$1-\cos\theta\le\theta^2/2$ for a lower bound on $z_B$.
[Row 1145](gap-solve2-astra62.md#1-straight-winding-holonomies-at-fixed-physical-size) ·
[Outline GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231)

The derivatives of $r_j$ of orders one and two have magnitudes at
most 2 and 8. Differentiate its normalized integral, using action
in $[0,2]$, $|\chi_j|\le j$, and the centered square minus the
variance for the second derivative. Parseval gives
$\sum_j j^2|r_j|^2=\|p_B\|_2^2\le\|p_B\|_\infty$.
For $k=0,1,2$ and $m\ge5$ we obtain
$$
 \|\partial_B^k(p_B^{*m}-1)\|_\infty
 \le C m^2(1+B)^{3/2}\exp[-c(m-4)/(1+B)].                     \tag{5}
$$
For each $j\ge2$ differentiate $r_j^m$. Keep two powers of
$|r_j|$ for Parseval and at least $m-4$ for the exponential.
The $j=1$ coefficient is constant. This gives an absolutely
summable series for each differentiated convolution. Its coefficients
also follow by differentiation of the finite group integral, which
identifies the series with the continuous derivative by completeness.

**PROVED for a whole class of branching supports.** Let $\mathcal T$ be
all plaquettes containing a fixed coordinate direction. At each $b$
one has, for every fixed $j>0$ and $0\le B\le b^{1-\delta_0}$,
$$
       \sum_{\substack{D\subseteq\mathcal T\\ |D|>1}}
             |L_D''(B)|=o(b^{-j}).                               \tag{6}
$$
The estimate is uniform in $B$ on that interval. The number of allowed
sets grows exponentially in the lattice volume. This is an absolute
sum **after** resumming the repetitions of each plaquette. Singleton
terms cancel exactly in the four-box contrast. A union over the four
choices of direction has the same bound, up to a factor of four.
This includes every coordinate two-torus and every unit transverse
square swept along a periodic axis, with all four lateral faces.
Thus these winding supports have vanishing ordinary susceptibility
on (4), even after summing over their positions.

Call the chosen coordinate time. A spatial edge $e$ has a column
of $b$ temporal plaquettes. At fixed temporal links, change the vertex
gauge along each time line to put all temporal links except the seam
to one. The spatial links stay independent Haar integration variables
under this change. The seam products $v_x$ at distinct spatial sites
are independent Haar variables when the temporal links are averaged.
In one column let $U_t(e)$ denote the spatial link at time $t$.
Off the seam its normalized weight between adjacent links is
$p_B(U_t(e)U_{t+1}(e)^{-1})$, up to inversion or cyclic order.
The seam weight includes $v_x,v_y$ at the two endpoints.
If any factor is absent, the cycle opens. Integration from its free
ends gives one, even at the seam, by invariance of Haar probability.
If all $b$ factors are present, integrate all the $U_t(e)$ but one.
The result is $p_B^{*b}(W_e)$, with $W_e$ a word in that remaining
link and $v_x,v_y$. This is the same elementary convolution used
in (5). Different columns have distinct spatial links. For an
arbitrary $D\subseteq\mathcal T$ we have therefore obtained the
exact identity
$$
 F_D(B)=|D|\log z_B+
 \log\int\prod_{e:\,{\rm column}(e)\subseteq D}
                  (1+h_e(B))\,d\pi,\qquad h_e=p_B^{*b}(W_e)-1 . \tag{7}
$$
The probability $\pi$ is fixed. The $h_e$ need not be independent.

Here is the absolute summation in (6). Use variables $x_e=0,1$ to
select complete columns. A polynomial in these variables has one
coefficient for each subset, with $x_e^2=x_e$. Its norm is the sum
of absolute coefficients after collecting equal subsets. Multiplication
takes the union of two subsets, so the norm of a product is at most
the product of its norms. Put $H=\int\prod_e(1+x_e h_e)d\pi-1$,
and let $m_0=3b^3$ be the number of spatial edges. Let $\epsilon_b$
bound the suprema of $h_e,h_e',h_e''$ using (5) with $m=b$.
Expansion and the product rule give
$$
 \begin{split}
 \|H\|&\le(1+\epsilon_b)^{m_0}-1,\\
 \|H'\|&\le m_0\epsilon_b(1+\epsilon_b)^{m_0-1},\\
 \|H''\|&\le m_0\epsilon_b(1+\epsilon_b)^{m_0-1}
       +m_0(m_0-1)\epsilon_b^2(1+\epsilon_b)^{m_0-2}.
 \end{split}
$$
All three bounds decay faster than every inverse power of $b$ on
the stated interval. Once $\|H\|<1/2$, the geometric series gives
$\|(1+H)^{-1}\|\le2$. The log series converges in the same norm.
Its second derivative has norm at most $2\|H''\|+4\|H'\|^2$.
For example, evaluation on each Boolean vector gives the usual
scalar derivative identity. Equality on all such vectors gives
coefficient equality by subset inversion. Replace $x_e$ by the
product of the $b$ face indicators in its column. Distinct spatial
edge sets give distinct face sets. The nonconstant coefficients of
the log are exactly the $L_D$ for unions of complete columns in
(7). All other nonsingleton coefficients vanish. This proves (6)
even with branching in the spatial graph. The proof also bounds
the forward second differences whenever the arguments of
the difference lie in the stated range, by averaging $L_D''$ there.

## The pole and the two known Wilson terms in the stronger test

For a finite signed energy measure $\gamma$, use
$$
       \mathcal N_u(\gamma)=\sup_{v>0}{|\gamma|([0,v])\over G(v)} .
$$
**PROVED.** If $\mathcal N_u(\gamma)\le A_0$, then
$|[B_{N,k}]\widehat\gamma|\le A_0[B_{N,k}]\widehat g$
for every $N,k,\tau$. Indeed $B_{N,k}(e^{-\tau r})$ is nonnegative
and decreasing in $r$. Integrate its level sets, which are initial
intervals. The bound includes the constant polynomial by taking
$v\to\infty$. Convolution with any probability of nonnegative
energy also preserves the cumulative bound by integration over
translations. For a log-mass term whose curvature has transform
$\widehat\gamma$, its forward second difference multiplies $d\gamma$
by $\phi_\epsilon(r)=[(1-e^{-\epsilon r})/(\epsilon r)]^2$,
with value one at zero. Indeed it averages the two independent
shifts used in the proof of (P). Since $0\le\phi_\epsilon\le1$,
the same bound holds for this difference.

For $0<v\le1/u$, integration on $[v/2,v]$ gives
$$
 G(v)\ge c_g v^2(1+\log(1/(uv)))^{-3/2},\qquad
 c_g={3\over16(1+\log 2)^{3/2}}.                                \tag{8}
$$
For $v\ge1/u$, $G(v)=G(1/u)$. This handles the end of the support
of $g$ without a pointwise density comparison.

**PROVED given row 2049's size estimate.** That row, (5) and (9),
extracts $k_b$ from the fixed-box Wilson density and obtains
$|k_b-k_\infty|\le C b^{-2}$. Its integrated estimate concerns (S).
The entire explicit curvature of $\sum c_b\log(\log(\beta+y)+k_b)$
has an inverse Laplace measure with
$$
                 \mathcal N_u\le C_u n^{-2}/\sqrt{\log\beta}.    \tag{9}
$$
To see this, take any $\kappa$ between two of the bounded $k_b$.
For late $\beta$,
$$
 {1\over\log(\beta+y)+\kappa}
   =\int_0^\infty e^{-\kappa z}(\beta+y)^{-z}\,dz .
$$
This is the Laplace transform of a **positive** measure in energy
$r$. For $z>0$ use the gamma integral with density
$r^{z-1}e^{-\beta r}/\Gamma(z)$ and apply Tonelli. Its total mass
is finite by the displayed formula at zero. Multiplying by $r^2$
gives the second derivative in $y$. Its total mass is at most
$C/[\beta^2(\log\beta)^2]$. Up to a cut $v>0$ its mass is at
most $e$ times its transform at $y=1/v$, since $e^{-r/v}\ge e^{-1}$
below the cut. The transform there is
$$
 {D^{-2}+2D^{-3}\over(\beta+1/v)^2},\qquad
 D=\log(\beta+1/v)+\kappa .
$$
When $v\le1/u$, $1+\log(1/(uv))\le C_u\log(\beta+1/v)$ and
$D\ge\tfrac12\log(\beta+1/v)$ for late $\beta$. Divide by (8).
The result is bounded by $C_u/\sqrt{\log\beta}$. Above $1/u$
use the total mass bound. Integrating this positive kernel in
$\kappa$ gives each log difference with its sign. The sum of
the two interval lengths with weights $1,w$ is $O(n^{-2})$ by
the cited size estimate. This proves (9) in total variation.
It does not use an unproved uniform remainder for the fixed-box saddle.

**PROVED given the fixed-box coefficient in row 2049.** Write
$b_1=4\sum c_b\ell_b$ using that row's last coefficient calculation.
It is bounded on the sequence. The curvature of the explicit pressure
term $b_1/(\beta+y)$ has inverse measure $b_1 r^2e^{-\beta r}dr$.
Its $\mathcal N_u$ is
$O_u(|b_1|(1+\log(\beta/u))^{3/2}/\beta)$. For $v\le1/\beta$
use $|b_1|v^3/3$ and (8). Writing $z=\beta v$ bounds the remaining
factor by the supremum of $z(1+\log(1/z))^{3/2}$ on $(0,1]$,
which is finite by differentiation. For $v\ge1/\beta$ divide the
total mass $2|b_1|/\beta^3$ by $G(1/\beta)$. Thus both actual
Wilson subtractions cost $o(1)$ in every test in (P), relative to
its positive envelope, even for $N$ depending on the cutoff.
They cannot produce a pole with fixed $u$ in this norm.
[Row 2049, logarithmic finite part](gap-suscept-astra62.md#size-dependence-of-the-logarithmic-finite-part) ·
[Row 2049, bare pole](gap-suscept-astra62.md#the-part-of-the-trial-pole-that-remains-to-be-produced)

**PROVED for an effective one-step law.** Consider the unmarked
pressure $\tfrac32\log[(u-d+y)/(u+y)]$, with $0<d/u\le1/2$.
This is the exact log change for inverse coupling decreasing by $d$
in a terminal pressure $\tfrac32\log u$. Its curvature plus
$3d/(u+y)^3$ has signed energy density
$$
       -\tfrac32 r e^{-ur}(e^{dr}-1-dr).                         \tag{10}
$$
The formula follows by transforming $r e^{-vr}$. Taylor's integral
remainder gives $0\le e^s-1-s\le s^2e^s/2$. Thus the absolute
density in (10) is at most $(3d^2/4)r^3 e^{-ur/2}$.
For $v\le1/u$ integrate this without the exponential and use (8).
The function $z^2(1+\log(1/z))^{3/2}$ is at most one for $0<z\le1$,
since $1+h\le e^h$ for $h\ge0$. For $v\ge1/u$ integrate the bound
on the full half-line and use $G(1/u)\ge c_g/u^2$. This gives
$$
 \mathcal N_u\big((10)\,dr\big)\le (72/c_g)(d/u)^2
                              =(48/c_g)\,a(d/u).
$$
For example $d/u\le c_g/(48\cdot256)$ puts the error below $a/256$
in every exact-curvature test at once. Using a forward difference
on the log while adding the exact pole also leaves
$(1-\phi_\epsilon)h\,dr$. Since $1-\phi_\epsilon\le\epsilon r$
and $\mathcal N_u(r h\,dr)<\infty$ by (8) and the exponential
tail, its cost can be made at most $a/256$ by reducing $\epsilon$
before testing. This smallness restriction on $d/u$ is for the
effective comparison only. The implication (P) to (A) holds for
every stated $u>0$. Identifying the remaining Wilson pressure at
the specified calibration with this effective law to the required
accuracy is open. The sign in (10) comes from an explicit model
for the weak step, and is not asserted for the remaining Wilson supports.

## Turning on the other plaquettes

**PROVED on the Wilson measure, on the source interval (4).** The
first two orders in the purely spatial plaquette coupling are bulk
terms, to errors smaller than any inverse power of the side. The
remaining ordinary variance contrast has an exact formula involving
a third cumulant. This also treats some supports with no common
coordinate direction.

Choose time as in (7). Write $A_e$ for the temporal action and
$A_m$ for the sum of the three spatial plaquette actions per site.
Let
$$
 F_b(B,z)=\log\int \exp(-B A_e-z A_m)dU,\qquad
 r(B)=\int \operatorname{tr}(U)\,p_B(U)dU .
$$
The isotropic log mass is $F_b(B,B)$. At $z=0$ the spatial
mean and variance satisfy
$$
 \begin{split}
 \mathbb E_{B,0} A_m&=3b^4,\\
 \operatorname{Var}_{B,0} A_m&=
  {3b^4\over4}{1+r(B)^4\over 1-r(B)^4}+o(b^{-j}).              \tag{11}
 \end{split}
$$
The first mean is exactly $3b^4$. Flip one spatial link and all its
time translates by the central sign. This preserves the temporal
action and reverses the marked trace. Row 1145, (21), uses this flip,
the second moment $1/4$, and the four-link eigenvalue $r^4$. Its §8
computes the stationary correlation below. Here the estimate also
controls the finite cubic projection and its two $B$ derivatives.
The variance error obeys the same bound after zero, one or two $B$ derivatives,
for each fixed $j$ uniformly on $0\le B\le b^{1-\delta_0}$.

Take two marked time slices separated by the shorter cyclic distance
$\ell\le b/2$. Use a seam in the complementary arc. Integrating the
interior of that arc leaves one factor $p_B^{*(b-\ell)}(W_e)$
per spatial edge. In the shorter arc the starting spatial links are
independent Haar, and each edge takes $\ell$ independent group steps
of density $p_B$. The remaining seam variables are integrated with
Haar law. To obtain the normalized two-slice expectation, multiply
this short-arc law by the product of the long-arc factors and divide
by its mean. The formulas follow by the same edge integrations as
(7). For coincident marks use $\ell=0$.

Each long-arc factor differs from one by $o(b^{-j})$ in the first
three bounds of (5). There are $3b^3$ factors, so their product
minus one and its first two derivatives still satisfy $o(b^{-j})$
for every fixed $j$. The short-arc law also depends on $B$.
Its first derivative divided by its density is bounded by twice
the number of steps. Its second derivative divided by the density
is bounded by eight times the square of one plus that number.
These bounds follow by differentiating the product of the normalized
$p_B$'s, each with centered action bounded by 2. There are at most
$3b^4$ steps. Thus removing the long-arc factors in an expectation
of a fixed bounded mark costs $o(b^{-j})$ through two derivatives.
The denominator tends uniformly to one with the same error, so the
claim applies after division as well.

In the short-arc law a single plaquette trace has mean zero.
If the two spatial plaquettes differ as spatial edge sets, at least
one spatial edge occurs in only one mark. Its link at that time
is Haar and independent of all the other edge paths. Integration gives
zero for their trace product. If the spatial plaquettes agree,
conditionally on the starting links, each of the four terminal
link matrices has mean $r^\ell$ times its starting matrix.
Indeed the mean of one group step is $r$ times identity by
conjugation invariance, also for an inverse step. Independence
over edges gives $r^{4\ell}$ times the starting trace. The
holonomy at time zero is Haar, and its normalized trace is one
coordinate of a uniform unit quaternion. Its second moment is
$1/4$ by coordinate symmetry and the unit norm. The covariance
of the two matching spatial actions is therefore $r^{4\ell}/4$,
up to the error already bounded.

For each of the $3b^4$ first plaquettes, sum this covariance over
the second plaquette and the time offsets. The cyclic sum can be
replaced by $1+2\sum_{\ell\ge1}r^{4\ell}$ at cost $o(b^{-j})$
through two derivatives. To check the tail, use the bound for
$r=r_2$ in (5)'s proof and $|r'|\le2$, $|r''|\le8$. For
$\ell\ge b/2$ the differentiated summands are bounded by
$C(1+\ell)^2(1-c/(1+B))^{4\ell-2}$. Keep one exponential
$\exp[-c'b/(1+B)]$ and sum the rest as a geometric series and
its first two derivatives. This costs at most a polynomial in
$1+B$. The possible single offset at $b/2$ has the same bound.
The number of errors from individual plaquette pairs is polynomial
in $b$. This proves (11).

Write $\mathcal D$ for the four-box contrast and let
$\kappa_{3;b,B,z}(A_m)$ be the centered third moment of $A_m$.
Taylor's formula in $z$, at each fixed $B$, gives the **exact**
remainder
$$
 \begin{split}
 I(B)&=B^3\int_0^1(1-v)^2\,
             \mathcal D\,\kappa_{3;b,B,vB}(A_m)\,dv,\\
 \mathcal D F_b(B,B)
 &=\mathcal D\left[F_b(B,0)-B\mathbb E_{B,0}A_m
              +\tfrac12 B^2\operatorname{Var}_{B,0}A_m\right]
              -\tfrac12 I(B).                                  \tag{12}
 \end{split}
$$
All source derivatives exist by compactness and positivity of the
finite real integrals. In the brackets, (7) gives the common bulk
$3b^4\log z_B$ with a negligible residual. Both expressions in
(11) also have common coefficients per site. Since
$\sum c_b b^4=0$, the bracket and its first two $B$ derivatives
are $o(n^{-j})$ on (4), for all fixed $j$. Multiplication by
$B^2$ costs at most a polynomial there. In particular
$$
              \sum_b c_b V_b(\beta)=-I''(\beta)/2+o(1)          \tag{13}
$$
on the first-passage sequence. The derivative in (13) acts also on
the argument $vB$ of the cumulant.

This gives a specific sign test at the true weak coupling. At the top
cut $T$, the probability of $S>T/2$ is at most $e^{-3DW}$ with
$D=C+6\log(\beta)/n$, by the proof of row 2049, (1). Multiplying
by $18W^2$ still gives $o(1)$. The discarded convolution is bounded
by $e^{-3DW}\int h+\int_{T/2}^\infty h$, also $o(1)$. Thus (A) requires
$$
       \big| I''(\beta)-6d/u^3\big|
                      \le (a/8)G(\infty)+o(1).                  \tag{14}
$$
Since $G(\infty)\le1/(4u^2)$ and $a=3d/(2u)$, the allowance
is at most $3d/(64u^3)$, or $1/128$ of the required center.
For a populated interior cut, (2) and (13) give the same test with
$2\mathbb E_X C_M(E-X)/F(E)$ subtracted from $I''(\beta)$.
This identifies the missing source of the sign after summing the
pure temporal sector and the first two spatial orders. No sign
has been proved for the integral in (12). At all other source
shifts (12) remains an identity, but (4) need not apply.

## A real interval of the magnetic interpolation

**PROVED using rows 1145 and 1146.** A whole interval at the
electric end of (12) can be removed from (13). Row 863 introduced
this interpolation. Row 1145, §§7–8, supplies the electric bridge
construction, its convergent expansion for a small complex spatial
coupling, and the stationary plaquette correlation used in (11).
Row 1146 checked that construction. Its comparison (22) doubles
time at a fixed spatial side and fixed temporal coupling. Here we
need four cubic volumes and derivatives of the temporal coupling.
The following extension makes those two changes.
[Row 1145](gap-solve2-astra62.md#7-continuing-from-the-exactly-seeded-electric-theory) ·
[Check 1146](gap-solve2-check-opus.md#step-3-section-7-l258-309-the-block-polymer-expansion-and-22)

Fix a real $B\ge1$ in (4). Choose $h$ to be the least power of $L$
at least $A(1+6B)$, with the fixed $A$ chosen below. Minimality gives
$h<LA(1+6B)$.
For late $K$, $h$ divides all four sides since $n=2L^{m'}$,
$h<n/2$, and the other three sides have at least that power of $L$.
There are constants $c_*,c',C>0$, independent of $K,B$, such that
on a complex bidisk about $(B,0)$ one has
$$
 \sup_{|\zeta-B|,|z|\le c_*/h}
       |\mathcal D F_b(\zeta,z)|
       \le C n^4 e^{-c'n/h}.                                    \tag{15}
$$
The logarithms here are the branches real at $(B,0)$.

Use the normalized length-$h$ bridges of row 1145 at the **fixed**
real coefficient $B$, with independent Haar spatial endpoints and
a prescribed seam gauge. Its temporal endpoint density is $D_h$.
Keep the magnetic insertion of that row, in the shifted-action
convention. Replace its temporal factor $D_h$ by
$$
               D_h\exp[-(\zeta-B)A_{\rm col}],
$$
where $0\le A_{\rm col}\le2h$ is the action in this column block.
The common scalar removed from the mass is $z_B^{3b^4}$. The
product expectation is now the desired two-variable integral.
The temporal factor reads its original edge, its endpoints and
its own bridge. Thus the old dependency graph and its closed
neighborhood bound 64 still work at a prescribed seam gauge.

For the order of constants take $\sigma>0$ as in row 1145, §7,
with $\sigma e^2\le1/(4\cdot64^3)$. Its (1)–(2) give
$\|D_h-1\|_\infty\le\sum_{j\ge2}j^2e^{-A(j-1)}$.
Choose $A\ge1$ so this is at most $\sigma/4$.
Choose $c_*>0$ so $(1+\sigma/4)(e^{2c_*}-1)\le\sigma/2$.
Both temporal and magnetic factors differ from one by at most
$\sigma$ on the bidisk. The absolute connected-log bound of
row 1145, lines 288–295, applies verbatim with these factors.
It bounds the sum of absolute terms, weighted by the exponential
of their total label count, by $6b^4/h$. The proof uses the
rooted-tree theorem of Ethan Sussman and Levent Alpoge, with Claude
and Codex as authors of their text, outline 1271–1284, 1310–1340.
[Outline theorem](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1310-L1340)

For the change of volume, root a connected list at a label occurrence
and divide by its number of occurrences. Neighboring labels move
at most one block in time and at most two spatial lattice steps.
A list with total count $m<b/(16h)$ lifts from its root without any
extra periodic identifications. The seam can be moved outside its
time interval by the vertex gauge change of row 1145, line 295.
The added temporal action transforms with the two endpoints, so
that same change preserves it. Its rooted weight per coarse site
is now independent of $b$ and of the seam gauge. Sum such rooted
weights on the infinite block lattice, including the longer lists
there, to obtain a common coefficient $\theta(\zeta,z)$.
For justification, any finite set of rooted list shapes embeds in
a sufficiently large periodic box with side divisible by $h$.
The absolute weighted sum per coarse site of these shapes is at
most 6 by the preceding bound and translation invariance with
identity seam. Taking the supremum over finite sets proves absolute
and locally uniform convergence on the bidisk.

For each $b$ use its own cutoff $b/(16h)$ on list length. The log
mass at each prescribed seam equals
$3b^4\log z_B+(b^4/h)\theta$ up to an error at most
$12(b^4/h)e^{-b/(16h)}$. This tends to zero uniformly for $b\ge n$
in (4). Average the exponential over the seam gauge. If the error
is bounded by $s<1/4$, its exponential differs from one by at most
$e^s-1$, and the log of that average costs at most $4s$ by its
convergent power series about one. This proves the same bound,
up to a constant, after projection. The two common coefficients
cancel since $\sum c_bb^4=0$. Using
$\sum |c_b|b^4=2(L^4+1)n^4$ gives (15).

At a specified $B=\beta_K$ in (4), set
$v_0=\min(1,c_*/(4hB))$. **Hold $v_0$ and $h$ fixed when taking
derivatives at that $B$.** For $v\le v_0$, the point
$(\zeta,v\zeta)$ stays in a smaller bidisk when
$|\zeta-B|\le c_*/(4h)$, taking $c_*\le1$. The third $z$ derivative
of $\mathcal D F$ is the negative of the cumulant in (12).
Cauchy's formula in $z$, then twice in $\zeta$, bounds the
contribution of $0\le v\le v_0$ to $I''(B)$ by
$$
       C(1+B)^3 h^5 n^4 e^{-c'n/h}=o(n^{-j})
                           \qquad\hbox{for every fixed }j.       \tag{16}
$$
In particular (14) requires the indicated positive response from
$v_0<v\le1$. This uses the thermal strip already on file and
controls its contribution to the new signed four-cube derivative.
The strip shrinks in $v$ as the bare coupling grows. Its estimate
does not continue itself to the isotropic endpoint.

At this stage the signed quantity can also be read directly from
ordinary finite-volume joint cumulants. Put $D_v=A_e+vA_m$.
Inside (12) the integrand for $I''(B)$, apart from $(1-v)^2$ and
the contrast, is
$$
 6B\,\kappa(A_m,A_m,A_m)
 -6B^2\,\kappa(A_m,A_m,A_m,D_v)
 +B^3\,\kappa(A_m,A_m,A_m,D_v,D_v).                             \tag{17}
$$
All three use the same positive law at $(B,vB)$. One derivative
along this ray inserts $-D_v$ into a joint cumulant, by differentiating
its log generating function. Applying this twice and using the
product rule on $B^3$ proves (17). Equation (16) pays for the first
part of the integral. Equations (13)–(14) give the required sign and
tolerance for the rest at the bare endpoint. For (A) the pressure
tests in (P) must still hold across the full set of filters.

## Strength of the extra input

**PROVED for positive action laws.** Removing $\mu$ from the
pressure test imposes a real restriction. Near-cancelling action
shifts can pass (A) with ample slack and fail (P) on a fine mesh.
This also explains why a failure of (P) would leave (A) open.

Fix $\tau,u,d>0$, choose $r=2/u$ and $A_*=aG(\infty)$.
In the slot with coefficient $-1$ use a compound Poisson energy
with jump intensity $h(v)dv/v^2$, as in row 2049. Add independent
Poisson jumps of size $r+\ell$ with mean $A_* /(r+\ell)^2$ there.
In the $+1$ slot add Poisson jumps of size $r$ with mean $A_*/r^2$.
Take $0<\ell<r$. In all four slots also add independent uniform
energies on $[0,1/(16u)]$. The common uniform log masses cancel
in $P$ since $\sum c_b=0$.
For a finite Poisson jump intensity $\lambda$, summing the Poisson series
gives log Laplace transform $\int(e^{-yv}-1)d\lambda(v)$.
Equation (1) then gives
$$
 R(y)=A_*(e^{-yr}-e^{-y(r+\ell)}),\qquad
 \nu=A_*\mu*(\delta_r-\delta_{r+\ell}).
$$
For the second identity, Laplace uniqueness follows on setting
$x=e^{-v}$ and using density of polynomials on $[0,1]$. All measures here have finite total variation.

For $E<r$ the residual is zero. Elsewhere its cumulative magnitude
is at most $16u A_*\ell$ because one independent uniform already
bounds the density. The event of no Poisson jumps in any copy has
probability at least $\exp[-2(a+2A_*/r^2)]$. On that event the
uniform energies sum to at most $1/(2u)$. Thus for $E\ge r$ the
comparison mass $\omega([0,E])$ is at least this probability times
$G(\infty)$. Choose $\ell$ small enough to put the residual below
$(a/64)\omega([0,E])$ everywhere.

For the unsmoothed test, take $k/N\to e^{-\tau(r+\ell/2)}$.
The binomial variance bound gives $B_{N,k}(e^{-\tau r})\to1$ and
$B_{N,k}(e^{-\tau(r+\ell)})\to0$. For large enough finite order
the left side with true $R$ exceeds $A_*/2$, while the envelope
in (P) is at most $A_*/32$. The choice of $\eta$ and the forward
difference together can cost at most $2A_*/256$. A prescribed
finer order preserves the failure. Conditional on $i$ successes
among more trials, the probability of at least $k$ successes among
the first $N$ increases with $i$. Hence the lower-order tail is a
positive combination of higher-order tails with total weight at
most one.

The example also permits bounded energies. Truncate the compound
energies by conditioning each on being at most $R_*>r+\ell$,
keeping the uniforms independent. Below $R_*$ the original and
conditioned cumulative measures differ only by the common
normalization, since each energy entering the sum is nonnegative.
Above $R_*$ the signed and positive measures converge in total
variation as $R_*\to\infty$. Bound the change on the discarded
event by $\mathbb E[(1+|Q|)1_{\rm discarded}]$ and the change of
normalization. The second moments are finite, and the convolution
kernels have finite mass. The uniform lower bound just obtained
then preserves (A) on all cuts. At the fixed failing mesh every
tilted second moment also converges, so the failure persists.
The laws can be realized at the prescribed bare coefficient by
reweighting their bounded single-copy base measures. They serve
only to separate the two mathematical tests.

## Verification

Run `sh ym4d-actionA/replay.sh` from the lane folder. Lean 4.36.0
with `import Init` checks the Bernstein thinning identity at every
degree, preservation of order, the mixed subset cancellation for
additive log masses, the final error budget, and the relative tolerance
in (14). The printed axioms are `propext`, `Classical.choice` and
`Quot.sound`. The Lean kernel
checks the proof terms. No compiled decision procedure enters the
proof. The Wilson integrals, estimates and limits above are hand
arguments. No numerical run or cross-provider check was made here.
[Lean source](../ym4d-actionA/ActionPressure.lean) · [Replay](../ym4d-actionA/replay.sh)

## Summary

**PROVED from one extra input.** The finite real-pressure test (P)
implies (A) at both physical sides. Rows 2049, 2035 and the implication
checked in row 2034 then give row 2032's cutoff-uniform step.
For $\Phi_K(t)=q^4F_{tL^K}(\beta_K)-F_{qtL^K}(\beta_K)$
and $0<x_{qs}\le2x_s$, this is
$$
 \Phi_K(Ls)-\Phi_K(s)\le
 -{11x_s\log L\over8\pi^2}\left({3q^4\over4}-{5\over2}\right)<0 .
$$
The GUIDE failure at 2.2 concerns a bounded bare coupling and a
different box geometry. The sequence eventually leaves every
bounded bare interval.
[Step in row 2032](gap-step1-cub-astra62.md#what-a-cutoff-uniform-step-would-need) ·
[Check in row 2034](gap-step1-cub-check-opus.md#item-5-the-sufficient-condition-6-l563-l616)

**PROVED on the first-passage sequence.**
On populated cuts (2) removes the conditioning error of the two
physical-box marks. The auxiliary response and the signed bare
variance remain. On the growing source interval (4), (6) sums all
plaquette supports sharing one direction, and (11) removes the
first two spatial orders from the matched pressure. Equations
(12)–(17) locate the remaining bare sign in a specified integral
of interacting magnetic cumulants. The known zero-mode logarithm
and bare one-loop term have vanishing cost even in the unsmoothed
pressure tests.

**ARGUED.** A proof by the magnetic interpolation must control the
signed sum in (17) after all four boxes have been combined. The
positive-measure estimates close the electric end of that integral.
Their domain stops short of the isotropic coupling.

**GUESSED.** The Wilson middle-energy comparison holds at a
sufficiently weak physical calibration. Its sign on the actual
sequence, including the populated bands, remains unverified.

RESULT: Beta 2.2 is outside the required tail. The finite unmarked-pressure input (P) suffices for (A). A whole family of winding supports and a real interval of the magnetic interpolation are controlled on the first-passage sequence. The signed interacting remainder, the unconditional negative step and CUB-SEED remain open.

# CR291. What fixed cuts can miss even on late predictions

30 December 2026 UTC. Working argument, same family, separate context. [Exact finite diagnostics](critic291.py). Sections 1 and 6 use the actual isotropic Wilson SU(2) transfer. Sections 2–5 give controls with the same crossing and a **changed, nonlocal spatial action**. They separate the proposed slab lower in [RS290](sources290.md) from physical-time contraction. Section 6 excludes the control's high-character signal on the actual Wilson law at every wait and volume. No empirical input.

## 1. An endpoint test for a direction of one Wilson cut

Use [RS290 §1](sources290.md)'s stationary Wilson pair, side $s\ge4$, $\beta>0$. Write $A f=E[f(X)\mid Z_S]$, $B f=E[f(Y)\mid Z_S]$ for a fixed mask. Use centered invariant spaces. Given the record, the missing parts of the two rows are independent by the product crossing with separate endpoint factors. Thus $A^*B=B^*A=P$, the actual Perron transform. Returning all of $S$ or all of $S^c$ at once gives respectively $AA^*$ or $BB^*$. An empty return is the identity. For
$$
 D(G)=\langle G,(2I-AA^*-BB^*)G\rangle
$$
one has, at **each** cut,
$$
 (1-\rho_1)\|G\|^2\le D(G),\qquad D(Af)\le\|f\|^2-\|Pf\|^2.      \tag{1}
$$
Indeed $[A\ B]^*[A\ B]$ has diagonal contractions and off-diagonals $P$, hence norm at most $1+\rho_1$. The second claim follows by subtracting $\|(I-A^*A)f\|^2$ from its right side.

There is no nonzero invariant direction exactly perpendicular to all predictions at a fixed cutoff. In the common temporal frame, with $b$ from [AR290 §1](angular290.md), $Af=C_S(bf)/(C_S b)$ where $C_S$ convolves the $S$ links by the normalized crossing. Densities and their inverses are bounded at each fixed geometry. All convolution multipliers are strictly positive by §2, so the range is dense by finite representation expansions. Project to invariants by gauge averaging and then subtract the mean. The same argument gives dense range for $P$ and hence for $AP^j$ at every finite $j$. Density imposes no bound on the cost in input norm.

For a centered invariant unit $G$ put $D=D(G)<1$ and $x=A^*G$, $y=B^*G$. The best regression of $x(X)$ onto $Y$ has residual
$$
 \|x\|^2-\|Px\|^2\le E|x(X)-y(Y)|^2\le 2D,\qquad \|x\|^2\ge1-D .
$$
Insert $G(Z_S)$ between the two terms. For $u=x/\|x\|$ and $M\ge1$,
$$
 \|P^M u\|^2\ge 1-\frac{2MD}{1-D},\qquad
 \|G-AP^M u\|\le \sqrt D+D+\sqrt{2MD/(1-D)} .                    \tag{2}
$$
Use $(I-AA^*)^2\preceq I-AA^*$ and $(1-z^M)^2\le1-z^{2M}\le M(1-z^2)$ on $[0,1]$. At any prescribed finite wait $w$, approximate $u$ arbitrarily well by $P^w v/\|P^w v\|$ by finite spectral truncation. The preparation norm before normalization can be arbitrarily small. Thus if $D=o(1/M)$ the cut unit is reached up to $o(1)$ by actual late predictions with $q\to1$. Small loss for individual slabs need not give small $D$.

## 2. Two calibrations on the same compact crossing

Let $M\to\infty$, $\beta/\log M\to 11/(3\pi^2)$ and take **every integer** $s\ge2M$. Partition the links by first base coordinate into slabs of width $\lfloor\sqrt M\rfloor$ with the last remainder joined to its neighbor. Use $N=s\lfloor s/2\rfloor^2$ disjoint 23 plaquettes based at second and third coordinates $2i,2j$ with $0\le i,j<\lfloor s/2\rfloor$. Each lies in one slab. Write $C$ for the normalized product crossing.

For the character $\chi_l$ of SU(2) of dimension $l+1$, the one-link multiplier is
$$
 c_l=\frac{I_{l+1}(\beta)}{I_1(\beta)},\qquad
 I_j(\beta)=\sum_{k\ge0}\frac{(\beta/2)^{j+2k}}{k!(j+k)!}.
$$
Indeed the series gives $\pi^{-1}\int_0^\pi e^{\beta\cos v}\cos(jv)\,dv$ by multiplying the two exponential series. With Haar angle density $(2/\pi)\sin^2 v$ and $\chi_l=\sin((l+1)v)/\sin v$, the integral against the character divided by its dimension gives the formula after normalization, using $I_j-I_{j+2}=2(j+1)I_{j+1}/\beta$ from the series. Central convolution acts as this scalar on each representation entry by irreducibility. Hence for the character $\phi$ of a plaquette holonomy the four-link multiplier is $t=c_l^4$, including inverse links. Under Haar, $E\phi=0$, $E\phi^2=1$ for $l\ge1$, and $|\phi|\le l+1$.

Put $\tau=\sqrt M\,s^{-95/32}$ and use the first positive $l$ with $t\le\tau$. Then
$$
 l=O(\log s),\qquad c\,\tau(1+\log s)^{-4}\le t\le\tau\le s^{-79/32}.
$$
Indeed $c_j\le1$ by contraction, and $I_{j+1}/I_j\le\beta/[2(j+1)]$ by the series, giving geometric decay once $j\ge\beta$. At the crossing step $I_l/I_{l+1}=2(l+1)/\beta+I_{l+2}/I_{l+1}=O(1+\log s)$.

For $k=1$ or $2$ define
$$
 p=(16M^k)^{-1},\quad d=e^{-\sqrt M},\quad
 \delta^2 t=\tanh\!\left(\frac{\log(1/(dp))}{2N}\right),
 \quad v_a(X)=\prod_{i=1}^N (1+a\delta\phi_i(X)),\quad
 v=v_++d v_- .                                                     \tag{3}
$$
Here $a=\pm1$. Uniformly, $\delta^2\asymp\sqrt M/(Nt)$ and $c\,s^{-1/32}\le\delta^2\le C s^{-1/32}(1+\log s)^4$. All factors are strictly positive for large $M$. Use [CB290 §6](compact290.md)'s construction $D_s=\sqrt{v/(Cv)}$, transfer $D_s C D_s$ with the time gauge projection, Perron vector proportional to $\sqrt{v(Cv)}$ and stationary pair proportional to $v(X)C(X,Y)v(Y)$. These identities follow by multiplication and simultaneous gauge invariance. The one-link log derivatives through order two of $v$ and $Cv$ tend to zero uniformly. Indeed $Cv_a=\prod_i(1+a\delta t\phi_i)$, a link is in at most one selected plaquette, and the first two derivatives along any unit geodesic of its character are bounded by $(l+1)l$ and $(l+1)l^2$ by the weights $-l,-l+2,\ldots,l$ in that representation. Take the log of each factor and then the mixture, whose second derivative adds the variance of the first derivatives. These local bounds coexist with a nonlocal multiplier $D_s$.

Expand the endpoint sums with signs $L,R$. Given them, the plaquette pairs and unused link pairs are independent across cells. Each plaquette normalizer is $1+LR\delta^2t$. Since $[(1-\delta^2t)/(1+\delta^2t)]^N=dp$, the sign weights and second transition eigenvalue are
$$
 W\ \propto\
 \begin{pmatrix}1&d^2p\\d^2p&d^2\end{pmatrix},\qquad
 r=1-\frac{p}{1+p}-\frac{d^2p}{1+d^2p}=1-p+o(p).                 \tag{4}
$$
Write $\pi_-=\Pr(L=-)\asymp d^2$ and $h(a)=({\bf1}_{a=-}-\pi_-)/\sqrt{\pi_-(1-\pi_-)}$. The sign table is a two-row disintegration. No Markov assertion about signs over long trajectories is needed.

## 3. The full transfer gap on the controls

With true stationary endpoints,
$$
             \rho_1=1-p+o(p),\qquad \rho_2\le1-c/\beta            \tag{5}
$$
uniformly in $s$, counting from the vacuum $\rho_0=1$ with multiplicities. A real unit first excited vector $u$ can be oriented so $\|u(X)-h(L)\|_2=o(1)$. We give the upper argument as well as a slow test, since the test alone cannot distinguish the two calibrations.

**Internal contraction.** Given $L=a,R=b$, the conditional maximal correlation of the complete rows is at most $1-g$, $g=c/\beta$. For the unweighted link this follows by the short-translation proof of [CB290 §6](compact290.md). The normalized kernel dominates $c\beta^{3/2}$ on the angle cap of radius $\beta^{-1/2}$ by the radial density and $1-\cos v\asymp v^2$ on $[0,\pi]$. For $j=\lceil\pi\sqrt\beta\rceil$ the shortest $j$th root of Haar has density at most $j^3$ on that cap by $|\sin(jv)|\le j|\sin v|$. Break a Haar translation into $j$ equal translations, telescope and apply Cauchy and Haar invariance. Thus the one-link variance costs $O(\beta)$ times the crossing Dirichlet form, and the multipliers are positive. For independent pairs maximal correlation is at most the largest cell value, by the orthogonal expansion into constants and centered factors on each side. This gives the same bound on four links. Tilting one plaquette pair by $(1+a\delta\phi(X))(1+b\delta\phi(Y))$ keeps its normalized density ratio in a fixed positive interval. Compare the infimum over $G$ of $E|F(X)-G(Y)|^2$ and the variance of $F$ separately. Their ratio remains at least $c'/\beta$, giving the claimed contraction on each tilted pair even for opposite signs. Apply the product argument again.

**Leakage from the opposite sign.** Given $L=a,R=b$ one $X$-cell has Haar density
$$
       \frac{(1+a\delta\phi)(1+b\delta t\phi)}{1+ab\delta^2t}.
$$
At fixed $a$ changing $b$ costs at most $C\delta^2t^2$ in either chi-square divergence by $E_{\rm Haar}\phi^2=1$ and uniform boundedness of the densities and reciprocals. Multiplying $1+\chi^2$ over cells bounds the row divergence by
$$
        \epsilon^2=\exp(CN\delta^2t^2)-1=O(\sqrt M\,s^{-3/2})=o(1).
$$
This comparison fixes the near sign. Comparing $L=+$ with $L=-$ would be expensive.

For a centered real unit $f(X)$ write $m_a=E[f\mid L=a]$, $V_a=\operatorname{Var}(f\mid L=a)$, $V=E V_L$ and $z_{ab}=E[f\mid L=a,R=b]-m_a$. Since $E[z_{LR}\mid L]=0$ and $\Pr(R\ne a\mid L=a)\le p$,
$$
                Z^2:=E z_{LR}^2\le 2p\epsilon^2 V .              \tag{6}
$$
Indeed the squared difference of the two conditional means is at most $\epsilon^2$ times the variance in the same-sign law by Cauchy against the density ratio minus one. That variance is at most $V_a/(1-p)$. Take the two-point variance in $b$. The analogous quantities on the other row are obtained by swapping labels.

**Combining the two estimates.** Since $m_L$ is a multiple of $h(L)$ with squared norm $1-V$, one has $E[m_Lm_R]=r(1-V)$ and $E[(m_R-rm_L)^2]=(1-r^2)(1-V)$. Pair $z_{LR}$ with $m_R-rm_L$ when estimating the cross term. The product of the two $z$ terms costs at most $Z^2$. Conditional covariance is at most $(1-g)$ times the arithmetic mean of the two conditional variances, averaging to $(1-g)(V-Z^2)$. Thus
$$
 \langle f,Pf\rangle\le r(1-V)+(1-g)V
          +2\sqrt{(1-r^2)(1-V)}\,Z+gZ^2
        \le r-\tfrac12 gV+O(p\epsilon).                            \tag{7}
$$
Here $p=o(g)$. In the codimension-at-most-one subspace $m_L=0$ the cross term vanishes, giving the $\rho_2$ bound by the variational principle. This argument works before the restriction to invariant functions.

**A decoder in any one slab.** Conditional on the signs the mean of $a\phi$ on each $X$-cell is at least $\delta/2$ for large $M$, by the displayed density and $|E_{\rm Haar}\phi^3|\le l+1$. The analogous statement holds for $b\phi$ on $Y$. Read the sign of the sum of characters in any one slab, resolving ties deterministically. The probability of an error or even of signed slab average below $\delta/4$ is at most
$$
 \eta=\exp\{-c \sqrt M\,s^{2-1/32}/(1+\log s)^2\}.                           \tag{8}
$$
Indeed a slab contains at least $c N\sqrt M/s$ independent cells given the signs. A centered variable of range $2(l+1)$ has log moment generating function at most $z^2(l+1)^2/2$ at $z$ by integrating its tilted variance bound. Exponential Markov then gives (8) using $\delta^2\ge c\,s^{-1/32}$. In particular $\eta/d^2$ beats any fixed inverse power of $s$ uniformly for $s\ge2M$.

Applied to the slab decoder, $h$ differs from $h(L)$ in $L^2$ by at most $C\sqrt{\eta}/d$. Centering and normalizing the result gives a gauge-invariant trial of Rayleigh quotient at least $r-o(p)$ by (4) and Cauchy. Together with (7) this proves (5), and forces $V=o(1)$ for a real first unit. Choosing its sign proves the stated approximation.

## 4. Both slab tests fail on the gapped control

Take the actual first unit $u$. It is a normalized survivor at every wait since its eigenvalue is positive. At $f=P^M u$ one has
$$
 q=\|f\|^2=\rho_1^{2M}\ \longrightarrow\
 \begin{cases} e^{-1/8}& k=1,\\1&k=2 .\end{cases}                \tag{9}
$$
For $k=1$, (5) supplies relative contraction over $M$ steps on **every** centered state after every wait, uniformly in volume. For $k=2$ the first state has vanishing scaled energy $-M\log\rho_1$. Neither is a claim about a continuum field.

At any cut let $H_S$ be $h$ of a decoder from one slab on a side retaining at least two slabs. Then
$$
                \|Af-\rho_1^M H_S\|_2=o(1)
$$
uniformly, by (5), (8), $E|h(L)-h(R)|^2=2(1-r)$ and conditional contraction. For **any** stationary one-slab update preserving the others, compare the chosen decoder before and after to a second unchanged slab of the same side if the first is updated. At either endpoint the probability of inconsistent decoded signs is at most $2\eta$ by (8) and the cut marginal. Thus a sequence of $J$ such moves changes the chosen sign with probability at most $4J\eta$. Its mean squared normalized change is at most $CJ\eta/d^2$. For any fixed polynomial bound on $J$ in $s$, this tends to zero, even at the smallest allowed volume. This includes $M$ complete forward passes of the two-leg returns. The same vanishing follows for $Af$ by the triangle inequality using only the first and last marginals. Hence even the lower restricted to actual late predictions with $q\ge1/2$ fails on **every** cut of the $k=1$ control. Centered normalized $H_S$ also defeats the unrestricted sweep lower.

There are additional slow directions. If each side retains at least two slabs, decode both signs and replace $L,R$ by these decoders in
$$
                  H=\frac{h(L)-h(R)}{\sqrt{2(1-r)}} .
$$
This changes a centered unit by $O(\sqrt{\eta}/(d\sqrt p))$ in norm. Recenter and normalize to obtain a cut unit $G$. The two unchanged-slab arguments give vanishing loss for the same sweeps. Yet
$$
                       \|A^*G\|+\|B^*G\|=O(\sqrt p).              \tag{10}
$$
Indeed $E[f(X)(h(L)-h(R))]=(1-r)E[m_L h(L)]-E[z_{LR}(h(R)-rh(L))]$ for every centered real unit $f$. The absolute value is bounded by $1-r+\sqrt{1-r^2}\,Z=O(p)$ by (6). Divide and use symmetry. Thus $D(G)=2-O(p)$ and no bounded-norm endpoint inputs, including normalized late survivors, can approximate $G$. Such cuts have probability $1-4/(n+1)$ under RS290 for $n\ge4$ slabs. This separates the two senses of reachability in §1.

## 5. Moving masks and rare samples

Here is a limitation even when the masks move. Fix a sequence of cuts and a coupling having the correct marginal at every step. Suppose each transition leaves at least one specified slab unchanged **on the same side**. Choose such a witness for each transition. Write $K$ for the number of changes of the witness side between successive transitions. The schedule and witnesses may be randomized independently of the row, provided the stated marginal and preservation requirements hold conditional on them.

At a junction between transitions the two witness decoders disagree with probability at most $2\eta$ for the same side, and at most $2\eta+\Pr(L\ne R)$ otherwise. Here $\Pr(L\ne R)=2d^2p/(1+d^2+2d^2p)$. Across each transition the witness decoder itself is unchanged. The probability that first and last decoded signs differ is therefore at most $2J\eta+2Kd^2p$ by a union bound, for $J$ transitions. A squared difference of $h$ is a constant times the disagreement indicator. The endpoint predicted reads $E[f(X)\mid Z_{S_i}]$ thus have mean squared difference at most
$$
                     o(1)+C(J\eta/d^2+Kp),                        \tag{11}
$$
using the §4 endpoint approximation, valid for **either** available side. This also applies with conditional costs averaged over schedules. Polynomially many moves with $E K=o(M)$ still fail to discriminate at $k=1$. A sweep erasing every $X$ slab and restoring every one can force changes of witness side. The estimate does not exclude a linear number of such excursions, or a transition without a preserved witness.

For independent stationary draws, detecting even one negative decoder with probability bounded below requires order at least $d^{-2}$ draws by the union bound. For one decoded mismatch on a mixed cut it requires order at least $d^{-2}/p$. The normalized rare sign carries asymptotically all its second moment on the rare event. Likewise $H^2$ vanishes off the mismatch. Thus clipping these vectors at any fixed height loses the signal, unlike the uniformly square-integrable premise of [GA30](activation30.md#limits-and-discrimination). These costs concern direct unweighted observation. They give no lower bound for importance sampling or analytic evaluation.

## 6. The true Wilson action excludes this replicated signal

Return to the actual stationary isotropic Wilson law on the same spatial sides and trajectory. Let $E$ be the event that in **some** slab the absolute mean of the characters from §2 is at least $\delta/4$. With constants uniform on $s\ge2M$,
$$
 \|\mathbf1_E P\|_{2\to2}^2=\|P\mathbf1_E\|_{2\to2}^2
       \le \exp\{-c\sqrt M\,s^{2-1/32}/(1+\log s)^2\}=:\xi.       \tag{12}
$$
Here $\mathbf1_E$ is multiplication. The operator can act on the full invariant space including constants. In particular after **any** wait, a centered unit survivor $u$ with $\|P^M u\|^2\ge1/2$ has at most $2\xi$ of its normalized terminal squared mass in $E$. Any unit supported there has squared norm at most $\xi$ after one or more steps. In both controls (8) instead puts asymptotically the whole $L^2$ mass of the first unit in $E$, even if we require a negative slab average at most $-\delta/4$. Indeed on the rare minus label that stronger event fails with probability at most $\eta$, and the plus label contributes only $O(d^2)$ to $E[h(L)^2]$.

**One free link in every cell.** Use the full stationary three-row path $(U,X,Y)$ with time gauges carried to a common frame on the open interval. Given $U,Y$ the middle row has its full spatial action and both crossings. At each selected 23 plaquette choose a direction-2 link, at the lower third coordinate when the first coordinate is even and the upper one when odd, with coordinates starting at zero. For odd $s$ instead choose the lower direction-3 link (at the smaller second coordinate) throughout the last first-coordinate plane. No spatial plaquette contains two chosen links. Inside a plane the bases in a transverse direction are separated by at least two including the seam. Adjacent planes with the same free direction have disjoint transverse bases by the alternating offsets. The exceptional plane has a different direction. This also covers the seam when $s$ is odd.

Given all the remaining middle links the free links are independent, each with density proportional to $e^{h\cdot x}$ on the unit three-sphere, $|h|\le6\beta$, by four spatial staples and two temporal neighbors. This is the conditional line argument of [TL25 §1](timeline25.md) for one interior time. Therefore each $\phi$ has conditional mean bounded in absolute value by $(l+1)c_l(|h|)$, by convolution with its remaining holonomy fixed.

**Uniform harmonic suppression.** For $j\ge1$ let $R_j(z)=I_{j+1}(z)/I_j(z)$, $z>0$. This is the logarithmic derivative of $z^{-j} I_j(z)$ by the series. Up to a constant the latter is
$\int_{-1}^1 e^{zu}(1-u^2)^{j-1/2}du$, by expansion and the beta integral. Thus $0<R_j\le1$ and $R'_j\ge0$ by the variance formula. Differentiating and using the recurrence gives
$$
 0\le R'_j=1-(2j+1)R_j/z-R_j^2,\qquad
 \frac1{1+2(j+1)/z}\le R_j(z)\le\frac1{1+(j+1/2)/z}.
$$
The lower bound uses the recurrence with $R_{j+1}\le1$, the upper bound the positive quadratic root. Since $(j+1/2)/6\ge 2(j+1)/16$ for $j\ge1$, concavity of the logarithm gives $R_j(6\beta)\le R_j(\beta)^{1/16}$. Multiplying from $j=1$ to $l$ and using monotonicity (including the limit at zero) yields
$$
       (l+1)c_l(|h|)\le(l+1)t^{1/64}
          \le C(1+\log s)s^{-79/2048}=o(s^{-1/32})=o(\delta).
$$
In particular the estimate is uniform over all staples, including rare ones.

Independent bounded summands now give the same exponential tail as (8) for either sign of a deviation of size $\delta/4$. Take a union bound over at most $s$ slabs, absorb that factor in the exponent, and integrate out $U$ and the remaining links. This proves $\Pr(X\in E\mid Y)\le\xi$ uniformly up to null sets. Conditional Cauchy gives $|P(\mathbf1_E f)|^2\le\xi P|f|^2$. Integrate and take adjoints to prove (12). This is a dynamical exclusion for signals localized in $E$. It does not exclude weaker biases, unrelated rare sectors, or agreement of signs carried by much smaller averages.

## 7. Source check and decision

The targeted main and open-PR searches used “Wilson mixed cut”, “conditional Gibbs sweep comparison” and “Wilson pinned block prediction”. No estimate used here was identified in the returned entries. [CB290 §6](compact290.md) supplied the disjoint plaquettes and Perron construction. Its fixed low character makes unlike signs extremely costly. Here a growing character tunes their weight separately from the one-slab decoding error.

* Xavier Mak and James P. Hobert, [§5.2, (13)–(16) and Proposition 5.2](https://arxiv.org/pdf/2601.06745v1#page=24), compare two blockings via conditional independence given a middle variable. One collapsed kernel has a Student transition with state-dependent scale. They use the half-power drift and a minorization. In the displayed minorization on p. 28 the sublevel $\sqrt{|y-w|}\le d$ gives $(y-w)^2\le d^4$. Replacing $1+d^2$ by $1+d^4$ there suffices. At $|y-w|=d^2>1$, $w'=y$, the smaller denominator gives too large a lower bound. The separation here concerns uniform rates on a compact family with positive densities.
* Qian Qin, [Appendix D, Proposition 33, (20)–(22) and proof](https://arxiv.org/pdf/2504.01247v2#page=56), compares a conditional Dirichlet form and a mixing-label form involving reciprocal chi-square divergence, following Ge, Lee and Risteski. The Cauchy estimate on the difference of two means on p. 58 is used directly in (6). Here it is applied only to the two possible partner labels at a fixed near label. The off-diagonal suppression in (7) also uses centering on that label. No global overlap bound between the two near-sign components is assumed.

**Decision.** A fixed-cut lower even on predictions requires spatial information beyond a compact crossing, local smoothness and a uniform physical-time gap. When testing another schedule, count forced changes of a preserved witness side and challenge the same normalized rare sign. The actual Wilson action excludes the particular coherent signal in §6. Test the conflict-free conditional estimate there for lower characters after subtracting their local conditional means, then bound the part of the predictor carried by those means. No interacting match, vacuum uniqueness or physical edge follows.

# RD236. A thermal pair and a pinned return measure the full Wilson loss

28 December 2026 UTC. Working argument on the supplied isotropic four-dimensional pure SU(2) law. Changing the sampling law from [SP235](shuffle235.md) gives a finite test with four rows, integrated arcs and one potentially very long pinned return. The read uses no permanent, Perron data or stationary draw. A single prescribed wait gives a two-sided approximation to the full transfer norm. Its separation uniformly from one is open.

## 1. Common normalization

Use probability Haar, cost $\beta(1-\mathrm{Tr}\,U_p/2)$ once per face with $\beta>0$, periodic spatial side $s\ge6$ even and integer inverse spacing $m\ge1$. Use both spatial half weights and integrated temporal links in $T$, Perron value $\lambda$, positive unit Perron vector $\psi$, stationary law $\pi=\psi^2dx$. Write $P$ for the conjugated Markov operator. For $b\ge m$ integral put
$$
 K_t(x,y)=\frac{T^t(x,y)}{\lambda^t\psi(x)\psi(y)},\quad
 q_t=\|P^t|_{\mathbf1^\perp}\|,\quad k_t(y)=K_{2t}(y,y),\quad
 Z_b=\operatorname{Tr}P^{2b}=1+\tau_b.
$$
All traces include the entire gauge-invariant space. The transfer is self-adjoint, positive semidefinite by the quaternion power series, gauge projection and half weights, and Hilbert–Schmidt by compactness and continuity. Strict kernel positivity gives simplicity at fixed parameters. Thus $q_0=1$, $q_t=q_1^t$ for $t>0$, $1\le k_t=\int K_t^2\,d\pi$ and $\int k_t\,d\pi=1+\tau_t$. Take $1/M\le K_m\le M$, $M\ge2$, a bound that persists by composition. For a crude explicit choice, $h=e^{-12\beta s^3}\le T(x,y)\le1$ by counting faces. Then $h\le\lambda\le1$ and $h\le\psi\le1/h$ by comparing the Perron equation at two rows. Thus $M=h^{-3}$ suffices.

Under a reference law $E_0$ take independent $X_1,X_2\sim\pi$ independent of a stationary pair $Y_1,Y_2$ at separation $2m$. For a positive two by two array $a$, set
$$
 S=\sum_{ij}a_{ij}^2,\quad d_j=a_{1j}-a_{2j},\qquad
 U(a)=\frac{d_1^2+d_2^2}S,\qquad V(a)=\frac{(d_1-d_2)^2}S.
$$
Then $0\le U\le1$ and $0\le V\le2U$. Initially take $a_{ij}=K_b(X_i,Y_j)$ and $E$ the law of density $S/(4Z_b)$ relative to $E_0$. We have
$$
 u=EU(a)=\tau_b/Z_b,\qquad v=EV(a)=(\tau_b-\tau_{b+m})/Z_b.         \tag{1}
$$
Indeed $E_0d_j^2=2\tau_b$. For a shared $X_i$ the product of two factors integrates to $K_{2b}(Y_1,Y_2)$ by self-adjointness. Independent $X$ labels give one. Hence $E_0d_1d_2=2(\int K_{2b}K_{2m}\,d\pi^2-1)=2\tau_{b+m}$. This explains the factor two in $2m$.

Equivalently choose $i,j$ uniformly, draw antipodes $(X_i,Y_j)$ on one ordinary Wilson circle of period $2b$, then independently draw $X_{3-i}$ from $\pi$ and $Y_{3-j}$ by $P^{2m}$ from $Y_j$. The antipodes have density $K_b^2/Z_b$ against $\pi^2$ and the pair law is reversible. Replacing the antipodes by a stationary pair would omit a factor $K_b/Z_b$.

## 2. The finite experiment and two relative errors

Take integer $\ell\ge1$, $R=2m+2\ell$, $e=M\tau_\ell\le1/20$. Keep the uniform choice and thermal antipodes. Given $Y_j$, draw a new Wilson circle pinned there, with arcs of lengths $2m,R,R$, displaying in order $Y_{3-j},X_{3-i}$ before returning to $Y_j$. Its conditional density against the two displayed Haar rows is
$$
 \frac{T^{2m}(Y_j,Y_{3-j})T^R(Y_{3-j},X_{3-i})T^R(X_{3-i},Y_j)}
      {T^{2m+2R}(Y_j,Y_j)} .
$$
Call this full law $E_*$. Read $U_*,V_*$ by substituting
$$
 a'_{ij}=K_b(X_i,Y_j)K_{b+R}(X_{3-i},Y_{3-j})                       \tag{2}
$$
in $U,V$. Both kernels may be replaced by the corresponding $T$ powers. Their product contains the same four Perron factors and the same power of $\lambda$ in all four entries. With
$$
 L_e=\frac{(1-e)^2(1-3e)^2}{(1+e)^3},\qquad
 H_e=\frac{(1+e)^2(1+3e)^2}{(1-e)^3},
$$
one has the simultaneous bounds
$$
 L_e u\le E_* U_*\le H_e u,\qquad
 L_e v\le E_* V_*\le H_e v.                                        \tag{3}
$$
They remain relative to the loss itself however small it is.

For $t\ge2m$, $\sup|K_t-1|\le M q_{t-2m}$ by pairing two centered $K_m$ rows through $P^{t-2m}$. For $t\ge R$ this is at most $e$ since $q_{2\ell}\le\tau_\ell$. The density of the pinned completion relative to the completion under $E$ is the product of the two $K_R$'s divided by $K_{2m+2R}(Y_j,Y_j)$. It is between $(1-e)^2/(1+e)$ and $(1+e)^2/(1-e)$, with the chosen indices retained. Also $S'/S$ lies between $(1-e)^2$ and $(1+e)^2$.

Put $c=a'-a$ and $D=\tau_b-\tau_{b+m}$. Under $E_0$, conditioning on both $Y$'s and using the independence of $X_1,X_2$ gives
$$
 E_0 c_{ij}^2\le M\tau_{b+R}\le M q_R^2\tau_b\le e^2\tau_b.
$$
In the $L^2(E_0)$ norm of the pair of column differences, the perturbation is at most $2\sqrt{2}e\sqrt{\tau_b}$ against original norm $2\sqrt{\tau_b}$. For each row $i$, put $z_j=K_{b+R}(X_{3-i},Y_j)-1$. Then
$$
 c_{i1}-c_{i2}=(a_{i1}-a_{i2})z_2+a_{i2}(z_2-z_1).
$$
The first term has norm at most $e\sqrt{2D}$. For the second, integrate $X_i$ first, giving $k_b(Y_2)\le M$. Its squared norm is at most
$$
 2M(\tau_{b+R}-\tau_{b+R+m})\le 2M q_R^2 D\le2e^2D ,
$$
by retaining $1-\lambda_i^{2m}$ for each centered eigenvalue $\lambda_i$ in the trace. The double difference changes in norm by at most $4e\sqrt{2D}$ against original norm $2\sqrt D$. In both numerators the norm changes by at most a fraction $3e$. The old tilted density cancels the old divisor before these comparisons. Combining the three factors proves (3), including zero numerators.

## 3. One prescribed wait and the physical test

If $\tau_b>0$ write $a_0=q_m^2$ and $r_b=\tau_{b+m}/\tau_b$. At $b=nm$, integer $n\ge2$,
$$
 0\le a_0-r_b\le\frac{\log M+1}{n},\qquad
 \frac{L_e}{H_e}(1-r_b)\le \frac{E_*V_*}{E_*U_*}
                         \le\frac{H_e}{L_e}(1-r_b).                \tag{4}
$$
The trace ratio is a weighted average bounded by $a_0$. Cauchy makes the successive ratios nondecreasing. Therefore $a_0^n\le\tau_b\le\tau_m r_b^{n-1}\le M r_b^{n-1}$. Thus
$$
 a_0-r_b\le (1-M^{-1/n})a_0+r_b^{1-1/n}-r_b
              \le(\log M+1)/n,
$$
where the maximum of $x^{1-1/n}-x$ on $[0,1]$ is at most $1/n$. Zero centered heat forces $q_m=0$ and needs no ratio.

Prescribe $0<\eta\le1/20$ and take
$$
 \ell=m\left(1+\left\lceil\tfrac M2\log(M^2/\eta)\right\rceil\right).
                                                                    \tag{5}
$$
The minorization $P^m\ge M^{-1}\pi$ in kernel order gives $q_m\le1-1/M$ by subtracting this constant kernel and rescaling to a stationary Markov contraction. Hence $M\tau_\ell\le M^2(1-1/M)^{2(\ell/m-1)}\le\eta$. A lower $E_*V_*\ge\delta E_*U_*$ at just $n\ge2(H_\eta/L_\eta)(\log M+1)/\delta$ now implies $1-q_m^2\ge\delta L_\eta/(2H_\eta)$. Conversely a uniform bound $1-q_m^2\ge d>0$ gives a lower $dL_\eta/H_\eta$ on the measured fraction for all $b\ge m$. A shorter common $\ell\ge2$ can be certified by [L29 §1](lift29.md)'s bounded swap $p_\ell\ge1/(1+\eta/M)$ on two independent circles of period $2\ell$, since $p_\ell\le1/(1+\tau_\ell)$.

With $\ell=b$ one needs no advance bound on $M$. At fixed finite parameters $e\to0$ by compactness and simplicity, $E_*U_*/u\to1$ and $E_*V_*/v\to1$ when nonzero. The ratio of these means tends to $1-q_m^2$ by dominance of the top centered eigenvalue in the trace. This last convergence has no asserted volume-uniform speed. Uniform relative accuracy in $u$ when $u$ is near one does not estimate $Z_b$ to relative accuracy. A separate log-heat bound at [GA30.5](activation30.md) does not follow from (3).

## 4. Price

Even as $\tau_b\downarrow0$, the number of independent batches needed at a specified wait has a bound independent of $b$. Take $e\le1/20$. Let $c_0\le q_1$ be any positive certified lower bound. For Wilson, [SP235 (3)](shuffle235.md) with $G=1$ gives $c_0=\beta^4 e^{-168\beta}/2048$ by the centered bounded plaquette difference of that argument. No diagonal comparison input of SP235 is needed. Put $B=M^2 c_0^{-4m}$. Then
$$
 U_*, V_*\le C B u \quad\text{pointwise}.                            \tag{6}
$$
For $m\le b<2m$, $\tau_b\ge c_0^{4m}$. For $b\ge2m$, both $K_b$ and $K_{b+R}$ differ from one by at most $M q_{b-2m}\le\sqrt{B\tau_b}$. If $B\tau_b\le1/16$, (2) differs from the all-ones array entrywise by at most $3\sqrt{B\tau_b}$ and its divisor is bounded below by an absolute constant. Otherwise $Bu$ is bounded below by an absolute constant. The range bounds then prove (6).

By (3) and (6) both variances are at most $CBu^2$. Thus $\lceil C B/(\epsilon^2\zeta)\rceil$ independent batches suffice for additive error $\epsilon u$ in both means at failure probability $\zeta$ by Chebyshev and a union bound. For small $\epsilon$ this yields additive $O(\epsilon)$ on their ratio. This is a per-wait statement. Relative sampling of the loss itself can require extra cost if its fraction vanishes. One batch is one independent thermal circle and one fresh conditionally sampled pinned return, with all entries integrated exactly. Independent batches share neither draw. This prices no search over waits or tolerances. It excludes the costs of generating the laws and computing the kernels. Straight Haar rejection for a circle or a pinned return of period $t$ has mean proposals at most $e^{12\beta s^3t}$ by the pointwise action bound. If the two arc factors in (2) each have log errors at most $\rho\le1/4$, the normalized four-vector changes by $O(\rho)$ in Euclidean norm by the triangle inequality after division by its norm. Both square roots of the mean readings then change by $O(\rho)$ under the exact sampling law. A sufficient precision for additive $O(\epsilon u)$ in each mean is $\rho=O(\epsilon\sqrt u)$, potentially exponentially small in the wait.

On the additional inputs of [RE216 (1)](rare216.md), $0<\gamma<1/2$, $\beta$ large, $m\ge32\lceil\sqrt\beta\rceil$, $s\ge4m$, use
$$
 M=\max\{2,\exp[C_\gamma s^3(\beta^{-1/2+\gamma}+\beta^{3/2}/m)]\}.
$$
For $\beta\asymp\log m$, fixed tolerances, the logarithms of (5) and the batch count divided by $s^3$ go to zero with the spatial limit first and refinement second. Neither quantity need be small.

## 5. Which waits already lose the signal?

Apply [NP171i (1)](near171i.md), including its unverified inputs, at $n'=2b+2m$, $j=b+m$, $k=m$. Thus $1\le k\le j/2$. Take large dyadic $J$, $\beta\ge J^2$, even $s,n'\ge64J$. Its log convexity excess gives
$$
 \log Z_b+\log Z_{b+2m}-2\log Z_{b+m}
 \ge W=c s^3J^{-3}\min(m/J,1)^2\exp[-C(2b+2m)/J].
$$
For arbitrary fixed $\beta>0$ on [DP204 (1)](pins204.md)'s hypotheses, its lengths $b,b+2m$ give the same inequality with
$W=2s^3\exp[-A^{b+1}(1+\beta+\log_+(1/\beta))]$ for $s\ge A(b+2)$. Since $Z_{b+2m}\le Z_{b+m}$,
$$
 r_b\le Z_{b+m}/Z_b\le e^{-W},\qquad
 \frac{E_*V_*}{E_*U_*}\ge\frac{L_e}{H_e}(1-e^{-W}).                  \tag{7}
$$
In particular the ideal fraction tends to one at fixed $b,m,\beta$ with space first. At large $\beta$ take $J$ comparable to $\sqrt\beta$, $m\ge J$. The same holds if $s/J\to\infty$ and $b+m\le c' J\log(s/J)$ with $c'$ sufficiently small. This lower uses the actual Wilson dynamics on the named inputs. The exponential in $b/J$ loses it well before the one prescribed wait from (4) using (5) and the displayed RE216 bound. The elementary all-wait lower $1-r_b\ge2/M-1/M^2$ also degenerates. A bound with fixed positive right side only at the earlier waits cannot be extrapolated by log convexity, which makes the surviving ratio increase.

A two-state reversible chain with stationary masses $p,1-p$, $0<p<1$, and transition $q I+(1-q)\mathbf1\pi$, $q=\exp(-g/m)$, gives $v/u=1-e^{-2g}$ independent of $p,b$. Fixed $g>0$ passes. A vanishing $g=2\pi/L$ or a hidden bit at $g=L^{-2}$ fails even with $p\to0$. A static bit gives zero loss in (1), outside the strictly positive kernel assumptions of (5). With $d$ independent fixed-rate bits and one additional slow bit of rate $g_d\downarrow0$, the full $Z_b$ equals
$(1+e^{-2gb/m})^d(1+e^{-2g_d b/m})$. The earlier fraction tends to one for every fixed $b/m$ as $d\to\infty$, yet the late fraction tends to zero after taking $b\to\infty$ first at each $d$. Omitting the slow bit gives the same early behavior and a strictly positive late limit. This separates (7) from the needed inference.

A uniform upper $q_m^2\le1-d$ on the requisite finite sides and cutoffs gives $\|P^{w+m}f\|^2\le(1-d)\|P^w f\|^2$ at every $w\ge0$ on the full centered space. Passing fixed-time Grams on a common total unselected strongly continuous match and using density then yields a simple vacuum and physical edge at least $-\log(1-d)/2$. A nonzero matched subspace as in [UV235](outside235.md) alone permits an unseen static or arbitrarily slow summand. The uniform late estimate, interacting total identification and unselected simplicity remain open. This is specific to the supplied group and construction.

## 6. Checks and sources

[Finite checks](return236.py) enumerate all four rows on a rational three-state positive symmetric transfer with nonconstant Perron vector and two centered levels. Arc powers are multiplied from the matrix. The checks use exact fractions, including a case with $u<4\cdot10^{-12}$. The wrong sampling law and omission of the companion arc both fail. This checks the algebra on a finite control, without certifying the Wilson estimates.

Read [Qian Qin, James P. Hobert and Kshitij Khare, Proposition 1, pp. 6–7](https://arxiv.org/pdf/1704.00850#page=6). For their nonnegative trace-class Markov operator the centered power-sum roots decrease and the ratios increase toward the largest centered eigenvalue when present. Their proof separates the leading multiplicity and uses log convexity by symmetrizing two indices. Here apply the argument to $P^{2m}$, add the finite error in (4), and measure the centered difference directly through (1)–(3). No Monte Carlo variance result from that paper is assumed. Compared SP235, L29, GA30, SL187i, NP171i, DP204 and RE216. Default-branch and open PR searches for Wilson thermal permutation assignment determinant, Wilson independent heat exterior square and stationary thermal partial swap showed no such estimate in the returned excerpts. The PR hit #10172 was an October recovery index. No novelty inference.

Following [the OpenAI record](reading-openai.md) I read the [original preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) in the build sources. Euclidean intro.tex 55–119 distinguishes a common index from independent edges and tests direct sums of cut ranks. Arithmetic main.tex 431–515 deletes inconsistent indices, selects an identity block by squared error and uses a separate divisibility estimate on a minor. Adelic main.tex 383–460 compares expected local losses with a common global price. Simultaneous main.tex 940–1018 applies different estimates at opposite entries before reducing the off-diagonal coefficient. Dedekind main.tex 6060–6140 selects extrema on opposite sides of a perturbation and keeps one common sector. In (2) each entry includes every endpoint exactly once. The norm estimates separate the two ways the double difference can hit a changed factor, preserving the small physical loss in both. No divisibility or arithmetic comparison theorem applies to these real kernel values.

Separately [Levent Alpöge's outline](https://alpo.ge/remark.pdf) p. 3 note 4 and p. 4 items 8–10, 12, 14–16 distinguishes multiplicity by iterated theta lifts, common period, normalization, divisibility and averaging. [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concerns the separate December Alpöge–Anonymous–Claude release. Following [the saved reading](reading-alpoge.md), I read the [unofficial mirror M62381 lines 36–115](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L36-L115) on ceiling the square root, preserving both prime bounds and controlling a displaced argument. Here the two time scales in (4) and (5) have different costs. A finite test at the first length can still require the much longer second one. No archive comparison, Lean replay or import of an arithmetic result.

**Decision.** Test the lower in (4) at the prescribed late wait, or along unbounded waits at each cutoff with $\ell=b$. An early lower such as (7) cannot replace it. Same-family working argument only.

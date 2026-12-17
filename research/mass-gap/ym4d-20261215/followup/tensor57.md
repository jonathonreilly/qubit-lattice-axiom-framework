# TT57. Two current links, all previous observations

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor57. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda) · [handoff](sources56.md) · [BS56](bounded56.md) · [FI56](fixed56.md). Same-family exploratory proofs and finite self-tests. No empirical inputs, framework axioms, independent check or formal verification.

The upper below uses two single-link responses in opposite directions. In their crossed trace one only has to truncate the **output** of each response. Thus the effect of imposing an unlikely pin need not have an a priori smooth expansion in the pin. A second bounded estimate survives a rare fast channel on which the trace test fails. The common open quantity is a sum over ordinary random prefixes.

## 1. The upper on the integrated assignment

Take the [BS56 §1](bounded56.md) pure isotropic Wilson SU(2) torus, probability Haar, action $\beta\sum_p(1-\frac12\operatorname{ReTr} U_p)$, $\beta\ge2$, $n=4M$ and $M\ge1024$. Keep temporal links. Take the two disjoint opposite wall segments with gaps of at least two steps. Set $P_+=P(w,z)P(w',z')$ and $P_-=P(w,z')P(w',z)$ from their joint density $P$. The displayed law is $(P_++P_-)/2$, and $\mathcal D$ is its mean of $((P_+-P_-)/(P_++P_-))^2$. Order all links of each record $W,Z$ separately, spanning forests first. Work under **one normalized thermal circle** with all unobserved links integrated. At cell $i,j$ use
$$
 H=(W_{<i},Z_{<j}),\qquad X=W_i,\quad Y=Z_j .
$$
At fixed $H$ write $f(u,v)$ for the joint density of $X,Y$, $g(u,v)=p(u)q(v)$ for the product of its marginals. In this section the conditional quantities are
$$
 C=\int (f-g)^2/g,\qquad G=\frac12\int (f-g)^2/(f+g),
 \quad J=\sum_{i,j}E\log(1+C),\qquad V=\sum_{i,j}E G .
$$
Expectations use the genuine joint prefix distribution. Forest cells need not be charged if **either** current link is in the leading forest. A vertex gauge at a fresh endpoint, taking the trees outward from their roots, makes this link uniform even given the other record and the preceding links of its own tree. Vertex sets of the two records are disjoint. Keep the tree values in subsequent prefixes. Let $N$ be the number of remaining cells.

For the **same** $\mathcal D$ as in BS56, including both integrated seams of [SC56 §1](cost56.md),
$$
 \boxed{\qquad \mathcal D\le\min\{2(1-e^{-2J}),\ 64 V,\ 1\}.\qquad}       \tag{1}
$$
Also, writing $x_M=\operatorname{Tr}(T_n/\|T_n\|)^M-1$ with the entire gauge-invariant transfer,
$$
 \boxed{\qquad 1+x_M\le e^{a_*}/(e^{-J}-b_*)\qquad(e^{-J}>b_*).\qquad}   \tag{2}
$$
Here only (2) needs the wall hypotheses and prices of BS56.

**First proof.** All logarithms are natural. The relative entropy chain rule in each order gives $I(W;Z)=\sum_{i,j}E\int f\log(f/g)\le J$ by Jensen. If $P$ is the ordinary joint record density, $Q$ its entrywise square root as an integral kernel, then $\|Q\|\ge e^{-I(W;Z)/2}$ by testing on the two square roots of the marginal densities and applying Jensen under $P$. The affinity between the assignments is $\operatorname{Tr}[(QQ^*)^2]\ge\|Q\|^4$. Apply BS56 §2's elementary comparison to $\mathcal D$ and its good-record bound $\|Q\|^2\le e^{a_*}/(1+x_M)+b_*$. This proves the first part of (1) and (2).

**Bounded version.** Use $h^2(a,b)=\int(\sqrt a-\sqrt b)^2$. We need a one-sided chain estimate. For positive density laws $A,B$ on a finite list of coordinates let $x$ be the prefix density ratio $dB/dA$ and $y$ the next conditional ratio. Under $A$, $x$ updates to $xy$ with $E[y\mid\mathrm{prefix}]=1$. For $\phi(x)=(x-1)^2/(1+x)$,
$$
 \phi(xy)-\phi(x)-\phi'(x)x(y-1)
 =\frac{4x^2(y-1)^2}{(1+x)^2(1+xy)}
 \le\frac{4x}{1+x}(\sqrt y-1)^2 .
$$
The inequality uses $(1+\sqrt y)^2\le(1+1/x)(1+xy)$. Since $\phi(x)\ge(\sqrt x-1)^2$, telescoping gives
$$
 h^2(A,B)\le4\sum E_A h^2(A_{\rm next},B_{\rm next}).             \tag{3}
$$
The conditionals on the right use the same past. See §6 for a comparison.

In the displayed assignment experiment first reveal $W,W'$ fully, leaving the fair sign unchanged, then the letters of $Z,Z'$ in their two orders. By martingale orthogonality, the squared increments of the posterior sign sum in expectation to $\mathcal D$. At a step with positive-sign probability $t$, write $s=1-t$ and $a,b$ for the two possible next-link densities. With $c$ the ordinary density given just the earlier letters of this displayed second record,
$$
 4t^2 s^2\int\frac{(a-b)^2}{ta+sb}
 \le 4ts h^2(a,b)
 \le 4[t h^2(a,c)+s h^2(b,c)] .
$$
The left side is the conditional squared increment by Bayes. Use Cauchy and the weighted variance identity. The posterior weights restore the true assignment on averaging. Thus the result is at most
$$
 8\sum_j E\,h^2\big(P(Z_j\mid W,Z_{<j}),P(Z_j\mid Z_{<j})\big).
$$
At fixed $Z_{<j}$ apply (3) to the joint law of $(W,Z_j)$ versus the product of those two marginals, ordering $Z_j$ **first**, then $W$. The first discrepancy vanishes. Averaging each subsequent conditional discrepancy over $Z_j$ given $H$ gives exactly $h^2(f,g)$, at most $2G$. This proves (1). No likelihood under crossed prefixes is required in the final sum.

## 2. Opposite pins and a finite harmonic truncation

At the true prefixes define the two response kernels, first argument the imposed link,
$$
 K(u,v)=f(u,v)/p(u),\qquad L(v,u)=f(u,v)/q(v).
$$
Viewed on probability Haar these operators fix constants. Therefore
$$
 C=\int K(u,v)L(v,u)\,du\,dv-1
    =\operatorname{Tr}[(P_0 K P_0)(P_0 L P_0)]                       \tag{4}
$$
where $P_0$ removes constants. Indeed the constant block has trace one and the lower left blocks vanish. These are **opposite** conditionals. Even in a symmetric example the squared Haar norm of $K-1$ can be much larger.

Let $P_d$ project on the nonconstant real spherical harmonics on $S^3$ of degrees through $d\ge1$. Put
$$
 \begin{aligned}
 B&=\left[\int_{S^3}e^{-6\beta(1-e\cdot v)}\,dv\right]^{-1},
 &\delta&=2 B\,\exp[-\min\{d^2/(24\beta),d/2\}],\\
 C_d&=\operatorname{Tr}[(P_d K P_d)(P_d L P_d)] .
 \end{aligned}
$$
Here $e$ is any unit vector. Uniformly over **all** the prefix values,
$$
 \boxed{\qquad |C-C_d|\le2\sqrt B\,\delta .\qquad}                  \tag{5}
$$
We use neither a sign assumption on the truncated trace nor an adjoint relation for the two projected matrices. The dimension per link is $\sum_{r=1}^d(r+1)^2$ from homogeneous polynomials in four variables modulo the squared radius.

**Proof.** A single link given all others has conditional density
$$
 k_A(v)=\exp(A\cdot v)/\int\exp(A\cdot w)\,dw,\qquad |A|\le6\beta,
$$
by linearity of each incident half trace on quaternions, counting six plaquettes. Every $K(u,\cdot)$ and $L(v,\cdot)$ is a mixture of such densities. They are bounded by $B=O((1+\beta)^{3/2})$, using the radial density $2\sqrt{2h-h^2}/\pi$ of $h=1-e\cdot v$ on $[0,2]$ and integrating to $1/(6\beta)$ for a lower bound on the normalizer. The Hilbert–Schmidt norms are at most $\sqrt B$.

For $r=|A|>0$ and $\cos\theta=A\cdot v/r$ the function $e^{r(\cos\theta-1)}$ equals $E\cos(D\theta)$ for $D$ the difference of independent Poisson variables of mean $r/2$. Restriction to $|D|\le d$ yields a polynomial of degree at most $d$ in the coordinates. For $0\le z\le1$, $\log E e^{zD}=r(\cosh z-1)\le 6\beta z^2$. Take $z=\min(1,d/(12\beta))$ and both signs. Dividing by the original normalizer in shifted coordinates gives a uniform error at most $\delta$, including the constant case. The same holds for any mixture. Consequently the Hilbert–Schmidt norms of $K(P_0-P_d)$ and $L(P_0-P_d)$ are at most $\delta$. In the trace $\operatorname{Tr}(KP_0 LP_0)$ replace the two projections successively by $P_d$, applying Hilbert–Schmidt Cauchy at each replacement. Each removed column index is a smoothed output coordinate in the corresponding conditional density. This proves (5) without a regularity estimate in the imposed pin.

There is a related version with **no imposed pins**. Let $f_d,g_d$ be double orthogonal projections on degrees zero through $d$, followed by taking positive parts separately. Let $G_d$ use these in the formula for $G$, with $0/0=0$ and no renormalization. Then
$$
 |G-G_d|\le 3(2\delta+\delta^2).                                   \tag{6}
$$
The two links share no face. Given everything else their densities multiply, so $f$ is an actual mixture of products and $g$ has the independent mixing law. Projection of each single density has first-norm error at most $\delta$ by the polynomial estimate and second-norm minimization on probability Haar. The projected product thus has first-norm error at most $2\delta+\delta^2$, and positive parts only improve it. The integrand of $G$ is $(a+b)/2-2ab/(a+b)$, Lipschitz in each nonnegative variable with constant $3/2$ including the origin. This proves (6). The coordinates needed here are ordinary **conditional** moments.

For instance set $U=\log[8(1+N)^2 B^2]$ and $d=\lceil\sqrt{24\beta U}+2U\rceil$. In $J$ substitute $\max(0,C_d)+2\sqrt B\delta$ for $C$, in $V$ substitute $G_d+3(2\delta+\delta^2)$ for $G$. Both are upper estimates with aggregate excess $o(1)$ as $N\to\infty$. The degree is $O(\log n)$ when $\beta=O(\log n)$ since there are polynomially many links. Neither an error bound merely at fixed $d$ nor a norm count without its weights would give this conclusion.

## 3. A bound by the influence of two rows

At fixed $H$ take a spatial row strictly inside each gap and call the pair $S$. The two segments are conditionally independent given $S,H$ by the plaquette factorization. Define
$$
 R_X=\int \frac{\operatorname{Var}(p(u\mid S,H)\mid H)}{p(u)}\,du ,
$$
where $p(u\mid S,H)$ is the density of $X$ given the two rows and the prefixes. Use $R_Y$ similarly. Then
$$
                  C\le R_X R_Y,\qquad R_X,R_Y\le B-1 .               \tag{7}
$$
Indeed $f-g$ is the conditional covariance over $S$ of the two density functions at $u,v$. Apply Cauchy at each point and integrate. Each squared density is bounded by $B$ times that density. A single Haar intervention estimates $R_X$ without dividing by a small marginal. Draw $u$ from Haar, draw the rows at $H,X=u$, release the pin and evaluate $k_A(u)$ on an independent completion at $H,S$. Subtract one. Its mean is $R_X$ because the row law given the pin has tilt $p(u\mid S,H)/p(u)$ relative to the original row law. This upper can lose cancellations between directions in (4).

## 4. Replication and conditioning prices

At fixed prefixes the following two experiments have no inverse rare-prefix price. Use exact conditional circles, fresh in each indicated call. Conditioning means fixing the named links in the normalized Wilson density.

* For $C$, draw independent Haar $u,v$. Draw one completion at $X=u,H$ and a separate one at $Y=v,H$. Multiply the first one's single-link density at $Y=v$ by the second one's at $X=u$ and subtract one. The score lies in $[-1,B^2-1]$ with conditional mean (4). To use the average of this score, take $J\le\sum E C$. To estimate $J$ itself the logarithm must follow conditional averaging.
* For $G$, toss a fair sign. Under $+$ read $X,Y$ from the same completion at $H$, under $-$ from two independent ones at $H$. At the resulting $u,v$ draw a fresh sign and fresh completions in the same way. Accept with probability the product of the corresponding two single-link densities at $u,v$ divided by $B^2$, restarting the whole fresh trial on rejection. In the positive trial the density product has mean $f$ since no plaquette is shared, in the negative trial mean $g$. This draws the posterior sign with mean $(f-g)/(f+g)$. Its product with the original sign estimates $G$. Copying gives one. Mean trials at the observed pair are $2B^2/(f+g)$, hence **exactly** $B^2$ averaged at each fixed prefix. Replacing $B$ throughout by a larger explicit cap also works.

Draw the cell uniformly and the prefixes from one ordinary circle. For additive accuracy $\epsilon$ on $\sum E C$ or $V$ and failure probability $\alpha$, a sufficient independent sample count is $\lceil N^2 w^2\log(2/\alpha)/(2\epsilon^2)\rceil$ by Hoeffding, $w=B^2$ or $2$ respectively.

One can sample $J$ itself **without** estimating $C$ first. Use the product in the first trial before subtracting one, divided by $B^2$, as a success probability. Refresh even the two Haar pins on each attempt at fixed prefixes. The number $A$ of failures before success is geometric with success probability $r=(1+C)/B^2$, hence mean trial count at most $B^2$. With $H_a=\sum_{\ell=1}^a 1/\ell$, the score $2\log B-H_A$ has conditional mean $\log(1+C)$ and variance at most two. Indeed $E H_A=-\log r$ by the tail series. Its second moment is
$$
 \sum_{m\ge1}(1-r)^m(2H_{m-1}/m+1/m^2)
 =\log^2 r+\sum_{m\ge1}(1-r)^m/m^2
$$
by integrating the geometric logarithm series. The last sum is less than two. The conditional means lie in $[0,2\log B]$, so $\lceil N^2(2+\log^2 B)/(\alpha\epsilon^2)\rceil$ independent outer draws suffice for $J$ by Chebyshev. Keeping the same pins on retries would take the logarithm before the required average.

Use independent validation if choosing orders. For $N=0$ all sums vanish. Each pinned circle costs at most $O(Mn^3)\exp((1296/19)\beta n^3)$ operations in the [SC56 §2](cost56.md) bisection model, also after the interventions, counting exact one-link integrals as unit evaluations. Conditional independence alone does not provide efficient sampling. These costs are for diagnostics. Confidence intervals alone give no uniform proof.

## 5. Discriminating the slowest signal

On the **same** proposed matched refinement take $a\downarrow0$, $aM\le D_0<\infty$, $M\to\infty$, $a_*+b_*\to0$ as in FI56. Set $s=1/\sqrt{44}$ and $\theta=2s/(1+s)^2=0.22768656\ldots$. Either $\limsup J<-\tfrac12\log(1-\theta/2)=0.06043073\ldots$ or $\limsup 64V<\theta$ suffices for the bounded score. The direct heat test from (2) uses the larger threshold
$$
                       \limsup J<\log(1+s)=0.14041883\ldots.          \tag{8}
$$
Then $x_M<s$ eventually, so $x_{2M}\le x_M^2<1/44$ by positivity, retaining **the same** side $4M$. Under [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), enlarge first at each fixed coupling to obtain lattice rate at least $(\log44-3.775)/(2M)$. Only on a common, nontrivial matched system with convergent means and reflected Grams on a total algebra and strong continuity does this give a simple vacuum and norm at most $\exp[-\tau(\log44-3.775)/(2D_0)]$ on the entire vacuum complement for each increment $\tau>0$. It then applies to any survivor, including one normalized after any wait. The estimate (8), the bounded alternative and such matching are open. A specific sufficient dynamical input for (8) is $\sum_{ij}E R_X R_Y<0.14$ eventually. Test the signed trace instead if the two links see orthogonal directions at the gap rows.

**False passes and false rejections.** Outside Wilson keep opposite rows of a positive reversible bit with half-period transition $K=tI+(1-t)\mathbf1\pi^\top$, $\pi=(1-e,e)$, $0<t,e<1$. The joint thermal matrix is $P_{ab}=K_{ab}K_{ba}/(1+t^2)$. Encode each observed bit $a$ as $(h,h\oplus a)$ with independent fair pad $h$ for each record. Every unconditional single-symbol pair across records is independent. The full assignment score is unchanged by the reversible encoding with independent extra noise. The last cell conditioned on the two pads recovers the bit costs exactly. This defeats testing only a fixed menu of **unconditioned** single-link harmonics, even if all degrees are used.

* For $e=1/2$ the binary correlation is $2t/(1+t^2)$, $C$ its square and $J=\log(1+C)$. A fixed positive energy passes the $J$ test for sufficiently long bounded physical period, for example $t=1/12$. Here $64G$ alone does not certify the threshold.
* For $t\to1$, $e\to0$, the diagonal masses both approach $1/2$. Thus $\mathcal D\to1/2$, while substituting the stationary pair $\pi_a K_{ab}$ gives $\mathcal D\le2e\to0$ from the probability of distinct first bits. Tensoring an unrelated visible fast system cannot remove the hidden score by conditional projection.
* Take $t\to0$, $e=o(t^2)$. The off-diagonal masses are $O(e)$, the second diagonal mass is asymptotic to $t^2$. The Pearson cost is squared binary correlation, tending to one. Yet $G\le\operatorname{TV}(P,P_1\otimes P_2)=2|\det P|=O(t^2)$. The bounded estimate (1) passes while (8) fails. One may tensor this arbitrarily fast rare channel with a fixed positive-energy bit of sufficiently small $t$ by encoding separately in successive coordinates. Straddling cells vanish by product independence and the other costs add.
* For a massless oscillator with lattice frequency $1/n$ the geometric spectrum gives $x_{2M}=(e^{1/2}-1)^{-1}$ on $n=4M$. With complete opposite rows its square-root kernel is the normalized half-period transfer, so the assignment affinity is $\operatorname{Tr}R^{2M}/(\operatorname{Tr}R^M)^2=\tanh(1/8)$. Consequently (1)'s two uppers cannot pass. Equation (2) with zero prices likewise excludes (8). This comparison uses the oscillator's own complete records, without assigning it Wilson one-link constants.

**A conditional Wilson check.** For a four-step temporal circle fix every link except one time column of spatial links to identity. This smaller pinned check is separate from the thermal upper. Each free quaternion $u_i$ has four spatial plaquette contributions $4\beta\operatorname{Re}u_i$, and each consecutive pair contributes $\beta u_i\cdot u_{i+1}$ to the exponent up to constants. Integrating the two unobserved rows gives opposite density proportional to
$$
 e^{4\beta(x_0+y_0)}\,Z(\beta|4e_0+x+y|)^2,\qquad Z(r)=2I_1(r)/r .
$$
Here $x_0,y_0$ are real parts, $Z(0)=1$ from the semicircle density. At $\beta=0.8$ the direct $C$ is about $0.003420$, while replacing the crossed trace by $\int(K-1)^2$ gives $3.292$. Degree two gives about $0.003391$. The [script](tensor57.py) uses 20 and 32 nodes in each scalar variable and relative angle coordinate. With fixed real parts the imaginary directions are uniform on $S^2$ under reference Haar, with uniform relative cosine. The degree-$r$ modes at angular degree $\ell$ have radial factors $(1-x_0^2)^{\ell/2} C_{r-\ell}^{\ell+1}(x_0)$ up to normalization by separation of the spherical Laplacian. Integrating directions gives the Legendre factor of the relative cosine and multiplicity $2\ell+1$. Floating diagnostics without certified quadrature errors. The padded bit algebra uses rational arithmetic.

## 6. Source trail

Reused [the code reading](reading-openai.md), [TT56](tensor56.md), [WT56](weighted56.md) and [SC56](cost56.md). In the OpenAI preprints at the pinned revision the following steps motivated the tests.

* [Euclidean geometry, ew.tex 38–118][eu] uses coefficient extraction and two nonnegative restrictions to leave a free common label independent of a copied one. The pads above are fresh independent choices.
* [Arithmetic tensor geometry 432–520][rank] relies on both small norm and divisibility of a minor. The present trace has only a real norm error. [Lines 6991–7218][ar] use independent words, successive differences, simultaneous triangularization and cancellation of character factors. The subsequent digit lemma uses the prefix to identify the coset in which a digit decodes. Our prefix cells instead use the actual conditional probabilities of both next symbols.
* [Adelic comparison 1655–1778][ad] uses sign averaging to remove cross terms and external inputs in a parity network. [Lines 1794–1838][ad2] use integer multiplicities before separation, then type counts to recover a direct-sum price. Different coordinates here require a common conditional law before multiplying. The reversed terms of (4) cannot be replaced with independent unconditional averages.
* [Simultaneous comparison 683–905][si] uses compatible restrictions, finite sums before passing to a limit, and an exterior-algebra midpoint argument suppressing mixed placements. Here (5)–(6) retain the whole finite error sum before refinement.
* [Dedekind application 444–512][digit] shows the loss of the hidden digit when the pad is also specified. [Lines 6023–6220][de] choose the minimizing clause after lowering, keep one characteristic-zero sector for all place comparisons, then pay for sensor multiplicity. Our cutoff prices every cell, including the last one. No arithmetic, zeta or spectral-price assertion enters the proofs.

For comparison Dylan J. Foster, Yanjun Han, Jian Qian and Alexander Rakhlin, [Online Estimation via Offline Estimation, Lemma F.2, pp. 28–29](https://papers.nips.cc/paper_files/paper/2024/file/4b6908c6695009dd84846e273d6c2607-Paper-Conference.pdf#page=28), derive the one-sided chain bound with factor seven via a hypercube of hybrid kernels. Equation (3) uses a rational majorant for strictly positive densities. Searches included recent sequential Hellinger, trajectory information and lattice mass-gap results. Default-branch and open PR searches for “conditional Hellinger”, “Wilson assignment”, “Hellinger chain” and “two prefixes” returned PRs [10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131) and [10129](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10129) for “Wilson assignment”, no matching default-branch files. No priority inference.

Run `OPENBLAS_NUM_THREADS=1 python3 -B tensor57.py`.

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L118
[rank]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L520
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7218
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1655-L1778
[ad2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1794-L1838
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L683-L905
[digit]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L444-L512
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6023-L6220


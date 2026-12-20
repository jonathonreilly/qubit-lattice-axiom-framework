# SD101. Summing the posterior changes over all deleted links

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, locality worker. Working proof on [ES100 §5](entropy100.md) at 843ec5851, same family, independent review open. No framework premise.

Use [OC99 §1](opposite99.md) on one ordinary isotropic pure SU(2) Wilson circle with probability Haar and log weight $\beta>0$ times each plaquette half trace. Take $V=s^3$, $s\ge8$ even, $B=2d\ge6$, $N=3V$, $D=4N$, $R=T/\|T\|$, $h_b=\log\operatorname{Tr} R^b$,
$\Delta=h_{B-1}-h_B$. At the first seam observe its transported sum $A$ by $U_w=wA+W_w$ and $G=U_\beta$. Write $X,Y$ for the two spatial rows transported to a common frame at the opposite seam, $H=X+Y$, $Z_v=vH+\widetilde W_v$, $Z=Z_\beta$, with independent standard Brownian noises independent of the history. All gradients use the displayed $Z$ of covariance $\beta I$ before adding its mean. Set
$$
 m_w=E[A\mid U_w,Z]-E[A\mid U_w],\qquad
 \Lambda=\min\{\beta N,\sqrt{3\beta N\Delta},2\sqrt{N\Delta}+2\Delta\}.
$$

## A simultaneous estimate

For $0\le u\le\beta$,
$$
 \boxed{\displaystyle
 \beta\int_u^\beta E\|\nabla_Z m_w\|_{\rm HS}^2\,dw
 =\beta E|E[H\mid G,Z]-E[H\mid U_u,Z]|^2
 \le 4\Lambda .}                                                   \tag{1}
$$
For every component $j$ choose a family $\mathcal D_j$ of sets of at most $k$ opposite links, with each opposite link in at most $q$ members of that family. The choices may depend on $w,U_w$. Put $\alpha_k=2\Phi(-2\sqrt{\beta k})$ using the standard normal cdf. Then
$$
 \boxed{\displaystyle
 \int_u^\beta\sum_j\sum_{S\in\mathcal D_j}
 E\,\operatorname{Var}(m_{w,j}\mid U_w,Z_{S^c})\,dw
 \ \le\ 4q\Lambda/\alpha_k .}                                      \tag{2}
$$
For random families take the sum inside the expectation. In particular take **all** singletons simultaneously for **each** $j$, with $q=1$. For one common deterministic family independent of $w$,
$$
 \sum_{S\in\mathcal D}\mathsf I(G;Z_S\mid U_u,Z_{S^c})
                     \le 2q\Lambda/\alpha_k .                       \tag{3}
$$
The fixed exterior is averaged under the actual law. There is no uniform estimate in a prescribed exterior value. The price in (2) is useful for many deletions. For just one deletion per coordinate [ES100 (7)](entropy100.md) can be stronger.

## The two arms of the opposite seam

At $v=\beta$ the law of $X,Y$ given $G,Z$ is a product with identical factors. Indeed the two Gaussian likelihoods cancel the respective temporal crossings and leave equal linear weights at the two ends of each of the two arcs of length $d-1$. The return kernels on the arcs are separately gauge invariant at their ends. Haar transformation to the transported rows keeps product Haar and the spatial face actions unchanged. Thus the unused relative gauge integrates to one and reflection exchanges the two arcs. In particular $X,Y$ are exchangeable also given $Z_v$ for every $v$.

Write
$$
 F(v)=\mathsf I(X;Y\mid Z_v),\qquad
 S(v)=E(X\cdot Y)-E|E[X\mid Z_v]|^2 .
$$
The function $S$ is nonincreasing by the Brownian bridge and squared projection, with
$S_*:=S(\beta)=E|E[X\mid G,Z]-E[X\mid Z]|^2\in[0,N]$.
By the information chain,
$$
 F(v)=\mathsf I(X;Y)-\mathsf I(H;Z_v)
                 +\mathsf I(Y;Z_v\mid X)+\mathsf I(X;Z_v\mid Y).
$$
Differentiating the Gaussian informations as in [ES100 §2](entropy100.md) gives
$$
 -F'(v)=\tfrac12 E|H-E[H\mid Z_v]|^2-E|Y-E[Y\mid X,Z_v]|^2
       =S(v)+ E|E[Y\mid X,Z_v]-E[Y\mid Z_v]|^2.
$$
All signals are bounded at fixed size. In particular $F(v)\ge(\beta-v)S_*$.

For the upper bound use the product return trial of [SP95 §1](probes95.md). After transport, the opposite pair prior has weight given by the one-step crossing with both spatial half weights, times $R^{B-1}(Y,X)$, with overall operator normalization as in the trace. Replace this last factor by $b(Y)b(X)$ where $b(x)=\sqrt{R^{B-1}(x,x)}$. It dominates the kernel by positive-operator Cauchy. The normalized trial before attaching any observation has divergence **from the actual law to the trial** at most $\Delta$, since its normalizer before division is $\langle b,Rb\rangle\le e^{h_{B-1}}$ against $e^{h_B}$ originally. Here $b$ is gauge invariant so the integrated transfer and the transported crossing give the same normalizer.

Under this trial a terminal Gaussian sum makes $X,Y$ conditionally independent. Compare first $Z_v/\sqrt v$ to the trial terminal reading divided by $\sqrt\beta$, then $Z_v/v$ to the trial terminal divided by $\beta$. In either comparison the actual conditional information is at most the joint divergence to the trial, by subtracting the marginal and the two conditional divergences. The first comparison changes a Gaussian mean and the second only its variance. For $0<v\le\beta$, $x=\beta/v-1$,
$$
 (\beta-v)S_*\le F(v)
 \le\Delta+\min\{2N(\sqrt\beta-\sqrt v)^2,\ (D/2)(x-\log(1+x))\}.
                                                                    \tag{4}
$$
For the first take $\sqrt{v/\beta}=1-S_* /(2N+S_*)$, giving $\beta S_*^2\le(2N+S_*)\Delta$. For the second use $x-\log(1+x)\le x^2/2$ and take $x=\sqrt{\Delta/N}$, by a limit at zero. Together $\beta S_*\le\Lambda$.

## Differentiating in the other reading

The Gaussian likelihood gives $\nabla_Z m_w=\operatorname{Cov}(A,H\mid U_w,Z)$, with rows indexed by components of $A$. In the filtration of $Z$ and the first reading up to $w$, the martingale $E[H\mid Z,U_w]$ has diffusion matrix $\operatorname{Cov}(H,A\mid Z,U_w)$ by differentiation in $U_w$. The earlier path adds no information by Brownian bridging. Equivalently, its quadratic variation follows by Itô differentiation using $d[U_w]_w=I\,dw$. The coefficients are bounded at fixed sizes, so the isometry gives the equality in (1). Dropping $U_u$ from the smaller projection and using the identical conditional means of the two arms bounds the square by $4S_*$. This proves (1).

At fixed $w,U_w,Z_{S^c}$ the law on $Z_S$ is a mixture of Gaussians of covariance $\beta I$ with means of norm at most $2\beta\sqrt{k}$. For a scalar test $f$ on that fiber,
$$
 \operatorname{Var}(f)\le \alpha_k^{-1}
 E\operatorname{Var}(f\mid\text{mean})
 \le(\beta/\alpha_k) E|\nabla f|^2 .
$$
For the first step any two components overlap by at least $\alpha_k$ by projection onto the line of their centers. The mean-to-sample-to-mean Markov operator is positive self-adjoint and contracts oscillation by $1-\alpha_k$. Its norm on centered second moments is at most that number by iteration on bounded centered tests, the spectral theorem and density, as in ES100 (7). Thus the variance of the conditional expectation given the mean is at most $(1-\alpha_k)\operatorname{Var}(f)$. The second step is ordinary Gaussian Poincaré on each component. Summing these gradient costs with multiplicity $q$ gives (2). One can also use separately stopped reveal transcripts for the sets, depending only on $U_w$, independent coins and values already disclosed in that transcript. Condition on that transcript in its variance term, and require the multiplicity bound pointwise on the resulting sets. The unrevealed fiber is unchanged by such decisions. For (3) subtract the Gaussian information derivatives for $Z$ and $Z_{S^c}$ on $[u,\beta]$ and use the bridge through $G$. This gives half the integral for each set.

## Summed detours at large coupling

There is a spatially local improvement of (3) using [DE101 (4)–(5)](tensor101.md). Take its deterministic detour sets, so that every link of $S$ has a spatial plaquette with its other three links outside $S$. For a family $\mathcal D$ of such sets of size at most $k$ and multiplicity at most $q$, and $t\ge1$,
$$
 \boxed{\displaystyle
 \sum_{S\in\mathcal D}\mathsf I(G;Z_S\mid U_u,Z_{S^c})
 \le C e^{C(k+t)} q\Lambda+C|\mathcal D| e^{-t}.}                   \tag{5}
$$
Constants are absolute. In particular when $2\le\beta\le V$, $q$ fixed, $k,t$ of order $c\log B$ for sufficiently small absolute $c>0$, this is $O_q(VB^{-c'})$ with absolute $c'>0$ for nonempty sets. Indeed $|\mathcal D|\le qN$ and $\Delta\le2h_{B/2}/B\le CV/B$ by [CP100 (1)](period100.md) and monotonicity, taking a smaller even length at least six for large $B$. One can partition all spatial links into such sets by orientation and base parity along a perpendicular axis, splitting each class into packets. This bound includes one deletion at **each** position while keeping its exterior.

For a set $S$ put $c_S=Z_{S^c}$. In DE101 take the flag depending only on $H,c_S$ and let $J$ include the flag and, on failure, the missing $Z_S$. Then
$$
 I(G;J\mid c_S)+I(G;J\mid Z)\le Ce^{-t}.
$$
For the second term $Z$ already gives $Z_S$ so only the binary entropy in DE101 (5) is needed. Given $U_w,c_S,J$, the conditional variance of the **original** $m_w$ vanishes on failure. On success, $Z_S/\sqrt\beta$ is a unit Gaussian mixture whose means lie in a ball of radius $C\sqrt{k+t}$ by DE101 (4) and the flag definition. Hence the mixture argument in (2) bounds this variance, in expectation and summed over components, by
$C\beta e^{C(k+t)}E\|\nabla_{Z_S}m_w\|_{\rm HS}^2$.
No derivative of a flag or of a new posterior occurs.

To remove $J$, the other term of total variance costs the expected square of
$E[m_w\mid U_w,c_S,J]-E[m_w\mid U_w,c_S]$.
Writing $a(F)=E[A\mid U_w,F]$, this difference equals
$$
 E[a(Z)-a(Z,J)\mid U_w,c_S,J]+a(c_S,J)-a(c_S).
$$
By projection and the Gaussian information integral its squared norm integrated in expectation on $[u,\beta]$ costs at most
$4 I(G;J\mid Z)+4 I(G;J\mid c_S)$. One may enlarge to $[0,\beta]$ in those two nonnegative integrals. The initial noise is independent of the extra data given the history and the independent opposite noise. Summing the gradient costs with multiplicity $q$ and paying this last cost once per set proves (5).

## Scope

At each fixed coupling $\Delta/V=o(1/B)$ after even space first then even period, by convexity $\Delta\le 2(h_{B/2}-h_B)/B$ and the decreasing pressure limit in ES100 §4. For fixed $k,q$, (2) per site is $o(B^{-1/2})$. It still vanishes for fixed $q$ and $k=\lfloor(\log B-\log\log B)/(4\beta)\rfloor$ at large $B$, using $\alpha_k^{-1}\le C(1+\sqrt{\beta k})e^{2\beta k}$. All bounds permit $u=0$.

No inequality here permits **successive** deletions with an increasingly missing exterior. A uniform conditional Poincaré bound $C_\beta$ on the actual law of $Z$ given $U_w$, even just integrated on the tests $m_w$ for $w\ge u$, would give $\mathsf I(G;Z\mid U_u)\le2C_\beta\Lambda/\beta$ by (1). This would remove the residual if available for arbitrarily small fixed $u>0$ by [CP100 (10)](period100.md). The small gradient alone does not give it. Indeed (1)–(4) also hold for the nearest-neighbor Ising rows of [CR101 §§1–3](critic101.md), with $N$ spins, since there $D=N\le4N$, the crossing is the same dot product, and the two conditional arms again have identical law. In the isotropic example $B=N$ at fixed $\beta\ge8$, [CR101 (2)](critic101.md) bounds $\Delta\le h_{B-2}-h_B=O(N^2e^{-2N})$. Thus the gradient integral is $O_\beta(N^{3/2}e^{-N})$, whereas (1) of that note gives $\mathsf I(G;Z\mid U_u)\ge c e^{-4Nu}$ for fixed $0\le u<1/8$. This defeats a size-uniform comparison in that model even on these particular tests. It does not disprove a Wilson estimate or one allowing an unspecified vanishing density error.

For [GA30](activation30.md), $aB\sim C_*\log L$, $L=as$, even such a comparison would require $CV(u/\beta)^2+2C_\beta\Lambda/\beta\le L^{\delta+o(1)}$, $\delta<1$, to use this upper bound at small $u$, together with the stated matching inputs. A single centered level at $E=L^{-2}$ contributes bounded log heat and has normalized return $e^{-ajE}$ after every prior wait at increment $j$. A full upper $h_B\le e^{-gaB+o(aB)}$ would exclude it and all levels below $g-o(1)$ by $e^{-aBE}\le e^{h_B}-1$. Neither rate nor a continuum match or vacuum assertion follows.


## Method and checks

The information derivative uses the real vector formula of Dongning Guo, Shlomo Shamai and Sergio Verdú, [Theorem 2, (21)–(22), p. 3](https://arxiv.org/pdf/cs/0412108#page=3), with identity matrix and input the bounded signal after subtraction of any known offset. To see it directly, an extra independent reading of precision $\epsilon$ contributes the information from a channel $N+\sqrt\epsilon M$ on the current posterior of the signal $M$. Relative to a standard normal centered at $\sqrt\epsilon E M$, its mean conditional divergence is $\epsilon E|M-E M|^2/2$. The marginal divergence is bounded above by the chi-square divergence $E e^{\epsilon(M-E M)\cdot(M'-E M)}-1=O(\epsilon^2)$ for conditionally independent copies. The remainder is uniform at fixed geometry by boundedness. Brownian sufficiency gives the stated derivatives by continuity, also with the auxiliary observations specified.

Compared [SP95](probes95.md), [IC94](incident94.md), [UL97a](unlabelled97a.md), ES100, CP100 and the round 100 handoff. Default-branch search for posterior resampling with Wilson returned no result. The open PR query on conditional, posterior and Wilson returned #10114 on different conditional constructions. A literature search on residual entropy, lattice transfer, Gibbs tails and mutual information found no estimate used here beyond the Gaussian formula. No novelty or independent standing is claimed.

[Exact arithmetic](locality101.py) tests two terminal pins against each singly weakened one, both terms in the error decomposition, the posterior derivative against a binary response and the need for the overlap factor. These finite sign computations do not test the Wilson limit.

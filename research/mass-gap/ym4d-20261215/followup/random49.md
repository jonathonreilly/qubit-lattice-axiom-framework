# RD49. Uniformly sampled missing links and the projected thermal cost

17 December 2026 UTC. Lead49 and noisecritic49, OpenAI GPT-6.3 Astra max. Working continuation of [NE49](noise49.md). Randomization improves the bound for missing observations from order $k$ to order $k(k/N)^a$ in the logarithm. The projected circle calculation has no additive $\log n$ charge. Neither bound controls the rest of the heat integral.

## 1. Mixing before taking the moment

Keep exactly the four-dimensional isotropic Wilson SU(2) action, half trace, probability Haar, Perron normalization, stationary time first, $n$ even, $\beta\ge2$, $N=3n^3$ and all probability laws and observations of NE49. For the thermal comparison take odd $j\ge5$ and either of the two stated projections on the long arc. The mask $D$ is a uniform independent $k$-subset of $\mathcal E$, the $M=n^3/4$ direction-one links with disjoint $12$ plaquettes. All other readings are retained. At $\beta/t=1+u$ complete these readings as in NE49 (8) by the other three links in each face and fresh unit variance Gaussian noise.

Write $\nu$ for the law of $V,w_\beta$ before any change, using either the actual $q$ input or the thermal $Q_V$ input. Write $\nu_k^u$ for the completed law, with the same input and the mask **summed out**. There are absolute $a>0,C$ such that for $p=1+a<2$ and $0\le k\le M$,
$$
               \log E_\nu \left(\frac{d\nu_k^0}{d\nu}\right)^p
                       \le C k^p/M^{p-1}.                           \tag{1}
$$
A fixed positive fraction of erased readings still costs an extensive price here.

At $u=0$, condition on $V$ and all reference readings off $\mathcal E$. Put $b_e=2\sqrt\beta\widehat X_e-\sqrt\beta S_e$ as in NE49, using just the helpers. Against each true conditional Gaussian the imputation has ratio
$$
 \rho_e=\exp(b_e\cdot G_e-|b_e|^2/2),\qquad
 E[\rho_e\mid V,\text{helpers}]=1,\qquad
 E[\rho_e^p\mid V,\text{helpers}]=Y_e=e^{p(p-1)|b_e|^2/2}.
$$
The ratios are conditionally independent. We show below that if $A$ is an independent uniform $s$-subset of the candidates then
$$
                        E_{\nu,A}\prod_{e\in A}Y_e\le C^s .         \tag{2}
$$
This uses the actual fields, with no independence assumption on the helpers or the defects.

For $k\ge1$ take $k$ disjoint ordered blocks of $b=\lfloor M/k\rfloor$ candidates by one independent uniform random permutation. Ignore the leftover positions. Erase one independent uniform index in each block. This gives exactly the uniform $k$-subset by permutation symmetry. At fixed partition the likelihood ratio is the product over blocks $I$ of $b^{-1}\sum_{e\in I}\rho_e$. Its conditional $p$-moment is bounded by
$$
                         \prod_I(1+C b^{-p}\sum_{e\in I}Y_e).
$$
Indeed $|x+y|^p\le|x|^p+p\,{\rm sign}(x)|x|^{p-1}y+C|y|^p$ by integrating the $(p-1)$-Hölder derivative, which follows by concavity on each half-axis and the triangle inequality across zero. Start from one and add $(\rho_e-1)/b$ successively. Each linear term vanishes conditionally and each error costs at most $C b^{-p}Y_e$. Multiplication uses the conditional independence. On expansion, the chosen positions from any $s$ different blocks have the uniform subset law. Thus (2) gives $(1+C b^{1-p})^k$ after the two averages. Convexity bounds the moment for the partition mixture by the average of these moments. This proves (1) since $b\ge M/(2k)$. The mask sum before taking the power is essential. No extra replication of the hidden field was made.

## 2. Removing the projection penalty in (2)

Take $p$ sufficiently close to one. For every nonempty **fixed** $A$ of size $s$,
$$
             E_\nu\prod_{e\in A}Y_e^6\le C M C_0^s .                 \tag{3}
$$
Under $q$, [NE49 (8)](noise49.md) gives this even without $CM$ by choosing the coefficient small for the sixth power. For $Q_V$ repeat the face exponential argument of [TS48 §1](tensor48.md). A spatial-face multiplier is positive. For temporal faces the crossing with the listed couplings halved is a positive operator by the exponential series. In either case the other trace factor is positive and contains the commuting projector, which can be removed in the numerator by operator order, even if the insertion itself is not translation invariant. The denominator loses at most $8n^3$ by the identity twist. The unprojected exponential bound uses [GC47 §1](tgcritic47.md) and [H17.3](heat17.md) with the given periods. Combine the at most six orientations by Hölder, retaining a single factor $8n^3$. The helpers use disjoint normals. This gives (3). For instance NE49 (8) follows with $64\beta$ per face defect and $32$ per squared Gaussian norm by squaring the sum of the eight chord and noise terms. One can take $a=1/8192$ since $64\cdot 3p(p-1)<1/12$ and $32\cdot 3p(p-1)<1/2$.

Here is why the factor $M$ in (3) need not enter the final cost for randomly located projections. For $s\ge\log M$ absorb it into the exponential in $s$. For $1\le s<\log M$ truncate $Y_e$ above at $\sqrt M$, writing $Z_e$ for the result. In a product on $A$ the contribution where some $Y_e>\sqrt M$ is at most
$$
            s M^{-5/2} E_\nu\prod_{e\in A} Y_e^6\le C^s,
$$
since $Y_e\ge1$. For the truncated part, $e^{Z_e/\sqrt M}\le1+C Y_e/\sqrt M$. Expanding the product and using (3) yields
$$
 E_\nu\exp\left(\sum_e Z_e/\sqrt M\right)
                \le 1+CM(1+C/\sqrt M)^M\le e^{C'\sqrt M}.
$$
Outside an event of probability at most $e^{-\sqrt M}$ the average of all $Z_e$ is therefore bounded by $C'+1$. On this good event the average of their products without replacement is at most $[e(C'+1)]^s$ since allowing repeated indices in the sum costs at most $M^s/(M)_s\le e^s$, with $(M)_s$ the falling factorial. The factorial inequality follows by averaging the first $s$ of the descending logarithms and using $\log M!\ge M\log M-M$. On the exceptional event the product is at most $M^{s/2}$, whose product with $e^{-\sqrt M}$ is bounded uniformly for $s<\log M$. This proves (2), including the exact zero-momentum sector.

## 3. Price for heat and for a visible hidden state

Write $J_k=k^p/M^{p-1}$. For the centered information of NE49 (9), for every $u\ge0$,
$$
 \boxed{\qquad E_D B_D(t)\le
                    2\Delta+C[J_k+N(u-\log(1+u))].\qquad}         \tag{4}
$$
Indeed $D_{\rm KL}(\nu_k^u\Vert\nu_k^0)\le2N[u-\log(1+u)]$ by keeping the mask, input and retained readings before completing the field, then using data processing. For $R=d\nu_k^0/d\nu$ the entropy inequality gives
$$
 a E_{\nu_k^u}\log R\le D_{\rm KL}(\nu_k^u\Vert\nu_k^0)
                                 +\log E_{\nu}R^{1+a}.
$$
Add the first divergence to the bound for $E_{\nu_k^u}\log R$ to bound $D_{\rm KL}(\nu_k^u\Vert\nu)$. Now apply the forecast of NE49 (9). The same terminal predictor is used for each mask. Its loss can be averaged before the change of measure, even though the algorithm forming its input knows the mask. A predictor allowed to know the mask directly can only improve the mean risk. For $J_k\lesssim\Delta$ this yields bounded relative deletion cost at $u=0$. When $\Delta$ is extremely small there need not be any positive allowed $k$ under this condition.

For the bounded $v$ variance of NE49 §3, $0\le u\le1/8$, some fixed $\theta>0$,
$$
        E_D A_D(t)\le C e^{C(J_k+Nu^2)} A_{\rm end}^{\theta}.       \tag{5}
$$
First take $u=0$. Hölder and (1) applied to the common terminal square loss give the bound with exponent $a/(1+a)$. To inflate the retained variance, keep the mask before taking the ratio, with the same independent imputation noise. The second moment of this change is at most $e^{CNu^2}$ by NE49 (2). Cauchy, using that the square loss is at most four, gives (5) with $\theta=a/(2(1+a))$.

On the bounded **projected** heat, matching and extra invariant hypotheses of NE49 §4, take $\mathcal W=L^{4/3}/\log L$. With a sufficiently small fixed $c>0$ depending on the witness constants choose
$$
       u=c\sqrt{\mathcal W/N},\qquad
       k=\left\lfloor c\mathcal W(M/\mathcal W)^{a/(1+a)}\right\rfloor.
$$
For all but an $e^{-c'\mathcal W}$ fraction of masks, (11) and the corresponding covariance necessity (12) of NE49 hold with adjusted positive constants on the **entire** bounded witness space. Indeed apply (5) to each vector of a fixed orthonormal basis after scaling to unit sup bound. The sum of basis losses dominates the loss of every unit combination by trace domination of a positive quadratic form. Its expectation is exponentially small, so Markov gives the assertion. The dimension here is fixed. Since $M/\mathcal W\to\infty$, this removes asymptotically more than $\mathcal W$ observations. It says nothing comparable for the worst mask. A typical mask is fixed before the posterior argument and the conclusion is simultaneous on that space.

**Controls.** At $k=M$ there is no mixing gain. For a density ratio taking values 0 and $b$ with probabilities $1-1/b$ and $1/b$, a block of $b$ independent copies has an averaged ratio with second moment $2-1/b$. This need not approach one if the component moments are unbounded. With the same ratio in every position averaging changes nothing at all. On a replicated hidden sign there may be no face control, as in NE49. A massless free gas without the zero oscillator still fails the required projected heat conclusion by paired momenta. No spatial erasure on its own is a decisive spectral test.

[Exact controls](random49.py) · [output](RANDOM49.txt). The distinction between the power of an average and the average of powers follows the separate projections and multiplicities in [PR49](reserve49.md) and [CP49](period49.md). The independent Gaussian likelihood calculation uses no arithmetic theorem. Next estimate the interior covariance for typical fixed masks or the projected heat integral before the shortened terminal interval. Same-family only, with all earlier chart and matching claims still conditional where used.

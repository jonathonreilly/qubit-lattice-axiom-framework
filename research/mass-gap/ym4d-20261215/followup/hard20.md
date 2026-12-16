# Hard-end kinetic parity laws under the actual Wilson trace

R20 defect worker, 16 December 2026 UTC. Complement to [defect20](defect20.md), using inherited signed fold and defect energy D19.1–2, hence H17.1, the orientation forest M19.1 and mixed-orientation erasure proof. Same-lineage. This tests actual Wilson dynamics at the hard temporal endpoint of the soft crossing interpolation, including the true Perron vector. No gap conclusion.

## 1. All character moments have Wilson defect suppression

Use the spatial neutral transfer at $\eta=e^{-\lambda}=0$ in D20.1–6, with cubic spatial side $n\ge5$, $N=n^3$, temporal period $u\ge4$, and $\beta$ sufficiently large. Write $K=K_\infty=V^*V$ with $V=C^{1/2}M^{1/2}$. The kinetic parity laws $\nu_{u,\infty},\nu_{0,\infty}$ are the thermal and Perron probabilities of D20.5 at this endpoint. For any spatial edge cochain $z$, their Fourier character is $(-1)^{\langle q,z\rangle}$. The actual finite-period moment is exactly
$$
 \widehat\nu_{u,\infty}(z)
  =\frac{\operatorname{Tr}(K^{u-1}V^*U_zV)}
             {\operatorname{Tr}K^u}.
\tag{HE20.1}
$$
Because $U_z$ commutes with $C^{1/2}$, the inserted crossing operator is exactly $M^{1/2}CU_zM^{1/2}$. It makes the specified temporal plaquette signs negative in one crossing layer; no modification of the spatial action. Tracing on the neutral/gauge sector is precisely the same eight electric seam average as in A19.3. Let $b_z$ be the four-dimensional face word supported on this crossing layer, equal there to $z$, and $\tau$ range over the eight closed electric seams. With ordinary Wilson partition $Z_W$, neutral sum $W_0(u)=8^{-1}\sum_\tau Z_\tau$, the right side of HE20.1 is
$$
 \frac{\sum_\tau Z_{\tau+b_z}}{\sum_\tau Z_\tau}.
$$
In this sign word the bad cube set is exactly the mixed cube word $d_{\rm sp}z$ on this layer; adding a closed seam changes none. Use D19.2 with $L=\min(n,u)$ and define
$$
 t_{\beta,L}=[C\beta^{3/4+9/(2L)}]^6 e^{-\alpha\beta/4},
 \qquad \alpha=6-3\sqrt3.
$$
Every numerator term is bounded by $Z_W t_{\beta,L}^{|dz|}$; denominator includes $Z_W$. Every term is a positive real Wilson partition, even though the sign operator itself need not be PSD. Thus
$$
 0\le \widehat\nu_{u,\infty}(z)\le \min(1,8 t_{\beta,L}^{|dz|}) \quad(dz\ne0).
\tag{HE20.2}
$$
For $dz=0$ the moment is exactly one by neutral invariance. The moment is therefore a function of $dz\in B$, as required on the spatial sign quotient. The same estimate applies to $\widehat\nu_{0,\infty}$ with $L=n$: at fixed $n,\beta$, let integer period $P\to\infty$ in the trace ratio, converging to the actual Perron expectation divided by its eigenvalue. Compact positivity, the simple top, bounded insertion and trace-class high powers justify that limit. No estimate assumes that stationary rarity implies finite-period rarity.

## 2. Quantitative Hamming estimate from simultaneous moment bounds

Let $U$ be the uniform probability on $L^\perp=\operatorname{im}d^T$. In the finite probability normalization, Parseval gives for either $\nu$ in HE20.2
$$
 1+\chi^2(\nu\Vert U)=\sum_{[z]\in\mathbb F_2^E/L}|\widehat\nu(z)|^2
 \le1+64\left(\sum_{w\in B} (t_{\beta,L}^2)^{|w|}-1\right).
$$
The map $[z]\mapsto dz$ is bijective onto $B$; no factor for flat multiplicity appears. In dimension three, these are exact closed dual-edge sets. Their nonempty connected components have size at least four, with a bounded-degree rooted count $A^s$. Relaxing compatibility and total exactness only increases the positive weight sum. For sufficiently large $\beta$ uniformly in $L\ge4$,
$$
 \sum_{w\in B}(t_{\beta,L}^2)^{|w|}
 \le\exp(CN t_{\beta,L}^8).
$$
Thus, writing $t=t_{\beta,L}$, $D_{\rm KL}(\nu\Vert U)\le\log(1+\chi^2)\le C N t^8$. The KL inequality is Jensen for $\log(d\nu/dU)$ under $\nu$. In the last estimate use $1+64(e^x-1)\le e^{64x}$ for $x\ge0$ (binomial theorem), not addition of a spurious constant $\log64$ at small $x$.

Lift $U$ to independent fair face bits $s\in\mathbb F_2^F$ via $d^Ts=q$, where each fiber has the same cardinality. Lift $\nu$ by retaining uniform conditional probabilities in these fibers; relative entropy to the independent fair face reference is exactly $D_{\rm KL}(\nu\Vert U)$. A product-binary Hamming transport estimate is elementary: sample the lifted measure one bit at a time and couple that conditional Bernoulli to a fresh fair bit by maximal coupling. Conditional discrepancy probability is $|p_i-1/2|\le\sqrt{D_{\rm KL}(\mathrm{Bern}(p_i)\Vert\mathrm{Bern}(1/2))/2}$ (the relative entropy second derivative $1/[p_i(1-p_i)]\ge4$ proves this including endpoints). Sum and apply Cauchy-Schwarz plus the chain rule. The fair bits remain independent because at each step their conditional probability given both past sequences is fair. This gives expected Hamming cost at most $\sqrt{F D_{\rm KL}(\nu\Vert U)/2}$ on face bits. Changing one face bit changes at most four edge parities under $d^T$; push the coupling forward:
$$
 W_{1,\rm Ham}(\nu,U)\le C N t_{\beta,L}^4.
$$
Use the triangle through the same uniform law and the monotonicity of this numerical upper bound in $L$, since $\beta\ge2$. We obtain the genuine actual hard-end discrepancy estimate
$$
 \boxed{W_{1,\rm Ham}(\nu_{u,\infty},\nu_{0,\infty})
 \le C N \beta^{18+108/\min(n,u)} e^{-\alpha\beta}.}\tag{HE20.3}
$$
This provides an additional Wilson suppression factor compared with the trivial $3N$ in D20.6. It is *total* transport, not a claim of small joint total variation at physical volume. The coupling is a mathematical coupling of parity labels inferred from the actual operators; it is not independent sampling of the continuous Wilson Gibbs fields. There is no step of replicating one conditional cochain independently across physical blocks.

## 3. Actual first normalized pressure coefficient

At fixed $n,\beta,u$ the transfer is analytic in $\eta$ near zero, as all finitely many $R_\lambda(q)$ are analytic there. Its simple isolated Perron eigenvalue is analytic near zero; the trace of the $u$th power is analytic by the same compact trace estimates as D20.5. D20.3 gives $A_\lambda=I-2\eta^4\sum_q|q|P_q+O_{n}(\eta^5)$ in operator norm at this fixed cutoff. Differentiate at this first nonzero power, including the actual Perron contribution:
$$
 \log\frac{M_\lambda(u)}{M_\infty(u)}
 =c_4(n,\beta,u)\eta^4+O_{n,\beta,u}(\eta^5),
 \quad c_4=-2u(\mathbb E_{\nu_{u,\infty}}|q|-\mathbb E_{\nu_{0,\infty}}|q|).
$$
Equivalently $c_4=u\sum_{e}(\widehat\nu_{u,\infty}(e)-\widehat\nu_{0,\infty}(e))$. Each single edge has $|de|=4$. Thus by HE20.2 or HE20.3,
$$
 \boxed{|c_4|\le C u N \beta^{18+108/\min(n,u)} e^{-\alpha\beta}.}\tag{HE20.4}
$$
The scalar crossing pressure has been subtracted exactly before computing this coefficient. In particular a volume-only sign argument would miss this extra suppression. The error is a fixed-cutoff analytic remainder, **not** controlled uniformly at the physical trajectory. HE20.3 has not been propagated to finite $\lambda$. At finite softening the analogous Fourier ratios are sums of positive signed Wilson weights with defect words shifted on one layer; bounding numerator termwise by D19.2 and denominator just by the flat term incurs an exponential factor from every unshifted layer, growing like $\exp(CNu(\eta t)^4)$. This cannot be used at stationary $P\to\infty$ to propagate HE20.3. The residual obstruction remains concrete: obtain local conditional defect insertion ratios under the softened actual measure after the extensive common factor is paid, and use them to bound thermal versus Perron kinetic transport throughout a useful interval. No endpoint coefficient alone proves a normalized heat or mass gap. The $uN$ factor still exceeds the given hypothetical one-loop scaling unless it is paid or further canceled; no matched trajectory is assumed.

## 4. Controls and source limits

The abstract rank-two nonlocal convolution of defect20 has a slow state of extensive different parity. Its hard-end Fourier moments do not satisfy HE20.2 (e.g. the moment for many local shifts is near one even though $dz\ne0$), so it cannot refute or justify HE20.3 on actual Wilson. Independent whole-experiment replicas add KL and transport bounds in product Hamming metric; they do not turn jointly weighted face constraints into independent trials. A sign-trivial massless continuous factor can satisfy both hard-end kinetic comparison and coefficient cancellation identically while failing the continuous neutral heat test.

The concrete comparison uses the weighted abelian character-cut and common-period normalization motifs of the two separate source records [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md), with the pins, mirror dependencies and unresolved arithmetic hypotheses there; no new primary retrieval or proof claim. Here divisibility and theta lift are absent: Fourier rank and KL are elementary group identities, and the actual Wilson fold supplies the decay. [Finite diagnostic](hard20.py) checks the Fourier/entropy and exact product lifting, derivative coefficient and a counterexample with non-suppressed characters. Same-lineage only. The full matched nontrivial construction, unique physical vacuum and strictly positive physical lower edge remain open for SU(2) and general compact simple groups.

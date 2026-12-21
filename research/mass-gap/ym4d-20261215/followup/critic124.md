# CR124. A converse for sparse Wilson records with one product witness

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same family, separate context. Working proof, no independent or formal verification. The required positive overlap margin is open.

## 1. A finite test against stationary slabs

Use the ordinary isotropic Wilson SU(2) law of [TW123](tube123.md) with probability Haar, plaquette action $\beta(1-\operatorname{ReTr} U_p/2)$, both spatial halves and all temporal transports. Let $R$ be the transfer divided by its true Perron eigenvalue, $Z_j=\operatorname{Tr} R^j$, $G_j=\log Z_j$. For any records $A,B$ write
$$
 H(A;B)=-2\log\|\sqrt{p_{AB}}\|_{\rm op},\qquad
 \mathcal A(P,Q)=\int\sqrt{dP\,dQ}.
$$
The square root is pointwise, with operator norm between the two $L^2$ spaces of any dominating product reference. This norm is the supremum of $\mathcal A(P_{AB},Q_A\otimes Q_B)$ over product laws. Indeed take absolute values of the two unit test vectors and square them to get densities, discarding singular components against the references. The formula is invariant under reference changes. By conditional Cauchy, sending both measures through one channel can only increase affinity. Separate local channels thus decrease $H$. Jensen gives $H(A;B)\le I(A;B)$ by using the true marginals. For finite alphabets compare Amos Lapidoth and Christoph Pfister, [Two Measures of Dependence, (122)–(126)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7515307/). Their $J_{1/2}$ uses the optimized product.

Take a circle of period $L'=2(r+h)$ with integers $r\ge1,h\ge1$. Let $A,B$ be arbitrary readings inside two full slabs of width $h$ transfer steps, separated in both directions by $r$ steps. Include the endpoint spatial rows but only the temporal links internal to each slab. Separate private coins are allowed. Denote by $\nu_A,\nu_B$ their laws in stationary infinite time at this same spatial size and coupling. Put
$$
 a=\mathcal A(P_{AB},\nu_A\otimes\nu_B).
$$
Then
$$
 \boxed{\ e^{-H(A;B)/2}\ \ge\ a\ \ge\ Z_{L'}^{-1/2}
       \left(1-\sqrt{(Z_{2r}-Z_{L'})/2}\right).\ }                    \tag{1}
$$
There is no lower bound on stationary probabilities and no spectral truncation.

**Proof.** Use the reversible stationary realization with law $\pi$ given by the square of the normalized Perron vector. Write $k_j$ for the symmetric density of its $j$-step transition against $\pi$. If the Perron vector is $\psi$, this density is the kernel of $R^j$ divided by $\psi(x)\psi(y)$. The spatial marginal at a thermal endpoint need not equal $\pi$.

Take two independent stationary slabs with endpoints $(X,X')$ and $(Y',Y)$ in temporal order. Each pair thus has density $k_h$ against $\pi^2$. The density of the thermal pair of slabs relative to their independent stationary law is exactly
$$
                      uv/Z_{L'},\qquad u=k_r(X,Y),\quad v=k_r(X',Y').
$$
Indeed close the two missing gaps and cancel the four endpoint Perron factors. The internal links retain their complete conditional law. By circle composition and independent sampling of the two slabs,
$$
 Eu=Ev=1,\qquad Eu^2=Ev^2=Z_{2r},\qquad Euv=Z_{L'}.
$$
Consequently
$$
 1-E\sqrt{uv}=\tfrac12 E(\sqrt u-\sqrt v)^2
 \le\tfrac12 E|u-v|\le \sqrt{(Z_{2r}-Z_{L'})/2}.
$$
Projecting the two slabs onto the records increases affinity, proving (1). For a single pair of antipodal spatial rows take $h=0$ directly. The affinity with $\pi^2$ is exactly $Z_{2r}^{-1/2}$ and is optimal since $k_r$ has operator norm one.

## 2. A vanishing physical shift suffices

Suppose an earlier even period $L$ is given and $L'=L+2\Delta$, $\Delta>h$. Then $r=L/2+\Delta-h$ and
$$
 Z_{2r}-Z_{L'}\le (Z_L-1)\frac{h}{\Delta-h}.                         \tag{2}
$$
For each eigenvalue $0\le\lambda\le1$ remove $\lambda^L$ and bound $\lambda^{2(\Delta-h)}(1-\lambda^{2h})$ by $h/(\Delta-h)$ using $1-e^{-y}\le y$ and $xe^{-x}\le1$. The ground term cancels.

On the same sequence of dyadic $m$, spatial side $s=m^{12}$, $S=s/m$ and $\beta_m$ as in [round 123](sources123-slow.md), let $L\sim C_*m\log S$ and $h=o(m)$ enclose all record links and padding. Choose, for instance, $\Delta=\lceil\sqrt{m(h+1)}\rceil$. Then $\Delta/m\to0$, $h/\Delta\to0$. Under $Z_L=O(1)$ equations (1)–(2) give
$$
 H(A;B)\le -2\log a\le G_{L'}+o(1).
$$
Suppose a record construction for these periods supports the additive forward estimate
$$
             Z_{L'}^{-1/2}\ge e^{-H(A;B)/2}-o(1).                    \tag{3}
$$
Then under $Z_L=O(1)$ both inequalities above are equalities up to $o(1)$, since the quantities being logged stay bounded away from zero. No logarithmic conclusion from (3) alone is asserted for vanishing overlaps. In particular for these records the following three tests, each existential in an even period asymptotic to $C_*m\log S$, are equivalent at the **same** $C_*$ and the same couplings:

* $\limsup Z_L<2$.
* $\limsup H(A;B)<\log2$.
* $\liminf a>1/\sqrt2$.

The forward implication from the heat uses a shift of $o(m)$ lattice steps, with the two records drawn on the shifted circle. Equations (1)–(2) alone give no such reverse comparison at a prescribed unshifted period without controlling $Z_{L-2h}-Z_L$. The direction from the records to the heat uses the forward estimate at the very period tested. The converse never assumes this estimate for arbitrary choices of $A,B$.

The last test may even use the product of the two corresponding **separately drawn** longer-circle record laws at a period at least $KL$, $K\to\infty$ integral, in place of the stationary product. Indeed under the strict margin choose $q<1$ with $Z_L-1\le q$ eventually. Each excited level has $\lambda^L\le q$, so $Z_{KL-h}-1\le q^{K-1}$ for $h\le L$. For a mark bounded by one, its width-$h$ operator is pointwise dominated in modulus by $R^h$ and thus has norm at most one. At period $J\ge KL$, expanding the unmarked arc into its Perron term and the rest and dividing by $Z_J$ bounds the difference from the stationary expectation by $2q^{K-1}$. This proves total variation convergence for both factors. The affinity changes by $o(1)$ using $\|\sqrt p-\sqrt q\|_2^2\le\|p-q\|_1$. In the other direction any product witness suffices. No estimate of a Perron eigenfunction or optimizing vector is required in this version.

### Recovery of the singular spectrum

For even $h$ let $X_0,Y_0$ be the middle rows. Suppose the joint law $P$ of $(X_0,A,Y_0,B)$ differs in total variation by at most $\eta$ from a law obtained from $P_{AB}$ by generating each row separately from its local record. This joint approximation is a stronger input than (3). Denote the singular values of the square-root record kernel by $\sigma_i$ and the transfer eigenvalues by $\lambda_i$, in decreasing order padded by zeros. Then
$$
 \left(\sum_i\left|\sigma_i-
 \frac{\lambda_i^{L'/2}}{\sqrt{Z_{L'}}}\right|^2\right)^{1/2}
 \le \sqrt{2\eta}+\sqrt{2(Z_{2r}-Z_{L'})/Z_{L'}}.                    \tag{4}
$$
Under the shifted bounded heat assumption this is $o(1)$ for $\eta=o(1)$. This gives absolute errors only.

In the stationary independent slabs put $w=k_{r+h}(X_0,Y_0)$. Conditional on the middle rows, the two variables $u,v$ of §1 each have expectation $w$ by composing through the two half-slabs. Hence $E(u-w)^2=E(v-w)^2=Z_{2r}-Z_{L'}$. Replacing $uv/Z_{L'}$ by $w^2/Z_{L'}$ gives the exact thermal row pair with separate stationary conditional slab draws. Since $\sqrt{uv}$ lies between $u$ and $v$, the distance in $L^2$ between square roots is at most the second term of (4), also after projecting to the four variables. The assumed approximation costs at most $\sqrt{2\eta}$ in the same metric.

Appending independent local conditional observations to the two arguments preserves the singular values. On each side use a common dominating reference on the pair, for example the sum of the three marginal laws. Pull a function back from the starting coordinate and multiply by the square root of the appended conditional density against the reference conditional. This is an isometry on the relevant support. The two approximating square-root kernels are thus isometric lifts of respectively the row and record kernels. The former has singular values $\lambda_i^{L'/2}/\sqrt{Z_{L'}}$. The $\ell^2$ distance of singular lists is bounded by the Hilbert–Schmidt difference. Indeed in their two singular expansions, absolute products of left and right basis overlaps have row and column sums at most one by Cauchy and Bessel. Summing against two decreasing lists gives at most their ordered dot product by writing the lists as integrals of initial segments. Expand the squared difference to conclude (4).

## 3. Discrimination and scope

* A two-state reversible reset with stationary mass $p\in(0,1)$ on one state and nonconstant eigenvalue $\lambda=e^{-1/(m S^2)}$ has $Z_{L'}=1+\lambda^{L'}\to2$ independently of $p$. With the two full slabs, projecting to their middle rows gives $H\ge G_{L'}$ for even $h$. Equations (1)–(2) force $a\to1/\sqrt2$, even for $p\downarrow0$. Its normalized centered mode can survive every fixed wait. Sampling independent **stationary** endpoint pairs in place of the thermal pair would give the spurious affinity one.
* With a fixed physical rate $\mu>0$ in the same reset, $Z_L\to1$ and (1) gives $a\to1$ for every such record. For a massive Bose gas with $\mu>3/C_*$ the heat margin also passes. Indeed choose $0<\epsilon<1$ with $(1-\epsilon)\mu C_*>3$. Use $\sqrt{\mu^2+|p|^2}\ge(1-\epsilon)\mu+\epsilon|p|$ in the oscillator sum at $p=2\pi j/S$, giving $G_L=O(e^{-(1-\epsilon)\mu L/m}(1+Sm/L)^3)=o(1)$. For zero-deleted massless modes [GA30](activation30.md), the order $(S/\log S)^3$ low modes already violate the heat margin. These gas tests concern the heat only. They assign no Wilson record to an external model.

### A gapped obstruction to a Shannon converse at a prescribed period

Use $N=S^3$ independent two-state reversible resets, each with rare stationary probability $p=N^{-3}$ and nonconstant eigenvalue $\lambda=\exp(-3/(C_*m))$. Their physical gap is exactly $3/C_*$. Choose the nearest even $L$ to $C_*m(\log S+(\log2)/3)$, so $x=\lambda^L\sim1/(2N)$. Then
$$
 G_L=N\log(1+x)\longrightarrow \tfrac12<\log2.
$$
Take two complete antipodal slabs of even width $h=o(m)$. The difference $Z_{L-2h}-Z_L$ tends to zero directly. Thus by (1) and projection to the two middle rows, $H(A;B)$ and $-2\log a$ tend to $1/2$ on this very period.

For one bit the thermal rare probability is $q=(p+(1-p)x)/(1+x)\sim x$. The probability of disagreement of the antipodal bits is $d=2p(1-p)(1-\sqrt x)^2/(1+x)\le 2p$, by closing the two half-arcs. Given one bit and the disagreement, the other bit is determined. With $h_2$ the binary entropy in nats, the mutual information between the two middle rows lies between $N[h_2(q)-h_2(d)]$ and $Nh_2(q)$, and hence is asymptotic to $(\log N)/2$. The Shannon information between one middle row and the entire opposite slab is at least this large. Thus neither the strict heat margin nor a positive physical rate forces the strict Shannon test on this prescribed period in this class. Increasing the period by $C_*m\sqrt{\log S}$ up to parity leaves the same asymptotic constant and sends the row entropy bound $Nh_2(q)$ to zero. This comparison has no Wilson geometry and does not exclude a Shannon bound there.

The strict margin for Wilson remains open. Physical consequences still need the comparisons, symmetries, pressure and bounded buffered refinement of [NZ119](neutral119.md) and [TL123](lifts123.md). Motion at the same couplings and total interacting identification are separate obligations. The [finite diagnostics](critic124.py) test the two closures, operator normalization and adverse reset examples. Searches of main and open PRs for Wilson Hellinger heat, Wilson antipodal sparse and Wilson square root slab found no matching estimate in returned material. Compare [PA122](tensor122.md) for the full density singular values and [RP123](tensor123.md) for the information bound.

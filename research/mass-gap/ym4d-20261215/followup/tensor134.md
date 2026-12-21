# BT134. Delayed Wilson heat from two independent choices of a bit

21 December 2026 UTC. Same-family working proof, no independent verification. This reduces [DL133 (2)](delay133.md) to a positive average of delayed overlaps and gives an obstruction to dropping the conditioning factors. The required average on the selected coupling remains open.

## 1. The finite comparison

Use ordinary four-dimensional isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, all temporal integrations and full gauge projection. At **one** step of DL133 use its same cube of volume $V$, $n=n_j$, $q=2n+D$ and $t=q/2$. Conjugate $T/\|T\|$ by multiplication by its positive unit Perron vector $\psi$ to obtain the stationary Markov transfer $P$ on $L^2(\pi)$, $\pi=\psi^2\,dx$. Thus $P1=1$, $0\le P\le I$, $G_l=\log\operatorname{Tr}P^l$ is unchanged, and the pair law at lag $l$ has density
$$
 k_l(x,y)= (T/\|T\|)^l(x,y)/(\psi(x)\psi(y))
$$
against $\pi\otimes\pi$. The middle experiments use this stationary pair, with its own normalization. They do not substitute it for the circle histories in [WS133](score133.md).

Give a row a word of $L$ fair independent bits under $\pi$ as in §2. Extend the row by its independent randomizers, refreshed every step, so $P$ has an additional projection on constants and unchanged positive spectrum. Let $Q_i$ project onto functions of the first $i$ bits, $Q_0$ onto constants, $\Delta_i=Q_i-Q_{i-1}$, $1\le i\le L$. Put
$$
 Z_i=\operatorname{Tr} Q_iP^n,\quad d_i=Z_i/Z_{i-1}-1,\quad H=\sum_i d_i,\qquad
 C_{a,b}=\|Q_aP^tQ_b\|_{\rm HS}^2,\quad C_a=C_{a,a}.
$$
Use $Z_0=C_0=1$. With $\delta=m^{-8}$ one has
$$
 0\le d_i\le1,\quad G_n-\delta\le H\le G_n/\log 2,\qquad
 G_q-\delta\le W:=\sum_{i,j=1}^L
 \frac{\|\Delta_iP^t\Delta_j\|_{\rm HS}^2}{C_{\max(i,j)-1}}
 \le \frac{3}{\log4}G_q .                                         \tag{1}
$$

Indeed $Z_i=2^i\Pr_n(X_{\le i}=Y_{\le i})$ for a stationary pair at lag $n$, by tracing in normalized prefix indicators. The event decreases and the trace increases by positivity. Thus $0\le d_i\le1$. Also
$$
 C_{a,b}=2^{a+b}\sum_{u,v}p_{a,b}(u,v)^2,\qquad
 p_{a,b}(u,v)=\Pr_t(X_{\le a}=u,Y_{\le b}=v).
$$
This follows in the two indicator bases. Squaring requires independent stationary pairs. Consequently $C_i/C_{i-1}\le4$ by event inclusion. Orthogonal blocks make $C_{a,b}$ increasing. Blocks joining $\Delta_i$ to constants vanish. Grouping the other blocks by their **later** position gives
$W=\sum_i(C_i/C_{i-1}-1)$. On $[1,h]$ the logarithm lies between the chord from $1$ to $h$ and the tangent at $1$. Apply this for $h=2,4$ using §2's terminal estimates. This proves (1).

For $a=i-1,b=j-1$ draw $(u,v)$ from probabilities proportional to $p_{a,b}^2$. Write $S_i=(-1)^{X_i}$ and $S'_j=(-1)^{Y_j}$. The summand in (1) equals
$$
 \frac{C_{a,b}}{C_{\max(a,b)}}\ E_{p_{a,b}^2/\sum p_{a,b}^2}
          \left(E_t[S_i S'_j\mid u,v]\right)^2.                      \tag{2}
$$
Use the same prefix indicators multiplied by the next sign as orthonormal bases of the increment spaces. Thus every term is in $[0,1]$. Conditioning two independent stationary pairs on equal prefixes at both endpoints produces the indicated outer law, then two independent completions. The expected number of pair-pair attempts is $2^{a+b}/C_{a,b}$. Reusing the completion would square a sign to one. No efficiency claim is made.

There is also one experiment at each diagonal prefix length. Given the two $(i-1)$-prefixes under the squared law of (2), let $a,b,c$ be the respective conditional means of the two next signs and their product in one true pair. Then
$
 C_i/C_{i-1}-1=E[a^2+b^2+c^2].
$
The four probabilities of the next two bits are $(1+u a+v b+uv c)/4$, $u,v=\pm1$. Sum their squares and use the definition of $C_i$. Four times the indicator that two fresh completions agree on both next bits, minus one, has the displayed mean. In particular discarding the two separate biases at a fixed pair of prefixes would require justification even though each bit is fair in isolation.

## 2. Fair bits at a uniform precision

Use $L=3VB$ with $B=O(1+\beta+\log(V/\delta))$. Partition each link sphere into cells of diameter at most $h=c\delta/((1+\beta)V)$ and Haar mass at least $c_0 h^3$, using Voronoi cells of a maximal $h/2$-separated set. Each contains an open ball of radius $h/4$. Boundaries are null. The one-endpoint log oscillation of the untransformed normalized kernel at one link is at most $3\beta$ times the spherical distance, by the four spatial half faces and one temporal face, also after positive integration. The Perron equation gives the same bound for $\log\psi$. For the entire sphere use oscillation $6\beta$ by the chord bound. Thus every current cell conditional on preceding cells under $\pi$ has probability $\ge p_*=c_0h^3e^{-12\beta}$. The log oscillation of $k_l$ on one pair of complete cell words is at most $36\beta V h$, uniformly at integer $l\ge1$.

In a fixed link order, subdivide the unit interval in the conditional cell probabilities given the actual previous cells. Draw uniformly in the current cell's interval with a fresh randomizer and report the first $B$ binary digits. Conditional on previous cells and previous randomizers the interval point is uniform on $[0,1]$. Thus the reported bits are independent and fair under the extended row law. Decode recursively. If a dyadic bin straddles an interval boundary, declare failure. Otherwise the cell and the next subdivision are determined. Even given the entire raw row, failure probability is at most $6V2^{-B}/p_*$ by the two boundary bins per cell. Choose $B$ to make this at most $\delta/16$ and $c$ to make the log oscillation at most $\delta/8$.

For $l=t,n/2$, the squared norm $\|Q_LP^lQ_L\|_{\rm HS}^2$ integrates the square of the conditional mean of $k_l$ on the word pairs under independent rows. On successfully decoded words it is pointwise within a factor $e^{\delta/4}$ of the original square. The failure bound conditional on raw rows applies even after weighting by $k_l^2$. Hence for large $m$
$$
 e^{G_{2l}-\delta}\le\|Q_LP^lQ_L\|_{\rm HS}^2
 \le\|P^l Q_L\|_{\rm HS}^2=\operatorname{Tr}Q_LP^{2l}\le e^{G_{2l}}.
$$
This suffices for both $C_L$ and $Z_L$. No lower bound on the probability of a complete history was used. Computing the conditional cell probabilities requires the actual stationary law.

## 3. What two short experiments must supply

For $d_i>0$ define two trace-one positive operators and their common delay map by
$$
 \rho_i=P^{n/2} Q_{i-1}P^{n/2}/Z_{i-1},\qquad
 \sigma_i=P^{n/2}\Delta_iP^{n/2}/(Z_{i-1}d_i),\qquad
 F(X)=P^{D/4} X P^{D/4}.
$$
Ignore zero weights. Then $P^{n/2}\Delta_i=0$ there, so no block is lost. Draw $I,J$ **independently** with law $d_i/H$. Write
$$
 r_i=\frac{\|F(\sigma_i)\|_{\rm HS}}{\|F(\rho_i)\|_{\rm HS}},\qquad
 B_{ij}=\frac{\sqrt{C_{i-1}C_{j-1}}}{C_{\max(i,j)-1}}\,
        \frac{\langle F(\sigma_i),F(\sigma_j)\rangle_{\rm HS}}
             {\|F(\rho_i)\|_{\rm HS}\|F(\rho_j)\|_{\rm HS}}.
$$
The exact comparison and a simpler sufficient test are
$$
 W=H^2 E B_{IJ}\le (H E r_I)^2,\qquad
 d_i r_i=\sqrt{E_{p_{i-1,i-1}^2/\sum p_{i-1,i-1}^2}
                    (E_t[S_i S'_i\mid u,v])^2}\le1.                 \tag{3}
$$
Use zero products when $H=0$. Indeed $\sqrt{C_{i-1}}=Z_{i-1}\|F(\rho_i)\|_{\rm HS}$. Cycling the product of the two delayed increments in the trace gives exactly the squared block in (1) divided by $Z_{i-1}d_i Z_{j-1}d_j$. The first factor of $B_{ij}$ is at most one. Apply Cauchy, then (2) on the diagonal. One can draw $I$ by offering a uniform position and accepting with probability $d_i$ given the exact values. Equivalently $d_i$ is the mean sign product at lag $n$ conditional on agreement of the two $(i-1)$-prefixes, since $2\Pr(\text{next match}\mid\text{past match})-1=d_i$. A single sign product is a signed report, not an acceptance probability.

Consequently up to absolute constants and the allowed additive error, DL133 (2) is equivalent to
$$
 H^2 E B_{IJ}\ \le\ K\left(m^{1/32}H^2/V+V m^{-4}\right).             \tag{4}
$$
This follows in both directions from (1) and $\delta=m^{-8}$. A sufficient condition using **only same-position** long tests is
$$
 \sum_i d_i r_i\ \le\ K\sqrt V\left(m^{1/64}U_n+m^{-2}\right),         \tag{5}
$$
where $3VU_n\le G_n\le9VU_n$ on [WS133 (1)](score133.md)'s inputs. Its right side retains the exact strict prefixes of WS133. On squaring, any two experiments for $U_n$ must be independent through the choice of position, histories and all four separately normalized scores. Neither (4) nor (5) has been proved at the selected couplings. In [MW133 §1](window133.md)'s Wilson regime, (1) forces $V E B_{IJ}\ge m^{30/17-o(1)}$ at every step, and the additive allowance in (4) is negligible relative to $W$. Thus even (4) fails there.

**A finite sign average.** Given exact endpoint integrals, independent sign masks estimate each squared norm without locating coincident histories. At lag $t$ set
$$
 M_{uv}=2^{(a+b)/2} E_t[1_{\{u,v\}}S_iS'_j].
$$
For the denominator omit both signs and use the two required equal prefix lengths. For independent fair sign vectors $\epsilon,\eta$ with independent entries,
$E(\epsilon^\top M\eta)^2=\|M\|_{\rm HS}^2$ and the fourth moment is at most $9\|M\|_{\rm HS}^4$. Indeed, for a linear sign sum its fourth moment is at most three times the squared second moment by pairing indices. Condition first on $\eta$, then bound products of squared row sums by Cauchy and the same fourth moment estimate. Taking a ratio of estimates need not be unbiased. Replacing an integral by one path before squaring would give $2^{a+b}$ identically. The bounded relative variance applies only to mask randomization.

## 4. Controls

For a tensor product of independent fair binary transfers with nonconstant eigenvalues $\lambda_i\in(0,1)$, read one bit per factor. In the mean and sign basis, $Q_i$ keeps all modes supported on the prefix. Hence $d_i=\lambda_i^n$, $C_{i-1}=\prod_{j<i}(1+\lambda_j^{2t})$, the off-diagonal blocks vanish and $r_i=\lambda_i^{D/2}$. If $\lambda_i\le e^{-g/m}$ with $Ag>3$, then $\sum d_i r_i\le e^{-Dg/(2m)} G_n/\log 2$, enough for (5) with $U_n$ replaced by $G_n/V$. At the opposite extreme, the zero-deleted massless gas in [DL133 §4](delay133.md) has $G_M$ bounded below by the first nonzero momentum and satisfies entry. Any implementation of (1) covering that gas to the stated precision must therefore fail (4) at some step. This uses the spectral control alone.

**A superpolynomial change of conditioning.** Fix the tested step $j$ before choosing the transfer. Take uniform $k+1$ bits, $x$ the first $k$, $y$ the last. Let $Q_x,Q_y$ denote the two conditional expectations onto these disjoint sets. Put
$$
 b=m^{-2},\quad P=bQ_x+(1-b)Q_y,\qquad
 k=\lceil2n\log_2 m+(\log_2 m)^2\rceil .
$$
This is a positive semidefinite Markov transfer with simple top and strictly positive square. Its other nonzero eigenvalues are $b$ of multiplicity $2^k-1$ and $1-b$ once, by the orthogonal mean-zero subspaces on $x$ and $y$. On the chosen step, $G_n=\Theta(\log^2 m)$ and $G_q\to\log 2$. For the last bit,
$$
 d_{k+1}=\frac{(1-b)^n}{1+(2^k-1)b^n},\qquad
 d_{k+1} r_{k+1}=\frac{(1-b)^t}{\sqrt{1+(2^k-1)b^{2t}}}\longrightarrow1 .
$$
The first expression is smaller than every inverse power. Thus replacing $r_i$ by a polynomial bound uniformly on Markov transfers of this kind is false. Dropping all indices of tiny $d_i$ can remove the entire delayed signal even with $G_n/V=m^{-3+o(1)}$. The earlier blocks together contribute at most $(3/\log4)\log(1+(2^k-1)b^{2t})=o(1)$ to $W$.

For one transfer exhibiting a superpolynomial $r_i$ at **each** of the six steps, take the tensor product of the six examples, ordered by whole factors. At each targeted last bit all previous factors cancel from both displayed ratios and subsequent factors project to constants. Entry survives since the total bit count is $O(m\log^2 m)$. This version need not concentrate the entire signal on one bit. These are abstract controls with no Wilson locality. For the Wilson estimate keep the paired prefixes in (2) and test the norm ratio in (3) under its actual weights. The sufficient single-position bound (5) can lose the near orthogonality retained by (4).

## 5. Source steps and limits

Following [the initial tensor reading](reading-openai.md), [ST32](simultaneous32.md), [SD130](adelic130.md), [GE131](geometry131.md) and [TW132](tensor132.md), the following selected passages of OpenAI's original TeX were read. They informed the construction. No arithmetic statement, simulation or empirical law enters the inequalities.

* [Euclidean geometry, prices.tex 9–75](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L9-L75) compares powers of a shared alphabet by restrictions and joins two wires by identifying the intermediate label. Here orthonormal prefix indicators supply the precise power of two at a join. Unrestricted local equivalence would lose the metric.
* [Arithmetic tensor geometry 2390–2419](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2390-L2419) projects onto consistent labels with signs and permutations, then pays for independent averaging at a cost depending on the angle. Its conclusion invokes the modular approximation bound. In §3 independent signs on the two prefix alphabets project paired indices after squaring. The variance is computed directly.
* [Adelic comparison 14563–14651](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14563-L14651) obtains a squared distance after removing the external baselines twice. The error at the first use includes the cost of the second copy. In (1) the later prefix supplies the common denominator for both inputs. The Hilbert space identity here needs neither ray geometry nor a product formula.
* [Simultaneous comparison 10508–10573](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10508-L10573) fixes quotient precision before the limits and budgets the lost digits at the largest order. [The coordinate recursion 10776–10825](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10776-L10825) establishes homogeneity separately in the two inputs before specialization. In §2 precision is chosen before either lag, and the error is controlled even under the squared kernel. There is no Witt ring or arithmetic valuation on these Wilson data.
* [Dedekind zeta application 7573–7655](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7573-L7655) introduces a fresh box label, determines its partner by subtraction and accounts for enlarged translated boxes as well as overlap of the supports. Here independent randomizers realize exact marginal fairness. Ambiguous interval boundaries are charged under the full raw law before truncation. No claim on zeta zeros is required.

Compare Matthew B. Hastings, Iván González, Ann B. Kallin and Roger G. Melko [equations (10)–(11)](https://arxiv.org/pdf/1001.2335#page=3) for a different calculation by successive swap ratios under modified weights. Main and open-PR searches on Perron prefix, balanced Wilson bits, activated transfer and Wilson thermal collision, and literature searches on Wilson transfer heat and conditioned replica estimates, yielded no delayed upper used here. [Exact finite diagnostics](tensor134.py) compare collision probabilities to matrix powers and exercise incorrect normalizations. They confer no independent standing.


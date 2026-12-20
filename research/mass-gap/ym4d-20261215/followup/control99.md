# NL99. An exponentially small terminal integral can miss a positive residual

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 798c98174. Working proof, independent review open. This is a **different model** isolating the role of spatial locality in [OC99](opposite99.md). The ordinary Wilson claim remains open.

Fix any $\beta>0$ and any $0<u_0\le\beta$, however small. Keep the cubic spatial torus, all SU(2) links with probability Haar, all temporal Wilson faces at $\beta$, temporal gauge projection, and precisely the common-field interpolation [CG98 (1)](comparison98.md). Change only the spatial row weight to a smooth, strictly positive gauge-invariant function. It will be **nonlocal**, chosen for each side independently of the time period, with one-link log derivatives bounded uniformly in the side. We do not impose spatial translation invariance. For this family, along $4\mid s$, for all sufficiently large even $B$,
$$
 \begin{split}
  \limsup_s |D_B/s^3-r/64|&\le C e^{-\kappa B},\\
  \limsup_s \sup_{u_0\le u\le\beta} (D_B-I_u)/s^3
                       &\le C e^{-\kappa B},                     \tag{1}
 \end{split}
$$
with $r,\kappa>0$ and $C$ allowed to depend on the fixed inputs. Here $D_B=2\log Z_B-\log Z_{2B}$ and $I_\beta=D_B$ as before. The second line includes the full integral on any interior interval above $u_0$. The first forces strictly positive residual pressure density in the iterated limit. In particular there is no positive uniform lattice gap in this family, as also shown directly below.

[RS75 §2](restart75.md) uses separated sign strings for a transfer built from loop amplitudes. Here the temporal convolution is unchanged. We need to handle all paths of the spatial labels around time, and all gauge projections on the full lattice, including links between cells.

## 1. One cell

Split the row into $n=s^3/64$ cells of side four. Use two vertex-disjoint unit plaquettes per cell, e.g. in planes 12 at heights zero and two at the same horizontal position. Their eight edges are active. All other spatial edges remain present as individual spectator links. For plaquette deficits $h_i=1-\operatorname{Re}U_i$ with quaternion real part use two cell half weights
$$
       b_+=\exp[-\beta(h_1+2h_2)/2],\qquad
       b_-=\exp[-\beta(2h_1+h_2)/2].
$$
For now use temporal gauge before projection. Let $C_0$ denote the product convolution with kernel $\prod_e\exp[\beta(x_e\cdot y_e-1)]$ on these eight edges. It is positive semidefinite, trace class and injective. Indeed its power series is a sum of positive tensor kernels of finite total integrated diagonal, and zero quadratic form implies all polynomial moments vanish, which forces zero by uniform polynomial density and Haar approximation. These statements hold on one spectator too. Write $A_{ij}=b_i C_0 b_j$ for multiplication at the indicated ends.

The diagonal operators have equal top $\lambda>0$ by the exchange of the plaquettes. There is a unique unit positive continuous top vector $\psi_i$ for $A_{ii}$, bounded below, and a strict spectral ratio below one on its complement. Indeed compactness gives the top, and taking absolute values in the strictly positive kernel excludes sign change there. Orthogonality excludes a second eigenvector. The eigen-equation gives continuity and the positive minimum. The common vertex action commutes with the kernel, so $\psi_i$ is invariant. The same statements hold for a spectator with top denoted $\lambda_0$.

Crucially
$$
                   \|A_{+-}\|/\lambda=\rho<1.                     \tag{2}
$$
Cauchy on the factors $C_0^{1/2}b_i$ gives the weak inequality. If equality held, compactness would give norm maximizers, necessarily diagonal top vectors up to scalar. Equality in Cauchy and injectivity would make $b_+\psi_+$ proportional to $b_-\psi_-$. The two eigen-equations would then make $b_+^2=b_-^2$ pointwise, a contradiction.

## 2. Spatial weight and changes of label

Take $M=\lfloor e^{rn}\rfloor$ strings in $\{+,-\}^n$ with pairwise distance at least $n/4$. For sufficiently small $r>0$ such a set $\mathcal C$ exists for all large $n$. For independent fair strings the chance of distance below $n/4$ is at most $e^{-n/8}$ by the sign exponential moment $\cosh t\le e^{t^2/2}$. Sum over pairs. Set the **whole** spatial weight on one row to
$$
                  b(x)^2=\sum_{c\in\mathcal C}
                          \prod_{l=1}^n b_{c_l}(x_l)^2 .            \tag{3}
$$
The one-link log derivative is an average of bounded cell derivatives, even though (3) couples arbitrarily distant cells. The transfer is $b C_{\rm all} P b$, with all-link convolution and ordinary vertex gauge projection $P$. It is positive and has strictly positive kernel. Both [CG98 §1](comparison98.md) and [OC99 §1](opposite99.md) apply verbatim by their factorizations.

Expand (3) at each time to get a path of labels $\mathbf c=(c_0,\ldots,c_{B-1})$. Change vertex frames successively around time to put all temporal links at identity except on one unobserved step, leaving a product Haar twist at the vertices there. This follows by replacing the time links along each line by successive products, then changing the row variables by the corresponding vertex gauges. The cell weights are invariant. Equivalently the one remaining projection is the average of a common vertex rotation since every step operator intertwines the same gauge actions. At fixed twist the trace for a specified path factors over cells and spectator edges. A vertex shared by factors uses the same fixed twist in them. No independence of these twists after weighting is needed.

Normalize by $\Lambda^B$, $\Lambda=\lambda^n\lambda_0^{3s^3-8n}$. For a constant path the normalized trace lies between
$\exp[\pm Cn e^{-\kappa B}]$, uniformly in the twist. In each factor the normalized diagonal operator to power $l$ differs from its Perron projection by at most $C e^{-\kappa l}$ in trace norm, by the strict ratio and trace class. The twist is unitary fixing the top. Multiply and use that the number of spectators per cell is fixed.

For a path with $k>0$ changes in the cycle the total number of unequal cell steps is at least $kn/4$. Each costs the factor $\rho$ in operator norm. Here are details ensuring the traces do not consume that saving. Use normalized operators throughout.

* If $k$ is at most a fixed $k_0$, the longest constant run has at least $B/k_0-1$ diagonal steps in succession. Use that power in trace norm in every cell. It costs at most $1+C\exp[-\kappa(B/k_0-1)]$ per cell. All other steps use operator norm and the twist can be moved out of the run by commutation.
* For $k>k_0$ use one arbitrary step in trace norm per cell, at cost bounded by an absolute-in-size factor $C_\beta$ times its operator bound, including division by $\rho>0$ if necessary. Trace class follows from the two Hilbert–Schmidt factors above. Take $k_0$ large enough for this fixed loss per cell to use less than half the exponent $kn|\log\rho|/4$.

The spectator cost is still $\exp[O(n e^{-\kappa B})]$. Thus for all sufficiently large $B$ the normalized trace of each changing path is at most $e^{-c n k}$, uniformly over twists, with $c>0$ independent of $B,n$. These traces are nonnegative by the pointwise kernels. There are at most $M {B\choose k}M^k$ paths at that count. Choose $r<c/4$, increasing the lower bound on $B$ if needed for the constant-path lower. Summing gives probability $\le e^{-c' n}$ of any change for $B$ large and $n$ sufficiently large at each fixed $B$. The same estimates hold through $B\le e^{c' n}$ after decreasing $c'$. Hence
$$
       |\log Z_B-B\log\Lambda-\log M|
                   \le C n e^{-\kappa B}+C e^{-c'n}.               \tag{4}
$$
Use (4) for both periods to prove the first line of (1). For a direct spectral check take $B$ even of order $n^2$ and then $2B$. A uniform ratio bound $r_1\le1-\delta$ on the complement of the simple top would imply $\operatorname{Tr} R^{2B}-1\le(1-\delta)^B(\operatorname{Tr}R^B-1)$ for the normalized transfer $R$. To bound the normalization apply (4) also at $B^2$. It gives $|\log\|T\|-\log\Lambda|\le (\log M+o(1))/B^2$ on the upper side and $\|T\|\ge\Lambda$ by the positive constant-label trial. For the latter, the top of $b C_{\rm all} b$ is gauge invariant, and $b$ dominates every product of the cell half weights. Test the positive product of their Perron functions and the spectator tops. The error multiplied by $2B$ tends to zero, so the two normalized traces are both $M(1+o(1))$. This contradicts the uniform ratio bound.

## 3. Observations at two seams

Given a constant path and a fixed twist, the pair of incident rows at each of the two opposite seams, before adding the observation noise, has density within factors
$$
                     \exp[\pm C n e^{-\kappa' B}]                   \tag{5}
$$
of the product of two separate stationary one-step laws of all the factors, with each cell using its prescribed sign. To verify this, place the twist off the two seams. For each cell use the powers $d-1$ in the two complementary arcs, $B=2d$. The convergence to the Perron kernel is uniform even with a twist at an end, by peeling one bounded kernel off each end and using the operator norm estimate in between. The limiting kernel $\psi_i(x)\psi_i(y)$ is bounded below. Thus the relative estimate holds pointwise for both arcs, and normalization costs the same order. Apply this also on every spectator and multiply. The one-step stationary law of a cell has density $\psi_i(x) A_{ii}(x,y)\psi_i(y)/\lambda$.

For the readings use the frame of the first row of each seam. If a change to temporal gauge has moved these frames, one can apply independent fresh common vertex gauges at the two seams. This leaves their joint law given the labels unchanged by gauge invariance and isotropic noise. The stationary products in (5) are invariant under these rotations, even on shared vertices, since each factor is invariant under the common rotation of its two arguments. Integrate the twist and apply the observation channels. Thus (5) still bounds the joint law of $G,Z$ in OC99 against a product over seams and cells given a constant label. In particular $\mathsf I(G;Z\mid\mathbf c=\text{a specified constant path})\le Cn e^{-\kappa'B}$ by comparison to this product. The same upper holds after conditioning on $U=G_{u_0}$ in the sense of conditional information, since $U$ is a channel of $G$ independent of $Z$ given $G$. For a changing path use $C_\beta n$ instead, by comparing the starting Gaussian of bounded signal to centered noise, conditional on the whole history.

The two single-cell stationary emission laws at $u_0$ are distinct. First at $\beta$ their densities against centered Gaussian are proportional to
$$
      \left(\int e^{g\cdot x} b_i(x)\psi_i(x)\,dx\right)^2 .
$$
This follows by cancelling the temporal convolution against the Gaussian likelihood. If the laws agreed, positivity, continuity and polynomial moments would force $b_+\psi_+$ proportional to $b_-\psi_-$, already excluded in (2). The Brownian bridge channel to any $u_0>0$ is a nonzero scaling followed by independent Gaussian convolution, hence injective on laws by characteristic functions. The two emission laws therefore have affinity $a<1$.

Use maximum likelihood on $U$ for the stationary product alternatives. The error under any one of these alternatives is at most $M a^{n/4}$ by testing square roots of likelihood ratios. Choose also $r<|\log a|/8$. By (5) the error on every actual constant path is exponentially small in $n$ for $B$ sufficiently large. Include changing paths as errors. The resulting estimate of the whole path gives
$$
        H(\mathbf c\mid U)\le h_2(e^{-c''n})+e^{-c''n}B\log M
$$
for a suitable $c''>0$ and all sufficiently large $n$ at each such $B$, with $h_2$ binary entropy. This follows by disclosing the error indicator. Combining the entropy and information bounds gives
$$
 \mathsf I(G;Z\mid U)
       \le H(\mathbf c\mid U)+\mathsf I(G;Z\mid U,\mathbf c)
       \le C n e^{-\kappa' B}+o_B(n).
$$
Apply OC99 (2) and monotonicity of $I_u$ to finish (1).

**Decision.** Even the original full-strength temporal interaction, independent Haar links as base, gauge averaging, local bounded derivatives and strict finite positivity do not suffice to propagate an exponential terminal bound down to zero precision. The missing property in this control is local spatial interaction. The family depends on $u_0$ and makes no claim about all thresholds in one model. It does not give a counterexample for isotropic Wilson theory or establish a continuum sector.

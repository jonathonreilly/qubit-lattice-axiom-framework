# FA139. A finite local tensor for the same-period neutral spectrum

21 December 2026. Working estimate for [LS139](localsigns139.md) and [FD138](lifts138.md). Use LS139's isotropic four-dimensional pure Wilson SU(2), probability Haar, $V$ spatial sites, two half weights, temporal integration, physical gauge projection, eight spatial flat signs on **each** arc, and the true Perron normalization in each box. Independent verification is open.

## 1. What the finite comparison controls

At dyadic $m\to\infty$ take the [AP138](application138.md) first finite coupling and any of the four [G4](four138.md) spatial shapes, $n=O(m)$, $8\mid M$, $8\le M\le n/32$. Only the lower on $\beta$ in [MP112 §2](match112.md) is used for the error to vanish. For each link the common alphabet below has size
$$
 O\left((\sqrt{\beta\log(m\beta)}+\log(m\beta))^3\right).
$$
The spatial rows consist of three projective symbols per site. The time step $L$ is a finite matrix, using nonnegative local weights and the spatial period checks of LS139. Count in its orthonormal weighted basis. For the original neutral transfer $K=P_0T/\lambda$ and $L$ divided by its **own** spectral radius $\lambda_L$,
$$
 \begin{split}
 \frac{\operatorname{Tr}(L/\lambda_L)^M}{\operatorname{Tr}K^M}
     &=1+O(M\eta),\\
 \sup_i |\ell_i-r_i|&=O(\eta),\qquad
 \eta=V\big[\beta^8 e^{-4\beta}+\beta^{10}(m\beta)^{-20}\big].
 \end{split}                                                       \tag{1}
$$
Here $r_i$ and $\ell_i$ denote the ordered **absolute** eigenvalues of $K,L/\lambda_L$, counting multiplicities, padded by zeros. In particular $m\eta=o(1)$, so (1) tracks every eigenvalue at bounded physical energy, regardless of stationary mass. No bounded-heat assumption, strip observation or change of period is needed. The construction is a new finite model for evaluating the test, without claiming TV proximity of an atomic row to Haar.

The two- and three-copy score and the determinant computed from the two complete finite antipodal rows agree to $O(M\eta)$ with those of the **complete** true neutral Wilson rows (§5). In particular a uniform negative margin on this finite tensor is necessary and sufficient for a uniform strict margin below $1/4$ for the original excess. [RT139](rate139.md) excludes such a margin in its short-time range. A fixed-time upper at larger physical duration is open.

## 2. Harmonic truncation from above

For $b=\beta,\beta/2$ put $w_b(x)=e^{-b(1-x)}$ on half traces $x=\cos\theta$. Take a symmetric nearest-neighbor walk on $\mathbb Z$ with independent Poisson number of steps of mean $b$ and let $p_j$ be its position probabilities. Put
$$
 \epsilon=(m\beta)^{-20},\quad H=\log(2/\epsilon),\quad
 d=\lceil 2\sqrt{\beta H}+2H\rceil,\qquad
 P_b(\cos\theta)=\epsilon+\sum_{|j|\le d}p_j e^{ij\theta}.
$$
This is a real polynomial of degree at most $d$. The full Fourier sum is $w_b$. Indeed the moment generating function is $\exp[b(\cosh u-1)]$. For $0\le u\le1$, $\cosh u-1\le u^2$, so choosing $u=\min(1,\sqrt{H/\beta})$ bounds the two-sided omitted mass by $\epsilon$. Thus
$$
               w_b\le P_b\le w_b+2\epsilon .                       \tag{2}
$$
The central function $P_b$ is positive definite on SU(2). To see this write $\chi_j(\theta)=\sum_{i=0}^j e^{i(j-2i)\theta}$ for the trace on the $j$th symmetric power of the defining representation, hence positive definite by the matrix-entry Gram formula. The truncated sum has coefficients $p_j-p_{j+2}$ on these traces, reading omitted probabilities as zero. These are nonnegative by conditioning on the walk length and comparing symmetric binomial coefficients. The additional constant is positive. Without the floor, uniform additive error would not ensure nonnegative path weights.

Use $P_{\beta/2}$ separately on every spatial half and $P_\beta$ at every crossing. The resulting physical projected step $A$ is positive semidefinite on the original continuous row space by the product Gram representation, commuting projections and multiplication by the same spatial factor on the two ends. In this note take $A$ in raw units. It has finite rank. Its kernel is polynomial of degree at most $5d$ in each endpoint link, four spatial incidences and one crossing. Each time link enters at most $6d$ degrees.

Take a positive probability cubature on SU(2) of degree $10d$, symmetrized under the antipode and inversion. For example in the parametrization $(\sqrt z\,e^{i\phi},\sqrt{1-z}\,e^{i\psi})$ take $10d+1$ equally spaced angles each and $10d+1$ positive Gauss–Legendre nodes in the uniform $z$ coordinate. Exactly balanced phases leave ordinary polynomials in $z$ of sufficient degree. Average the symmetry images and combine identical nodes. This gives the promised order of alphabet size. Use the product rule on all links. It integrates time links exactly and makes evaluation an isometry on row polynomials of degree at most $5d$ separately per link, by exactness on their products. Consequently the resulting row matrix $A_{\rm f}$ has **exactly** the same nonzero spectrum as $A$. For instance expand $A$ in an orthonormal basis of that polynomial space and evaluate the basis at the nodes. This also holds if any faces are deleted in a repeated step. There is no claim that general vertex rotations act by permutations of the nodes.

## 3. The cost of every error location

The additive errors in (2) have potentially huge relative size on rare records. To price them let $B=e^2\beta^2$, $\beta\ge2$. Deleting any specified $k$ entire faces in the ordinary Wilson torus costs a partition factor at most $B^k$. Apply [LS139 (2)](localsigns139.md) at $u=1-1/\beta$ and use $h\le2$ on the remaining exponent. In the projected circle this costs at most $8B^k$. The bound is simultaneous, with **one** factor eight.

Deleting sets $X,Y$ of spatial half factors at the two endpoints and $J$ of crossing factors in one raw projected step costs at most
$$
              \lambda B^{|J|+(|X|+|Y|)/2}                         \tag{3}
$$
in operator norm. For $X=Y$ repeat in the ordinary time torus, take long trace roots at fixed side and coupling, and restrict to the invariant neutral space. The crossing with deleted bonds is positive semidefinite by the same Gram argument, since deletion gives the constant kernel on a bond. For different endpoints split at the crossing square root and use the two symmetric bounds by operator Cauchy. The spatial multipliers still commute with the gauge and flat projections. Expanding the pointwise upper using (2), testing against absolute values, and summing over all omitted locations gives
$$
 \|A/\lambda-K\|
   \le (1+2\epsilon\sqrt B)^{6V}(1+2\epsilon B)^{3V}-1
   =O(V\epsilon B).                                               \tag{4}
$$
Also $\|A\|\ge\lambda$ by pointwise domination on the Perron trial. On a closed path $P_{\beta/2}^2\le w_\beta+8\epsilon$. For all even $t\ge4$ the period ratio before top normalization obeys
$$
 1\le\frac{\operatorname{Tr} A_{\rm f}^{\,t}}
             {\lambda^t\operatorname{Tr}K^t}
       \le 1+8\big[(1+8\epsilon B)^{6Vt}-1\big].                   \tag{5}
$$
The prefactor is only charged on nonempty deleted sets. With $k$ prescribed entire faces already deleted the upper on this ratio is $8B^k(1+8\epsilon B)^{6Vt}$. The corresponding symmetric step with $k$ prescribed deletions per step has norm at most $\lambda B^k(1+8\epsilon B)^{6V}$, by arbitrarily long even roots of that bound. These estimates use exact cubature **before** imposing any discontinuous local decision.

## 4. Selecting the finite projected paths

On the discrete alphabet apply the radius-three spatial and radius-one temporal rules of [LS139 §3](localsigns139.md), minimizing the **original** costs $1-(-1)^b r$ with the same constraints. Reject a local tie only if both central bit values occur among minimizers. This is equivariant and avoids any appeal to Haar-null sets. Replace the exponential weights in LS139 (3) by the corresponding polynomial weights of §2, integrating with the projective pushforward of the finite rule. Keep the factor $2^{-3V}$ exactly. This defines $L$ in raw units. Symmetry follows using inversion invariance. Antipodal node weights are equal, so the same orbit isometry $U$ and multiplicity count as LS139 apply. Write $S=ULU^*$ on the full finite row space. It has nonnegative entries and is pointwise bounded by $A_{\rm f}$. We make no positive-semidefiniteness assumption for $S$.

A spatial error forces a connected component of size at least four with mean true cost at least one, by LS139 (4). A crossing error after correct endpoint decisions forces at least five. At a central tie choose a minimizing assignment wrong at the center. In each case the $k$ largest costs in the component, $k=4,5$ respectively, sum to at least $k$. There are only a bounded number of candidate subsets per center. For any such subset, on its failure event,
$$
          \prod_{p\in F} P_{\beta/2}(r_p^{\rm true})^2
                \le e^{-k\beta}+C_k\epsilon                         \tag{6}
$$
in the spatial case, and the same holds with $P_\beta$ in place of the square at a crossing. This follows by expanding (2) on the fixed list. Dropping the factors on that list now leaves exactly the deleted integrand of §3. By (5) and a union bound the fraction lost from the polynomial periodic law at $M$ is $O(M\eta)$. In particular the discrete decision cost has been proved in its own law, without inferring it by quadrature of an indicator.

For the operator comparison let $D_F$ indicate a spatial witness and $D$ all spatial failures. The kernel $D_F A_{\rm f} D_F$ is bounded by $e^{-4\beta}+C\epsilon$ times the symmetric polynomial step deleting that subset at both ends, by taking the square root of (6) at each end. Thus
$$
 \|A_{\rm f}^{1/2}D A_{\rm f}^{1/2}\|/\lambda
 \le \sum_F\|D_F A_{\rm f}D_F\|/\lambda
 \le C V B^4(e^{-4\beta}+\epsilon)(1+8\epsilon B)^{6V}.
$$
On the spatially retained set, the discarded temporal kernel has norm divided by $\lambda$ at most $C V B^5(e^{-5\beta}+\epsilon)(1+8\epsilon B)^{6V}$ by (6). These costs sum to $O(\eta)$. The positive eigenvalues of $(1-D)A_{\rm f}(1-D)$ equal those of $A_{\rm f}^{1/2}(1-D)A_{\rm f}^{1/2}$. The variational principle, (4) and the crossing norm bound therefore control all ordered positive eigenvalues of $S/\lambda$ to $O(\eta)$ against $K$. Negative eigenvalues have absolute values $O(\eta)$, so sorting by magnitude preserves the error up to an absolute factor. The top stays within $O(\eta)$ of one. This proves (1) using (5) and the periodic comparison. The endpoint and interior telescoping of LS139 (6) likewise gives $O(\sqrt\eta+b\eta)$ operator error for powers $1\le b=O(m)$ after embedding the two spaces in a common Hilbert space. Identify the polynomial subspace by evaluation and put the two orthogonal remainders in separate summands, extending operators by zero. Use (4) first for the continuous polynomial step. This estimate applies to the same normalized survivor after any wait, without equating separately evolved normalized histories.

## 5. Signed tensor test at a single period

Use the weighted finite matrix in an orthonormal basis of delta functions. The normalized joint probability of two antipodes is the entrywise square of $L^{M/2}$ divided by $\operatorname{Tr}L^M$. Thus the squared singular weights of its entrywise root are
$$
              c'_i=\ell_i^M/\sum_j\ell_j^M .
$$
The identical formula holds for the complete continuous projected rows with $r_i$ and weights $c_i$. By (1), $\sup_i|c_i-c'_i|=O(M\eta)$, since the denominators are at least one and the relative heat is controlled. Both lists sum to one. Telescoping powers immediately controls $\sum c_i^j$ for $j=2,3$ to this order, hence the [FD138 (5)](lifts138.md) score. For $a=5/4$ write the determinant as
$$
                   e^{-a}\prod_i [(1-a c_i)e^{a c_i}].
$$
The bracket as a function of $x=c_i\in[0,1]$ has absolute value at most one and derivative bounded by $a^2e^a x$ in absolute value. Telescoping and $\sum_i\max(c_i,c'_i)\le2$ give a determinant error at most $2a^2\sup_i|c_i-c'_i|$. This avoids a dimension or inverse-mass cost. It compares complete rows. The distinct [FR138](finite138.md) noisy strips retain their own one-sided comparison.

The matrix can be summed and powered in $[C(1+d)]^{O(V)}\operatorname{poly}(M,V)$ ideal operations with coefficients and cubature available. A sample of the two-row test uses an independent assignment drawn from the computed probability. Three independent pairs are needed for the bounded three-pair test, or the determinant can be evaluated directly. Zero entries cause no problem for the spectral formulas. A repeated single pair cannot replace independent samples. The exact cost still grows exponentially in volume and we claim no finite-precision bound. The tensor construction trades the spatial alphabet and the control of every power against the use of all links on each row.

**Decision and failure controls.** Keep the same-period finite comparison when attacking the full normalized operator. A single level with collapsing physical energy forces the second contribution to heat toward one and defeats the determinant even on this discrete tensor. A zero-deleted massless parity level at $4\pi/n$ also fails, whereas a single centered level at physical energy $\mu$ passes when $\mu M/m>\log4$ with fixed slack. The approximation does not yield a strict upper on the heat. The next estimate is the uniform signed bound at the **larger** fixed physical periods outside RT139's excluded interval. Only after it passes can G4 and NF138 take the stationary limits. No independent verification, matched interacting continuum or general-group conclusion is supplied.

[Exact checks](finite139.py) exercise character positivity, deletion accounting, spectral normalization and the determinant cancellation. For Gaussian quadrature in a different tensor problem compare Muhammad Asaduzzaman, Simon Catterall, Yannick Meurice, Ryo Sakai and Goksu Can Toga, [§ on discretization, (12)–(13)](https://arxiv.org/pdf/2312.16167#page=7). Their two-dimensional setting and subsequent truncation are not assumptions here. See also [FD138 §4](lifts138.md) for a positive Taylor proposal and [the two source records](reading-openai.md) [on separate methods](reading-alpoge.md). The multiplicity of possible omitted positions in (4)–(5) is paid before taking roots. The same discrete alphabet and sector are used for the heat and every power, and the normalization is recomputed. No arithmetic height or theta-lift bound is imported.

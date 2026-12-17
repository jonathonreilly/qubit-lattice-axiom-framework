# RO44. A lower bound on the cost of rotating one family of Wilson links

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, rotation44. Working obstruction to extending [NT43 §§4–5,8](neutral43.md) by improving its estimate of the change of law. The two inputs are the elementary moments [H17.3](heat17.md) and the fixed finite list case of [T17.4](match17.md). Only the actual unperturbed isotropic Wilson law occurs. No independence of the selecting axes from the transverse links or small-fluctuation conditioning is imposed.

## 1. Claim

Use NT43 conventions, even spatial side $n$, even time period $N\ge n$ with $N>4\ell+4$, integer $\ell\ge1$, $\lambda=\sqrt\beta\to\infty$, $n\ge1024$ times the first dyadic integer at least $\sqrt\lambda$. Write $Q$ for the normalized law including any independent external randomness. Let $M=n^3\ell$. At positive $x$ links in $|t|<\ell$ allow the changes
$$
 S_\pm\colon U_i\mapsto \exp(\pm\tau X_i) U_i,\qquad
       0<\tau=\theta/n=o(1),\qquad X_i\in{\rm Im}\,\mathbb H,\quad |X_i|\le 1 .
$$
Here $i$ is the starting vertex, and $X_i=0$ elsewhere. Keep all other links and the randomness fixed. Assume
$$
             \mathbb E_Q\sum_i |X_i|^2\ge \alpha M                  \tag{1}
$$
for some fixed $\alpha>0$. The axes may be arbitrary measurable functions of everything except the links allowed to move. More generally allow dependence on these links as follows. Conditional on everything else, assume both maps are $C^1$ diffeomorphisms in the moving variables and each row $X_i$ is $C^1$ with Lipschitz bound $l_i$ in their product Riemannian metric (unit sphere per link), with deterministic bounds satisfying $\sum_i l_i^2=o(M)$. The frozen case uses $l_i=0$.

Then for all sufficiently large cutoffs, for the sum of relative entropies,
$$
 \sum_\pm D((S_\pm)_*Q\,\|\,Q)\ \ge\
           c_\alpha \theta^2(n\ell+\beta n/\ell).                   \tag{2}
$$
If $\liminf\theta^2(n\ell+\beta n/\ell)>0$ the **maximum** of the two total variation distances from $Q$ stays bounded below. In the frozen case these distances coincide. These statements hold along arbitrary such torus sequences, including time periods arbitrarily large before the other limits. For the frozen finite-slab construction of NT43 they also apply on the stationary cylinder, by passage of the local relative density formulas below.

In particular $n\gtrsim\sqrt\beta$ and $\liminf\theta\sqrt\beta>0$ already suffice, for *any* slab thickness. This includes $n\asymp\beta$. The diverging rank estimate by the concentration argument of [PW43 §3](power43.md) requires $K\theta\to\infty$ at $K\le\sqrt\beta$. Thus the desired comparison of full laws in that proof cannot extend here by sharper costing of the same rotations. This is silent about comparing only a specified marginal, maps with larger derivatives or additional link directions, and the actual neutral spectral question.

## 2. Exact cost and the determinant

Write $S$ for the Wilson action including $\beta$, and $J_\pm$ for Haar Jacobians. The sum of the two random log losses
$$
 L_\pm=S\circ S_\pm-S-\log J_\pm
$$
has expectation the left side of (2). Also $\mathbb E|1-e^{-L_\pm}|=2\|(S_\pm)_*Q-Q\|_{\rm TV}$ by change of variables. Thus a positive lower bound for $L_++L_-$ on an event of fixed positive probability suffices for the TV claim. There is no converse Pinsker step here.

Use the tangent coordinates $\delta U_i=h_i U_i$. Undoing the output orthogonal adjoint rotations, the derivative in moving variables is
$$
 I\pm\tau B_\pm DX,\qquad
 (B_\pm)_i=\int_0^1{\rm Ad}_{\exp(\mp s\tau X_i)}\,ds .
$$
This follows by differentiation of the exponential. Thus $\|B_\pm\|\le1$, $\|B_+-B_-\|\le C\tau$. From $\log|\det(I+C)|\le{\rm tr}\,C+\|C\|_{\rm HS}^2/2$ by applying $\log r\le r-1$ to squared singular values,
$$
 \log J_++\log J_-\le C\tau^2(\sum_i l_i+\sum_i l_i^2)=o(\tau^2 M).  \tag{3}
$$
A row has range dimension three. A divergent negative log Jacobian can only increase entropy, with each log loss bounded below at each cutoff.

Put $a_i=\sin(\tau |X_i|)X_i/(\tau|X_i|)$ by continuity, $c_i=\cos(\tau|X_i|)$. In a fixed $x$ layer let $e=ij$ be a positive transverse edge in $y,z,t$, with link $Y_e$, and $P_e$ the $x$-first plaquette starting at $i$, ending in $Y_e^{-1}$. Set
$$
 b_e={\rm Ad}_{Y_e} a_j,\qquad
 D_e=\lambda(a_i-b_e),\quad F_e=\lambda\,{\rm Im}\,P_e,\quad p_e=\lambda|1-P_e| .
$$
The sum of action increments divided by $\tau^2$ equals $H=\sum_e H_e$ with
$$
 H_e=\left(|D_e|^2+\beta(c_i-c_j)^2/\tau^2\right){\rm Re}\,P_e
                      -2 D_e\cdot(F_e\times a_i).                  \tag{4}
$$
Indeed the averaged right-left insertion is $c_i c_j+\tau^2 a_i\cdot b_e+\tau^2 a_i\times b_e$ by cyclicity. This fixes the sign of the cross term. Uniformly,
$$
                    H_e\ge c |D_e|^2-Cp_e^2 .                      \tag{5}
$$
Use Young's inequality when $\operatorname{Re}P_e\ge1/2$. Otherwise $p_e\ge\lambda$ and all terms have magnitude at most $C\lambda^2$. Include only edges touching the slab. Summing (5) and using $||a_i|-|a_j||\le|D_e|/\lambda$ along time from the vanishing boundary gives
$$
 H\ge c(\beta/\ell^2)\sum_i |a_i|^2-C\sum_e p_e^2,\qquad
                     \mathbb E\sum_e p_e^2\le C M.                \tag{6}
$$

## 3. The local lower bound

The other estimate is
$$
                 H\ge c\sum_i |a_i|^2-r,\qquad
                  r\ge0,\quad \mathbb E r=o(M)                    \tag{7}
$$
when $\ell\to\infty$. Partition the active vertices of each $x$ layer into disjoint transverse cubes $C$ of $R^3$ sites with fixed integer $R\ge4$, omitting end strips. Edges between cubes or in the strips cost $O(M(1/R+R/n+R/\ell))$ in expected negative part by (5), and the missing mass has the same upper bound. Take cutoff limits before $R\to\infty$.

On each cube choose a spanning tree made of the left layer's transverse links, and express all left colors in its rooted gauge. This gauge uses no moving link. Write $A_e=\lambda\,{\rm Im}\,Y_e$ in this gauge and $a$ for the value of $a_i$ at its root. All unqualified cube norms and inner products below sum over internal edges and color coordinates. Let $G$ be the orthogonal projection onto ordinary gradients $(dh)_{ij}=h_i-h_j$ on the free cube, $T=I-G$, $G_0$ the projection onto gradients with $h=0$ on boundary sites, and $G_b=G-G_0$. The rank of $G_b$ is $O(R^2)$.

For fixed $R$, $\lambda|1-Y_e|$ has bounded moments of every fixed order by decomposition of any fixed tree loop into finitely many faces and H17.3. Define
$$
 Z_C=\left\langle
    G_0(a\times D)/(1+\|GD\|), F\right\rangle .
$$
The cross products with a single vector act edgewise. We show
$$
 \sum_{e\subset C} H_e\ \ge\
 4\langle TA\times a,T(A+F)\times a\rangle
       -C_1(1+|Z_C|^2+\|G_b F\|^2)-r_C                           \tag{8}
$$
on the range $\|D\|\le C_2(R^{3/2}+\|p\|)$, with $\mathbb E r_C=o_R(1)$, meaning cutoff convergence for fixed $R$. Outside this range (5) directly dominates $\sum_{i\in C}|a_i|^2$ by choosing $C_2$ large enough.

Indeed on the indicated range all fixed moments of $D$ restricted to the range are bounded with constants depending on $R$. Along the tree, $a_i-a$ is then $O_R(1/\lambda)$ in each such norm. Quaternion multiplication gives
$$
 D=\lambda\,d(a_i)-2A\times a+O_R(1/\lambda),\qquad
                 TD=-2TA\times a+O_R(1/\lambda)
$$
in restricted second norm, since the adjoint Taylor remainder is bounded by $C|1-Y_e|^2$. In (4) replace $\operatorname{Re}P_e$ by one on $|D_e|^2$ and $a_i$ by $a$ in the cross term at vanishing first-norm cost. Drop the extra scalar square where $\operatorname{Re}P_e\ge0$ and charge $C\lambda^2$ on its complement, negligible by H17.3. The transverse part of $\|D\|^2-2\langle D,F\times a\rangle$ is now the displayed main term. The gradient pairing costs at most
$$
 (1+\|GD\|)|Z_C|+\|GD\|\,\|G_b F\|.
$$
Young's inequality gives (8). Using a pointwise lower bound on the transverse term below allows arbitrary correlation of $a$ with both layers.

### The Dirichlet gradient pairing

For frozen axes,
$$
                  \mathbb E |Z_C|^2\le 1+o_R(1).                    \tag{9}
$$
Write $dh=G_0(a\times D)/(1+\|GD\|)$ with zero boundary values. Then $\|dh\|\le1$, $\max |h|\le C_R$. This $h$ is fixed conditional on all links except interior $x$ links of the cube. Vary these by $\exp(s h_i)U_i$ in the left rooted gauge. Only internal edges contribute. The first action derivative divided by $\lambda$ is $\sum_e(h_i-{\rm Ad}_{Y_e} h_j)\cdot F_e$, differing from $Z_C$ by $o_R(1)$ in second norm. Conditional Haar integration by parts gives $\mathbb E(S'/\lambda)^2=\mathbb E S''/\beta$. By (4) at infinitesimal parameter with $h$ in place of $X$ this last expression is $\mathbb E\|dh\|^2+o_R(1)$, by the fixed-cube moment bounds. This proves (9).

For the adaptive class (9) holds **averaged over cubes**. Replace each interior moving link in the input to $X$ by the transport of a boundary $x$ link along the two transverse sides of a chosen path to the boundary, using the left and right layers. This replacement uses no interior $x$ link. The product distance of the changed inputs is $O_R(1/\lambda)$ in fourth norm by telescoping the mixed plaquettes, since spherical distance is at most $\pi/2$ times chord. If $l_C^2=\sum_{i\in C}l_i^2$, the resulting changes of $a$ and $D$ have fourth norms at most $C_R l_C/\lambda$ and $C_R l_C$. The normalized test $G_0(a\times D)/(1+\|GD\|)$ is uniformly Lipschitz in $a,GD$ on $|a|\le1$. Thus the error in $Z_C$ costs $C_R l_C$ in second norm. The replacement test is conditionally fixed, so the same integration by parts applies to it. Since the mean of $l_C^2$ over cubes tends to zero at fixed $R$, (9) follows in the required average. This argument does not differentiate the selector inside a Wilson expectation or require conditional Gaussianity.

### Two adjacent transverse potentials

Apply T17.4 with exterior multiplier one to all faces of the fixed two-layer complex and connector paths inside a fixed enclosing dyadic cell. In a common rooted frame the scaled fields converge in law to $d_{\rm lat}\mathcal A$, with $\mathcal A$ having three independent colors, one independent centered real Gaussian field per direction and color of covariance $\Delta^{-1}$ on $\mathbb Z^4$ (positive nearest-neighbor Laplacian). This realization has exactly the face covariance $d_{\rm lat} d_{\rm lat}^*\Delta^{-1}$. All the moments below converge by H17.3. The dyadic paths share a prefix to the cell, so switching the local paths to our left-layer tree induces only a common rotation and $o_R(1)$ in each fixed moment norm. Indeed the relative local paths sweep finitely many faces at fixed $R$. The common rotation can be random. We use only rotation-invariant statistics of the joint arrays in applying convergence.

Let $U,V$ denote the restrictions of the transverse $\mathcal A$ components to cube edges in the left and right layers respectively. Then the limiting pair for $TA,T(A+F)$, up to common rotation, is
$$
                             (TU,TV).                              \tag{10}
$$
To see this, the oriented linear curl of $A$ on each left face agrees up to $o_R(1)$ with its scaled imaginary part by multiplication in the tree gauge. On a free cube the kernel of this curl is the gradients, by path independence using square swaps and cancellation. Thus the transverse projection is determined linearly by the curl. Also the $x$-first mixed curl is $V-U$ plus a transverse gradient of the $x$ potential. This proves (10) with the indicated **plus** sign. The same face convergence gives
$\mathbb E\|G_b F\|^2\le C R^2+o_R(1)$
since the limiting joint face covariance is an orthogonal projection compressed to the mixed faces.

For one color and direction, the two transverse layer fields have cross covariance with Fourier multiplier on $[-\pi,\pi]^3$
$$
 m_1(p)=\int_{-\pi}^{\pi}
    \frac{\cos u}{q(p)+2-2\cos u}\frac{du}{2\pi},
 \qquad q(p)=2\sum_{i=1}^3(1-\cos p_i).
$$
The same-layer multiplier $m_0$ uses numerator one. For $p\ne0$, expansion in $2\cos u/(q+2)$ gives $m_1\ge(q+2)^{-2}\ge1/196$ by retaining the first nonzero term, all other terms integrating nonnegatively. Moreover $|m_1|\le m_0\le C/|p|$ by bounding the denominator below by $c(|p|^2+u^2)$. Hence the one-color matrices $C_j$ of these covariances restricted to the transverse cube edges satisfy $C_1\ge I/196$ and $\|C_j\|_{\rm HS}^2\le C R^3$ for $j=0,1$, by zero extension and Parseval. These statements concern ordinary restrictions, with no periodic zero-mode convention.

Let $B$ be the real symmetric three-by-three matrix representing the quadratic form
$$
            a\mapsto4\langle TA\times a,T(A+F)\times a\rangle .
$$
In the Gaussian realization (10) its mean is $8\,{\rm tr}(TC_1) I_3$, with $T$ here taken on one color. Indeed $(u\times a)\cdot(v\times a)=(u\cdot v)|a|^2-(u\cdot a)(v\cdot a)$. The rank of $T$ on one color is $3R^2(R-1)-R^3+1\ge R^3$. Each entry has variance at most $C R^3$. For each sum of products of two projected scalar fields, the two remaining Wick pairings after centering are bounded by products of Hilbert–Schmidt norms of the projected covariances, no bigger than the unprojected norms. Consequently
$$
 \mathbb E\|B-8\,{\rm tr}(TC_1)I_3\|_{\rm HS}
                          \le C R^{3/2}+o_R(1)                   \tag{11}
$$
on the actual Wilson law by convergence of this rotation-invariant norm. The expectation here does not include an optimizing direction. Pointwise the main term in (8) is at least $c R^3 |a|^2$ minus the norm in (11), for **every** selected $a$ of length at most one.

On the range in (8), $R^3 |a|^2$ can be replaced by $\sum_{i\in C}|a_i|^2$ at $o_R(1)$ expected absolute cost by the tree bound. Outside the range use (5) as above. Thus the expected positive part of $c\sum_{i\in C}|a_i|^2-\sum_{e\subset C}H_e$ averaged over cubes is at most $C(R^2+R^{3/2}+1)+o_R(1)$. Summing, adding the strip costs and letting $R$ increase proves (7), taking $r$ to be the positive part of the global deficit. This step uses fixed-cube convergence followed by a first-moment estimate. The number of cubes never multiplies a required simultaneous good-event probability.

## 4. Consequences

Eventually $\mathbb E\sum_i|a_i|^2\ge\alpha M/2$ and with probability at least $\alpha/8$ that sum is at least $\alpha M/4$, since it is at most $2M$. When $\beta/\ell^2$ exceeds a sufficiently large constant depending on $\alpha$, use (6) both in mean and on this event after discarding $\sum p_e^2>C_\alpha M$ at cost at most $\alpha/16$ in probability. Otherwise $\ell\to\infty$ along the remaining subsequence and (7) gives the two bounds by Markov. By (3),
$$
 \mathbb E(L_++L_-)\ge c_\alpha\tau^2 M(1+\beta/\ell^2),\qquad
 Q\{L_++L_-\ge c_\alpha\tau^2 M(1+\beta/\ell^2)\}\ge c'_\alpha .
$$
These imply (2) and the TV assertion. For frozen axes the maps are inverse and preserve product Haar. For an axis rule reading a fixed finite time interval at each cutoff, both the action change and its exponential are bounded measurable functions of finite support at that cutoff. The torus Perron limit gives the same formulas on the stationary process, equivalently by conditioning the finite moving set on its exterior. No estimate is needed for a wrap normalization.

For the NT43 interpolation with its tent included in $X$, (1) follows if its stated unit-edge bound $nG=o(1)$ holds. Indeed every point can be reached from a coarse corner in at most $3n$ edges and the corner has unit length on the common event of probability at least $1/3$. The tent is at least $1/2$ on the middle half. Thus the mass assumption cannot be removed from this obstruction by allowing that particular axis to shrink silently. A different rule activating a vanishing fraction of the slab needs separate analysis.

In fact the underlying $nG=o(1)$ itself fails at $n\gtrsim\sqrt\beta$ for **arbitrary** bounded, possibly nondifferentiable adaptive fields of positive mass density on a slab of diverging thickness. For any $|X_i|\le 1$ satisfying (1) with $\ell\to\infty$, on edges internal to the slab,
$$
 \beta\sum_{e=ij}|X_i-{\rm Ad}_{Y_e}X_j|^2
                  \ \ge\ c\sum_i |X_i|^2-r',\qquad
             r'\ge0,\quad\mathbb E r'=o(M).                        \tag{12}
$$
Repeat the proof of (7) with $a_i=X_i$, retaining just $\|D\|^2$ on each cube. On the range in (8) use $\|D\|^2\ge\|TD\|^2=4\|TA\times a\|^2+o_R(1)$ in restricted first norm. Formula (11) applies with $C_0$ in place of $C_1$, since $m_0\ge m_1$. Outside this range use the large norm itself. No gradient pairing, integration by parts or determinant enters. Hence any common second-norm bound $G$ for these unscaled edge differences has $G\ge c_\alpha/\sqrt\beta$. Apply this version to the axis before multiplication by the tent. The stronger point of (2) is that the signed Wilson cross term and the allowed Jacobian cannot cancel that order of cost.

Even averaging over $u\in[\theta/2,\theta]$ before measuring TV cannot give full-law closeness in the frozen case with the same axes for all $u$. Let $\mathcal T$ be the average of the pushforwards $S_{u/n}$, indexing the group here by the signed multiplier. By iteration and contraction,
$$
 \|(S_{\theta/n})_* Q-Q\|_{\rm TV}
       \le 2k\|\mathcal T Q-Q\|_{\rm TV}+C/\sqrt k .
$$
Indeed translating the $k$-fold convolution of the uniform interval by $\theta$ costs at most $C/\sqrt k$ in TV. After centering and rescaling to $[-1,1]$ the shift is four. Each convolution density is symmetric decreasing away from zero by the sliding integral, and its supremum for $k\ge2$ is at most $(2\pi)^{-1}\int|\sin s/s|^k ds=O(k^{-1/2})$ by a Gaussian bound near zero, strict contraction on $1\le|s|\le2$ and the power tail. Take $k$ large and fixed. This tests the full law with any external randomness retained. Marginalizing the randomness, or testing only the displaced angle, can change the comparison.

## 5. Source and control record

The [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round44.md) and the NT43/PW43 handoff identified the color price. Main and open-PR searches for toron, with Wilson on main, gave no matching hit. The local Gaussian argument uses [T17.3–4](match17.md) in its fixed-list regime only, as in [coarse18, Local weak limit](coarse18.md). The determinant, Hodge split, score and two-layer lower bound above are derived directly. A targeted literature search for weak-coupling torons, transverse holonomy bounds and connection Laplacians also led to Tatsuhiro Misumi, [Glueball bound state and mass gap at weak coupling](https://arxiv.org/pdf/2612.00849), Appendix A (A4)–(A6) and Lemma 9, (88) and proof. His setup fixes two compact sizes and magnetic flux, the corner estimate uses the anticommutator of compact windings, and the local Gaussian argument uses the bound on marked expansion terms in Lemma 8. We do not use a twisted Gaussian or import an expansion estimate into the ordinary periodic problem.

[Diagnostic](rotation44.py) tests the finite quaternion identity, the gradient projection and the adjacent-layer multiplier, including a reversed-sign control. It carries no Wilson probability input. Outside44 examined the argument of §§2–4 through (11) conditional on H17.3 and T17.4, within the same family. The next test is a direct comparison of the angular marginal after integrating the transverse short-distance fluctuations, or a rotation paying the local derivative and determinant terms outside §1. No slow neutral state or lower gap at the calibrated size follows here.

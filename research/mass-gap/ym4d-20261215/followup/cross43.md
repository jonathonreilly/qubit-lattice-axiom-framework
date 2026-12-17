# BC43. A signed Bianchi estimate beyond the single-chart scale

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, cross43. Working argument on the local Wilson estimates below at [8e605935](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8e6059353ffaaeb06949ca680be50b8c7961bcbe). Same family, no independent review or formal verification.

Use the ordinary four-dimensional isotropic pure Wilson SU(2) law with probability Haar and action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$, half trace. Let $\lambda\to\infty$ and
$$
                   \lambda^{.9}\le m\le\lambda^{1.004}.              \tag{1}
$$
Take even periods with shortest period divided by $m$ diverging, also allowing infinite time first at each cutoff with the same spatial margins. Work on a fixed multiple of the side-$m$ lift. Let $T$ be a corner dyadic tree of side comparable with $m$ containing the tests, with fixed axis order and signs, allowing a common preceding trunk of $O(\log m)$ signed runs in the lift. Read the positive faces in that frame as $F_x^T=\lambda\operatorname{Ad}_{T_x}\operatorname{Im} U_x$.

**Claim on the indicated inputs.** For any deterministic three-cochain $l$ of compact support there, $|l|\le C/m$ and nearest-neighbor differences bounded by $C/m^2$, with all required face bases in the tree,
$$
                \mathbb E|\langle d^*l,F^T\rangle|=o(1).             \tag{2}
$$
Here scalar coefficients may be used componentwise. Also two such trees with common root give $o(1)$ difference in first norm against any deterministic face weights $O(m^{-2})$ on their overlap. There is no requirement that the two dyadic grids agree. This includes the individual packet comparisons of [MC35 §4](matching35.md) with the actual bridge prepended. The estimates are uniform in these stated bounds with fixed lift and run constants.

In particular, if a putative crossing subsequence is in (1), any joint limit of its linear transported tests annihilates smooth coexact tests, since (2) applies to the lattice differences themselves. For a fixed smooth compactly supported $l_0$, replacing $d^*(m^{-1}l_0(\cdot/m))$ by its sampled leading differential changes the pairing by $o(1)$ by the side-$M$ cell bound below, at cost $O((m/M)^2/m)$. This is just the closedness part of a Maxwell comparison. The unsmoothed crossing need not be in (1).

## 1. A mesoscopic coupling in second norm

Write $\lesssim$ allowing fixed log powers. Take dyadic $M\asymp\lambda^{.82}$, allowing any fixed multiplier. Use [AF41](averagedframe41.md)'s open chart in $Q$ of side $M$, with its own independent projected normals. Use [SH40](shield40.md) notation $E$ for the open one-form energy norm, $A$ for the chart field, $Y$ for its scaled imaginary faces, $Q(A)=dA-Y$. Here and below the chart cutoff and negligible events are as in SH40 §§2–5. The comparison field $V$ has [RL40 §1](relative40.md)'s symmetric full-space reference law on this same chart, including the anchored determinant in the chart. No empirical or pressure input enters.

We need a coupling in the concentric interior, say of side $M/4$. Write $W=A-V$. It can be arranged there that $W=H+e$ with $H$ componentwise harmonic, and
$$
 D=M\|H\|_\infty+M^2\|\nabla H\|_\infty,\quad
 \|D\|_1\lesssim1,\quad \|D\|_2\lesssim U=\lambda^{.15},\quad
 \|E(e)\|_2\lesssim\lambda^{-.165}U .                              \tag{3}
$$
Here $e$ is the global remainder in the last interior resampling, zero outside its resampling cube. A cutoff of $H$ to a slightly smaller cube has energy at most $CD$. Use this cutoff for norms on the central region below. All probability norms are on this coupling.

To justify (3), [TB41 (1)](tree41.md) and AF41 (4) give the ordinary second moment of all ball sums of $Y$ of weights $r^{-2}$, since $.82\cdot1.2<1$. Apply [QC41 §§1–4](curl41.md) at $s\asymp\lambda^{.49}$ and $u\asymp\lambda^{.5}$ with its small prefactor. Its Hodge tail bound uses just the preceding ball estimate and the normal kernel squares. Its absorption costs $s^2/\lambda,su/\lambda,sM/\lambda^{3/2},M/\lambda$ vanish with power slack. Thus $A,Z,B_1$ are bounded up to logs outside negligible events and $\sup_i\|(B_1)_i\|_2\lesssim1/s$. QC41 (6) gives the needed first norm. For a **second** norm, in QC41 (3) bound the singleton residual separately at each face in second norm by $O_{\log}(1/\lambda)$ and use $\|X\|_\infty\lesssim1$ on the good event, paying the full absolute kernel sum $s$. Its frame derivative costs at most the same. The other product derivatives are bounded on this event as in QC41 §2, with polynomial moments on the negligible exceptions. Use only one $B_1$ in second norm on the tail pair. Thus for $|w|\le M^{-2}$,
$$
 \|\langle w,Q(A)\rangle\|_2\lesssim
       su/\lambda+M^2s/\lambda^2+M^2/(s\lambda)\lesssim U.
$$
The cubic remainder $M^2/\lambda^2$ is included. Hodge inversion as in SH40 after (17) gives $\|\langle f,A\rangle\|_2\lesssim U$ for all $|f|\le M^{-3}$, with first norm bounded by a constant. The reference has both bounds with a constant by energy Poincaré.

Take chart radius $\lambda^{.83}$, inner radius $\lambda^{.825}$ and reference maximum threshold $\lambda^{.002}$. The AF41 supremum estimate and the SH40 cutoff, inverse and Hessian arguments apply with contraction $\epsilon=\lambda^{-.165}$ since $.83-1=-.17$. Use 24 iterations in [OA40 §1](annulus40.md) and 24 nested triples in SH40 §6 plus its last step, with fixed fractional margins. The proof with the second marginal from RL40 §1 works simultaneously for $p=1,2$. Specifically in SH40 (18) apply Minkowski to the damped integral before taking the $p$-norm. The near drift is bounded by $C\epsilon$ times the same two discrepancies as there, the far drift by $C\lambda^{-2}\|W_t\|_{\ell^2(Q)}$ by OA40 (2). Its $p$-norm is $O(M^2/\lambda^2)$ by the two stationary marginals. Restoration and exceptions are negligible also in second norm by the polynomial moments there. In (19) use the $p$-norm of each averaged value **before** the last absolute kernel sum, costing $U_p/M$ with $U_1=1,U_2=U$, plus the energy remainder divided by $M$. The second harmonic averaging gives the supremum as in (19). Thus the $p$-norm of the successive interior discrepancy $B$ is bounded by $C_{\log}U_p+C\epsilon\|B_{\rm old}\|_p$. Initially it costs $O(M^2)$ in both norms. The final step gives (3). No estimate on a prescribed rare exterior is used.

## 2. Ordered tree derivatives in the symmetric reference

Use any dyadic tree of side comparable with $M$ inside the region of (3), even for a subset of its leaves. Write $R_x(B)$ for its path adjoint on the links $U(B)$ of SH40 (6). Use a smooth, color-equivariant SU(2)-valued extension of a single link away from $|B_i|\le\lambda/2$, by smoothly cutting the imaginary coordinate to zero before $3\lambda/4$. The first two link derivatives cost $C/\lambda,C/\lambda^2$. This agrees with both chart maps outside negligible events. For deterministic scalar weights put
$$
 S(B)=\sum_x w_x R_x(B)Y_x(B),\qquad
 P(B)=S(B)-\sum_x w_x (dB)_x .
$$
The same estimates apply with no tree, i.e. $R=I$. Denote the subtree sum restricted to leaves using an occurrence $y$ by $S_y$, and $b_y=\|w_{\rm desc(y)}\|_{\ell^2}$. Treat the run to each child corner as its own list of occurrences, even if geometric links coincide. Each insertion has a common prefix for all its descendants. Write $k_2(t)=(1+|t|)^{-2}$.

Two deterministic estimates for the energy dual will be used. For occurrences on runs of parent side at least $L$,
$$
 \left(\sum_{y,z} b_y b_z k_2(y-z)\right)^{1/2}
      \lesssim (\sqrt M+M/L)\|w\|_{\ell^2}.                       \tag{4}
$$
Indeed at side $r$, bound $b_y$ by the parent weight norm. Summing $k_2$ between paths in nearby parents costs $O(r)$ by line summability. For parents at grid distance $j$ large the bound is $C/j^2$, with row sum $O((M/r)^2)$. Apply the symmetric row bound and sum levels. For cross levels one may use a positive kernel comparable to $k_2$, for instance $(1+|z|^2)^{-1}=\int_0^\infty e^{-t} e^{-t|z|^2}dt$ with Euclidean norm, and Cauchy. Also the row sum of $k_2$ along any one path costs at most logs, so $\sum_{y\in T_x}|h_y|\lesssim\sqrt M E(h)$ by the SH40 inverse bound. Signs and fixed neighboring translations are harmless.

Use $L^p$ Poincaré in the reference, for dyadic $2\le p\le C\log\lambda$. A centered real function satisfies $\|f\|_p\le Cp\|\|Df\|_{E^*}\|_p$ by applying the ordinary inequality to $|f|^{p/2}$ and iterating. For Hilbert-valued centered functions the same bound follows by applying this to the norm and bounding its second moment componentwise. The maximum of the link amplitudes costs only logs in these moments by RL40 and a union bound at logarithmic order. All omitted log powers below are uniform in this range.

First,
$$
                    \|S(V)\|_p\lesssim\|w\|_{\ell^2}.                \tag{5}
$$
Take the supremum $N_p$ of the ratio over scalar weights on the fixed tree. It is finite at each cutoff. The mean is zero by common color symmetry. In the derivative, $DY=d+O(|V|_{\rm local}/\lambda)$ with fixed local multiplicity. Thus its contribution costs $O_{\log}(1+M/\lambda)\|w\|_2$ by the energy norm, using $\|h\|_2\le CM E(h)$ for the error. Each path derivative has the form of a prefix-dependent skew matrix linear in $h_y$, times $S_y$, with matrix norm $O(|h_y|/\lambda)$. By (4) at $L=1$ and Minkowski in the squared sum its dual norm costs $O_{\log}(M/\lambda)N_p\|w\|_2$. Absorb after Poincaré. This also bounds every $S_y$ by $O_{\log}(b_y)$ with negligible exceptions simultaneously, by logarithmic moments.

For $P$ use a second Poincaré estimate on its gradient. In the following formula $\mathcal I$ may also be only the fine occurrences of parent side below some fixed threshold. Define
$$
 J_{\mathcal I}(V)[h]=\sum_x w_x D_{\mathcal I}R_x(V)[h]Y_x(V)
$$
by keeping only those insertions in $DR$. Then
$$
 \big\|\|J_{\mathcal I}\|_{E^*}\big\|_p+
 \big\|\|DP(V)\|_{E^*}\big\|_p+\|P(V)\|_p
             \lesssim (\sqrt M/\lambda)\|w\|_2.                   \tag{6}
$$
Here are the details of the mean and variance estimates.

* The root-to-insertion adjoint has fluctuations $O_{\log}(\sqrt M/\lambda)$ by the path estimate and Poincaré. It differs from identity by the same order in $L^p$. Indeed its mean is scalar by rotation symmetry, its squared distance to the mean has expectation $O_{\log}(M/\lambda^2)$, and the scalar is positive for large $\lambda$ by the crude $O_{\log}(M/\lambda)$ telescoping estimate. Orthogonality then bounds the scalar deficit. The right logarithmic derivative at the inserted link differs from its value at zero by $O(|V_y|/\lambda^2)$, also for a reverse step. Since $\mathbb E S_y=0$, Cauchy and (5) bound each coefficient of $\mathbb E J_{\mathcal I}$ by $O_{\log}(\sqrt M b_y/\lambda^2)$. By (4) its dual norm costs $O_{\log}(M^{3/2}/\lambda^2)\|w\|_2$.
* Differentiate $J_{\mathcal I}$ once more and take the Hilbert–Schmidt norm in two $E$ arguments. For two path derivatives group by the **later** occurrence $y$. The earlier occurrence runs on the fixed prefix through $y$. The coefficient is bounded by $C|S_y|/\lambda^2$, including repeated differentiation at $y$. This follows by factoring the common product up to $y$ out of the subtree sum, leaving orthogonal matrices and the two insertions. In the squared norm use the two copies of the kernel $Ck_2$ for the two energy arguments. The sum in the two earlier positions costs $O_{\log}(M)$ by line summability. On the two later positions use (5) and (4) at $L=1$. Either derivative order is bounded separately. After the square root this costs $O_{\log}(M^{3/2}/\lambda^2)\|w\|_2$ in $L^p$.
* For the path derivative times $DY$, the $d$ part costs $O_{\log}(\sqrt M/\lambda)\|w\|_2$. Indeed sum over an orthonormal energy basis in the path slot after using $\|d\|_{E\to\ell^2}\le1$ in the other slot. Each path derivative row has squared norm $O_{\log}(M/\lambda^2)$. The error in $DY$ instead uses $\|h\|_2\le CM E(h)$ and costs a further relative $O_{\log}(M/\lambda)$ in these moments. This proves the bound on $J_{\mathcal I}$ by Poincaré.
* The rest of $DP$ contains $(R-I)d$ and $R(DY-d)$. The first costs the desired amount by the path estimate above. For the second, the mean coefficient at each site before weighting is $O_{\log}((1+\sqrt M)/\lambda^2)$ by Taylor expansion at zero, $\mathbb E V=0$ and Cauchy with $R-I$. Charge $CM$ for its dual norm. Its derivative is covered by the preceding mixed bound and the local $D^2Y=O(1/\lambda)$ term. The latter has squared Hilbert–Schmidt norm at most $C\lambda^{-2}\sum |w_x w_z| k_2(x-z)^2\lesssim\lambda^{-2}\|w\|_2^2$. Apply Poincaré, then use $\mathbb E P=0$ once more. With $R=I$ this proof gives $O_{\log}(1/\lambda)\|w\|_2$ for $DP$ and $P$.

## 3. Transport to the true law

For $|w_x|\le M^{-2}$ in one central tree we claim
$$
          \mathbb E|P(A)|\lesssim\lambda^{-.565}.                   \tag{7}
$$
All uses of (5)–(6) on the reference can take simultaneous bounds with negligible exceptions by increasing the log powers. On exceptions the extended variables, the finite products and all derivatives used have polynomial moment bounds. The true law has the analogous negligible chart convention. Put $B=D+E(e)$, so $\|B\|_1\lesssim1$ and $\|B\|_2\lesssim U$ by (3). Then on the central region $\|W\|_{\ell^2}\le CMB$ and $\|dW\|_{\ell^2}\le CB$.

First try expanding every rotation at $V$. A term with the path variation and $dW$ costs $O_{\log}(\sqrt M U^2/\lambda)$ after averaging. This loses power after summing the patches in (2). Instead split at dyadic $L\asymp\lambda^{.60}$. Replace only the coarse path factors in $S(A)$ by those of $V$, from root to leaves. Each telescoping difference is bounded by $C|W_y|/\lambda$ times the **true** subtree norm $|S_y(A)|$, since the common prefix is orthogonal. By TB41, $\|S_y(A)\|_2\le C(r/M)^2$ on a parent of side $r$ since the descendants form one child and the actual chart rotation at the root drops from the norm. For $H$ use the pointwise bound $D/M$ and sum $(M/r)^4$ parents with $O(r)$ occurrences each. For $e$ use (4) with majorants $(r/M)^2$ instead of $b_y$ (the parent square sum is bounded), applied to the absolute values, then Cauchy in probability. The total first-norm cost is
$$
   \lesssim \frac{U M}{\lambda L}
      +\frac{\lambda^{-.165}U}{\lambda}(\sqrt M+M/L).                \tag{8}
$$
This estimate does not assume a comparison of the two laws on all leaves jointly in total variation.

In the remaining expression write $R^*_x$ for the mixed product with coarse factors at $V$ and fine factors at $A$. On the last part of every path
$$
 \sum_{y\ {\rm fine}} |W_y|\lesssim K=(L/M)D+\sqrt L E(e)
$$
by the harmonic bound and the energy row estimate on a path of length $O(L)$. Thus $|R^*_x-R_x(V)|\lesssim K/\lambda$. Expand against $Y(A)-Y(V)=DY(V)W+O(|W|_{\rm local}^2/\lambda)$. The quadratic remainder summed with the weights costs $CB^2/\lambda$. Using $R^*-R(V)$ times $DY(V)W$ costs $O_{\log}(KB/\lambda)$ by Cauchy on the sites. For the remaining linear terms, after subtracting $\sum w_x(dW)_x$, use
$$
       DP(V)[W]-J_{\rm coarse}(V)[W]
$$
at cost $O_{\log}(\sqrt M B/\lambda)$ by (6). This includes the fine derivative on the remaining $Y(V)$ term.

For the Taylor remainder of $R^*-R(V)$ times $Y(V)$, telescope fine factors with the preceding factors mixed and subsequent factors at $V$. Subtract the linear insertion at $V$ in each summand. A preceding change or a second-order error at the insertion bounds the remainder by
$$
                 C_{\log} K\lambda^{-2}
                      \sum_{y\ {\rm fine}} |W_y| |S_y(V)|
                 \lesssim K M B/\lambda^2 .
$$
Here each prefix change costs at most $C_{\log}K/\lambda$, and the last step uses (5), (4) at unit scale and an energy cutoff of $W$. The first-norm budget in addition to (8) and (6) is therefore
$$
 \lesssim\frac{U^2}{\lambda}+\frac{\sqrt M}{\lambda}+
      \frac{U^2}{\lambda}\left(L/M+\sqrt L\,\lambda^{-.165}\right).
$$
The largest exponent is $-.565$, proving (7). For $R=I$ the argument gives the stronger central nonlinear curl estimate $\mathbb E|\langle w,Q(A)\rangle|\lesssim (1+U^2)/\lambda$. In particular the split has changed the critical pair of prices in [HT42 §2](chartcheck42.md). It has not produced an open chart of side $m$.

## 4. Overlap and the exact closedness cancellation

Use a partition of unity $\chi_i$ on the lift of the support of $l$ from products of one-dimensional piecewise linear hats of dyadic spacing comparable with $M$, with bounded overlap. Include one lattice step of margin around each support. Take the chart for each support of a sufficiently large fixed multiple of this spacing, so that all dyadic tree cells of the spacing meeting the support are in its central comparison region. Bounded changes of the multiplier of $M$ are allowed throughout. Use the same chart for all cells in one patch. All estimates apply to these local marginals of the original law. There is no independence of the patches or of their frames.

In the chart of one patch write $G$ for its gauge and $c$ for the root of one of those tree cells. On that cell
$$
 F_x^T=\operatorname{Ad}_{T_c G_c^{-1}} R_x(A)Y_x(A).
$$
Use (7) to replace the last two factors applied as shown by $(dA)_x$, with the **same** outer rotation on the sum. It is useful to unify the outer rotations **before** (7), while TB41 still bounds the cell sum in second norm. Pick one cell root $p$ in the patch. For a second root $c$, take a short $O(1)$-run coordinate path from $p$ to $c$. Inserting this path bounds the second norm of the difference of the two outer rotations by
$$
         C_{\log}\big(\sqrt s/\lambda+s/\lambda^{7/5}\big),          \tag{9}
$$
where $s$ is the least common parent side, at least the cell spacing for distinct cells. Indeed the two tree paths after prefix cancellation and this connector make a loop of size $O(s)$, to which [XR42 (3)](cross42.md) and sorting apply. For the chart part use [AF41+ §1](frameplus41.md) with XR42 (3) as in [HT42 §2](chartcheck42.md), giving $O_{\log}(\sqrt M/\lambda+M/\lambda^{7/5})$. For the comparison of two different trees with the same root use $s=O(m)$ instead and include their actual trunks. On a patch each tree has only boundedly many cells. No common vertex outside the patch is needed in the chart.

Now $w=d^*(\chi_i l)$ has coefficients bounded by $C/(mM)$, so the per-patch prices (7) and (9) multiply by $CM/m$. Use Cauchy with TB41 for (9), including arbitrary omissions of sites. After unification the resulting sum is exactly zero by $\langle d^*(\chi_i l),dA\rangle=0$, since the entire differentiated support is internal. The number of patches meeting two cells with first common side $s$ is at most $C(m/M)^4 M/s$ by counting the coordinate cuts of grid spacing $s/2$. Sum over dyadic $s$ and then all patches. The first norm in (2) is at most
$$
  C_{\log}(m/M)^3
       \big(\lambda^{-.565}+\sqrt M/\lambda+M/\lambda^{7/5}\big)=o(1).
$$
The worst exponent in (1) is $3(1.004-.82)-.565=-.013$. This uses the fraction of large seams. Charging side $m$ in every patch here would fail. For two arbitrary stated trees take face weights $O(m^{-2})$, split by patches using the same hats, rotate both trees into one chart frame, and subtract the identical linear term on each patch. The first norm costs
$$
   C_{\log}(m/M)^2
     \big(\lambda^{-.565}+\sqrt m/\lambda+m/\lambda^{7/5}\big)=o(1).
$$
Again a switched prefix is paid on a true cell by TB41. The order of limits is uniform on embedded tori and passes to the Perron cylinder by convergence on the finite windows at each cutoff.

## Scope and tests

The same local substitutions apply to a fixed list of translated or axis-reversed dyadic trees on their positive face bases, using signs in the corner runs as in HT42 §1. Triangle bounds and summation do not require simultaneous couplings across patches. The scalar $l$ is deterministic. The result alone does not give a characteristic function on the exact two-forms, an exterior Ward estimate for the true drift, a changed power for the first crossing, or any spectral conclusion. For instance the identically zero array satisfies (2) and every path comparison. More stringently a Gaussian curl with Fourier covariance $|p|^2/(|p|^2+\mu^2)$ times the exact-form projection also annihilates every coexact test for any $\mu>0$. A next test is the actual Wilson drift against a partitioned one-form, retaining the derivatives of the partition and the root gauges. A crude sum of the relative $O_{\log}(M/\lambda)$ Hessian error per patch with test energy $O(M/m)$ would cost $(m/M)^3M/\lambda$, which grows at $m=\lambda$.

Targeted main and open-PR searches for “Wilson quadratic curl”, “Wilson dyadic path” and “Yang-Mills Ward identity” gave no matching hit. The literature search included recent weak-coupling Wilson and SU(2) scaling work. For scope, Sourav Chatterjee's [Theorem 3.2 and proof after Lemma 5.7, pp. 12–13 and 44–45](https://arxiv.org/pdf/2401.10507) selects exponents in (5.13)–(5.16) under $g=O(\varepsilon^{50d})$ with a Higgs coupling. No result of that model is used. All estimates above depend on the cited internal local proofs and their inputs, especially the symmetric reference comparison, the tree second moment and the inverse estimates on the original chart.

[Exact power and finite checks](cross43.py) and [log](CROSS43.txt). The checks do not verify the analytic estimates or continuum identification.

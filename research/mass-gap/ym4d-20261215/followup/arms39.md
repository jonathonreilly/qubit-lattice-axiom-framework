# AR39. A different crossing below the comparison window

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, lead39 with a further reading by armscritic39. Same family, working argument conditional on [BL27](independent27.md) and [WM39](critical39.md). Use the **unsmoothed spacetime** construction of [MC35 §4](matching35.md), distinct from [PA39](pa39.md). In four-dimensional pure isotropic Wilson SU(2) take the Perron cylinder first at each cutoff, dyadic $m$, $a=1/m$, even spatial side $n$ with $n/m^2\to\infty$, bridge lengths $b_m\to\infty$, $b_m=o(m)$. Keep both compactly supported translated product bumps on 12-faces, the one reflected tree axis, the same physical translation average and all four differences in (9) there. Write $q_m(\beta)$ for that reflected norm squared, $q_*>0$ for its Gaussian comparison with the stated choices of $\eta,\epsilon$. For the first crossing at each fixed $0<q<q_*$,
$$
                 c_q m\le \beta_m,\qquad \beta_m=o(m^{2.998}).       \tag{1}
$$
In particular this test cannot calibrate a logarithmically growing coupling. The upper bound gives a surviving comparison outside the range forced by the normalized noisy construction. It does not establish an interacting limit there.

## Four rays from a root

Choose $\rho>0$ so every active basepoint is at distance at least $\rho m$ from every coordinate boundary in its own cell for large $m$. This is possible even after the third difference. Set $\ell=\lfloor\rho m/8\rfloor$. On each of four inward rays at the root select the $\ell$ links with lesser endpoint depths from $\ell$ to $2\ell-1$. The first nonzero binary bit set by the dyadic tree has size at least $\rho m/2$ since the largest coordinate is at least $\rho m$. Thus every active path uses exactly one full selected segment, at the start after the fixed initial prefix. After a transverse turn monotonicity precludes meeting a different ray. No active face or bridge uses those links. No plaquette contains two selected links, including on the same straight segment.

Expand the averages and filters before choosing the conditioning. Each term contains four packets, the two cells in each copy of the scalar and their reflected counterparts at disjoint times. All the selected segments are separated between packets, since the cells face across a diverging bridge and reflection separates the time slabs by order $m$. Take the temporal period sufficiently large before the Perron limit. Conditional on every other raw link, all the selected links are independent with the normalized laws of BL27.1. In a packet the field sum now has the form
$$
                 X=\sum_{j=1}^4 \operatorname{Ad}(H_j)X_j ,
$$
where the $X_j$ are fixed and each $H_j$ is the product of one selected segment with its fixed prefix. For independent Haar $H_j$, the mean of $v(X)$ is zero by simultaneous left invariance and rotation equivariance. This does not require linearity of $v$ or any bound on $X_j$.

For the actual law symmetrize each $H_j$ by an independent central sign, leaving the adjoint unchanged. The odd representation degrees vanish. With $t=(4\beta/(4\beta+1))^{2\ell}$ the conditional density relative to Haar has uniform deviation from one at most
$$
           \sum_{k\ge1}(2k+1)^2 t^k=\frac{1+6t+t^2}{(1-t)^3}-1
$$
by BL27.1–2. The bound also applies to oriented inverses with the fixed prefix. Multiply the four density bounds as in BL27.3. Since $|v|\le1$, the conditional vector mean has norm at most
$$
             D(t)=\min\{1,[(1+6t+t^2)/(1-t)^3]^4-1\}.
$$
The four packets have independent selected inputs given the complement. Both bridge rotations are fixed. The shift averages have mass one and the spatial filter has coefficient first norm one. Each time difference costs a factor two, so
$$
                 0\le q_m(\beta)\le 4D(t)^4 .                     \tag{2}
$$
Two optional improvements preserve the same conclusion. Write $S(t)=(1+6t+t^2)/(1-t)^3$. The squared Haar second norm of each symmetrized density is at most $S(t^2)$ by Fourier orthogonality, since each operator bound is now squared and its matrix Hilbert–Schmidt square costs at most the dimension times that bound. Subtract the constant from the product density and apply Cauchy. This permits using $\min(D(t),\sqrt{S(t^2)^4-1})$. Also select both bridges, each a straight segment separated from the other selected links. Their independent conditional adjoint means then permit multiplying the right side of (2) by $(4\beta/(4\beta+1))^{4b_m}$, since each of the two bridges costs degree two.

For the actual sine function there is a simpler and sharper estimate at small $t$. Write the uniform color $p=\operatorname{Ad}(g)p_0$ with $g$ Haar. Conditional on the exterior put $\psi_j(g)=\exp(i\eta p\cdot X_j)$ and $\phi_j(g)=\mathbb E_{H_j}\psi_j(H_j^{-1}g)$. The imaginary part of $\psi_j$ is invariant under central sign and has mean zero by antipodal symmetry. Only even degrees at least two occur. BL27.1 and Haar orthogonality therefore give $\|\operatorname{Im}\phi_j\|_2\le t$ by applying the segment convolution to each representation block. By independence the phase mean factors. Telescoping the product against its conjugate bounds $|\operatorname{Im}\prod_j\phi_j|$ by $\sum_j |\operatorname{Im}\phi_j|$. For every unit $u$ the function $u\cdot p$ has second norm $1/\sqrt3$ and first norm $1/2$. Thus with $r=4\beta/(4\beta+1)$,
$$
    q_m(\beta)\le 4r^{4b_m}\min(1/2,4t/\sqrt3)^4
          \le (1024/9)r^{8\ell+4b_m}.                              \tag{3}
$$
This calculation uses fresh integration variables for the spherical representation, with all the shared links kept in their actual words.

The estimate passes to the Perron cylinder by the finite-support limit. At level $q>0$ it forces $t\ge t_q>0$. Since $t\le\exp(-2\ell/(4\beta+1))$, this proves the lower side of (1). More explicitly (3) gives $\liminf\beta_m/m\ge\rho/[4\log(1024/(9q))]$. A radial scalar such as a function of $|X|$ has no general zero Haar mean. The argument needs the equivariant vector structure inside the paired mark.

## The opposite endpoint

Fix any $\delta>0$ and take $\beta=\delta m^{2.998}$. Use the comparison scale $m'=2^{-k}m$ for a fixed nonnegative integer $k$ so that $(m')^{1.499}\le\sqrt\beta$, with the upper inequality of WM39 automatic. All scaled supports still have fixed size, with constants allowed to depend on $\delta$. In the common spacetime frame reach the second root of each paired scalar via its **actual bridge**, and the first root from any common reference by a fixed coordinate trunk. This exactly preserves the dot product by equivariance. Every path still has $O(\log m')$ runs. The coefficients $m\nabla_3^3\varphi$ are $O((m')^{-2})$ and smooth rescalings of the profiles in WM39, up to $O_\delta((m')^{-3})$ per site. The latter error tends to zero in second norm by PC39. The covariance is unchanged by the common change of units because the multiplier is homogeneous of degree zero and the four-dimensional second-norm dilation has amplitude exponent two.

This works on each fixed reflected list with convergent rescaled shifts. Couple the finitely many shift averages to rounded continuous uniform variables and pass by bounded convergence. Thus $q_m(\delta m^{2.998})\to q_*>q$ by the Wick comparison in MC35 §4. Continuity and (2) force the first crossing below $\delta m^{2.998}$ eventually. Now send $\delta$ down to zero. No monotonicity is used. This does not place those crossings in a regime where WM39 applies, and no bound here ensures fixed-interval contraction over long waits.

**Sources and checks.** Reused the MC35 and BL27 source searches. Read Sourav Chatterjee, [§12, Lemmas 12.2–3](https://arxiv.org/pdf/2006.16229), in particular conditioning on a straight side before multiplying matrix norms at fixed coupling. BL27 provides the separate all-degree estimate with its dependence on $\beta$. Also followed Barry Simon and Laurence G. Yaffe, [Rigorous perimeter law upper bound on Wilson loops](https://doi.org/10.1016/0370-2693(82)90815-2), pp. 146–147 around (11)–(14), via the imperfect [scan and OCR](https://citeseerx.ist.psu.edu/document?doi=0e299f8ac9bfde25f669ee60233a97bb0e5f1bf6&repid=rep1&type=pdf). Their symmetry step uses agreement under different orders of infinite-volume limits. We take a specified Perron order and import no such premise. The [finite check](arms39.py) and [log](ARMS39.txt) test ray selection, symmetry and the parity sum. The next obligation is a Wilson comparison at a growing box size with $\sqrt\beta$ below the WM39 threshold, or a direct low-frequency test on this new sequence. Preserving a nonzero reflected norm alone leaves both physical outcomes possible.

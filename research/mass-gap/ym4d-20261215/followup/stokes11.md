# Dyadic Stokes bound for a smooth test in a common color frame

OpenAI Codex adversarial worker, 15 December 2026. This Wilson estimate uses the rectangular bound (W10.6) and the hierarchical paths of [ward10](ward10.md). There is no seed assumption. The argument keeps the cancellations in an aligned planar sum before comparing its absolute size.

Use an isotropic periodic lattice of side $L$, $\beta\ge2$, with $L$ even and sufficiently large, $L\ge\log\beta$. In an embedded dyadic cube of sites of side $B<L/2$, take the common paths of ward10. In each generation the path to a child corner uses coordinate blocks from the parent lower corner in fixed order. Write $G_x$ for the path product to $x$, and $F_{ij}(x)=\sqrt\beta\,\operatorname{Im}(G_x U_{ij}(x)G_x^{-1})$ for the transported face field, $i<j$. All estimates hold for **each** fixed offset of the grid. The basepoints of the plaquettes, not necessarily all four of their vertices, must be in the cube.

Let $1\le m\le B$. Suppose a scalar test $q$ is supported on basepoints in any box of radius $m$ inside this cube, with
$$
           |q|\le m^{-4},\qquad |\nabla_i q|,|\nabla_j q|\le m^{-5}
$$
on neighboring sites of the cube, allowing zeros off the support. Then
$$
 \left\|\sum_x q(x)F_{ij}(x)\right\|_2
    \le C\left(\frac{\log(2m)}{m}+
                \frac{m\sqrt{\log(2m)}}{\sqrt\beta}\right).       \tag{S11.1}
$$
The norm is over the Wilson field. Bounded constant factors on the hypotheses multiply the conclusion. The same bound holds for deterministic color projections and sums over the six orientations up to absolute constants.

## Elementary face moments

Here are details of the four directional replications of [the slab note](slab.md) to specify the dependence on moment order. With $D_p=1-\operatorname{Re}U_p$, multiply the Wilson integrand by $\exp(\beta D_p/2)$. For any subset of coordinates already replicated the insertion is the product over all translations of this factor in just those coordinates. In a new direction all marked faces are still in a single time step or all on one boundary slice. In the step case the corresponding temporal crossing couplings have been reduced to $\beta/2$, with the appropriate constant factors, only on those links. The resulting one-step transfer $\widetilde T$ is positive by the exponential inner-product expansion on each link and the commuting gauge projection, since those couplings are nonnegative. In the slice case use $\widetilde T=T^{1/2} M T^{1/2}$ for the positive slice multiplier $M$, with $T$ the raw ordinary transfer. In either case the unnormalized reading is $\operatorname{Tr} T^{L-1}\widetilde T$. Trace Hölder bounds its ratio to $Z$ by $(\operatorname{Tr}\widetilde T^L/Z)^{1/L}$. This last trace is the integral with the factors repeated in the new direction. The inequality also follows by summing in the two spectral bases and applying scalar Hölder with the squared basis overlaps. Iterating over four axes,
$$
       \mathbb E e^{\beta D_p/2}\le[Z(\beta/2)/Z(\beta)]^{1/L^4}\le C
$$
by the full partition bounds in the proof of (W10.2). The last inequality uses $L\ge\log\beta$. Therefore for every $p'\ge2$
$$
                 \|1-U_p\|_{p'}\le C\sqrt{p'/\beta}.             \tag{S11.2}
$$
Indeed $|1-U_p|^2=2D_p$ and $t^{p'/2}e^{-t}\le(p'/(2e))^{p'/2}$ for $t\ge0$.

## Aligned squares

At fixed transverse coordinates consider a planar dyadic square $S$ of side $s$ in directions $i,j$. Thus it consists of the basepoints in a planar section of a side-$s$ cell. Let $U_S$ be its boundary product oriented like its plaquettes and based at its lower corner $x_S$, and set $H_S=G_{x_S}U_S G_{x_S}^{-1}$. By (W10.6),
$$
                       \|1-H_S\|_2\le Cs/\sqrt\beta .
$$
This follows for large $\beta$, and the elementary bound by two suffices on any bounded coupling interval. The same inequality holds for the following discrepancy loops. To compare a child $S'$ with $S$, the direct frame at $x_{S'}$ and the frame through $x_S$ followed by at most two sides of child length share the path to the four-dimensional cell corner of $S$. After canceling this common prefix up to conjugation, the resulting loop has a list of coordinate segments of lengths $a_l$ satisfying
$$
              \sum_l \sqrt{a_l}\le C\sqrt{s},\qquad \sum_l a_l\le Cs.
$$
This uses the geometric decrease of segment lengths on the two remaining paths, including motion in transverse coordinates. Sorting by axis uses each pair of segments at most once. Exchanging two perpendicular segments has $L^2$ cost at most $C\sqrt{a_l a_h/\beta}$ by (W10.6) and $L^{p'}$ cost at most $C a_l a_h \sqrt{p'/\beta}$ by elementary swaps and (S11.2). Inversions and conjugations preserve the pointwise norm of the difference from identity. Thus for any such loop or child boundary $W$,
$$
  \|1-W\|_2\le Cs/\sqrt\beta,\qquad
  \|1-W\|_{p'}\le Cs^2\sqrt{p'/\beta}.
$$
Interpolate to exponent four with $p'=8+4\log(2s)$. The exponent on the second estimate is $p'/(2(p'-2))=1/2+1/(p'-2)$. Consequently
$$
                   \|1-W\|_4\le
         Cs^{3/2}(\log(2s))^{1/4}/\sqrt\beta.                   \tag{S11.3}
$$

Name the children in planar order $A,B',C',D'$ from bottom left, bottom right, top left, top right. Transport their boundaries to the parent lower corner using respectively the empty path, one step right, one step up, and right then up, in units of the child side. The product in order $B',D',A,C'$ is exactly the parent boundary by cancellation. Conjugate by $G_{x_S}$. Replacing the imaginary part of this product by the sum of the four imaginary parts costs at most the sum of pairwise products of the boundary deviations in norm by telescoping. Replacing each transported boundary by the corresponding $H_{S'}$ costs at most twice its deviation times that of its discrepancy loop, by expanding the conjugation on the deviation alone. Thus for
$$
     E(s)=\sup_S\left\|\sum_{x\in S}F_{ij}(x)
                    -\sqrt\beta\,\operatorname{Im}H_S\right\|_2
$$
we have $E(1)=0$ and by (S11.3) and Cauchy–Schwarz,
$$
       E(s)\le4E(s/2)+Cs^3\sqrt{\log(2s)}/\sqrt\beta .
$$
The sum over generations has ratio at most $1/2$. Therefore
$$
       \left\|\sum_{x\in S}F_{ij}(x)\right\|_2
                 \le C(s+s^3\sqrt{\log(2s)}/\sqrt\beta).          \tag{S11.4}
$$

## Smooth weights at any location

Let $s_0$ be the largest dyadic size at most $m$. In each plane replace $q$ by its means on aligned squares of size $s_0$ and add the differences of successive child and parent means down to singletons. At each dyadic size $s\le s_0$ the coefficients are bounded by $Cs m^{-5}$, including at $s_0$ itself. At most $C(m/s)^2$ squares occur per plane since only parents meeting the support are needed. There are $O(m^2)$ planes. By (S11.4) the entire size-$s$ contribution in $L^2$ is at most
$$
 C m^2(m/s)^2 s m^{-5}(s+s^3\sqrt{\log(2s)}/\sqrt\beta)
        = C m^{-1}(1+s^2\sqrt{\log(2s)}/\sqrt\beta).
$$
Summing proves (S11.1) without any estimate on a larger containing cell. For tests only on a single plane the corresponding result with normalization $m^{-2}$ and first differences $m^{-3}$ is identical by the same proof.

[Finite diagnostics](stokes11.py) test the order of the child loops as free words, the geometric loss in the dyadic sum and reconstruction at displaced supports. This estimate alone supplies no matched signal or lower spectral edge. It relies on summing signed fields on squares before estimating their norm. Taking absolute values inside the planar sum would lose this gain.

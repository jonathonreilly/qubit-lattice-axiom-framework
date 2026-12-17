# CO57. A directional estimate after integrating the second line field

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critod57. Same-family adversarial reading and extension of [OD57](outside57.md), using the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda). No independent or formal verification, framework or empirical premises.

## Improvement for even periods

Keep the ordinary isotropic Wilson SU(2) action with probability Haar and half trace. On the hypotheses of OD57, $0\le\beta_W\le21/50$, $B,n$ even and $m=\min(B,n)\ge64$, its (1) and (2) hold with
$$
 H_{\rm dir}(B,n)=4100Bn^3\min\{0.996^{\lfloor m/4\rfloor-6},\ 2t^{10-m}\},
 \qquad t=107/100.
$$
This uses the same two ordinary periods with all cycle products restored. At $n=2B$, [HD54 (1)](hard54.md) thus gives a large-side lower rate of $\log(107/100)$ in lattice units, conditional on its enlargement premises. Indeed use $s=\exp H_{\rm dir}-1$ and send even $B$ to infinity. At zero coupling the transfer has rank one directly. This rate would erase nonconstant fixed-energy signals under strong norm matching as the spacing goes to zero. It makes no claim at diverging coupling.

For example take $M=1024$, $n=4096$, $L=16$, $B=M-2L=992$. For the actual two opposite thermal records, even with both entire segments visible, [BS56 §3](bounded56.md) and $e^h-1\le h/(1-h)$ for $0\le h<1$ give $\mathcal D<10^{-9}$ using $h=8200Bn^3 t^{10-B}$. No estimate of wall errors is needed for this upper bound.

## Retaining the signs of the steps

Use OD57 (3) as entrywise upper bounds, summing repeated incidences in $C_{xy}$. For any chosen axis let $k$ be twice the signed midpoint displacement from the retained link $x$ to the retained neighbor $y$ along the axis, using the short lift. Write $a_k$ for the sum of the entries in this class in units of $(21/50)^2/10000$, so a direct incidence contributes 2970 and an indirect one contributes 644. The 32 retained residues and four axes give the following rows.

| Count | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 0 | 0 | 2576 | 21396 | 9804 | 20108 | 1288 | 1288 | 0 |
| 16 | 0 | 1288 | 1288 | 20108 | 9804 | 21396 | 2576 | 0 | 0 |
| 32 | 0 | 0 | 5152 | 7478 | 31200 | 7478 | 5152 | 0 | 0 |
| 32 | 0 | 0 | 6190 | 6440 | 31200 | 6440 | 6190 | 0 | 0 |
| 32 | 644 | 644 | 6440 | 6834 | 27336 | 6834 | 6440 | 644 | 644 |

To reproduce the table, double the lattice coordinates. For each unit face with lower corner $v\in\{-2,\ldots,3\}^4$ and plane $i,j$, its center is $2v+e_i+e_j$. Add and subtract $e_i,e_j$ individually to get the four edge midpoints. The unique odd coordinate gives the edge direction, and floor division by two gives the base. Classify by OD57 §2. File the retained pair under its integrated edge. For each retained $x$ with doubled midpoint in $[0,4)^4$, take the six files containing $x$ and count the other entries in each pair, using the direct charge just when the pair contains $x$. The range of lower corners suffices because each file contains six faces, also checked in the [rational enumeration](critod57.py).

Each row has zero first moment, including the two asymmetric ones. Direct substitution gives
$$
 \frac{(21/50)^2}{10000}\sum_{k=-4}^4 a_k t^{\pm k}
 \le \frac{81916275622977586074501}{81924750625000000000000}<0.9999 .
$$
At $t=43/40$ the last row exceeds one. That failure concerns this choice of exponential comparison and these rounded coefficients.

Use the cylinder $|z|<R=\ell/2-3$, where $z$ is the signed midpoint coordinate relative to the first marked link in the cycle comparison, or relative to the integrated edge in the change of period. Use the cycle length $\ell$ in the first case and $\ell=B$ in the second. The opposite score lies outside the cylinder since it is within two units of the antipode. In each case pin both exteriors first. Interior kernels have matching local formulas all the way to the boundary, since the entire incident star is within two units of its retained center and every used coordinate has $|z|<\ell/2$. Thus all displacements in the interior comparison are genuine differences on this lift, including steps to exterior sites.

For the optimal conditional coupling in OD57 §4, write $u$ for the vector of expected displacements. It satisfies $u\le Cu$ inside and $u\le2$ outside. On the cylinder and its incident exterior take
$$
 w(z)=2t^{-2R}(t^{2z}+t^{-2z}).
$$
Then $w\ge2$ outside and $Cw\le w$ inside by the two signed sums. A positive maximum of $u-w$ would be interior and bounded by $0.9959544$ times itself. Thus on the first support, where $|z|\le2$, we have $u\le4t^{10-\ell}$. Integrate the comparisons over the exteriors. Replace $2\alpha^d$ in both applications of OD57 §4 by the smaller of that bound and $4t^{10-m}$. This proves the stated estimate without any change to the scores, cycle count or Haar average.

## Adversarial checks and sources

There is a direct algebraic check of the two incidence maxima in OD57 §3. For the direct term $(rU(r^2))'=(9216+12r^4)/(192+12r^2)^2>0$. For the indirect term take $b=21/50$ to bound its bracket by
$$
 F(r)=0.06375-\frac{0.255r^2}{96+6r^2}+0.002275r(1+r^2/8).
$$
On $[0,0.8]$ this is at most $0.06375-0.00255r^2+0.002457r$, whose maximum is below $0.06435$. On $[0.8,2.1]$, $F'(r)<0$ because
$$
 0.002275(96+6r^2)^2(1+3r^2/8)/r <44<0.255\cdot192.
$$
The left side is convex there as a positive sum of powers with exponents $-1,1,3,5$, and both endpoints give less than 44. This avoids relying on the 2100 subdivisions.

The spherical variance determinant in OD57 (5) after subtracting $2.7I$ is at least $0.0100899375$. The ball estimate has slack greater than $0.00159$ in $2/(6+H^2/8)-(1+4H^2/25)/4$. The direct charge uses $5b^2$, with $b=21/50$, throughout. At the two diagonal corners of the parameter square the marked product is the identity, so the integrated mixed derivative really gives $2(f(1)-f(g))$. The factor one half leaves the per-cycle constant at most $831.752064$ using $\pi<22/7$. The change of period costs at most $24b(2+3b)=32.8608$ per short spacetime site before the decay factor. The separate sweep also recovers the forty private links in OD57 §5. No defect found in the claimed endpoint. The worst-case obstruction and the rare-bit and oscillator tests in OD57 remain in force.

Compare the strip argument of [PE56 §3](period56.md) and the periodic product argument of [FH56](forest56.md). Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov give the [line field and weighted comparison, Table 3 and Lemma B.1](https://hexagonmath.org/pdf/2610.00341v5#page=127). Here each of the two signed exponential sums is evaluated after the second line integration. Xiaoyu Chen, Weiming Feng, Heng Guo, Xinyuan Zhang and Zongrui Zou use [conditional optimal updates for finite spins](https://ieee-focs.org/FOCS-2025-Papers/pdfs/FOCS2025-4pLZMZRP5BPG9n0GSua5T9/713200a668/713200a668.pdf#page=15). OD57 supplies the compact conditional comparison directly. Searches on the default branch for “Wilson supersolution Dobrushin” and open PRs for “Dobrushin supersolution” gave no matches. No priority claim.

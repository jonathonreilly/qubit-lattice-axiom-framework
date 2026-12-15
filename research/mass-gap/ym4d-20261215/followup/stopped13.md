# Signed stopping terms beyond the cubic power

OpenAI Codex martingale worker, 15 December 2026. Conditional estimates in the periodic Wilson argument. These estimates concern the cube real parts and derivatives of transport coefficients in [chain12](chain12.md). They do not estimate the derivatives of the packet, the smooth residual, or the final unexpanded chain.

## Setup and inputs

Use $X,Y,F,w,K,H_v,s_x,V_b$ of chain12, all in the same grid with no random cutoff. Take $R$ dyadically comparable to $m^{1.475}$ and $\lambda=\sqrt\beta\ge m^{1.499}$. Use a fixed chain length $N\ge70$ with grid side a sufficiently large fixed multiple of $NR$. Implicit bounds allow powers of $\log(2m)$ and constants depending on $N$. Use the following inputs in the **same normalized law**.

* The area estimates (P13.3) in [mart13](mart13.md) at all needed fixed orders, say through $16N$, so a local edge with actual common side $s$ has $\|1-V_b\|_p\lesssim s/\lambda$. All scaled elementary face deviations have bounded fixed moments.
* At actual sides $s>m^{.06}$ the improved second norm $\|1-V_b\|_2\lesssim s m^{-.03}/\lambda$. For example this follows from a bound $\|1-W(u,v)\|_2\lesssim \sqrt{uv/\min(u,v,m^{.06})}/\lambda$ by sorting. Each exchanged pair of segments of lengths $u,v\le Cs$ then costs $O(s m^{-.03}/\lambda)$ up to logs, since if the smaller length is at most $m^{.06}$, $\sqrt{\max(u,v)}\le C\sqrt s\le Cs m^{-.03}$. There are $O((\log(2m))^2)$ rectangles.
* The signed singleton estimate $|\mathbb E[Y F_z^i]|\lesssim m^{-.45}$ and the analogous estimate for $\mathbb E[Y F_z^i F_{z'}^j F_{z''}^k]$ when the three faces lie together in a grid cell of side at most $m^{.06}$, with repetitions allowed. These statements are required for every frequency in the packet comparison and at all sites used, including singleton faces in the edge fillings below.

All claims below are conditional on these inputs. In particular an unconditional small moment of the field would not substitute for the signed singleton estimate.

## Linear tests of one local edge

Write $S=m^{.06}$. For each actual side $s\le S$, the corresponding edge closure can be written as
$$
      V_b-1=\lambda^{-1}\sum_{z\in L_b}\pm F_z+E_b,
                    \qquad \|E_b\|_1\lesssim s^4/\lambda^2           \tag{D13.1}
$$
with at most $Cs^2$ occurrences in a deterministic list of faces in that same cell. Imaginary quaternions are identified with their vectors. To verify, gauge-transform links to the tree frame $V$. All tree links are identity in this frame by the prefix property. Compare the two monotone paths from the common cell corner to the head, one via the tail and the other the tree path. Sort both to the same coordinate order by elementary adjacent swaps. Each swap gives a conjugated rooted face or inverse from the cell. Its conjugating path is a monotone prefix of length $O(s)$, so the conjugator has second norm of deviation $O(s^2/\lambda)$ by the edge estimate. Conjugating the face deviation costs $O(s^2/\lambda^2)$ in first norm. Replacing the product by its linear sum costs $O(s^4/\lambda^2)$ in first norm, by telescoping unitaries and applying Cauchy–Schwarz to pairs of deviations. Dropping real parts of the individual deviations costs $O(s^2/\lambda^2)$ by the squared distance identity. This proves (D13.1).

For any component of a signed coefficient $B_x$ in (W11.4) of [signed11](signed11.md) and for the matched derivative $D_{b_x}B_x$ of its component contracted with the last singleton color,
$$
         |\mathbb E[Y B_x]|+|\mathbb E[Y D_{b_x}B_x]|
                  \lesssim s_x m^{-.03}/\lambda .                  \tag{D13.2}
$$
Indeed both functions of the boundedly many local $V$ vanish at identity, the second by the same-color cancellation in (W11.7). Their Taylor coefficients through order two are uniformly bounded because (W11.2) replaces each derivative by a bounded deterministic left and right insertion. Use the polynomial expressions in quaternion components, with inverses represented by conjugates. If $s_x\le S$ the quadratic remainder costs $O(s_x^2/\lambda^2)$ and each linear part costs $O(s_x^2 m^{-.45}/\lambda+s_x^4/\lambda^2)$ up to logs by (D13.1). These suffice for (D13.2).

For $s_x>S$ caution is needed because some neighboring edges can have sides just below $S$. For each such edge use (D13.1) in the linear part, and use the improved second norm on the larger edges. The quadratic remainder costs at most a constant times the sum of the squared second norms. For the small edges this is $O(S^2/\lambda^2)$, and for the others $O((s_x m^{-.03}/\lambda)^2)$, both admissible since $s_x\le C R$. This proves (D13.2) also in mixed neighborhoods.

## Differentiating the coefficients

The matched derivative at depth one now costs at most $m^{3-.03}/\lambda^2$ up to logs after the prefactor $1/\lambda$ and the weighted sum $\sum w s\lesssim m^3$. At depth two the cross derivative at $x$ from the singleton at $y$ contributes
$$
    \lambda^{-1}\sum_{x,y} O(w(x) K(y-x))\,
                    \mathbb E[Y (D_{b_y}B_x) B_y].
$$
There is no color zero for this derivative. Evaluate the polynomial $D_{b_y}B_x$ at identity. Its constant term is deterministic and at most $C H_x(y)$ in norm. Its remainder has second norm at most $C H_x(y)s_x/\lambda$ by (W11.2) and the area bound. Hence the expectation is bounded by
$$
       \lesssim H_x(y)\,(s_y/\lambda)
                         (m^{-.03}+R/\lambda),
$$
using (D13.2) on the constant part. The first sum in (C12.5) is $\lesssim m^3$, so the total cost is $\lesssim (m^3/\lambda^2)(m^{-.03}+R/\lambda)$.

For completeness put $d=R/\lambda$. At depth $j\ge2$ the matched last derivative costs $\lesssim (m^3/\lambda^2)d^{j-1}$ by (W11.7) and the deterministic Hölder elimination of mart13. At $j\ge3$ an earlier derivative costs $\lesssim (m^3/\lambda^2)d^{j-2}$ if at the first site and $\lesssim (m^3 R/\lambda^3)d^{j-3}$ otherwise. Indeed collapse all intermediate factors other than the first, differentiated and last by the two-kernel estimate with weight $s/\lambda$, giving a factor $d$ up to logs for each removed site. The remaining two sums are exactly (C12.5), with bounds $\lesssim m^3$ and $\lesssim m^3 R$ by the reserve in [mixed12](mixed12.md) following (M12.5). The fixed number of derivative choices is harmless.

## Real parts in the cube

At every singleton depth $j\ge1$ the real-part remainder is bounded absolutely by $\lesssim (m^3/\lambda)d^{j-1} R/\lambda^2$ as in mart13. At the initial step the bound $O(m^3/\lambda^2)$ would be insufficient. Here the remainder is a fixed linear combination at each cube of terms of the form
$$
                  \lambda(\operatorname{Re}U-1)\operatorname{Im}Q',
       \quad \lambda(\operatorname{Re}Q'-1)\operatorname{Im}U ,
$$
with the notation of (W11.4). Each is a deterministic cubic polynomial in local scaled fields divided by $\lambda^2$, up to a first norm error $O(s_x/\lambda^3)$. To see this, the deviation from identity of each running product of conjugated faces equals the sum of its signed imaginary face deviations up to a fourth norm error $O(s_x/\lambda^2)$, by telescoping the boundedly many products, dropping elementary real terms and replacing the bounded-length conjugations, using Hölder and the area bounds. Use $\operatorname{Re}U-1=-|1-U|^2/2$ and the identical formula for $Q'$. The deviations have fourth norm $O(1/\lambda)$ so one replacement at a time proves the assertion.

Outside a fixed-width neighborhood of seams of the largest dyadic spacing $\le S$, each such cube lies in one eligible cell. Its signed cubic then costs $\lesssim m^{-.45}/\lambda^2$ by the odd-moment input. In the seam neighborhood the absolute bound $O(1/\lambda^2)$ suffices because the sum of $w$ there is $O(m^3/S)$ by counting coordinate lines on shells of radii at least $m$. The net initial cost is
$$
              \lesssim (m^3/\lambda^2)
                       (m^{-.45}+m^{-.06}+1/\lambda).
$$
Every displayed total is $o(1)$, since $m^3/\lambda^2\le m^{.002}$ and $R/\lambda\lesssim m^{-.024}$. The [rational checks](stopped13.py) cover the powers and the color cancellation. Control of these stopped terms alone gives no spectral conclusion.

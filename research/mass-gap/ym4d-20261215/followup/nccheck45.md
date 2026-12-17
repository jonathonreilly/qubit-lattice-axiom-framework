# NS45. A larger whitening range and successive returns to the true tree

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, nccheck45. Same-family adversarial argument, conditional on the indicated Wilson estimates. I used the [pushed digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md), [sources44](sources44.md) and drafts [NC45](crcheck45.md), [CR45](critic45.md), [MW45](matching45.md), [MP45](mwcheck45.md) with SHA-256 prefixes ea940b8fed18, 73a68ec607d2, 946faf1acc33, dfd75467fd9f. Reused their search records. No new external theorem, independent review or formal standing.

## 1. Separate the two scaling costs

Use the stationary ordinary SU(2) Wilson law, actual Perron normalization, lists, signed trees, exterior, time buffers and survival conditions of NC45 §1 and CR45 §1 without changes. In particular $\lambda=\sqrt\beta$, $0<\delta<1/100$, dyadic $r\to\infty$, $r\le\lambda^{13/12-\delta}$ and even spatial side $n$ with $n/r\to\infty$. In NC45 (1) one may use
$$
           V\ge c\lambda^{-2a}I,\qquad 0\le a<9\delta/8.             \tag{1}
$$
Apply this to the entire stack read jointly in one half. Section 2 below gives a further conditional enlargement.

Put $A=\lambda^a$. After whitening the individual coefficients cost $O(A/r^2)$ and the projected norm stays bounded. Use NC45 §2 at exactly this $A$. In particular the backward difference of the negative ray sum starts with the $k=0$ term, while the positive primitive starts at $k=1$ with a minus. This gives the same $u_i$ in either longitudinal derivative. On intersecting slabs the two axes are distinct, so the outward ray on one stays inside both. Telescoping the mismatch from infinity then uses only the curl error independent of $A$. The common cutoff commutators are therefore $O(D^{-4}r^{-2})$ uniformly, with the $O(1)$ lattice margins there. Use the ordinary first moment at side $Dr$ for the resulting $O(D^{-2})$ error, taking the cutoff limit first at each fixed $D$.

The integration by parts in [MW44 (2)](matching44.md) uses a **bounded** multiplier on the original mark. Its polynomial first derivative is allowed. On dividing both the score row and marked rows by $A$, restoration costs $A$ on all value substitutions in the score, including the tree changes and the undifferentiated frame errors. Only a derivative on the marked rows brings a second $A$, by the chain rule. Thus the rank estimate may charge $A^2$ on all velocity errors. The determinant cutoff for the raw Jacobian still has polynomial cost and the Stein derivative still costs logarithms by CR45 §4. No derivative of a discontinuous selection is taken.

Here are upper powers of $\lambda$ including restoration, ignoring fixed logarithms. Below $\lambda^{9/10}$ the elementary and intermediate bounds of NC45 §3 give $-1/5+2a$. Through $\lambda^{37/36-\delta}$, CR45 (8) gives $-19\delta/8+2a$ and $-1/36-15\delta/4+2a$. For $r\ge\lambda$ use CR45 §7 with the MW45 parameters.

| Source | First power | Second power |
|---|---:|---:|
| MW45 (9) on the score | $-21\delta/8+a$ | $-9\delta/8+a$ |
| MW45 (13) on the score | $-3\delta+a$ | $-21\delta/8+a$ |
| Actual derivatives and frames | $-1/4-9\delta/4+2a$ | $-1/12-11\delta/8+2a$ |

All are strictly negative. The term $NM^{9/10}/\lambda$ of MW45 (15) is absent because CR45 §3 differentiates the original cell readings and never replaces the multiplier. Using the substituted multiplier would invalidate this power count. These estimates prove the averaged conditional variation assertion via NC45 §3.

For reflection the scaled currents $r^{-1}d^*w$ of NC45 §4 tested at lattice points divided by $r$ are uniformly bounded against the scaled gradient norm, without any power of $A$. In particular the mixed difference test there costs $r^{-2}$ times the counting norm over $O(r^8)$ pairs, hence at most a constant times the supremum of the rescaled mixed difference. The separated Green convergence thus survives this change of $A$. For a null joint combination its Gaussian field part must vanish as a distribution. The two disjoint current supports force each current separately to vanish. The independent noise terms must vanish separately too, contradicting either nonzero marginal coefficient vector after whitening. The joint list therefore has uniformly positive comparison covariance along the extracted subsequence. The preceding estimates apply with bounded projected norms also to that list. The product-density approximation of NC45 §4 then gives the compact singlet, and [LE44 §§3–4](localedge44.md) gives the limiting $C_K E^8$ upper bound, the survivor powers and CR45 (2). No lower bound on a first nonzero spectral coefficient was used.

## 2. A refinement by successive dyadic cells

On the same inputs one can take **$a<3\delta$** in (1), and **$a<4\delta$** using also MP45 (1). This changes the return estimate, keeping the same physical window.

Choose a sufficiently small fixed $\epsilon>0$ with $4\epsilon<\delta$. Use the local MW45 parameters with slack $4\epsilon$, so $M\asymp\lambda^{5/6-\epsilon}$, $\zeta=\epsilon$, $N=r/M$. For $r\ge\lambda$ let $L$ be the largest dyadic side at most $\lambda$. With the fixed lift constants of MW45, for unit arrays $|w|\le C_D/r^2$ the following replaces MW45 (9), up to logarithms:
$$
 \mathbb E|\langle w,F^T-\widehat F\rangle|
 \lesssim_D
 (r/L)^2\lambda^\epsilon N\sqrt M/\lambda
       +N^3(L/M)/\lambda+\lambda^\epsilon N^2\sqrt M/\lambda.        \tag{2}
$$
For signed faces match their linear base in $\widehat F$ as in CR45 §7. All true cells down to $M$ have first norm $O_D((s/r)^2)$ at side $s\le L$ by [SHL44](shell44.md), [EH44 §2](exterior44.md) and CR45 §3's signed tree change at that side. These estimates use only the earlier window. They hold uniformly by extraction along any choice $M\le s\le L$. Common incoming rotations drop in vector norm. A true $M$-cell also has second norm $O_{\log,D}(N^{-2})$ by CR45 (3), including omissions.

For each actual cell corner $c$ choose a grid point $p_c$ at distance $O(M)$ and a short rectilinear connector $H_c$ from $p_c$ to $c$. At side $s$ replace the prefix to each such corner by $X_{p_c}H_c$ of MW45 §3 and leave the entire actual suffix. Extend dyadic ancestors by a cancelling reverse trunk if needed. At $L$ the initial change costs the first term of (2) exactly as in MW45 §4. The comparison uses the simultaneous high-probability path estimate there at loss $\lambda^\epsilon$ against a first moment. Choose its failure exponent larger than all polynomial costs, including the union over rectangles in the lift. On the exceptional set use the absolute deterministic bound on the packet uniform in the weights.

Compare these expressions at successive sides $2s,s$ for $M\le s<L$. For a parent corner $c$ and child corner $d$, continue $X_{p_c}$ to $p_d$ by $O(s/M)$ coarse steps in coordinate order with product $U$. Insert $X_{p_c}U H_d$ between $X_{p_d}H_d$ and $X_{p_c}H_c$ followed by the actual path from $c$ to $d$.

* The discrepancy $X_{p_d}-X_{p_c}U$ costs $O_{\log,D}((s/M)N/\lambda)$ in second norm by MW45 (6) including reverse steps. Use Cauchy against the unrotated child packet. Its second norm by summing its actual $M$-cells is at most $O_{\log,D}((s/M)^4 N^{-2})$. Summing over $O_D((r/s)^4)$ children costs $O_{\log,D}(N^3(s/M)/\lambda)$.
* In the other difference $X_{p_c}$ is a common contraction. Straighten each step of $U$ separately as in MW45 §4, concatenate straight runs and compare the resulting path with the parent connector and actual run to the child inside a box of side $O(s)$. The simultaneous high-probability cost is $O_{\log,D}(\lambda^\epsilon((s/M)\sqrt M+\sqrt s)/\lambda)$. Now use the child **first** norm. Summed over children this costs $O_{\log,D}(\lambda^\epsilon N^2\sqrt M/(\lambda(s/M)))$. Exceptional costs are negligible by the same path estimates and the deterministic polynomial bound on the packet.

The two geometric sums are controlled respectively by the largest and smallest scale. The last substitution on intersections of actual and auxiliary $M$-cells is unchanged from MW45 §4 and CR45 §7, costing $O_{\log,D}(N^2\sqrt M/\lambda)$. This proves (2) without a second-moment assumption on a normalized full side-$L$ packet.

At the upper endpoint the three powers in (2) before restoration are
$$
 -1/6-3\delta+3\epsilon/2,\qquad
 -1/12-3\delta+4\epsilon,\qquad
 -1/12-2\delta+5\epsilon/2.
$$
Add $a$ to each. The remaining score costs MW45 (13) have powers $-4\delta+4\epsilon+a$ and $-3\delta+3\epsilon/2+a$. With MP45 §4 only the former remains. The actual derivative and frame costs have powers $-1/4-3\delta+3\epsilon+2a$ and $-1/12-2\delta+5\epsilon/2+2a$. All are negative for sufficiently small $\epsilon$ in the respective stated ranges. For $r\le\lambda$ use CR45 (8) above $\lambda^{9/10}$, giving $-1/12+5\epsilon/2+2a$ and $-1/6+5\epsilon+2a$, both negative since $8\delta<1/12$. The smaller regimes still cost at most $-1/5+2a$. This proves the refinement by §1.

[Exact controls](nccheck45.py) test the scale sums and exponent endpoints, including a failed single intermediate scale. They do not establish the Wilson estimates. The $N^4/\lambda$ score cost from the strip still reaches order one at $13/12$ without slack. A next step is to control the signed strip sum before taking absolute values. Exact null currents, charged sectors and the positive stationary crossing remain outside these conclusions.

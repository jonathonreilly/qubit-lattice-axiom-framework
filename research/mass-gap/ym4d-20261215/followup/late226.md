# LD226. A delayed pin for the actual one-step information

27 December 2026 UTC. Same-family working estimate on the infinite-law hypotheses of [OL222 (6)](link222.md#a-stronger-prefactor-from-simultaneous-face-moments), [PS224b](physical224b.md), [GT226 (1)](gram226.md) and [SH170i (2)](heat170i.md). Use pure isotropic Wilson SU(2) at large $\beta$, probability Haar, stationary time and spatial limit at fixed cutoff before varying $\beta$. As in [DI222](decrease222.md), let $q_u$ be full row information per spatial site at lag $u$ in nats and $\delta_u=q_u-q_{u+1}$. This is the incoming information of [EC225](entropy225.md) in the specified limit. It is nonnegative and decreasing under the cited inputs. Keep one law throughout. Put $p=p_*$ of SH170i, $R=\lfloor\beta^{4/15}\rfloor$. For every integer $u\ge1$ we obtain
$$
 \boxed{\quad \delta_u\ \ge\
 c\,R^{-17-18/(1+p)}
        [\log(2+\beta)]^{-1/(1+p)}\exp(-Cu/R). \quad}              \tag{1}
$$
This improves the prefactor in the [PS223 information consequence](physical223.md#consequence-for-information-bounds) and its extension to this $R$. Two changes are needed. The magnetic difference now uses the full action coefficient, and a long empty interval precedes the randomization. Its cost is estimated by the original normalized heat at that length, with the volume limit first.

## 1. Prefix cost

Write $F=h_B$ for the magnetic action of BI226. Take $b=\lfloor c_*R\rfloor$ for small fixed $c_*>0$ and $a=c_1 R^{-8}$ for sufficiently small fixed $c_1>0$. The reflected vector of $F(X_0)-F(X_b)$ at its end row has spectral weight at least $a$ on $z\in[e^{-C/b},1]$. Indeed its return at $2b$ is at least $c b^{-8}$ and at $b$ at most $C b^{-8}$ by the three-point second differences in PS223. Below the stated band the former costs at most $e^{-C}$ times the latter, taking the band constant large.

Fix an integer $K\ge1$ and a delay $w=Kb$. On a spatial side-$s$ cube with volume $V$, use all interior translates $i$ of the mark, numbering $N=V-O(s^2)$. Put
$$
 D_{ik}=F_i(X_{w+kb})-F_i(X_{w+(k+1)b}),\quad 0\le k<K .
$$
Observe signs $S_{ik}$ independent conditional on the field with means $\alpha D_{ik}$. We will have $C\alpha\beta\le1$. For each layer condition its signs successively in any fixed order on that layer's prefix and the restricted starting row at time zero. Write $p_{ik}$ for those conditional means. Then
$$
 \limsup_s {1\over KN}\sum_{k,i} E p_{ik}^2
   \le C\left({q_w\over K}+b\alpha^4\right)
   \le C'\left({\log(2+\beta)\over K(Kb)^p}+b\alpha^4\right).        \tag{2}
$$
Here $\alpha^2\beta$ and $b\alpha^4\beta$ are assumed sufficiently small. The second inequality uses [QL221 (4)](likelihood221.md) and SH170i, $w\ge4$.

For the first inequality the joint divergence against independent fair signs conditional on the starting row dominates half the sum by conditional subadditivity across layers, the within-layer chain rule and Pinsker. Its excess above the unconditional divergence is the information between the start and the whole sign list. This costs at most $i_{s,w}+C_\beta(2w)s^2$ by the QL221 path divergence comparison on $[0,2w]$: add the restricted row at $w$, then bound the remaining conditional information using the comparison path cut there. In that path the two parts are independent given this row, including the new sign noises. The chain rule bounds their conditional information in the actual path by its divergence. No revealed sign in the list precedes $w$.

For the unconditional divergence use the log second moment relative to fair signs. With two independent fields it is at most
$$
 \log E\prod_{i,k}(1+\alpha^2 D_{ik}D'_{ik})
 \le \log E\exp(C b\alpha^4\sum_{ik}(D'_{ik})^2)
 \le C' b\alpha^4 K N .
$$
Hold the primed field fixed, use $1+x\le e^x$, and telescope each difference along its $b$ bonds in GT226 (1). The coefficients are $O(\alpha^2\beta)$ and the blocks have disjoint step interiors. The last inequality follows by bounded face multiplicity, the fixed finite face list of $F$, and the simultaneous square bound OL222 (5). Using the same field twice would give the wrong second moment.

The ordinary-period exponential bound GT226 (1) transfers to the translation-invariant Gibbs law for finite coefficient lists by the tiling proof of OL222 (5). In detail for the finite exponent $G$ take $k\asymp_G n^4$ disjoint, sufficiently separated translates in a side-$n$ torus with $8\mid n$. Every subset obeys GT226 with additive squared cost. Thus the log expectation of $\prod_j(1+t e^{G_j})$ in the infinite Gibbs law is bounded by $C\beta n^3+k\log(1+t e^{C\sum z^2})$ by comparison of boundary densities. Jensen below gives $k E\log(1+t e^G)$. Divide, pass to $n\to\infty$ then take the right derivative at zero. The array being transferred is fixed before this limit.

## 2. Scale and projection

Choose
$$
 \alpha^2=c_2 a/b,\qquad
 K=\left\lceil C_2\left(
           {b^{1-p}\log(2+\beta)\over a^2}
                         \right)^{1/(1+p)}\right\rceil .
$$
The sign and tilt conditions hold since $\beta=O(R^{15/4})$, $\alpha=O(R^{-9/2})$. With $c_2$ small first and $C_2$ large, the right side of (2) is below $\alpha^2a/8$. For all large sides some layer has mean squared prediction at most $\alpha^2a/4$. Denote its end time by $r$, $w<r\le2w$.

For this layer the residual $S_{ik}-p_{ik}$ has average squared projection at the whole row $r$ onto the indicated band at least $\alpha^2 a/4$. Indeed the conditional expectation of $S_{ik}$ there is the translated signed difference projected to its end row, times $\alpha$, because the auxiliary noise is independent. Use contraction on the predictors and the triangle inequality in the spatial direct sum. The ordinary-cut hypothesis propagates these row projections to the whole row $r+u$ by $P^u$. Thus the sum of squared norms at that final row is at least $N(\alpha^2a/4)e^{-Cu/b}$. By conditional Jensen the sum is at most twice the layer information with the whole final row given the restricted start. In each term condition also on the start and the prefix before applying Pinsker, then sum by the chain rule.

As in the infinite version of OL222 (6), replacing the full final row by its restriction costs $O_\beta((r+u)s^2)$ by the spatial bridge comparison conditional on both restricted pins. The restricted information is at most $i_{s,u}-i_{s,u+r}+O_\beta((r+u)s^2)$ by the path comparison cut at $r$. Indeed add the restricted row at $r$ and use the divergence bound on the residual conditional information, then subtract the start to final information. Let $s\to\infty$ first at fixed $\beta,u,K,b$. The layer can vary among finitely many choices and $q_u-q_{u+r}\le r\delta_u$. Therefore
$$
 \delta_u\ge {c\alpha^2 a\over Kb}\, e^{-Cu/b}
       \ge c\,a^{2+2/(1+p)}b^{-1-2/(1+p)}
                   [\log(2+\beta)]^{-1/(1+p)}e^{-Cu/b}.
$$
This proves (1). The same proof with no heat power and just the elementary pin budget $C\log(2+\beta)$ gives $p=0$, hence $R^{-35}/\log(2+\beta)$, still without the previous $\beta^{-4}$. No earlier time is taken to infinity at a fixed aspect.

**Decision.** This supplies a necessary information cost on the original prediction used in EC225. It cannot imply a fixed fractional decrease. The massless Gaussian site control of [225](reading225.md#a-massless-control-with-a-uniform-unweighted-coefficient-at-every-site) has $\delta_u\asymp (1+u)^{-4}$ and passes (1) for all large $R$ after constants are adjusted, while failing the physical loss. The lower also permits a common physical rate at $m\gg R$. For a summable comparison with bounded total information use the sum of $R^{-30}e^{-u/R}$ and $m^{-1}e^{-u/m}$ with the first exponential slowed by a fixed factor if needed. This is a rate comparison only. Target the remaining conditional decrease at arbitrarily late waits on logarithmic running. The unselected vacuum and total interacting match are separate. [Finite tests](late226.py), no independent or formal verification.

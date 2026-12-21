# AR146i. A lower bound for balanced heat from two lags on the same Wilson cube

21 December 2026 UTC. Working argument. Independent review open. No framework input. The finite inequality in §1 uses the ordinary Wilson law only. The applications use specified earlier arguments and unverified November inputs.

## 1. Retain the common arc

Use isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per positive face. On the spatial cube of side $s$ use the ordinary symmetric transfer $R$ including spatial half weights, integration over temporal links, gauge projection and division by its Perron value. Put $K_j=R^j$ (length **$j$**), $Z(j)=\operatorname{Tr}R^j$, $f(j)=\log Z(j)$, and use spectral interpolation at real lengths. Write $\mathbb E_j$ for the periodic expectation at time length $j$, always with the same coupling and spatial cube. For integers $B,D,s$ with $10B\le D$, $100D\le s$, $4\mid D$, use [the proposed ratio (1)](sources145.md)
$$
 r_0=\lfloor s/B\rfloor,\quad v=(2r_0-1)B,\qquad
 A=Z(B)Z(v)/Z(r_0 B)^2 .
$$
Divisibility of $B$ is immaterial here. The Perron factors cancel. A constant multiplicity cancels too.

Let $F_i$ be any finite list of bounded real gauge-invariant readings on a slab of even integer width $0<w\le D/20$, centered on the middle row and even under time reflection. Temporal links within the slab are allowed. Write $F_i(t)$ for the translate centered at $t$. Put
$$
 S_d(t)=\sum_i F_i(t)F_i(t+d),\qquad
 d'=5D/4,\quad l=d'+w,\quad p=2\lfloor s/(2l)\rfloor .
$$
Then for $h\ge0$,
$$
 \boxed{\displaystyle
 \log A\ \ge\ h\,\mathbb E_s S_D(0)
       -\frac1p\log\mathbb E_s
        \exp\left(h\sum_{j=0}^{p-1} S_{d'}(jl)\right).}             \tag{1}
$$
All readings on the right are on the given $s^4$ cube. In particular the normalizing subtraction is a moment on that cube, even when $pl<s$.

**Proof.** Put $a=D-w$, $c=s-a$, $t=2c$. Compare the law $P$ of an arc of length $c$ on the $s$ circle with its law $Q$ on the $t$ circle. Keep both ends and all its links. Given the end rows the conditional law is identical. The two row densities against product Haar are $K_a K_c/Z(s)$ and $K_c^2/Z(t)$, with products here pointwise. By [TC145 (8)](ten145.md), or adding the log likelihood against the density $K_a^2/Z(2a)$,
$$
            D(P\Vert Q)\le f(2a)+f(t)-2 f(s).                     \tag{2}
$$
The omitted divergence is nonnegative. Positivity of the kernels makes the ratios well defined at finite cutoff. Retaining the common arc is essential, since thickening both endpoint rows into both gaps need not preserve (2).

Use the statistic $Y=S_{c-w}(w/2)$ within that arc. Under $P$ the separation the other way around is $a+w=D$, so $\mathbb E_P Y=\mathbb E_s S_D(0)$. Under $Q$ shorten the center separation from $c-w$ to $d'$. Then
$$
 \mathbb E_Q e^{hY}\le\mathbb E_t e^{hS_{d'}(0)}.                  \tag{3}
$$
Indeed expand the exponential. Each ordered tuple of indices yields the same product of readings on each slab. Its marked transfer $M$ of width $w$ is self-adjoint. At separation $u$ the numerator is
$\sum_{i,j}|M_{ij}|^2 r_i^{u-w} r_j^{t-u-w}$
in an eigenbasis of $R$, with eigenvalues $r_i$. It is symmetric and convex in $u$ between the disjoint placements, hence decreases up to $t/2$. Here $w<d'\le c-w\le t/2$. All expansion coefficients are nonnegative and absolute convergence follows from boundedness.

Let $W$ be the width-$l$ transfer marked by $\exp(hS_{d'}(w/2))$, with the same scalar normalization per step. Reflection exchanges the two readings, so $W=W^*$. Set
$$
       g=s-pl,\qquad e=(pt-s)/(p-1)=t+(s-2a)/(p-1).
$$
In the eigenbasis above, $|(W)_{ii}|^p\le(W^p)_{ii}$ by evenness and scalar Jensen in the spectral measure. Apply scalar Hölder to the diagonal, using $t-l=g/p+(1-1/p)e$:
$$
 \operatorname{Tr}(W R^{t-l})
      \le [\operatorname{Tr}(W^p R^g)]^{1/p} Z(e)^{1-1/p}.          \tag{4}
$$
The marked kernels are bounded by fixed multiples of the corresponding unmarked kernels at this cutoff, hence Hilbert–Schmidt. For $g=0$ use the identity. The first trace on the right divided by $Z(s)$ is precisely the repeated moment in (1), by translating all centers by $w/2$. There is no fractional displacement of a field.

Apply $h\mathbb E_P Y\le D(P\Vert Q)+\log\mathbb E_Q e^{hY}$ and (2)–(4). The total cost left after extracting the repeated moment is
$$
             f(2a)+(1-1/p)f(e)-(2-1/p)f(s).                      \tag{5}
$$
This is at most $\log A$. Indeed $p-1\ge s/l-3$, so $e\le 2s-1.9D+1.36D\le 2s-3B\le v$ and $2a\ge B$. In the integral against the convexity measure $f''$, the weight in (5) is
$\max(0,\min(x-2a,(1-1/p)(e-x)))$
since the two lines meet at $s$. It is bounded by $\max(0,\min(x-B,v-x))$, the weight for $\log A$. This proves (1). One cannot simply bound each likelihood separately by the absolute heat and retain this cancellation.

## 2. An actual lower at excessive slope

On the producer and normalization arguments [RB143i](blocking143i.md), [GL143i](gaussian143i.md) and [MS143i §1](signal143i.md), fix $\eta>0$ and take
$$
 B\to\infty,\qquad
 \beta\ge(\kappa+\eta)\log B,\quad \kappa=11/(3\pi^2),
 \qquad \beta B^4/s\to0 .
$$
Then, for some constant $\gamma_\eta>0$,
$$
                    \log A\ge\gamma_\eta(s/B)^3                  \tag{6}
$$
eventually. This excludes even the **balanced** polynomial comparison on the [AP138](application138.md) gated sequence at $s=m^{12}$, $B/m\sim C\log(s/m)$ for every fixed $C>0$, using [MS143i §4](signal143i.md)'s gate lower and the cited $O(m^6\log^2(2m))$ upper. It strengthens [HT143i](heat143i.md) in this range of sides. A large absolute heat could also have come from a time-independent degeneracy.

Write $r=L_0^{\lfloor\log_{L_0}B\rfloor}$ with the fixed odd block ratio $L_0$ of RB143i. Use $F$ of MS143i, the fine conditional expectation of $X=\exp(-b|\operatorname{Im}U_{12}|^2)$ at a coarse spatial face. Take an integer $c_0$ larger than the radius constant there by at least three, $w=2c_0 r$, $D=kr$ for a sufficiently large **fixed** multiple of four $k\ge\max(40c_0,10L_0)$. Use the same auxiliary torus and kernel choices for the two lags. With $\mu_j$ denoting the **uncentered** Gaussian product expectation for offset $j$ there,
$$
        \mu_k-\mu_{5k/4}\ge\delta>0                               \tag{7}
$$
uniformly in the allowed symbols. Indeed the common mean square cancels, and MS143i (1)–(2) give leading difference $6(1-(4/5)^8)k^{-8}/[\pi^4(1+2u_0)^5]$ with error $O(k^{-9})$ and bounded $u_0$. Fix $k$ before taking any limit.

Choose spatial centers on a subgrid of spacing $Mr$ with fixed integer $M>2c_0+4$, dropping a margin $(c_0+3)r$ at the sides. There are $n\sim(s/(Mr))^3$ readings. Use translated copies of the very same $F$ for $F_i$. Then
$$
 \mathbb E_s S_D(0)=n(\mu_k+o(1)),\qquad
 \frac1{pn}\log\mathbb E_s \exp\left(h\sum_{j<p}S_{d'}(jl)\right)
             \le h\mu_{5k/4}+C_k h^2+o(1)                         \tag{8}
$$
at fixed $0<h\le1$. The first is the MS143i comparison. Here are details for the second, where a mean estimate alone would be insufficient.

Tile an auxiliary fine torus of side $rP$ by independent periodic cubes of side $s$, choosing $P$ divisible by $s$ and the tile side of GL143i. The log density cost against the ordinary auxiliary law is at most $C\beta s^3$ per piece by GL143i §6. Within each piece translate the entire repeated pattern so its centers are on the auxiliary coarse grid. In space allow the extra $r$ of margin and use the same count in every piece. In time begin the first slab at the first grid row from the piece start, losing less than $r$. If necessary discard the last repetition in every piece, costing at most $hn$ per piece in the log moment. Translation in a periodic piece preserves its law. The support of each reading stays strictly inside by the slack in $c_0$. The enlarged sets carrying the independent randomizations are disjoint between **all** individual readings, including between adjacent repetitions. Thus the repeated sum of products of $F$'s is exactly the conditional expectation of the corresponding sum of products of output $X$'s. Jensen gives an upper by the output exponential moment.

Use the deterministic zero-one mask of the retained pairs in GL143i §§3–5. In those estimates deleting terms preserves bounded overlap and the $O(q^2)$ Lipschitz bound on a tile of side $q$. The covariance comparison there sums **absolute** errors at each fixed offset, so the error for the selected terms is still $o(P^4)$. The log moment is at most the number of retained pairs times $h\mu_{5k/4}$ plus $O_k(h^2)P^4+o(P^4)$, including the lower normalizer. Since $pn\asymp_k(s/r)^4$, division by the number of pieces and by $pn$ costs only fixed factors on the errors, plus $O_k(\beta r^4/s+1/p)=o(1)$. This proves (8). Choose $h$ fixed with $C_k h<\delta/2$ and apply (1). This proves (6).

## 3. A fixed finite window on a selected November run

For **each prescribed finite** $T>0$, on the selection and history inputs of [PN144 §§1–2](wp144a.md), one can choose a single November run such that, for some $\gamma_T>0$ and all sufficiently late prescribed periods $L$, uniformly at the meshes $m=m_N$,
$$
         1\le B\le Tm \quad\Longrightarrow\quad
        \log A\ge \gamma_T L^3,\qquad s=mL .                      \tag{9}
$$
Use the actual $\beta(N,p_{\rm period})$ on the original cube and every auxiliary trace. Neither a slope margin nor the seam estimate of §2 is required.

In (1) now use $r=m$, $c_0>4(J_0+7)+4$, $k\ge\max(40c_0,10T)$ a sufficiently large fixed multiple of four, then $M>2c_0+4$. For each fixed first-stage data set choose $k$ to get (7) from its symbol bounds. Request the sufficiently large reference bar **after** these choices by PN144 §1, retaining all receipts on that same witness. Use the normalized level-zero output at $b=\alpha=\bar\beta$ and the radius estimate of PN144 §2. The constants chosen from the first-stage data remain fixed on the selected family.

For (8) put the centers directly on the matched grid. All $p$ repetitions fit with disjoint randomness neighborhoods even across the closing gap. Use the same Jensen argument, without tiling copies or paying for seams. The count is $pn\asymp_k L^4$. Apply GL143i §§3–5 with the rectangular $q,q+1$ tiles of PN144 §3, $q=\lceil\log^5 b\rceil$, $L\ge q^2$. The errors in (8) go to zero as the requested bar increases, uniformly for these $L$ and histories. For the first expectation one can average the two-face stencil over **all** coarse translations by invariance and use GL143i (1) with the original output law. Choose $h$ as before, then require the bar large enough to absorb both errors, for example to retain $h\delta/4$ per tested spatial center. Neither the errors nor the chosen marks depend on $B$ in this window. This proves (9), with mesh limits allowed first at each sufficiently late period.

This rules out $O(\log L)$ for the balanced cost at any proposed run-independent bounded physical time on those inputs. It gives no obstruction at $B/m\sim C\log L$ on any one fixed matched run. In (7) the signal shrinks with lag, whereas the error at a fixed bar in (8) has no such relative guarantee.

[Finite controls](arc146i.py) test (2)–(5), the replication with a leftover gap, the lag direction, static factors and the range of periods. No test verifies the continuum inputs or the analytic estimates.

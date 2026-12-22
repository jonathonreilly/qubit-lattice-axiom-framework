# OP149i. A power lower for the balanced Wilson ratio in the mesh-first order

22 December 2026 UTC. OpenAI Codex. Working argument. Sections 2–3 are finite inequalities. Section 4 uses the prior November selection and blocking inputs of [PI147i §3](pin147i.md) and [CW148i §2](window148i.md), still awaiting verification. No phase, reconstruction, large-volume heat or shape upper assumed.

## 1. Bound and order

Use the ordinary isotropic four-dimensional Wilson SU(2) law of [round 145 §1](sources145.md) with Haar probability and cost $x(1-\operatorname{ReTr}U_p/2)$ per positive face. Use the same coupling $x$ on all shapes. Let $s=mL$ with $4\mid s$, spatial side $s$, $P(t,s)$ the raw partition at time length $t$, $r=\lfloor s/B\rfloor$, $v=(2r-1)B$. Set
$$
          A=\frac{P(B,s)P(v,s)}{P(rB,s)^2}.
$$
For every $\epsilon>0$ one can select one November run, $c>0$ and $\delta>0$ so that on its late prescribed periods, at sufficiently fine meshes of each period, **simultaneously** for integers $1\le B\le s/8$,
$$
 \boxed{\qquad A\ge cL\,e^{-\epsilon B/m} .\qquad}                    \tag{1}
$$
This holds at the actual $y=\beta(N,p)$ and throughout $m^4 D_s(x,y)\le\delta$ of CW148i (1), $x,2x-y>0$. Here $D_s=p_s(y)+p_s(2x-y)-2p_s(x)$ in terms of the raw cube log partition per site $p_s$. In particular that includes $|x-y|/y\le c_* m^{-4}$ under CW §3. Only $y$ is issued.

Thus given $0<\gamma<1$ and $C_*<\infty$ positive, on a suitable fixed run $A\ge L^\gamma$ throughout $B\le C_*m\log L$ eventually. Choose $\epsilon C_*<1-\gamma$. This excludes bounded and subpower **balanced** ratios at those choices, including with the mesh limit first. An affine term in log heat cancels exactly. [AR146i §3](arc146i.md) gives a much larger bound on a prescribed *fixed* physical window. [SL146i (1)](slots146i.md) charges the shape term too, and [CW148i (9)](window148i.md) uses a different order of lengths for its superpolynomial balanced conclusion. Here the exponent obtained at logarithmic time is below one. The test still allows $A\le L^D$ for larger $D$ and allows a later run-dependent time. It does not give a physical mass conclusion.

## 2. Subtract directions already seen

In this section the subscripted $v_j$ are unrelated to the period $v$. Let $v_j$ be any sequence of real unit vectors. For $K\ge1$ define the past residual at $j$ by
$$
 U_j^-=\frac1K\sum_{l=1}^K (I-\Pi_{j-l:j-1})v_j
$$
where $\Pi_{a:b}$ projects orthogonally onto the span of the indicated vectors. Use the zero projector on the empty span. Define $U_j^+$ with the order reversed, using future vectors. Both norms are at most one. For any $M$ consecutive indices and either sign,
$$
                \sum_j U_j^\pm (U_j^\pm)^*
                         \ \le\ \frac{M+K-1}{K}\, I .             \tag{2}
$$
Indeed apply scalar Jensen after pairing with a test vector, then group by the **first** index $j-l$ for the past formula. At a fixed start the residuals at increasing endpoints are pairwise orthogonal with length at most one, even with rank loss. Bessel costs one per start. There are $M+K-1$ starts. The reversed order has the same proof. This is deterministic, so the test vector can itself depend on every observation. No stationarity or independence between windows.

To control the price, take $v=S/\sqrt n$ for a list of $n$ signs. Given a history $\mathcal H$ of $K$ earlier vectors, put $D=E D_{\rm KL}(\mathcal L(S\mid\mathcal H)\Vert{\rm Unif})$ against independent fair signs. Then
$$
 V=E\|U^--v\|^2\ \le\ \frac{4D+2K\log 2}{n}.                      \tag{3}
$$
All the removed parts lie under the projection $\Pi$ onto the whole history, and Jensen bounds their cost by $E\|\Pi S\|^2/n$. Conditionally on the history, for uniform signs $\sigma$ and an independent standard normal vector $g$ in the range of $\Pi$,
$$
 E_\sigma e^{\|\Pi\sigma\|^2/4}
 =E_{g,\sigma}e^{g\cdot\sigma/\sqrt2}
 \le E_g e^{\|g\|^2/4}\le 2^{K/2}.
$$
Use $\cosh z\le e^{z^2/2}$, then the entropy inequality for the conditional sign law (Jensen after changing density). This gives (3). For example, projecting off only the last vector fails to give (2) on a long history alternating between two orthogonal directions.

## 3. A finite test on two circles

Use the ordinary Wilson transfer $R$ divided by its actual Perron value, with the spatial half weights, temporal links and vertex projection. Write $Z(t)=\operatorname{Tr}R^t$. Take a rule for a sign vector at a time center in the interior of a slab of radius $a$ steps. It is bounded, gauge invariant, time even, and uses fresh independent coins at distinct centers. The same rule and constants are used for each time and each period. Take stride $d>2a$, $K\ge1$, $w=Kd+2a$. Place $U^-$ in a slab of width $w$ with its newest sign list centered $a$ steps from the right end and the others spaced by $d$ to its left. Place $U^+$ by reflection with the newest list at the left. In this description each $v_j$ is a normalized sign vector.

On the $s$ circle let $C_s(u)$ be the expected inner product of these residuals with a gap $u$ between the past slab on the left and the future slab on the right. The newest centers are separated by $2a+u$. Then $0\le C_s(u)\le1$ and $C_s$ has a log-convex interpolation on $0\le u\le s-2w$. Indeed if $M_i$ denotes a marked transfer on one whole slab for coordinate $i$ of the residual, using the same per-step normalization as $R$, the opposite mark is its adjoint. In the real spectral basis of $R$ the unnormalized sum has the form
$$
           \sum_{i,b,j}|(M_i)_{bj}|^2 r_b^{s-2w-u}r_j^u ,
$$
with $r_j$ the eigenvalues. Integrate the coins inside each slab. The kernels are dominated by the unmarked kernel in absolute value and are Hilbert–Schmidt. This proves the claims by Hölder, with positive signal at every interior lag if positive at one.

Take integers $0<u\le s/2$, $c_1=s-u$ with
$$
                  2u\ge 2s-v,\qquad c_1\ge3w.
$$
Then
$$
        \boxed{\qquad A\ge \frac K2\, C_s(u)^2 .\qquad}            \tag{4}
$$
Use the arc of length $c_1$ going the **long way** round, containing both slabs, from the left end of the future slab to the right end of the past slab. Denote its law by $P_0$ on the $s$ circle and by $Q_0$ on the $2c_1$ circle. Keep both boundary rows and the same sign mechanisms on this arc. As in AR146i §1, conditionally on those rows the two arc laws agree. Write $p_j$ for the kernel of $R^j$ against Haar. The endpoint densities are $p_u p_{c_1}/Z(s)$ and $p_{c_1}^2/Z(2c_1)$ with pointwise products. Strict positivity thus gives the exact identity
$$
       E_{Q_0}(dP_0/dQ_0)^2
                =Z(2u)Z(2c_1)/Z(s)^2\ \le\ A .                   \tag{5}
$$
Indeed $\int p_u^2=Z(2u)$ by symmetry and the trace formula. For the inequality, the interval with endpoints $2u,2c_1$ lies in $[B,v]$ by $2s-v\ge B$ and $u\le s/2$. The tent of height given by distance to the nearer endpoint, zero outside, is dominated by the tent for $[B,v]$. Integrate against $(\log Z)''$, or use increasing secant slopes. The two midpoints are $s$ and $rB$. Scalar transfer normalizations cancel.

Let $Y$ be the inner product in $C_s(u)$. Under $Q_0$, the empty gap between the two slabs in the other direction now has length $c_1$. On this longer circle let $J(q)$ be the expectation of $Y^2$ when this empty gap is $q$, the remaining gap $2c_1-2w-q$. The squared inner product uses the products $U_i^- U_j^-$ and their reflections on the opposite slab, with **shared** coins within each product. The same spectral argument gives convexity in $q$. In particular,
$$
 E_{Q_0}Y^2=J(c_1)\le\frac1{2K+1}\sum_{l=-K}^K J(c_1+ld)
                      \le \frac{3}{2K+1}.                         \tag{6}
$$
All gaps are admissible since $c_1\ge3w$. To obtain the last inequality keep one slab fixed on this circle and slide the other by the indicated offsets. Couple all terms using one sign list per time center. Each term has its own correct joint law, since no two slabs in that term overlap in their sign supports. Apply (2) with $M=2K+1$ to the moving vectors against the fixed one. This also applies on a circle by lifting the sequence of centers with stride $d$. The length of the used moving history including the sweeps is at most $3Kd+2a$. No estimate on the law at the new period has entered. Cauchy on $E_{P_0}Y$ using (5)–(6) proves (4).

## 4. Signal on one issued family

Use the selection and normalized comparison in PI147i §§3–4 with [PN144](wp144a.md)'s stated selection premises. Thus $m=m_N$, $L=L_p$, $n=L^3$. Use all spatial coarse grid sites on the specified cube. Keep PI's time-even fine functions $f_i$ at the issued coefficient, centered by their Gaussian mean, of modulus at most one and supported strictly inside a time slab of radius $a=c_0m$. They are the conditional means of the blocked exponential curvature readings minus the centering constant, with all channel randomness already integrated. Draw signs independently given the links with means $\tau f_i$ for $0<\tau<1$.

We specify the two estimates used. For each fixed $j>2c_0$ on the finite list below, the unfiltered expected dot product of sign vectors at separation $jm$ is $\tau^2[b(j)+e_j]$. By PI (5) and CW (5), $b(j)=\lambda_*j^{-8}+O(j^{-9})$, uniformly for the fixed first-stage choices with $\lambda_*\ge\lambda_{\min}>0$ on the same symbol. The absolute errors $e_j$ can be made as small as required by the choices below. Second, for fixed integer $R_0>c_0$ take the current list at time zero and the complete spatial rows $W$ at $-R_0m$ and $s/2-R_0m$. Then
$$
 n^{-1}E D_{\rm KL}(\mathcal L(S\mid W)\Vert{\rm Unif})
       \le \tau^2 b(2R_0)+C_{R_0}\tau^4+o_\tau(1)+C_{R_0}\delta .   \tag{7}
$$
This uses the **middle entropy** of PI (6). Conditionally on $W$, sample two reflected sign lists in the two independent halves and compare the entropy with the log collision against the uniform law. Jensen gives the ordinary-cube log moment of $\prod_i(1+\tau^2 f_i(0)f_i(-2R_0m))$. The exponential upper, even repetitions and deterministic mask there give (7) at $y$. At $x$ use the full-cube collision comparison CW (4)–(5) on the repeated pattern before dividing by the number of repetitions. The pressure error divided by the number of retained pairs is $O_{R_0}(\delta)$ since the count is of order $L^4$. For the first estimate use the same comparison for translated pairs at both small parameters $\pm z$. Its error in the mean is at most $C_j |z|+o_z(1)/|z|+\delta/(2|z|)$ as in CW §2. These are inputs on fixed stencils. There is no Gaussian estimate of a growing sign history.

Choose
$$
 d=2R_0m,\qquad K=\lfloor L/(32R_0)\rfloor .
$$
For large $L$, $w\le s/8$. Every past list in (3) lies in the **other half** relative to the newest observation, between the two pins $W$. Given $W$ the entire history and the current signs are independent by the Wilson row Markov property and fresh coins. Convexity of divergence gives $D$ in (3) at most $n$ times the left side of (7). Reflection gives the identical statement for the future lists. In particular $V/\tau^2$ can be made arbitrarily small in the order specified next. The rank term costs only $O(K/n)$.

Take a sufficiently large even $k>4c_0$. At $j=k/2,k$ use $u_j=(j-2c_0)m$. Replacing both normalized sign vectors by their residuals in the unfiltered dot product costs at most
$$
                         2\tau\sqrt V+V .                         \tag{8}
$$
For either cross term, condition on the fine links and the other slab's coins and average the unmodified list, whose conditional mean has norm at most $\tau$. Use Cauchy also on the term with two errors. It is essential here that $V$ measures loss of the **normalized vector**, with no factor $n$.

First fix $k$ so the asymptotic errors are below one percent of the leading terms and $60(\log2)/k\le\epsilon$. Then take $R_0$ large enough to make $b(2R_0)$ as small as required compared with $k^{-16}$. Choose $\tau$ small for (7), the comparison parameters $|z|$ small for the means, then $\delta$ small and request a sufficiently large fixed reference bar on the chosen witness. Finally require $L$ large to absorb $K/n$. In particular by (3), (7)–(8) one can require
$2\sqrt{V/\tau^2}+V/\tau^2+\max_j|e_j|\le .05\lambda_{\min} k^{-8}$.
Thus
$$
 C_s(u_k)\ge .8\tau^2\lambda_* k^{-8},\qquad
 C_s(u_{k/2})\le 300\tau^2\lambda_* k^{-8}.
$$
The ratio is at least $2^{-10}$, independently of $\tau$. Log convexity now gives, for $u\ge u_k$ up to the last disjoint placement,
$$
                 C_s(u)\ge c_2 e^{-20(\log 2)(u-u_k)/(km)} .        \tag{9}
$$
Set $u=\max\{u_k,\lceil(2s-v)/2\rceil\}$. Then $2s-v=B+2(s-rB)$, so $0\le u-u_k\le 3B/2$, $u\le s/2$ and $s-u\ge3w$ eventually for all $B$ in (1). Substitute into (4) with $K\asymp_{R_0}L$. This proves (1). All inputs preceding (9) are fixed before letting the period diverge. In particular the $o_\tau(1)$ in (7) is made small at the reference-bar selection, without any demand that it decrease with $B$.

## 5. Limits of the method

The bound (2) is of order one for a length comparable to $K$. One cannot improve its resulting average to $o(1/K)$ for arbitrary data. For example cycle through $K+1$ orthonormal vectors and use the vector at the middle of the moving interval as the test. The residuals equal the raw vectors and one of the squared inner products is one. For $K+1$ a power of two use the normalized rows of a Walsh matrix to obtain sign lists. Conversely on a constant sequence all residuals vanish and the unmodified vector has full overlap at every placement. Neither sequence is a Wilson argument. The large branching graph [BT147i §4](branch147i.md) fails the collision input for its labels. In particular one cannot substitute just a one-coordinate decay estimate for (7).

This separates a test of the balanced cost alone from an estimate of the two costs together. It leaves open the superpolynomial lower or polynomial upper on an arbitrary fixed interacting run and the shape cost at the corresponding times. The ordinary Wilson result requires the cited selection and Gaussian estimates only for its **lower signal**. The comparison (2)–(6) can be tested without them. [Finite controls](train149i.py) check both orders of the slabs, the common-arc likelihood, the deterministic bound and the entropy price.

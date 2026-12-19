# ER93. A summable improvement at the actual Wilson endpoint

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [DS93](scales93.md) f9335dea7 and [IT89](iterate89.md). Independent verification open.

Use the ordinary isotropic four-dimensional SU(2) Wilson circles in [QP93](quaternion93.md), fixed $0<\beta<\infty$, even spatial side $s\ge8$, period $4d$, $d\ge2$. Keep its notation and normalized norms on $n=6s^3$ pin links. Write $N=n/2$, $Y,W$ for the other rows at times $d,3d$ along the circle, $A_1$ for the first forward step from $X$ including temporal links, and
$$
 \delta=I(A_1;Y\mid J)/N,\qquad
 f(t)=\|E[a+c\mid O_t,Y,W]-E[a+c\mid O_t]\|^2 ,
$$
where $O_t$ displays both pins after independent heat of duration $t$ with unit-sphere Laplacian. Thus $f(0)=j(0)$ in [FL64 (3)](flow64.md) and $f$ is exactly [OP86](opposite86.md). Define
$$
   H=2048,\qquad c_*=(16\log H)^{-1},\qquad
   \rho(R)=\exp[-c_*(\log\log(e^e+R))^2].
$$
Uniformly in the two sizes,
$$
 \boxed{\begin{split}
 j(0)&\le C_\beta\sqrt{\delta\,\rho(1/\delta)}
                  \le C'_\beta d^{-1/2}\sqrt{\rho(d)},\\
 \|D_Z m_X\|^2&\le C_\beta \rho(1/\delta)\le C'_\beta\rho(d),\\
 n^{-1}E\sum_{\operatorname{dist}(i,j)>R}|\Sigma_{ij}|^2
      &\le C_\beta\rho(R) \qquad (R\ge1),\\
 f(t)-f(0)&\le C_\beta t\{\rho(1/\delta)+\rho(1/t)\}
                                        \qquad(0<t\le1).
 \end{split}}                                                       \tag{1}
$$
Use zero for $\rho(1/0)$. Distances are maximum-norm spatial torus distances between bases and include both pin rows. In addition, the estimates on the heat and Gaussian experiments in IT89 (2), [HS89](join89.md) (1) and (6) hold with error $C_\beta\rho(1/t)$ or $C_\beta\rho(1/r)$ at the respective small parameters. Here in HS89 (1) the error applies to the first comparison and the right side of the lower estimate as there.

The factor $\rho$ beats every inverse power of the logarithm. In particular for every finite $p\ge0$ we obtain
$$
 \sup_{s\ {\rm even}\ge8}\sum_{d\ge2}(\log d)^p j_{s,d}(0)^2<\infty,
 \qquad
 \sup_{s,d}\frac1n E\sum_{i,j}
      (\log(e+\operatorname{dist}(i,j)))^p |\Sigma_{ij}|^2<\infty . \tag{2}
$$
In the first estimate even summing the separate suprema in $s$ works. The earlier bound with a small fixed logarithmic exponent did not imply this. The power of $d$ in the endpoint upper is still $-1/2$. No uniformity as $\beta$ increases or exponential time bound is asserted.

## 1. Precisions and exteriors

Take $x_i=2^{-i^2}$, $\tau_i=2^{-i}$, $i\ge2$. At $x=x_i$ use the nested partitions of IT89 §4 with spatial tile side scale $x^{-8}$ and depth $k=x^{-4}$, including its single-tile convention. Use two versions in separate runs of the argument.

* For estimates unrestricted by $\delta$ use exactly the deterministic exterior of IT89 §3. This hides the whole open arc apart from the spatial rims when $d<2k$.
* For estimates using $\delta$ stop at the largest required index and require $\delta\le x_i^4$ at **every** index used. From each end hide up to depth $\min(k,d)$, revealing the terminal spatial row and all the middle, including $Y$ even when the two terminal rows coincide. As before disclose two-base inner rims of the tiles in the hidden layers. With a single tile there is no rim.

The modified records are nested. Smaller hidden blocks lie in larger ones, and once the time extent stops increasing the terminal stays put. Given the pins and the deterministic exterior the hidden blocks are independent. A random transport uses at most one such block. A smaller block prediction, conditional on the larger exterior, needs only its own larger block and given data, since the smaller rims and terminals separating it are inside that block or revealed. In particular there is no coupling through the common **fixed** terminal. The hidden predictor on one end has no dependence on the opposite pin in this second version, at fixed raw arc.

Here are the information costs for either version. Delete from the transport list just for this count the links within four bases of tile walls. Their fraction is $O(x^8)$. For the retained transports the terminal record has information at most $C_\beta n x^4$ given $J$. With a middle portion present this follows at each end from [BX88 (3)](boxes88.md) at depth $k\le d$, or the bound $N\delta$ at $d$ if capped there. The first steps at the two ends are independent given the middle and the pins, so the joint information is bounded by the sum. In the short uncapped case of the first version there is no terminal price. The rims cost at most $C_\beta n k x^8$ by data processing to the disjoint first-step variables and the uniform conditional divergence per rim link to Haar. Consequently QP93 applies. Also the cost of the entire deterministic exterior for a Gaussian **force** reading at precision $4x$ given $J$ is at most $C_\beta n x^4$, as in IT89 (6), since the omitted readings cost at most $C_\beta nx^9$ by the Gaussian shift even if their transports are disclosed.

## 2. A single step with an older comparison

We detail which estimates are retained from IT89, since the auxiliary transport observation and the spacing both change. Denote the current time scale by $x=x_j$. Use a convex average $g,v$ of earlier hidden and plane predictors with a common deterministic exterior (the latest in the average), as in [GS89](subtract89.md) §1. Use
$$
 u=g-v,\qquad \Gamma=\operatorname{Cov}(g,a\mid J),\qquad
 e=\|u\|^2+\|Du\|^2+(\Gamma,\Sigma).
$$
Let $B$ bound the old incidence counts in GS89. Write $\eta$ for an additional error in GS89 (2). For the new pair one can arrange
$$
 \begin{split}
 \|g_j-m\|^2+\|v_j-m\|^2&\le C_\beta x,\qquad
 \|Dg_j\|^2+\|Dv_j\|^2\le C_\beta,\\
 a_j^*:=\|g_j-v_j\|^2+\|Dg_j-Dv_j\|^2
           &\le C_\beta(e+\eta+B^{30}x^{1/4}+\tau_j).              \tag{3}
 \end{split}
$$
They satisfy DS93 (2), (4), the first five individual derivative bounds and the spatial support counts in IT89. For initialization the first line and these properties hold without an older comparison.

For the plane function use IT89 §§1–2, in particular its entropy estimate (4) on the array of many pairs. This step uses just the older comparison and the original clean law. It gives $h\in[x,2x]$ with
$$
       z_{\rm tile}(h)/(2h)\le\|Dm\|^2+C_\beta(e+B^{30}x^{1/4}).
$$
The crude $C_\beta$ bound is always available from BX88 (4) or [JP88 (5)](joint88.md), taking the smaller upper. Use DS93 (4) with $\tau_j$, then IT89 (5) with this loss. Thus $\|Dv_j-Dm\|^2\le C_\beta(e+B^{30}x^{1/4}+\tau_j)$. The testing step uses $\|Dm-Dv\|^2\le 2\|Du\|^2+2\|\Gamma\|^2$ from differentiating the exact mean, and $\|\Gamma\|^2\le(\Gamma,\Sigma)$.

For the hidden function use just the force reading of DS93, with the new deterministic exterior. Let $A(r)$ be the gain for the force without this exterior as in GS89, $A_+(r)$ the gain with it, both relative to $m$. Write $M_{+,r}$ for the posterior force covariance including the exterior. As in IT89 §3,
$$
 0\le\int_0^{4x}(A_+(r)-A(r))\,dr\le C_\beta x^4,\qquad
 A_+(r)\le C_\beta x\quad(0\le r\le 3x).
$$
The first bound follows by differentiating the information of the Gaussian output with the exterior given the pins. The second follows also from QP93. Both gains are monotone and the difference is nonnegative by projection. Select $b\in[2x,3x]$ with $A_+(b)\le A(b)+C_\beta x^3$. Then
$$
  x^{-1}\int_x^{2x}\|M_{+,r}-\Sigma\|^2\,dr
            \le C_\beta(e+\eta+B^{30}x^{1/4}).                    \tag{4}
$$
Indeed extend the integral to $[0,b]$. The integral of the posterior square is $A_+(b)-A_+(0)$, bounded above by $A(b)+C_\beta x^3$. Subtract $b\|\Sigma\|^2$ and use GS89 (1). In the remaining cross term the covariance $P_r$ of the predictions at fixed $J$ has normalized expected trace at most $C_\beta x$ and lies between zero and $\Sigma$. The split at the old block matrix $L$ in GS89 gives
$(\Sigma,P_r)\le C_\beta Bx+\sqrt e\sqrt{(\Sigma,P_r)}$, since $\|\Sigma-L\|^2\le e$. This proves (4).

Choose the precision in $[x,2x]$ meeting (4) pointwise up to a constant and DS93 (1) simultaneously. The latter is available on average by QP93 even for the modified records. For $g_j$ average the posterior at this precision back over the noise. By DS93 §1,
$$
 \|Dg_j-E[Da\mid J]-E_\xi M_{+,r}\|\le C_\beta\sqrt x.
$$
As $Dm=E[Da\mid J]+\Sigma$, (4) gives the required derivative approximation by Jensen. This proves (3). The same construction without (4) gives the crude initialization since DS93 (1) bounds the posterior force covariance square. Individual derivative bounds through order five follow from the bounded-incidence quotient calculation of HS89 §3. The one Gaussian likelihood at generated noise involves differences of candidate and actual forces, with bounded moments in each prescribed derivative.

For an average with largest input precision scale $x_{\rm old}$, GS89 (2) holds with $\eta=C_\beta\sqrt{x_{\rm old}}$. Indeed its $\bar V$ differs from $Dg-E[Da\mid J]$ in norm by at most this amount by the last display, with both norms bounded. The latter matrix has conditional mean $\Sigma-\Gamma$ and orthogonal remainder of squared norm at most $\|Du\|^2$ since $Dv$ is pin-measurable. This verifies the old input directly. In GS89 §§2–4 the older records can include the single generated reading and its independent noise as specified there. Only their deterministic exteriors need to be nested.

## 3. Increasing the number of comparisons at each stage

For $\ell\ge1$ take $h=H^\ell$ and use the indices $h\le i<13h$ at stage $\ell$. Let $A_\ell$ be the largest $a_i^*$ there. Use the crude construction at the first stage. Form two averages of length $h$ in the stage, on $[h,2h)$ and $[12h,13h)$. Write $\Gamma_0$ and $\Gamma$ for their conditional covariance matrices with $a$. By DS93 (6) both averages have squared value plus derivative error for $u$ bounded by
$$
                 C_\beta(A_\ell/h+2^{-h/2})=:D_\ell .
$$
Also $\|\Gamma\|^2,\|\Gamma_0\|^2\le C_\beta D_\ell$. Indeed the weighted divergence of $u$ on the full law has normalized variance bounded by this amount as in DS93 §3. Center in the two arcs as in [CT88 §2](tail88.md). Its mixed part is $(g-m)\cdot(c-m)$, so the expected trace of $\operatorname{Cov}(g\mid J)\Sigma$ divided by $n$ has this upper bound. In an eigenbasis of $\Sigma$, regression bounds the sum of $\lambda_i|\Gamma_{ij}|^2/\lambda_j$ over positive eigenvalues by that trace. Zero columns vanish and symmetry permits pairing the two ratios, bounding the Frobenius square. The same proof applies to each single pair with $a_i^*$ in place of $D_\ell$.

Use the later average as the old comparison in the next stage. The early one is needed to bound the remaining term of $e$. In fact
$$
 (\Gamma,\Sigma)\le \|\Gamma\|\,\|\Gamma_0\|
                      + C_\beta x_{2h}^{-24} x_{12h}.
$$
The matrix $\Sigma-\Gamma_0=E[Dg_0-Da\mid J]$ for the earlier average has entries bounded by $C_\beta$ with at most $C x_{2h}^{-24}$ per row and column, by the spatial ranges. Test it against the positive $\Gamma$ of normalized expected trace at most $C_\beta x_{12h}$ by DS93. The second term costs $C_\beta 2^{-48h^2}$. All the old incidence counts fit $B\le C x_{13h}^{-24}$ including the neighborhoods of a block, since these are contained in spatial balls of radius $C x_{13h}^{-8}$ on the two pins.

For $j$ in the next stage,
$$
      B^{30}x_j^{1/4}\le C 2^{(720\cdot13^2-H^2/4)h^2}.
$$
The exponent is negative. The old $\eta$ and the new $\tau_j$ are smaller than $C_\beta 2^{-h/2}$. Applying (3) to all the new indices therefore gives
$$
           A_{\ell+1}\le C_\beta(H^{-\ell}A_\ell+2^{-H^\ell/2}).
                                                                    \tag{5}
$$
All constants here are independent of the lengths of the averages. Thus
$$
    A_\ell\le \exp\{-\tfrac12(\log H)\ell(\ell-1)+O_\beta(1+\ell)\}.
                                                                    \tag{6}
$$
For example multiply (5) by $H^{\ell(\ell+1)/2}$ and iterate. The additive terms after multiplication are summable, leaving at most geometric growth. All estimates use only completed stages, so they work with the stopping rule in §1.

## 4. Returning to the actual rows

For a large $R$ and fixed positive constant $a_0$, take the last whole stage satisfying $x_{13h}^{-1}\le R^{a_0}$. Then $\log\log R=2\ell\log H+O_{a_0}(1)$. Hence (6) is bounded by $C_{\beta,a_0}\rho(R)$ with room in the exponent, since $1/(8\log H)>c_*$. This also applies to $e+\eta$ for its averages. Before any such stage is available we use the crude bounds with larger constants.

* For the spatial estimate use the unrestricted construction with $a_0=1/16$. Each $\Sigma-\Gamma_i$ vanishes beyond distance $C x_i^{-8}$ by the conditional derivative identity, so the far square is bounded by $\|\Gamma_i\|^2$ at large $R$. For the cross-end estimate use the modified construction with $R=1/\delta$, $a_0=1/1000$. At fixed arc no $X$ output of $g_i$ reads $Z$. Thus the cross block of $\Sigma$ equals that of $\Gamma_i$ and equals $D_Zm_X$. If $\delta=0$ take arbitrarily late stages.
* With this same modified choice let $p=E[a_X\mid J,Y]-m_X$ and $u=E|p|^2/N$. The terminal always includes $Y$, so $E[g_{i,X}\mid J,Y]=m_X+p$. Apply the single-step duplication of CT88 §3 with velocity the $X$ outputs of $g_i-v_i$, holding $Z$ fixed. In the comparison law the first backward step is drawn at $J,Y$ instead of $J$, at divergence $N\delta$. The change in expected divergence of the velocity is $Nu$ by the preceding mean identity. Its full-law squared divergence divided by $N$ is bounded by $C_\beta a_i^*$ by DS93 §3. Thus CT88 (7) gives for small flow duration $b>0$,
$$
    u\le\delta/b+C_\beta b\{\rho(R)+B\sqrt u\}+C_\beta B^4 b^2,
                     \qquad B\le C R^{24/1000}.
$$
  Here the first three individual derivatives have the bounds required in that flow. Use $u\le C_\beta\sqrt\delta$ from FL64 and $b=\sqrt{\delta/\rho(R)}$. Since $\rho(R)^{-1}=R^{o(1)}$, both incidence errors are bounded by $C_\beta\sqrt{\delta\rho(R)}$. This gives the first line of (1) by $j(0)=2u$. At zero information the conditional prediction already agrees. Use $\delta\le C_\beta/d$ from FL64 §1 and the bounded ratio of $\rho$ at fixed multiplicative rescalings for the estimates in $d$.
* For the estimate at positive heat take $R=\min(1/\delta,1/t)$ and $a_0=1/10000$ in the modified construction. Apply IT89 (3) with the two labels $Y,W$. Its $B f(0)$ term is at most $C_\beta R^{-1/2+24/10000}$ and $B^{30}t^{1/4}$ costs at most $C_\beta R^{720/10000-1/4}$. This gives (1), using the crude increase $C_\beta t$ for bounded $R$. In HS89 and GS89 use the unrestricted construction with just $1/t$ or $1/r$ in this choice. The same powers and (6) give the asserted heat and Gaussian estimates. For the upper on the conditional information use the subtraction in IT89 §5, which uses the same $e+\eta$ and $B^{30}t^{1/4}$.
* For (2) sum the first bound in (1) after squaring. The integral test reduces the tail to a constant times $\int^\infty \exp((p+1)v-c_*v^2)\,dv$ with $v=\log\log d$. For the spatial sum separate shells $e^k<\operatorname{dist}\le e^{k+1}$, bounding each by $C_\beta(k+2)^p\rho(e^k)$. Use the total covariance square at bounded distances.

The estimates use finite periods and uniform spatial bounds throughout. In particular they do not change the order of limits in OP86 (3). At any fixed positive $t$ the new bound still allows a positive limit for the increase of $f(t)$. Nothing here constructs the continuum fields, selects a unique vacuum or gives the positive physical edge.

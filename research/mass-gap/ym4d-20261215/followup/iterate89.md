# IT89. A power of a logarithm in the clean and short-time estimates

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument after [GS89](subtract89.md) and [HS89](join89.md) f88c71c6a. Independent verification open.

Use their ordinary isotropic four-dimensional SU(2) Wilson circle, with the joint norms on the two ends and both real half-force vectors. Fix $0<\beta<\infty$. There exists $\alpha=\alpha_\beta>0$ such that, with $l(x)=\log(e+x)$, uniformly over every even $s\ge8$, $d\ge2$,
$$
 \boxed{\begin{split}
 n^{-1} E\sum_{\operatorname{dist}(i,j)>R}|\Sigma_{ij}|^2
              &\le C_\beta l(R)^{-\alpha},\\
 \|D_Z m_X\|^2&\le C_\beta l(d)^{-\alpha},\\
 f(0)=j(0)&\le C_\beta d^{-1/2}l(d)^{-\alpha/2},\\
 f(t)-f(0)&\le C_\beta t\left(l(d)^{-\alpha}
                                  +l(1/t)^{-\alpha}\right),
                                         \qquad 0<t\le1 .
 \end{split}}                                                       \tag{1}
$$
Indices in the first line include both ends, with maximum-norm spatial distance of starting bases, $R\ge1$. The force gain $f$ is exactly [OP86](opposite86.md). Moreover the left sides of HS89 (1), first estimate, and (6) are bounded by $C_\beta l(1/t)^{-\alpha}$, and
$$
  \left|I_P(A;C\mid O)/(nt^2)-2\sigma\right|\le C_\beta l(1/t)^{-\alpha},
 \qquad |A(r)/r-\sigma|+
 \frac1r\int_0^r\|M_q-\Sigma\|^2\,dq\le C_\beta l(1/r)^{-\alpha}       \tag{2}
$$
for $0<r,t\le1$ in the respective heat and Gaussian experiments. This replaces the double logarithms of CT88 and JP88 by a power of a single logarithm. The constants are not uniform as $\beta$ grows. No exponential in $d$ or vanishing at a fixed positive $t$ follows.

## 1. Heat with a collection of other rows

Fix a coarse pair $g,v$ as in GS89 §1, with $e,B$ there. For this section and §2 assume the high derivative bounds of HS89 and $\|Dv\|\le C_\beta$. Let $D$ be any list of other exact time rows. In this paragraph $D$ as a prefix on functions still denotes the frame derivative. Use
$$
 m'=E[F/2\mid J,D],\quad P_D=\operatorname{Cov}(m'\mid J),\quad
 f_D(t)=4\big(\|E[m'\mid O_t,D]\|^2-\|E[m\mid O_t]\|^2\big).
$$
Then $0\preceq P_D\preceq\Sigma/2$, $[P_D]=f_D(0)/4$ and
$$
 f_D(t)-f_D(0)\le C_\beta t\{e+B^{30}t^{1/4}+B f_D(0)\}.             \tag{3}
$$
Indeed the change equals $4(z-z')$ for the two prediction losses at duration $t$, with $z$ as in HS89 and $z'$ defined using $m'$ and the extra list. Suppose $z'\le z$, or we are done. By conditional heat differentiation, $z'/(2t)$ is the time average of the expected derivative square of $\widehat m'_w=E[m'\mid O_w,D]$. Test this square against $Dv(O_w)$. Uniformly through $w\le t$ the inner product differs from $(Dm',Dv)$ by at most $C_\beta B^5\sqrt t$. To see this integrate by parts on the display. This gives minus the pairing of $\widehat m'_w$ with the component Laplacians of $v$, and minus twice the contraction of $Dv$ with the outer square of $\widehat m'_w$, since the conditional score is $2\widehat m'_w$. Return all inputs to $J$ by bounded individual derivatives and displacement. Return $\widehat m'_w$ to $m'$ by bounded components and second norm error $\le\sqrt{z'}\le C_\beta\sqrt t$, using monotonicity of the prediction loss. Integrate by parts back at $J$. The square of the test has the same replacement bound by counting its entries. Since the conditional label score is $2(m'-m)$,
$$
   z'/(2t)\ge \|Dm\|^2-\|Dm-Dv\|^2-4(P_D,Dv)-C_\beta B^5\sqrt t .
$$
The derivative error costs $C_\beta e$ as in HS89 §1. Use the pointwise operator bound on $Dv$ and HS89 (1) to get (3). There is no restriction on the number of labels in this estimate.

If the nearest labelled rows on either side of each pin are at least $k$ steps away with $2\le k\le d$, then $f_D(0)\le C_\beta/\sqrt k$. Indeed each arm prediction at an end uses only its closest label in that arc. If there is none it is unchanged. Otherwise the first-step conditional information at the pins costs at most $C_\beta n/(k-1)$ by [BX88 (3)](boxes88.md) and monotonicity along the arm. The elementary duplicate-step test of [FL64 §§2–3](flow64.md) gives the claim on each arm separately. Cauchy suffices for their sum.

## 2. Paying for localization of a display

For a finer parameter $0<x\le1/4$ take $k=\lceil x^{-4}\rceil$, tile side scale $R=\lceil x^{-8}\rceil$ and side lengths in $[R,2R]$ with a single tile if necessary. A tile keeps the spatial links based in it on **both** pin rows. Write $\widetilde m_w$ for the concatenation over tiles of the predictions of their entries of $m$ from their own displayed links only. Set
$$
 z_{\rm tile}(w)=\|m-\widetilde m_w\|^2,\qquad
                     E_x=e+B^{30}x^{1/4}.
$$
We claim
$$
       \int_0^{2x} (z_{\rm tile}(w)-z(w))\,dw
                                      \le C_\beta x^2 E_x .         \tag{4}
$$
Using the boundary cost on a whole long cylinder for a **single** pair would give $C_\beta d/R$, which need not be small.

Take $p=\max(1,\lfloor 2d/k\rfloor)$ pairs with origins spaced around the time circle modulo $2d$ at $\lfloor j(2d)/p\rfloor$, $0\le j<p$. Include their opposite partners. If $p\ge2$ each gap is at least $k$ and $k\le d$. Always $d/p\le k$. Heat them all independently to the same time $w$. For a list of random variables use total correlation, the sum of their entropies minus their joint entropy with respect to product Haar. It is divergence to the product of the marginals and decreases under separate channels.

Form the rectangular array of pairs by tiles. Let $C_{\rm row}$ be the sum of the spatial total correlations inside individual pairs, $C_{\rm col}$ the sum of the temporal total correlations within tiles, $C_S$ the total correlation between whole tile columns, and $C_T$ that between whole pairs. Direct cancellation of entropies gives
$$
 C_{\rm row}=C_S+C_{\rm col}-C_T,\qquad
 \operatorname{drop} C_{\rm row}\le C_S(0)+\operatorname{drop} C_T
$$
where drop means value at zero minus value at $2x$. Initially $C_S(0)\le C_\beta n d/R$ by comparing the full law to that with cross-tile plaquettes removed, then projecting to the array. Indeed the cut law factors across tiles, and at most $C n d/R$ plaquettes changed, or none with a single tile.

Heat differentiation gives $\operatorname{drop} C_{\rm row}=4np\int_0^{2x}(z_{\rm tile}-z)$. The score of each tile marginal is precisely twice its displayed prediction. The drop of $C_T$ is the integral of the sum of squared score gains on each pair from the other displays. Each term is bounded above by $n f_D(w)$ with those other pairs **clean**, by nested observation or conditional projection. For $p=1$ this drop is zero. Otherwise use (3) with $f_D(0)\le C_\beta x^2$. Dividing by $np$ gives (4) since $d/(pR)\le C x^4$. This argument requires no independence between temporal pairs and no bound on their initial total correlation.

Consequently one can choose $h\in[x,2x]$ with $z_{\rm tile}(h)/(2h)\le\|Dm\|^2+C_\beta E_x$ by HS89 (1). Average the derivative square of $\widetilde m_w$ over $0\le w\le h$. By the tile heat quotient identity of BX88 §3 this equals $(z_{\rm tile}(h)-z_{\rm tile}(0))/(2h)$. Choose a time with derivative square no larger than that average and put $v_x(J)$ equal to the corresponding prediction averaged back over its heat noise. Then
$$
 \|v_x-m\|^2\le C_\beta x,\qquad
 \|Dv_x-Dm\|^2\le C_\beta E_x.                                    \tag{5}
$$
Here the value bound follows from monotonicity and the crude $O_\beta(x)$ bound for $z_{\rm tile}(h)$, the latter also following directly from BX88 (4) and JP88 (5) with the present $k,R$ (use the cut bridge if $d<4k$, the Perron predictor otherwise). Derivative commutation and Jensen give $\|Dv_x\|^2\le\|Dm\|^2+C_\beta E_x$. To see (5) without losing a square root, expand $\|Dv_x-Dv\|^2$ and replace $(Dv_x,Dv)$ by $(Dm,Dv)$ at cost $C_\beta B^2\sqrt x$ by one integration by parts against the old local $Dv$. Then use $\|Dm-Dv\|^2\le C_\beta e$ twice. We can also enforce $\|Dv_x\|^2\le C_\beta$ by the crude bound at $h$. The component derivative bounds through order five follow as in HS89 §3. In this procedure $v_x$ is allowed to use the other end in the same spatial tile.

## 3. Paying for localization of the hidden predictor

Use the same spatial tiling. For $d\ge 2k$ reveal the middle from depth $k$ at either end, inclusive of the two terminal rows. For smaller $d$ hide the whole open arc. In either case reveal the two-base inner rims through the hidden layers, with no rim for one tile, as in JP88 §1. Denote the resulting record by $G_x$. The information about a Gaussian reading of $a$ at precision $4x$ given $J$ costs
$$
             I(Y_{4x};G_x\mid J)/n\le C_\beta x^4 .               \tag{6}
$$
For the terminal cost use BX88 (3) from each end. More explicitly, the information about the two first steps together from the middle is at most the sum of their separate informations, since they are independent given the middle and pins. Each uses the closest terminal. The interior readings then cost at most $C_\beta k/R$ for the rims by the conditional rim argument of BX88 §1. The readings whose transports touch the rims cost $C_\beta x/R$ even given all other readings and terminal data. For the short case the same rim argument has $2d<4k$ layers and no terminal cost. This proves (6). Revealing the first steps noiselessly at the walls would invalidate this accounting.

Use a transport observation at precision $v'\in[x^{5/2},2x^{5/2}]$ as in GS89 §5. Let $A_+(q)$ be the gain on $a$ from this observation, $G_x$ and the force observation at $q$, given $J$. By GP88 (3) and its output divergence proof, $A_+(q)\ge A(q)$,
$$
 \int_0^{4x}(A_+(q)-A(q))\,dq\le C_\beta x^{5/2},\qquad
 A_+(q)\le C_\beta x\quad (0\le q\le3x).
$$
For the second bound use monotonicity and the integral bound together with $A(q)\le C_\beta q$. Choose $b'\in[2x,3x]$ with $A_+(b')\le A(b')+C_\beta x^{3/2}$. By GS89 (1) with its extra error $\eta$,
$$
  \frac1x\int_x^{2x}\|M_{+,q}-\Sigma\|^2\,dq
                         \le C_\beta(E_x+\eta).                   \tag{7}
$$
Indeed extend the nonnegative integral to $[0,b']$. The integral of the first square there equals $A_+(b')-A_+(0)$ by GP88. Drop the subtraction for an upper bound. In the cross term use $E[M_{+,q}\mid J]=\Sigma-P_{+,q}$ with $[P_{+,q}]\le C_\beta x$. Split at the **old** $L$ as in GS89 §4 to pay $C_\beta(B x+e)$. This proves (7), uniformly in $v'$.

Average also in $v'$. The mean of $x^{3/2}\|\operatorname{Cov}(a,q_{\rm tr}\mid J,\text{all readings and exterior})\|^2$ is bounded by $C_\beta$ by the second precision derivative as in GS89 §5. Choose a pair in the rectangle satisfying this bound, (7) pointwise up to a constant, and $\|M_{+,q}\|^2\le C_\beta$ (whose average bound follows already from $A_+(2x)$). This is possible by Markov's inequality. Average the chosen prediction over its noises at the actual arc to get $g_x$. The proof in GS89 §5 and conditional Jensen give
$$
 E[g_x\mid J]=m,\quad \|g_x-m\|^2\le C_\beta x,\qquad
       \|Dg_x-Dm\|^2\le C_\beta(E_x+\eta).                         \tag{8}
$$
In particular $g_x$ reads just one end near each output when $d\ge2k$. This property is used only for the hidden predictor.

## 4. The iteration

Take $x_i=2^{-M^i}$ for $i\ge1$, $M=2^{20}$. Use nested spatial partitions by successively bisecting each coordinate interval into integer halves when its length is at least twice the desired scale, starting at the full torus interval. At larger side scales the hidden boxes enlarge. Their exterior is contained in every earlier exterior, since their rims lie in earlier rims and the time depth increases. The convention without a rim on a single tile preserves this nesting. Separate end blocks become a single time interval when $d<2k$. A finer spatial block cannot cross a larger block's wall. Conditional hidden integrations for its outputs read only that larger block and the revealed data, including the finer rims and its terminal within that block or the revealed data. This verifies the block assumptions of GS89. All pin counts $B$ there for averages up to index $i$ are at most $C x_i^{-24}$ by the common spatial radius bound and two pin lists. The powers used below allow this absolute factor.

Write $u_i=g_{x_i}-v_{x_i}$ and $a_i^*=\|u_i\|^2+\|Du_i\|^2$. The first finitely many pairs can use the same constructions with only the crude bounds, choosing a time by averaging on $[0,x_i]$ and precisions by the crude GP88 bounds. All $a_i^*$ are bounded by $C_\beta$.

For an average over $K$ consecutive indices starting at $b$, with $a^*$ the largest individual cost in the group, the cost of the average satisfies
$$
          \|u\|^2+\|Du\|^2\le C_\beta(a^*/K+x_b^{1/4}).
$$
Indeed for $i<j$ integrate by parts against $Du_i$ in the full clean law. The cross inner product is at most $C_\beta x_i^{-24}\sqrt{x_j}$ as in QR88 §3. These cross bounds and the value cross bounds sum to at most $C_\beta x_b^{1/4}$ uniformly in $K$. Double centering the divergence as in [CT88 §2](tail88.md) gives $\|\Gamma\|^2\le C_\beta(\|u\|^2+\|Du\|^2)$, using the symmetry of $\Gamma$.

For index $j>2K$ use the average of the last $K$ earlier pairs in §§1–3, with $G$ their latest deterministic exterior. Take as comparison the average over the preceding $K$ indices, with covariance $\Gamma_0$. Put $b=j-2K$ and let $a^*$ now be the maximum over both groups. Then
$$
 (\Gamma,\Sigma)\le \|\Gamma\|\|\Gamma_0\|
                  +C_\beta x_{j-K-1}^{-24} x_{j-K}.
$$
Indeed $\Sigma-\Gamma_0=E[Dg_0-Da\mid J]$ has bounded entries and that earlier support count in each row and column. Also $[\Gamma]\le C_\beta x_{j-K}$ by the value bound on the posterior **before** averaging its noise. Thus $e+\eta\le C_\beta(a^*/K+x_b^{1/4})$, using GS89 §5. Equations (5) and (8) now give
$$
            a_j^*\le C_\beta\{a^*/K+x_{j-2K}^{1/4}\}.             \tag{9}
$$
In fact $B^{30}x_j^{1/4}\le C x_{j-1}^{1/4}$ by the choice of $M$. No constant in (9) depends on $K$. Choose one fixed integer $K$ large enough that the coefficient of $a^*$ is at most $1/4$. Induction gives $a_j^*\le C'_\beta 2^{-j/(2K)}$ since the maximum in the previous $2K$ entries loses at most a factor two, and the inhomogeneous term decays faster. Equivalently this is $C''_\beta l(1/x_j)^{-\alpha}$ with $\alpha=\log 2/(2K\log M)$. The same bound holds for $e+\eta$ of the averages used at $j$, increasing the constant for the first indices.

## 5. Reading off the estimates

* For a single pair $\|\Gamma_i\|^2\le C_\beta a_i^*$ as above. Off its spatial range $C x_i^{-8}$ the covariance $\Sigma$ equals $\Gamma_i$. The cross-end block also agrees whenever $d\ge 2\lceil x_i^{-4}\rceil$ by (8) and the absence of the other end from $g_{x_i}$. Choose the largest fitting index. Adjacent logarithms differ by a fixed factor, so these bounds give the first two lines of (1).
* For the actual middle row, use [CT88 §3](tail88.md) with just $u_i$ restricted to its $X$ outputs, and the first-step duplication on that side. Take the largest $i$ with $x_i^{-1}\le d^{1/1000}$. Its terminal is strictly before the middle row for large $d$ and the record includes that row. Hence $E[g_{x_i,X}\mid X,Z,Y]=E[a_X\mid X,Z,Y]$ by the tower property. The $Z$ input to $v_{x_i}$ stays fixed. The normalized variance of the restricted divergence is at most $C_\beta a_i^*$ by the full local Hessian bound. In CT88 (7) replace $k_0^{-1}$ by $C_\beta l(d)^{-\alpha}$, use $\delta\le C_\beta/d$, the elementary $u_{\rm CT}\le C_\beta d^{-1/2}$, $B\le C d^{24/1000}$ and duration $d^{-1/2}l(d)^{\alpha/2}$. The terms $B\sqrt{u_{\rm CT}}$ and the quadratic remainder after dividing by the duration are smaller than the required rate. This proves the third line.
* For the fourth take $j$ largest with $x_j^{-1}\le\min(d,1/t)^{1/10000}$ and use (3) with the average at $j$. The term $B f(0)$ costs at most $C_\beta d^{-1/2+24/10000}$ and $B^{30}t^{1/4}$ costs at most $C_\beta t^{1/4-720/10000}$. Bounded ranges, including when no such index is available, follow by the crude uniform $O_\beta(t)$ upper on the change.
* Use the same choice with just $1/t$ or $1/r$ in HS89 and GS89. To check the upper half of the information estimate, the proof of HS89 §3 gives the lower bound on $D(R\Vert Q)/n$ with the term $2t z_a$. Its (4) and lower bound on $z$ give $z_a\ge 2t\sigma-C_\beta t\mathcal E$. Subtract this divergence lower bound from the full divergence upper before subtracting the information in HS89 (3). This proves (2). For bounded ranges use TZ88 (4), GP88 (3) and the crude derivative square bounds.

At fixed positive duration the last line of (1) still allows positive loss at unbounded separation. In (4) a partition held fixed leaves a wall cost, while refining it as $t$ increases is not covered by the small-time expansion. The physical exponential tests and the continuum requirements are separate.

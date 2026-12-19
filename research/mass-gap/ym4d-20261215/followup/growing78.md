# GI78. Plane information and its loss at growing time separation

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [two-slab][two] (708), (721)–(724), [XC70 (2)](cross70.md), [BR65 §2](bridge65.md), [TP65](pressure65.md), [PN65 §1](pin65.md), [AC66](arc66.md) and [CB66](cubic66.md). Independent verification open.

## 1. Uniform estimate

Use any translation-invariant infinite four-dimensional isotropic SU(2) Wilson Gibbs probability $\eta$ at sufficiently large $\beta$. Write $J_\eta(j)$ for the information per base between the spatial planes at times zero and $j$ in (721). Take the spatial volume limit at that coupling and separation. Use natural logarithms. Put
$$
 T=\log(2\beta),\quad \epsilon=\beta^{-1/3}T^{2/3},\quad
 L=\lceil(\beta T)^{1/3}\rceil,\quad M=\epsilon^{-1/4},
 \qquad E(p)=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(p_i/2)} .
$$
With $dp$ probability Haar in three Fourier coordinates and absolute constants,
$$
 \boxed{\quad
 A(j)=-3\int\log(1-e^{-2jE(p)})\,dp,\qquad
 |J_\eta(j)-A(j)|\le C\sqrt\epsilon/j
                  \quad(1\le j\le M).\quad}                       \tag{1}
$$
For $j\ge M$ one has $J_\eta(j)\le C M^{-3}$. In particular for $j\to\infty$, $j^4\epsilon\to0$,
$$
 \boxed{\quad j^3 J_\eta(j)\to\pi^2/240,\qquad
       j^4[J_\eta(j)-J_\eta(j+1)]\to\pi^2/80,\qquad
       J_\eta(j)/a_\beta(2j)\to 1/2.\quad}                         \tag{2}
$$
The constants in (2) apply across all the states, including the maximizers in (722). Here $a_\beta$ is the normalized log heat per spatial base in (721).

[ME78](entropy78.md) uses finite-window convergence at fixed lag. The different argument here bounds the error even when the separation grows. The thermal input for $u\ge4$ is the stronger earlier estimate of TP65 (1) with CB66 §4, namely
$$
             |a_\beta(u)-2A(u/2)|\le C u\epsilon .                \tag{3}
$$
This follows in the same normalization by TP65 (3). [TP78](thermal78.md) gives a separate pressure computation, including period two, with no such uniform error. Equation (3) alone permits a factor of two too much in (1).

## 2. Divergence of short bridges in an arbitrary infinite law

We transfer the Gaussian comparison to a strip in $\eta$. A bound for ordinary Wilson tori alone would not identify the strip in every phase. Take a spatial cube of side $s$ a multiple of $2L$, and $u$ consecutive time layers, keeping all outgoing links at their bases. Denote this marginal by $P$. Regard the variables temporarily as a torus. Let $P^\circ$ be the genuine periodic Wilson probability there. At the same fixed $\beta$, as $s,u\to\infty$,
$$
    D(P\Vert P^\circ)\le C\beta s^3 u (s^{-1}+u^{-1}).             \tag{4}
$$
Indeed in the Gibbs conditional on all other links, only plaquettes at the cuts differ from the periodic prescription, and the log oscillation per term is at most $2\beta$. This bounds the log density ratio even after normalization and mixing.

Use the spatial forest coordinates of TP65 §1 and the full probability $Q$ in PN65 §1 with tile side $L$. Tree and intertile variables and temporal root links are Haar under $Q$. Given those links the scaled exponential coordinates have the normalized Gaussian density from TP65 (4), with the given root rotations and unbounded Euclidean domains. The same coordinate transformation on $P$ and $P^\circ$ preserves (4). The following estimate is for the entire box, $V=s^3u$,
$$
                \limsup_{s,u\to\infty} D(P\Vert Q)/V
                                                     \le C\epsilon. \tag{5}
$$

First verify the fourth moments needed for the change of law. In any coordinate direction, for a transverse edge compare its quaternion value $v_i$ at consecutive layers by transporting its ends along the two actual straight rails. The forward and backward one-step conditional predictions in the current frame given the entire current plane coincide by (708). The forward prediction is unchanged on adding the whole past, and the backward prediction is unchanged on adding the whole future, by the conditional independence there. Thus the telescoping proof of BR65 §2 works with no remote pin and zero internal discrepancies. In detail, the sum of forward errors $v_{i+1}-g_i^+$ in the initial frame is a martingale sum and the sum of reverse errors $v_i-g_{i+1}^-$ is one in the final frame. Here $g_i^\pm$ are the two predictions, transported with the terms. Only after summing move the latter sum to the initial frame by a common isometry. Subtract the sums and add the two end errors as in BR65. Each summand has fourth norm at most twice the one-step chord norm, which is at most $C/\sqrt\beta$ by XC70 (2). The squared fourth norm of either sum is at most three times the sum of the squared fourth norms by the second derivative argument there. The scaled chord of a thin rectangle of length $b$ therefore has fourth norm at most $C\sqrt b$. This uses the full infinite planes even for an edge lying in the finite display.

Sliding an edge along the successive tree runs as in TP65 §3 now gives fourth norm at most $C\sqrt L$ for each scaled coordinate, including temporal deviations except at the artificial last-to-first step. There the crude deterministic bound $\pi\sqrt\beta$ suffices. The spatial cut only affects links outside the internal tiles. For fixed $\beta,L$ the sum of fourth moments over the coordinates is at most $C V(L^2+\beta^2/u)$. The same bound holds after local face repetitions or rotations, with an absolute constant.

To justify (5), write $H$ for the periodic shifted action, $Q_0$ for the quadratic cost in CB66, and $D=D(P\Vert Q)$. The density comparison CB66 (8) becomes
$$
 D+E_P\sum_{\rm tiles}\log(J_I/J_O)
  \le D(P\Vert P^\circ)+(s/L)^3\log J_I-\log Z_{s,u}+E_P(Q_0-H).
$$
The extra term is essential. The determinant price on the left is nonnegative pointwise. Use CB66 (7) for the partition term on the **ordinary** torus. The estimate of the action difference under $P$ uses CB66 §§1–3 as follows. The fourth-order remainder costs $C V(L^2+\beta^2/u)/\beta$. For the cubic, adjoin the two conditional Gaussian lists at the same root rotations and orthogonally mix as in CB66 (5). The conditional linear mean of the first list of faces costs at most $\sqrt{2D}$ in total second norm. The cross products of coordinates of the other two lists cost $C\sqrt{V(L^2+\beta^2/u)}$ in total second norm by Cauchy and the summed fourth moments. The contraction with two Gaussian coordinates costs $CL\sqrt{VD}$ and the other two contractions cost $CV(L^2+\beta^2/u)^{1/4}$ by CB66 (3) and Hölder. These estimates use no torus symmetry of $P$. Multiply by $1/\sqrt\beta$ and absorb $D/2$. After division and the large-box limit at fixed $\beta$ the resulting upper is
$$
             C(T/L+L^2/\beta+\sqrt{L/\beta})\le C'\epsilon ,
$$
as claimed. In particular the crude bound at the artificial step is removed before varying $\beta$.

Fix $0<l<R<S$ in integer units, and let $u=mS$. At the time multiples of $S$ disclose the complete spatial rows in the box. Disclose all temporal root links as well. Under $Q$, on integrating the longitudinal variables as in TP65 §2, the remaining interior row lists in different intervals are conditionally independent bridges. Given the endpoints and rotations **of its own interval**, a bridge has the same kernel as with all the disclosed data. Spatial tree and unused row links have independent Haar references. This statement uses forest coordinates of the rows, which are individually invertible on the true support. A cut edge regarded as wrapping in this change of variables poses no problem for invertibility within a row.

Use $X_i^s$ for the raw row at time $i$ on the spatial cube and $H_S$ for the actual root links on $[0,S)$. Let $\mathcal C=(X_0^s,X_S^s,H_S)$, and $Q_{\mathcal C}$ denote the reference bridge law projected to the two interior rows $l,R$ in forest coordinates. Write
$$
 d_s= E_P D\big(P((X_l^s,X_R^s)\in\cdot\mid\mathcal C)
                                          \Vert Q_{\mathcal C}\big)
$$
in those coordinates. The entropy chain rule gives $(m-1)d_s\le D(P\Vert Q)$. Indeed keep each of the first $m-1$ intervals and discard the last one crossing the seam. Condition first on the full disclosure and earlier projected rows. Reducing that conditioning to the indicated endpoints and roots decreases each mean divergence by convexity with the reference fixed. All these marginal costs are identical in $P$ by actual time stationarity. Consequently
$$
                    \limsup_{s\to\infty} d_s/s^3\le C S\epsilon .   \tag{6}
$$
Here $d_s$ no longer depends on $m$ and the limsup is along the chosen multiples. This use of disjoint intervals avoids an unknown entropy price for the two endpoint laws.

## 3. Four rows and a cancellation

For a positive integer $j$ take $(l,R,S)=(3j,4j,7j)$. The cost of adding $H_S$ to the conditioning in $I_P(X_l^s;X_R^s\mid X_0^s,X_S^s)$ is in absolute value at most $C s^3 S T/L^3$. Indeed the change is a difference of two conditional informations involving $H_S$. Either is at most the mean divergence of its conditional law given all non-root links from product Haar. The root links are actual links since the spatial gauge at each root is identity. Given every other link the density of one such link is bounded by $C\beta^{3/2}$ against Haar by integrating a radius-$1/\sqrt\beta$ cap at the weight maximum, as in FG78 §3. Chain over these links and condition down. No root rotations have been given free of charge.

Let $W$ be the log ratio of the reference conditional density at row $l$ with row $R$ known to that without it, both given $\mathcal C$. Then
$$
       |I_P(X_l^s;X_R^s\mid\mathcal C)-E_P W|\le d_s .
$$
Before the spatial limit the discrepancy is the difference of two nonnegative conditional divergence costs each bounded by $d_s$ by the chain rule. Under $Q_{\mathcal C}$ rotate each tile's interior to the initial frame. In a transverse mode of energy $\omega$ the bridge variances for the two predictions are
$$
       v_b=\frac{\sinh(l\omega)\sinh((b-l)\omega)}
                   {\sinh\omega\,\sinh(b\omega)},\qquad b=R,S .
$$
The first prediction uses the intermediate value at $R$. The other uses the endpoint at $S$. The formula follows from the two principal minors on either side of $l$ in the path precision with diagonal $2\cosh\omega$ and off-diagonal $-1$. Conditional on $\mathcal C$, even for arbitrary endpoint values, the standardized errors are centered normals with correlation $\sqrt{v_R/v_S}$ by nested projection. The reference mean for $W$ is
$$
 w_s=\tfrac32(s/L)^3\sum_\nu n_\nu\log(v_S/v_R),
$$
with TP65's mode multiplicities $n_\nu=(\#\{i:\nu_i>0\}-1)_+$ at $p=\pi\nu/L$, $0\le\nu_i<L$. Each color contributes a centered difference of half squares after subtracting the mean. Thus as in AC66 (5),
$$
 \log E_{Q_{\mathcal C}}\exp(t(W-w_s))
                        \le C t^2 s^3 j^{-3},\qquad |t|\le1/2 .    \tag{7}
$$
Indeed the contribution per color to the log moment is $-\tfrac12\log(1-t^2(1-v_R/v_S))$. The factor $1-v_R/v_S$ is bounded by one and decays as $C e^{-2j\omega}$ above $j\omega=1$. Summing uses $\omega\ge c|\nu|/L$ and no zero mode. Estimating the two squares separately would lose $j^{-3}$.

Entropy duality conditional on $\mathcal C$ with both signs of $t$ gives an error at most $d_s/t+C t s^3 j^{-3}$ about $w_s$. Take $t=j^2\sqrt\epsilon/2$ for $j\le M$. Apply (6) and include the root cost and the conditional divergence difference. The total error per base in the spatial limit is at most $C\sqrt\epsilon/j$ since $j\epsilon\le\sqrt\epsilon/j$.

Define $\mathcal D f(j)=f(j)-2f(4j)+f(7j)$. The actual four-row conditional information per base tends to $\mathcal D J_\eta(j)$. For the ordered times $t_1<\cdots<t_k$, the joint spatial entropy rate equals $k$ times the single-plane rate minus $\sum_{i<k} J_\eta(t_{i+1}-t_i)$. Indeed apply (723) to each increment and (708) to remove the earlier full planes. Expanding the four entropies gives the assertion. On the reference side,
$$
   \log(v_S/v_R)=
    2\log(1-e^{-8j\omega})-\log(1-e^{-2j\omega})-\log(1-e^{-14j\omega}).
$$
The grid sum $w_s/s^3$ differs from $\mathcal D A(j)$ by at most $C/L$. Use TP65 §5 on each term, including the omitted faces. Explicitly the gradient of each log is bounded by $C/|p|$ and its size by $C+\log^+(1/|p|)$ independently of the positive integer multiplier. Sum the cell errors away from zero, the logarithmic cost on the omitted coordinate planes and the origin cell separately. Off the planes the multiplicity is two. Since $L^{-1}\le C\epsilon$ we have obtained
$$
            |\mathcal D(J_\eta-A)(j)|\le C\sqrt\epsilon/j
                                                    \quad(j\le M). \tag{8}
$$

## 4. Recovering the two-row rate

The scale choice in §3 matters. For $M<j\le 7M$ use (721) and (3), and $A(j)\le C j^{-3}$ from the linear lower bound on $E$. This gives $|J_\eta(j)-A(j)|\le C M^{-3}\le C'\sqrt\epsilon/j$ there. In (8) the weighted absolute error $j|J_\eta(j)-A(j)|$ is at most $C\sqrt\epsilon$ plus $2/4$ and $1/7$ times the corresponding weighted errors at $4j$ and $7j$. These coefficients sum to less than one. Descending induction proves (1), and monotonicity gives the bound beyond $M$. The equally spaced choice $j,2j,3j$ for the inner separations would give $2/2+1/3>1$ in this estimate.

Rescale the integral as in ME78 (1) for the first limit of (2). The error after rescaling is at most $C j^2\sqrt\epsilon$. The last limit follows from (3). For the middle limit $J_\eta$ is a convex sequence. Use the same four-row entropy formula at times $0,1,j+1,j+2$ to get $J_\eta(j)-2J_\eta(j+1)+J_\eta(j+2)\ge0$ by conditional information. Bound the one-step loss by the forward and backward losses per step at distances $\lfloor h j\rfloor$ for $0<h<1/2$. Take the growing window first at fixed $h$, then $h$ down to zero, obtaining three times the first coefficient.

At the upper end of (1) the error can be as large as the main term. A constant positive tail of order $M^{-3}$ or smaller at fixed $\beta$ is not excluded. The difference operator even annihilates constants. The argument does not give a positive physical rate, select an interacting calibration or settle the signed pressure complement.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
